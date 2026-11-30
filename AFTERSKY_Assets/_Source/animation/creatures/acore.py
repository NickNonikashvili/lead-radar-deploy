"""AFTERSKY creature animation core (Blender 4.0, headless).

Conventions
-----------
* Models face -Y in Blender, Z up, 1 unit = 1 stud. Character's right = -X (Blender).
* All motion is authored in a CHARACTER FRAME that matches Roblox: x = character right, y = up, z = back
  (the character faces -z).  Blender world = CW @ char  ->  (x, y, z)char = (-X, Z, Y)blender.
* Rotation channels use Roblox CFrame.Angles(x, y, z) = Rx @ Ry @ Rz in degrees, applied in the
  parent-carried rest frame at the bone head (exactly a Motor6D-style local rotation):
     +x : pitch "front up" (lean back / a hanging limb swings forward)
     +y : turn left (counter-clockwise from above)
     +z : roll so the character's right side goes up (raises the right arm sideways)
  Per bone this is converted to Blender's bone-local quaternion with the bone's rest orientation
  (head->tail direction + roll):  q_local = W^T R W  (W = rest bone basis in char space).
* Positions are authored as (right, up, forward) studs and converted with fwd(); 'char' vectors are (x, y, z).
"""
import bpy, math, os, json, time
from mathutils import Matrix, Vector, Quaternion

FPS = 30
REST_FRAME = -10
CW = Matrix(((-1, 0, 0), (0, 0, 1), (0, 1, 0)))       # char -> blender world (3x3), orthonormal, symmetric
I3 = Matrix.Identity(3)
ZERO = Vector((0, 0, 0))
ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets"


# ---------------------------------------------------------------------------------------------- maths
def rx(a):
    return Matrix.Rotation(math.radians(a), 3, 'X')


def ry(a):
    return Matrix.Rotation(math.radians(a), 3, 'Y')


def rz(a):
    return Matrix.Rotation(math.radians(a), 3, 'Z')


def eul(e):
    """Roblox CFrame.Angles(x,y,z) in degrees (char frame)."""
    if e is None:
        return I3.copy()
    return rx(e[0]) @ ry(e[1]) @ rz(e[2])


def rot_axis(axis, a):
    return Matrix.Rotation(math.radians(a), 3, Vector(axis).normalized())


def fwd(v):
    """(right, up, forward) -> char (x, y, z)."""
    return Vector((v[0], v[1], -v[2]))


def mirror(e):
    """Mirror a right-side Euler to the left side."""
    return (e[0], -e[1], -e[2])


def swing(a, b):
    """Minimal rotation taking direction a to direction b."""
    a = Vector(a).normalized(); b = Vector(b).normalized()
    c = a.cross(b); s = c.length; d = max(-1.0, min(1.0, a.dot(b)))
    if s < 1e-7:
        if d > 0:
            return I3.copy()
        perp = a.orthogonal().normalized()
        return Matrix.Rotation(math.pi, 3, perp)
    return Matrix.Rotation(math.atan2(s, d), 3, c / s)


def lerp(a, b, t):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return a + (b - a) * t
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def vadd(*vs):
    out = [0.0, 0.0, 0.0]
    for v in vs:
        if v is None:
            continue
        for i in range(3):
            out[i] += v[i]
    return tuple(out)


def vscale(v, k):
    return tuple(x * k for x in v)


def clamp(x, a, b):
    return a if x < a else b if x > b else x


def smooth(a):
    a = clamp(a, 0.0, 1.0)
    return a * a * (3 - 2 * a)


def window(t, t0, t1, t2, t3):
    """0 before t0, smooth up to 1 at t1, hold, smooth down to 0 at t3."""
    if t <= t0 or t >= t3:
        return 0.0
    if t < t1:
        return smooth((t - t0) / max(t1 - t0, 1e-6))
    if t <= t2:
        return 1.0
    return 1.0 - smooth((t - t2) / max(t3 - t2, 1e-6))


def wave(t, period, phase=0.0):
    return math.sin(2 * math.pi * (t / period + phase))


def noise1(t, seed=0.0):
    """Cheap smooth pseudo-noise in [-1, 1]."""
    return (math.sin(t * 1.7 + seed * 3.1) * 0.5 + math.sin(t * 2.9 + seed * 1.3) * 0.3
            + math.sin(t * 5.3 + seed * 7.7) * 0.2)


# ---------------------------------------------------------------------------------------------- easing / keys
EASE = {
    'lin': lambda a: a,
    'io': lambda a: a * a * (3 - 2 * a),
    'in': lambda a: a ** 3,
    'in2': lambda a: a * a,
    'out': lambda a: 1 - (1 - a) ** 3,
    'out2': lambda a: 1 - (1 - a) ** 2,
    'snap': lambda a: 1 - (1 - a) ** 5,
    'hold': lambda a: 0.0,
    'step': lambda a: 0.0 if a < 1 else 1.0,
    'back': lambda a: 1 + 2.2 * (a - 1) ** 3 + 1.2 * (a - 1) ** 2,   # slight overshoot
}


class Keys:
    """Key poses -> interpolated channel dict.  keys: [(t, {chan: value}, ease_into_next='io'), ...]
    A channel is interpolated between the keys that contain it; before its first / after its last key it holds."""

    def __init__(self, keys):
        self.tr = {}
        for k in sorted(keys, key=lambda k: k[0]):
            t, d = k[0], k[1]
            e = k[2] if len(k) > 2 else 'io'
            for ch, v in d.items():
                self.tr.setdefault(ch, []).append((t, v, e))
        self.end = max(k[0] for k in keys) if keys else 0.0

    def __call__(self, t):
        out = {}
        for ch, lst in self.tr.items():
            if t <= lst[0][0]:
                out[ch] = lst[0][1]
                continue
            if t >= lst[-1][0]:
                out[ch] = lst[-1][1]
                continue
            for (t0, v0, e), (t1, v1, _) in zip(lst, lst[1:]):
                if t0 <= t < t1:
                    a = EASE[e]((t - t0) / max(t1 - t0, 1e-6))
                    out[ch] = lerp(v0, v1, a)
                    break
        return out


def merge(*dicts):
    """Add channel dicts (vectors add component-wise, scalars add)."""
    out = {}
    for d in dicts:
        if not d:
            continue
        for k, v in d.items():
            if k in out:
                a = out[k]
                if isinstance(a, (int, float)):
                    out[k] = a + v
                else:
                    out[k] = tuple(x + y for x, y in zip(a, v))
            else:
                out[k] = v
    return out


# ---------------------------------------------------------------------------------------------- scene / import
def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scn = bpy.context.scene
    us = scn.unit_settings
    us.system = 'NONE'
    us.scale_length = 1.0
    scn.render.fps = FPS
    scn.render.fps_base = 1.0


def import_rig(path, tries=8, wait=20):
    """Import a model FBX (with retries: a background job may be re-exporting it)."""
    last = None
    for i in range(tries):
        reset_scene()
        try:
            if not os.path.exists(path):
                raise FileNotFoundError(path)
            bpy.ops.import_scene.fbx(filepath=path)
            # the FBX importer sets the scene frame rate from the file (the models were saved at 24 fps): force 30
            bpy.context.scene.render.fps = FPS
            bpy.context.scene.render.fps_base = 1.0
            arms = [o for o in bpy.context.scene.objects if o.type == 'ARMATURE']
            if arms:
                return arms[0]
            last = "no armature"
        except Exception as e:
            last = repr(e)
        print(f"[ANIM] import retry {i + 1} {os.path.basename(path)}: {last}")
        time.sleep(wait)
    raise RuntimeError(f"import failed {path}: {last}")


# ---------------------------------------------------------------------------------------------- rig
class Rig:
    def __init__(self, arm):
        self.arm = arm
        mw = arm.matrix_world
        sc = mw.to_scale()
        assert abs(sc[0] - 1) < 1e-3 and abs(sc[1] - 1) < 1e-3, f"armature scale {sc}"
        self.names = [b.name for b in arm.data.bones]
        self.parent, self.h, self.W, self.ydir, self.blen = {}, {}, {}, {}, {}
        CT = CW.transposed()
        for b in arm.data.bones:
            self.parent[b.name] = b.parent.name if b.parent else None
            self.h[b.name] = CT @ (mw @ b.head_local)
            Wb = (mw.to_3x3() @ b.matrix_local.to_3x3()).normalized()
            self.W[b.name] = CT @ Wb
            self.ydir[b.name] = (CT @ (Wb.col[1])).normalized()
            self.blen[b.name] = b.length
        self.children = {n: [] for n in self.names}
        for n, p in self.parent.items():
            if p:
                self.children[p].append(n)
        self.order = []
        todo = [n for n in self.names if self.parent[n] is None]
        while todo:
            n = todo.pop(0)
            self.order.append(n)
            todo += self.children[n]
        self.meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
        self._extents()
        for pb in arm.pose.bones:
            pb.rotation_mode = 'QUATERNION'

    def _extents(self):
        """far[b]: how far the vertices dominated by bone b reach along its axis (to find leaf-bone ends),
        plus overall char-space bbox."""
        self.far = {n: 0.0 for n in self.names}
        self.nverts = {n: 0 for n in self.names}
        mn = Vector((1e9, 1e9, 1e9)); mx = -mn
        CT = CW.transposed()
        for o in self.meshes:
            gi = {g.index: g.name for g in o.vertex_groups}
            M = o.matrix_world
            for v in o.data.vertices:
                cw = M @ v.co
                for k in range(3):
                    mn[k] = min(mn[k], cw[k]); mx[k] = max(mx[k], cw[k])
                if not v.groups:
                    continue
                g = max(v.groups, key=lambda g: g.weight)
                nm = gi.get(g.group)
                if nm in self.far and g.weight >= 0.5:
                    c = CT @ cw
                    self.nverts[nm] += 1
                    self.far[nm] = max(self.far[nm], (c - self.h[nm]).dot(self.ydir[nm]))
        self.bb_min_w, self.bb_max_w = mn, mx
        self.height = max(0.5, mx[2])
        self.length = mx[1] - mn[1]
        self.width = mx[0] - mn[0]

    # ------------------------------------------------------------------ helpers
    def has(self, *names):
        return all(n in self.h for n in names)

    def end_point(self, bone, ground=True):
        """Rest char-space end of a (leaf) bone: first child's head, else along its axis to its vertex reach,
        clipped at the ground plane."""
        kids = self.children.get(bone) or []
        if kids:
            return self.h[kids[0]].copy()
        L = max(self.far.get(bone, 0.0), 0.3 * self.blen[bone])
        d = self.ydir[bone]
        p = self.h[bone] + d * L
        if ground and p.y < 0 and d.y < -1e-3:
            p = self.h[bone] + d * (self.h[bone].y / -d.y)
        return p

    def fk(self, pose):
        """pose: {bone: (R char 3x3, L char vec)} -> (G, P): posed char rotation and head position per bone."""
        G, P = {}, {}
        for n in self.order:
            R, L = pose.get(n, (I3, ZERO))
            p = self.parent[n]
            if p is None:
                G[n] = R
                P[n] = self.h[n] + L
            else:
                G[n] = G[p] @ R
                P[n] = P[p] + G[p] @ (self.h[n] - self.h[p] + L)
        return G, P

    def carry(self, G, P, bone, rest_pt):
        """Where a rest point rigidly attached to `bone` ends up."""
        return P[bone] + G[bone] @ (rest_pt - self.h[bone])

    def ik2(self, pose, G, P, up, lo, end_rest, target, bend=None, end_bone=None, end_G=None):
        """Analytic 2-bone IK in char space. Sets pose[up], pose[lo] (and pose[end_bone] so that its world
        orientation is end_G). bend: rest bend-plane normal (default from rest geometry)."""
        par = self.parent[up]
        Gp = G[par] if par else I3
        if par:
            hip = P[par] + Gp @ (self.h[up] - self.h[par])
        else:
            hip = self.h[up].copy()
        v1 = self.h[lo] - self.h[up]
        v2 = end_rest - self.h[lo]
        L1, L2 = v1.length, v2.length
        n_rest = v1.cross(v2)
        if n_rest.length < 0.12 * L1 * L2:
            n_rest = Vector(bend) if bend is not None else Vector((-1, 0, 0))
            n_rest = (n_rest - n_rest.dot(v1.normalized()) * v1.normalized())
        n_rest.normalize()
        D = target - hip
        d = D.length
        lo_lim = abs(L1 - L2) + 0.02 * (L1 + L2)
        hi_lim = (L1 + L2) * 0.999
        if d < 1e-6:
            D = v1 + v2; d = D.length
        Dh = D.normalized()
        d = clamp(d, lo_lim, hi_lim)
        n = Gp @ n_rest
        n = n - n.dot(Dh) * Dh
        if n.length < 1e-6:
            n = Dh.orthogonal()
        n.normalize()
        cosA = clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1.0, 1.0)
        A = math.acos(cosA)
        u1 = Matrix.Rotation(-A, 3, n) @ Dh
        K = hip + u1 * L1
        tgt = hip + Dh * d
        u2 = (tgt - K).normalized()

        def frame(a, nn):
            a = a.normalized()
            c = a.cross(nn).normalized()
            nn2 = c.cross(a).normalized()
            return Matrix((a, nn2, c)).transposed()
        Fr1 = frame(v1, n_rest); Fp1 = frame(u1, n)
        Fr2 = frame(v2, n_rest); Fp2 = frame(u2, n)
        Gu = Fp1 @ Fr1.transposed()
        Gl = Fp2 @ Fr2.transposed()
        pose[up] = (Gp.transposed() @ Gu, ZERO)
        pose[lo] = (Gu.transposed() @ Gl, ZERO)
        if end_bone and end_bone in self.h:
            eg = end_G if end_G is not None else I3
            pose[end_bone] = (Gl.transposed() @ eg, ZERO)
        return Gu, Gl

    # ------------------------------------------------------------------ bake
    def to_local(self, n, R, L):
        W = self.W[n]
        q = (W.transposed() @ R @ W).to_quaternion()
        loc = W.transposed() @ L
        return q, loc

    def bake(self, act_name, fn, length, loop=False):
        """Sample fn(t) -> pose at 30 fps into a new Blender action (keys on every bone)."""
        nfr = max(2, int(round(length * FPS)))
        ch = {n: ([], []) for n in self.names}
        prevq = {}
        for f in range(nfr + 1):
            t = f / FPS
            if loop and f == nfr:
                t = 0.0
            pose = fn(min(t, length))
            for n in self.names:
                R, L = pose.get(n, (I3, ZERO))
                q, loc = self.to_local(n, R, L)
                pq = prevq.get(n)
                if pq is not None and pq.dot(q) < 0:
                    q = -q
                prevq[n] = q
                ch[n][0].append(q)
                ch[n][1].append(loc)
        act = bpy.data.actions.new(act_name)
        act.use_fake_user = True
        # A rest-pose key at REST_FRAME (outside the exported range): the FBX exporter writes each bone's Lcl transform
        # from the pose at the current frame, and an armature-only FBX has no bind pose, so we export while parked on a
        # rest frame so the file's default transforms equal the model's rest pose.
        frames = [REST_FRAME] + list(range(nfr + 1))
        for n in self.names:
            ch[n][0].insert(0, Quaternion((1, 0, 0, 0)))
            ch[n][1].insert(0, Vector((0, 0, 0)))
        for n in self.names:
            qs, ls = ch[n]
            for idx in range(4):
                fc = act.fcurves.new(f'pose.bones["{n}"].rotation_quaternion', index=idx, action_group=n)
                fc.keyframe_points.add(len(frames))
                co = []
                for f, q in zip(frames, qs):
                    co += [f, q[idx]]
                fc.keyframe_points.foreach_set("co", co)
                for kp in fc.keyframe_points:
                    kp.interpolation = 'LINEAR'
                fc.update()
            for idx in range(3):
                fc = act.fcurves.new(f'pose.bones["{n}"].location', index=idx, action_group=n)
                fc.keyframe_points.add(len(frames))
                co = []
                for f, l in zip(frames, ls):
                    co += [f, l[idx]]
                fc.keyframe_points.foreach_set("co", co)
                for kp in fc.keyframe_points:
                    kp.interpolation = 'LINEAR'
                fc.update()
        act["ak_frames"] = nfr
        return act, nfr

    # ------------------------------------------------------------------ export
    def export_action(self, act, nfr, path, with_mesh=False):
        scn = bpy.context.scene
        arm = self.arm
        if arm.animation_data is None:
            arm.animation_data_create()
        arm.animation_data.action = act
        scn.render.fps = FPS
        scn.render.fps_base = 1.0
        scn.frame_start = 0
        scn.frame_end = nfr
        scn.frame_set(REST_FRAME)
        for o in scn.objects:
            o.select_set(False)
        arm.select_set(True)
        if with_mesh:
            for o in self.meshes:
                o.select_set(True)
        bpy.context.view_layer.objects.active = arm
        os.makedirs(os.path.dirname(path), exist_ok=True)
        bpy.ops.export_scene.fbx(
            filepath=path, use_selection=True,
            object_types={'ARMATURE', 'MESH'} if with_mesh else {'ARMATURE'},
            apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS',
            axis_forward='-Z', axis_up='Y', bake_space_transform=False,
            add_leaf_bones=False, primary_bone_axis='Y', secondary_bone_axis='X',
            use_armature_deform_only=False, armature_nodetype='NULL',
            bake_anim=True, bake_anim_use_all_bones=True, bake_anim_use_nla_strips=False,
            bake_anim_use_all_actions=False, bake_anim_force_startend_keying=True,
            bake_anim_step=1.0, bake_anim_simplify_factor=0.0,
            path_mode='STRIP', embed_textures=False)

    # ------------------------------------------------------------------ preview
    def preview(self, act, times, labels, out, title, view_yaw=35.0, elev=14.0):
        """Filmstrip of the real skinned mesh at the given times (seconds)."""
        scn = bpy.context.scene
        arm = self.arm
        if arm.animation_data is None:
            arm.animation_data_create()
        arm.animation_data.action = act
        dg = bpy.context.evaluated_depsgraph_get()
        coll = bpy.data.collections.new("_preview")
        scn.collection.children.link(coll)
        copies = []
        Rv = Matrix.Rotation(math.radians(view_yaw), 4, 'Z')
        for i, t in enumerate(times):
            fr = t * FPS
            scn.frame_set(int(math.floor(fr)), subframe=fr - math.floor(fr))
            dg.update()
            group = []
            for o in self.meshes:
                ev = o.evaluated_get(dg)
                me = bpy.data.meshes.new_from_object(ev)
                me.transform(o.matrix_world)
                me.transform(Rv)
                ob = bpy.data.objects.new(f"_pv{i}_{o.name}", me)
                is_glow = "_Glow" in o.name
                ob.color = (0.55, 0.85, 1.0, 1) if is_glow else (0.72, 0.66, 0.58, 1)
                coll.objects.link(ob)
                group.append(ob)
            copies.append(group)
        # hide originals
        for o in self.meshes:
            o.hide_render = True
        arm.hide_render = True
        # layout: compute each group's bbox
        boxes = []
        for g in copies:
            mn = Vector((1e9, 1e9, 1e9)); mx = -mn
            for ob in g:
                for v in ob.data.vertices:
                    for k in range(3):
                        mn[k] = min(mn[k], v.co[k]); mx[k] = max(mx[k], v.co[k])
            boxes.append((mn, mx))
        wmax = max(b[1][0] - b[0][0] for b in boxes)
        zmin = min(min(b[0][2] for b in boxes), 0.0)
        zmax = max(b[1][2] for b in boxes)
        hgt = zmax - zmin
        cell = max(wmax, hgt * 0.75) * 1.12
        for i, (g, (mn, mx)) in enumerate(zip(copies, boxes)):
            cx = (mn[0] + mx[0]) / 2
            for ob in g:
                ob.location = (i * cell - cx, 0, 0)
        n = len(copies)
        # floor strip
        ymin = min(b[0][1] for b in boxes); ymax = max(b[1][1] for b in boxes)
        me = bpy.data.meshes.new("_floor")
        x0, x1 = -cell * 0.6, (n - 0.4) * cell
        # floor starts just in front of the feet so it never hides the labels (which sit in front of it, below z=0)
        me.from_pydata([(x0, ymin - 0.15, -0.02), (x1, ymin - 0.15, -0.02), (x1, ymax + cell, -0.02), (x0, ymax + cell, -0.02)], [], [(0, 1, 2, 3)])
        fl = bpy.data.objects.new("_floor", me)
        fl.color = (0.22, 0.22, 0.25, 1)
        coll.objects.link(fl)
        # labels
        lab_size = cell * 0.075
        for i, lab in enumerate(labels):
            for j, line in enumerate(lab.split("\n")):
                cu = bpy.data.curves.new("_t", 'FONT')
                cu.body = line
                cu.size = lab_size * (1.0 if j == 0 else 0.8)
                cu.align_x = 'CENTER'
                tob = bpy.data.objects.new("_t", cu)
                tob.location = (i * cell, ymin - 1.0, zmin - lab_size * (1.4 + 1.2 * j))
                tob.rotation_euler = (math.radians(90), 0, 0)
                tob.color = (1.0, 0.85, 0.45, 1) if j else (0.92, 0.92, 0.92, 1)
                coll.objects.link(tob)
        cu = bpy.data.curves.new("_title", 'FONT')
        cu.body = title
        cu.size = lab_size * 1.15
        cu.align_x = 'LEFT'
        tob = bpy.data.objects.new("_title", cu)
        tob.location = (-cell * 0.5, ymin - 1.0, zmax + lab_size * 1.6)
        tob.rotation_euler = (math.radians(90), 0, 0)
        tob.color = (1, 0.9, 0.7, 1)
        coll.objects.link(tob)
        # camera
        cam_d = bpy.data.cameras.new("_cam")
        cam_d.type = 'ORTHO'
        width = n * cell
        # frame vertically in screen space (the camera looks down by `elev`, so nearer points sit lower on screen)
        se, ce = math.sin(math.radians(elev)), math.cos(math.radians(elev))
        yl = ymin - 1.0
        vs = [y * se + z * ce for y in (ymin, ymax) for z in (zmin, zmax)]
        vs += [yl * se + (zmin - lab_size * 3.6) * ce, yl * se + (zmax + lab_size * 2.8) * ce]
        vmin, vmax = min(vs) - lab_size * 0.5, max(vs) + lab_size * 0.5
        height = vmax - vmin
        cam_d.ortho_scale = max(width, height)
        cam = bpy.data.objects.new("_cam", cam_d)
        coll.objects.link(cam)
        upv = Vector((0, se, ce))
        centre = Vector(((n - 1) * cell / 2, 0, 0)) + upv * ((vmin + vmax) / 2)
        d = Vector((0, -ce, se))
        cam.location = centre + d * (cell * 20 + 100)
        cam.rotation_euler = (centre - cam.location).to_track_quat('-Z', 'Y').to_euler()
        cam_d.clip_end = cell * 60 + 400
        scn.camera = cam
        scn.render.engine = 'BLENDER_WORKBENCH'
        sh = scn.display.shading
        sh.light = 'STUDIO'
        sh.color_type = 'OBJECT'
        sh.show_object_outline = True
        sh.show_cavity = True
        sh.cavity_type = 'WORLD'
        if scn.world is None:
            scn.world = bpy.data.worlds.new("w")
        scn.world.color = (0.035, 0.035, 0.045)
        px_w = 1680
        cam_d.sensor_fit = 'HORIZONTAL'
        cam_d.ortho_scale = width
        scn.render.resolution_x = px_w
        scn.render.resolution_y = int(clamp(px_w * height / width, 280, 1500))
        if px_w * height / width > 1500:
            cam_d.sensor_fit = 'VERTICAL'
            cam_d.ortho_scale = height
        scn.render.film_transparent = False
        scn.view_settings.view_transform = 'Standard'
        os.makedirs(os.path.dirname(out), exist_ok=True)
        scn.render.filepath = out
        bpy.ops.render.render(write_still=True)
        # cleanup
        for ob in list(coll.objects):
            data = ob.data
            bpy.data.objects.remove(ob, do_unlink=True)
            if isinstance(data, bpy.types.Mesh):
                bpy.data.meshes.remove(data)
        bpy.data.collections.remove(coll)
        for o in self.meshes:
            o.hide_render = False
