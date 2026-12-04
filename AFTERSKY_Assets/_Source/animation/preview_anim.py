"""Filmstrip previews for AFTERSKY R15 animation JSON (see FORMAT.md).

  xvfb-run -a blender -b --factory-startup --python _Source/animation/preview_anim.py -- <dir-or-json> [...]

Writes Animations/Previews/<same relative path as under Animations/Data>/<name>.png
Rig is an R15-proportioned box figure built in ROBLOX space (X right, Y up, Z back, faces -Z), posed with
exactly the same maths as Roblox Motor6D (part = parent * C0 * Transform * C1^-1, Transform = T(p)*Rx*Ry*Rz),
then mapped into Blender (Roblox (x,y,z) -> Blender (x,-z,y)).
Colours: RIGHT limbs red-ish, LEFT limbs blue-ish, so mirrored mistakes are obvious.
"""
import bpy, json, os, sys, math, glob
from mathutils import Matrix, Vector

ROOT = os.environ.get("AK_OUT", "/workspace/lead-radar-deploy/AFTERSKY_Assets")
DATA = os.path.join(ROOT, "Animations", "Data")
PREV = os.path.join(ROOT, "Animations", "Previews")
NFIG = 8
VIEW34 = os.environ.get("AK_VIEW") == "34"   # 3/4 camera: reads forward thrusts and beams (v3 powers)
SPACING = 7.0 if VIEW34 else 5.5

# name: (parent, pivot, box_centre, box_size, colour)   -- Roblox space, HumanoidRootPart centre = origin
R_COL, L_COL = (0.75, 0.33, 0.3), (0.3, 0.45, 0.78)
J = {
    "LowerTorso": (None, (0, -0.8, 0), (0, -0.8, 0), (2, 0.4, 1), (0.4, 0.4, 0.45)),
    "UpperTorso": ("LowerTorso", (0, -0.6, 0), (0, 0.2, 0), (2, 1.6, 1), (0.55, 0.55, 0.6)),
    "Head": ("UpperTorso", (0, 1.0, 0), (0, 1.6, 0), (1.15, 1.15, 1.15), (0.85, 0.8, 0.7)),
    "RightUpperArm": ("UpperTorso", (1.5, 0.75, 0), (1.5, 0.4, 0), (0.9, 1.1, 0.9), R_COL),
    "RightLowerArm": ("RightUpperArm", (1.5, -0.15, 0), (1.5, -0.55, 0), (0.85, 0.8, 0.85), R_COL),
    "RightHand": ("RightLowerArm", (1.5, -0.95, 0), (1.5, -1.1, 0), (0.8, 0.3, 0.8), (0.5, 0.2, 0.2)),
    "LeftUpperArm": ("UpperTorso", (-1.5, 0.75, 0), (-1.5, 0.4, 0), (0.9, 1.1, 0.9), L_COL),
    "LeftLowerArm": ("LeftUpperArm", (-1.5, -0.15, 0), (-1.5, -0.55, 0), (0.85, 0.8, 0.85), L_COL),
    "LeftHand": ("LeftLowerArm", (-1.5, -0.95, 0), (-1.5, -1.1, 0), (0.8, 0.3, 0.8), (0.2, 0.25, 0.5)),
    "RightUpperLeg": ("LowerTorso", (0.5, -1.0, 0), (0.5, -1.5, 0), (0.95, 1.0, 0.95), R_COL),
    "RightLowerLeg": ("RightUpperLeg", (0.5, -2.0, 0), (0.5, -2.375, 0), (0.9, 0.75, 0.9), R_COL),
    "RightFoot": ("RightLowerLeg", (0.5, -2.75, 0), (0.5, -2.875, -0.15), (0.9, 0.25, 1.2), (0.5, 0.2, 0.2)),
    "LeftUpperLeg": ("LowerTorso", (-0.5, -1.0, 0), (-0.5, -1.5, 0), (0.95, 1.0, 0.95), L_COL),
    "LeftLowerLeg": ("LeftUpperLeg", (-0.5, -2.0, 0), (-0.5, -2.375, 0), (0.9, 0.75, 0.9), L_COL),
    "LeftFoot": ("LeftLowerLeg", (-0.5, -2.75, 0), (-0.5, -2.875, -0.15), (0.9, 0.25, 1.2), (0.2, 0.25, 0.5)),
}
ORDER = ["LowerTorso", "UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm",
         "LeftLowerArm", "LeftHand", "RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg",
         "LeftFoot"]
STEEL, WOOD, DARK = (0.75, 0.77, 0.8), (0.45, 0.32, 0.2), (0.2, 0.2, 0.22)
GRIP_R, GRIP_L = Vector((1.5, -1.2, 0)), Vector((-1.5, -1.2, 0))


def _fwd_box(grip, length, w, h, back=0.0, col=STEEL):
    """Box from grip extending forward (-Z) by length (and `back` studs behind the grip)."""
    zc = -(length - back) / 2
    return (grip + Vector((0, 0, zc)), (w, h, length + back), col)


PROPS = {  # weapon -> list of (hand_joint, centre, size, colour)
    "sword": [("RightHand", *_fwd_box(GRIP_R, 3.8, 0.12, 0.3)), ("RightHand", GRIP_R + Vector((0, 0, -0.15)), (0.15, 0.8, 0.12), DARK)],
    "katana": [("RightHand", *_fwd_box(GRIP_R, 3.7, 0.08, 0.22, back=0.8))],
    "greatsword": [("RightHand", *_fwd_box(GRIP_R, 6.0, 0.15, 0.55, back=1.0))],
    "axe": [("RightHand", *_fwd_box(GRIP_R, 4.4, 0.18, 0.18, back=0.6, col=WOOD)), ("RightHand", GRIP_R + Vector((0, 0.5, -4.0)), (0.12, 1.4, 1.0), STEEL)],
    "hammer": [("RightHand", *_fwd_box(GRIP_R, 4.4, 0.2, 0.2, back=0.6, col=WOOD)), ("RightHand", GRIP_R + Vector((0, 0, -4.2)), (0.9, 0.9, 1.6), STEEL)],
    "dagger": [("RightHand", *_fwd_box(GRIP_R, 1.6, 0.08, 0.2))],
    "dual_dagger": [("RightHand", *_fwd_box(GRIP_R, 1.6, 0.08, 0.2)), ("LeftHand", *_fwd_box(GRIP_L, 1.6, 0.08, 0.2))],
    "spear": [("RightHand", *_fwd_box(GRIP_R, 6.0, 0.15, 0.15, back=2.5, col=WOOD)), ("RightHand", GRIP_R + Vector((0, 0, -6.4)), (0.1, 0.35, 0.9), STEEL)],
    "scythe": [("RightHand", *_fwd_box(GRIP_R, 5.0, 0.16, 0.16, back=1.2, col=WOOD)), ("RightHand", GRIP_R + Vector((0, -1.3, -5.0)), (0.08, 2.6, 0.35), STEEL)],
    "bow": [("LeftHand", GRIP_L + Vector((0, 0, 0)), (0.15, 4.4, 0.25), WOOD)],
    "crossbow": [("RightHand", *_fwd_box(GRIP_R, 2.4, 0.3, 0.3, back=0.3, col=WOOD)), ("RightHand", GRIP_R + Vector((0, 0.2, -2.1)), (2.6, 0.15, 0.2), WOOD)],
    "pistol": [("RightHand", *_fwd_box(GRIP_R + Vector((0, 0.25, 0)), 1.3, 0.18, 0.28, col=DARK))],
    "dual_pistol": [("RightHand", *_fwd_box(GRIP_R + Vector((0, 0.25, 0)), 1.3, 0.18, 0.28, col=DARK)), ("LeftHand", *_fwd_box(GRIP_L + Vector((0, 0.25, 0)), 1.3, 0.18, 0.28, col=DARK))],
    "musket": [("RightHand", *_fwd_box(GRIP_R + Vector((0, 0.2, 0)), 3.8, 0.2, 0.28, back=1.0, col=WOOD))],
    "fist": [("RightHand", GRIP_R + Vector((0, 0.1, 0)), (1.0, 0.55, 1.0), DARK), ("LeftHand", GRIP_L + Vector((0, 0.1, 0)), (1.0, 0.55, 1.0), DARK)],
    "staff": [("RightHand", *_fwd_box(GRIP_R, 4.5, 0.18, 0.18, back=2.0, col=WOOD)), ("RightHand", GRIP_R + Vector((0, 0, -4.7)), (0.6, 0.6, 0.6), (0.9, 0.8, 0.4))],
    "lantern": [("LeftHand", GRIP_L + Vector((0, -0.7, 0)), (0.6, 0.8, 0.6), (0.95, 0.8, 0.4))],
    "tome": [("LeftHand", GRIP_L + Vector((0, 0, -0.4)), (0.9, 0.2, 1.1), (0.45, 0.2, 0.15))],
    "sword_shield": [("RightHand", *_fwd_box(GRIP_R, 3.8, 0.12, 0.3)), ("LeftLowerArm", Vector((-2.05, -0.55, 0)), (0.2, 2.3, 1.9), WOOD)],
}

M = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))   # Roblox -> Blender


def _ease(a, style, direc):
    a = max(0.0, min(1.0, a))
    style = (style or "Linear").capitalize()
    direc = (direc or "Out").capitalize() if style != "Linear" else "In"
    if style == "Constant":
        return 0.0
    if style == "Linear":
        return a
    f = lambda x: x ** 3                      # cubic-ish stand-in for Cubic/Elastic/Bounce in previews
    if direc == "In":
        return f(a)
    if direc == "Out":
        return 1 - f(1 - a)
    return f(2 * a) / 2 if a < 0.5 else 1 - f(2 * (1 - a)) / 2


def tracks(anim):
    tr = {}
    for k in sorted(anim["keys"], key=lambda k: k["t"]):
        for j, v in (k.get("pose") or {}).items():
            if j not in J:
                raise ValueError(f"{anim['name']}: unknown joint '{j}'")
            tr.setdefault(j, []).append((k["t"], v.get("r", [0, 0, 0]), v.get("p", [0, 0, 0]), k.get("ease"), k.get("dir")))
    return tr


def sample(track, t):
    if t <= track[0][0]:
        return track[0][1], track[0][2]
    for (t0, r0, p0, e, d), (t1, r1, p1, _, _) in zip(track, track[1:]):
        if t0 <= t <= t1:
            a = _ease((t - t0) / max(t1 - t0, 1e-6), e, d)
            return [x + (y - x) * a for x, y in zip(r0, r1)], [x + (y - x) * a for x, y in zip(p0, p1)]
    return track[-1][1], track[-1][2]


def pose_matrices(tr, t):
    W = {}
    for j in ORDER:
        parent, piv, *_ = J[j]
        Wp = W[parent] if parent else Matrix.Identity(4)
        r, p = sample(tr[j], t) if j in tr else ([0, 0, 0], [0, 0, 0])
        T = (Matrix.Translation(Vector(p)) @ Matrix.Rotation(math.radians(r[0]), 4, 'X')
             @ Matrix.Rotation(math.radians(r[1]), 4, 'Y') @ Matrix.Rotation(math.radians(r[2]), 4, 'Z'))
        pv = Vector(piv)
        W[j] = Wp @ Matrix.Translation(pv) @ T @ Matrix.Translation(-pv)
    return W


FIG_ROT = Matrix.Rotation(math.radians(35), 4, 'Z')   # turn each figure 3/4 so its right (weapon) side faces the camera


def _box(name, centre, size, W, offset, col):
    hx, hy, hz = [s / 2 for s in size]
    c = Vector(centre)
    corners = [c + Vector((sx * hx, sy * hy, sz * hz)) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    verts = [tuple((FIG_ROT @ M @ (W @ v.to_4d())).to_3d() + offset) for v in corners]
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    ob = bpy.data.objects.new(name, me)
    ob.color = (*col, 1)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def _text(body, loc, size=0.42, col=(0.9, 0.9, 0.9)):
    cu = bpy.data.curves.new("t", 'FONT')
    cu.body = body
    cu.size = size
    cu.align_x = 'CENTER'
    ob = bpy.data.objects.new("t", cu)
    ob.location = loc
    ob.rotation_euler = (math.radians(90), 0, math.radians(180))
    ob.color = (*col, 1)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def render(anim, out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scn = bpy.context.scene
    tr = tracks(anim)
    L = float(anim["length"])
    loop = bool(anim.get("loop"))
    times = [L * i / NFIG for i in range(NFIG)] if loop else [L * i / (NFIG - 1) for i in range(NFIG)]
    props = PROPS.get(anim.get("weapon", "none"), [])
    markers = anim.get("markers", [])
    half = (times[1] - times[0]) / 2 if len(times) > 1 else 0.05
    for i, t in enumerate(times):
        off = Vector((-i * SPACING, 0, 0))   # camera looks from +Y, so -X is screen-right: time runs left->right
        W = pose_matrices(tr, t)
        for j in ORDER:
            _, _, c, s, col = J[j]
            _box(j, c, s, W[j], off, col)
        # face marker (nose) so facing is obvious
        _box("nose", (0, 1.55, -0.65), (0.25, 0.25, 0.25), W["Head"], off, (0.95, 0.7, 0.2))
        det = [m["t"] for m in markers if m["name"] == "PropDetach" and m["t"] <= t + 1e-6]
        att = [m["t"] for m in markers if m["name"] == "PropAttach" and m["t"] <= t + 1e-6]
        hidden = bool(det) and (not att or max(att) < max(det))
        for hand, c, s, col in ([] if hidden else props):
            _box("prop", c, s, W[hand], off, col)
        label = f"{t:.2f}s"
        near = [m["name"] for m in markers if abs(m["t"] - t) <= half + 1e-6]
        _text(label, off + Vector((0, 1.5, -3.75)))
        if near:
            _text(" ".join(near)[:24], off + Vector((0, 1.5, -4.35)), 0.34, (1.0, 0.75, 0.3))
    title = f"{anim['name']}   {L:.2f}s  {'loop ' if loop else ''}{anim.get('priority', 'Action')}  mask={anim.get('mask', 'full')}  weapon={anim.get('weapon', 'none')}"
    _text(title, Vector((-(NFIG - 1) * SPACING / 2, 0, 5.6)), 0.55, (1, 0.9, 0.7))
    # floor line
    me = bpy.data.meshes.new("floor")
    w = NFIG * SPACING
    me.from_pydata([(3, -3, -3.02), (-w, -3, -3.02), (-w, 1.2, -3.02), (3, 1.2, -3.02)], [], [(0, 3, 2, 1)])
    fl = bpy.data.objects.new("floor", me)
    fl.color = (0.16, 0.16, 0.18, 1)
    scn.collection.objects.link(fl)

    cam_d = bpy.data.cameras.new("cam")
    cam_d.type = 'ORTHO'
    width = NFIG * SPACING + 1.0
    cam_d.ortho_scale = width * (0.85 if VIEW34 else 1.0)
    cam = bpy.data.objects.new("cam", cam_d)
    scn.collection.objects.link(cam)
    centre = Vector((-(NFIG - 1) * SPACING / 2, 0, 0.6))
    d = (Vector((0.8, 0.6, 0.25)) if VIEW34 else Vector((0.0, 1.0, 0.22))).normalized()
    cam.location = centre + d * 60
    cam.rotation_euler = (centre - cam.location).to_track_quat('-Z', 'Y').to_euler()
    scn.camera = cam
    scn.render.engine = 'BLENDER_WORKBENCH'
    sh = scn.display.shading
    sh.light = 'STUDIO'
    sh.color_type = 'OBJECT'
    sh.show_object_outline = True
    sh.show_cavity = False
    if scn.world is None:
        scn.world = bpy.data.worlds.new("w")
    scn.world.color = (0.03, 0.03, 0.035)
    scn.render.resolution_x = int(width * 40)
    scn.render.resolution_y = int(width * 40 * 13.5 / width)
    scn.render.film_transparent = False
    scn.view_settings.view_transform = 'Standard'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    scn.render.filepath = out
    bpy.ops.render.render(write_still=True)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    files = []
    for a in argv:
        a = a if os.path.isabs(a) else os.path.join(ROOT, a)
        if os.path.isdir(a):
            files += sorted(glob.glob(os.path.join(a, "**", "*.json"), recursive=True))
        else:
            files.append(a)
    ok = bad = 0
    for f in files:
        try:
            anim = json.load(open(f))
            rel = os.path.relpath(os.path.dirname(f), DATA)
            out = os.path.join(PREV, rel, anim["name"] + ".png")
            render(anim, out)
            ok += 1
            print(f"[ANIM] preview {anim['name']} -> {out}")
        except Exception as e:
            bad += 1
            print(f"[ANIM] FAILED {f}: {e!r}")
    print(f"[ANIM] done: {ok} ok, {bad} failed")


main()
