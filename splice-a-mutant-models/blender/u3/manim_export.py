"""
Export the Update 3 mutant animation sets.

    python u3/manim_export.py OUT_DIR [Body,Body,...]

OUT_DIR/rbxmx/MutantAnims_<Body>.rbxmx     Folder of KeyframeSequences (one per animation), poses as export_walks.py
OUT_DIR/data/MutantAnimData/<Body>.lua     the same keys as compact ModuleScript data (quaternions + positions)
OUT_DIR/data/_index/<Body>.json            per body: speeds, animation list, markers, attachment points, checks
                                           (manim_index.py merges these into MutantAnimIndex.lua and attach_points.json)
Frames: kit frame K (X = creature left, Y = up, Z = forward), exactly as walk_data.json and MutantWalks.rbxmx.
"""
import json
import math
import os
import sys
import time

import bpy
from mathutils import Matrix, Quaternion, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import manim_core as K  # noqa: E402  (puts blender/ and blender/anim on the path)
import manim_gens as G  # noqa: E402
import common as C  # noqa: E402
import export_walks as EW  # noqa: E402
from rigbuild import build_rig  # noqa: E402
import walks as W  # noqa: E402

PRIO = {"Idle": 0, "Movement": 1, "Action": 2}
EASE = {"Linear": 0, "Constant": 1}
S = EW.S


def r3(x):
    x = round(x, 3)
    return 0.0 if x == 0 else x


def fmt(x, nd=3):
    s = ("%." + str(nd) + "f") % x
    s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "", "-") else s


# ------------------------------------------------------------------------------------------------ rbxmx
def pose_xml(name, R, t, weight, ease, children):
    v = [t.x, t.y, t.z] + [R[i][j] for i in range(3) for j in range(3)]
    tags = ("X", "Y", "Z", "R00", "R01", "R02", "R10", "R11", "R12", "R20", "R21", "R22")
    cf = "".join("<%s>%s</%s>" % (k, fmt(x, 4), k) for k, x in zip(tags, v))
    return ('<Item class="Pose" referent="%s"><Properties><CoordinateFrame name="CFrame">%s</CoordinateFrame>'
            '<token name="EasingDirection">0</token><token name="EasingStyle">%d</token>'
            '<float name="MaskWeight">0</float><string name="Name">%s</string><float name="Weight">%s</float>'
            '</Properties>%s</Item>' % (EW.Ref.next(), cf, ease, name, fmt(weight), "".join(children)))


def keyframe_xml(M, kpose, time_, ease, bones, markers):
    kids = {}
    for n in M.names:
        if n in bones:
            kids.setdefault(M.parent[n], []).append(n)

    def build(n):
        sub = [build(c) for c in kids.get(n, [])]
        if n == "Root":
            return pose_xml("Rig_Root", Matrix.Identity(3), Vector(), 0, ease, sub)
        R, t = kpose[n]
        return pose_xml("Rig_" + n, R, t, 1, ease, sub)

    mk = "".join('<Item class="KeyframeMarker" referent="%s"><Properties><string name="Name">%s</string>'
                 '<string name="Value">%s</string></Properties></Item>' % (EW.Ref.next(), m[0], m[2] if len(m) > 2
                                                                           else "") for m in markers)
    return ('<Item class="Keyframe" referent="%s"><Properties><string name="Name">Keyframe</string>'
            '<float name="Time">%s</float></Properties>%s%s</Item>' % (EW.Ref.next(), fmt(time_, 4), build("Root"),
                                                                       mk))


def to_kit(res):
    out = {}
    for n, (R, t) in res.items():
        Rk, tk = EW.to_k(Matrix(R), Vector(t))
        out[n] = (Rk, tk)
    return out


def animated(M, keys):
    """bones that move in this animation, plus their parents"""
    moving = set()
    for _, kp in keys:
        for n, (R, t) in kp.items():
            if n in moving:
                continue
            q = R.to_quaternion()
            if abs(q.w) < 0.99999 or t.length > 2e-4:
                moving.add(n)
    out = set(moving)
    for n in moving:
        p = M.parent[n]
        while p in M.parent:
            out.add(p)
            p = M.parent[p]
    return out


# ------------------------------------------------------------------------------------------------ data
def lua_list(vals):
    return "{" + ",".join(fmt(v) for v in vals) + "}"


def anim_lua(name, spec, keys, bones, M):
    n = len(keys)
    dt = spec.length / (n - 1)
    lines = ['\t\t%s = { length = %s, loop = %s, easing = "%s", dt = %s, n = %d, bones = {' % (
        name, fmt(spec.length, 4), "true" if spec.loop else "false", spec.easing, fmt(dt, 5), n)]
    for b in M.names:
        if b not in bones:
            continue
        qs, ps = [], []
        prev = None
        moves = False
        for _, kp in keys:
            R, t = kp[b]
            q = R.to_quaternion()
            if prev is not None and prev.dot(q) < 0:
                q = -q
            prev = q
            qs += [q.x, q.y, q.z, q.w]
            ps += [t.x, t.y, t.z]
            if t.length > 2e-4:
                moves = True
        ent = "q = " + lua_list(qs)
        if moves:
            ent += ", p = " + lua_list(ps)
        lines.append("\t\t\t%s = { %s }," % (b, ent))
    lines.append("\t\t} },")
    return "\n".join(lines)


# ------------------------------------------------------------------------------------------------ attachment points
def attach_points(M, rig):
    P = M.plan
    pts = M.pts
    out = {}

    def put(name, bone, p):
        piv = P.pivot_c[bone] if bone in P.pivot_c else Vector((0, 0, 0))
        off = S @ (p - piv)
        out[name] = dict(bone=bone if bone in P.pivot_c else "Root",
                         offset=[r3(v) for v in off], rest=[r3(v) for v in S @ p])

    def far(bone, frm):
        ps = pts.get(bone)
        if not ps:
            return None
        return max(ps, key=lambda q: (q - frm).length)

    main = M.main
    head_bone = None
    if M.head_c is not None:
        best = 1e9
        for n, ps in pts.items():
            d = min((q - M.head_c).length for q in ps)
            if n in M.heads:
                d -= 0.05
            if d < best:
                best, head_bone = d, n
        hb = [n for n in (["Head"] + M.heads) if n in pts]
        if hb:
            d = min((q - M.head_c).length for q in pts[hb[0]])
            if d < 1.5 * M.head_r + 0.25:
                head_bone = hb[0]
        r = M.head_r
        put("Mouth", head_bone, M.head_c + Vector((0, -0.25 * r, -0.95 * r)))
        put("HeadTop", head_bone, M.head_c + Vector((0, 1.0 * r, 0)))
    mp = pts.get(main) or [P.pivot_c.get(main, Vector())]
    zs = sorted(q.z for q in mp)
    zmed = zs[len(zs) // 2]
    front = [q for q in mp if q.z <= zmed]
    put("Chest", main, sum(front, Vector()) / len(front))
    put("HitCentre", main, (M.bmin + M.bmax) / 2)
    if M.tails:
        last = max(M.tails, key=lambda n: (M._chain(n), n == "TailM"))
        tip = far(last, P.pivot_c[last])
        if tip is not None:
            put("TailTip", last, tip)
            if M.body in ("Scorpion", "Hornet", "Manticore"):
                put("Stinger", last, tip)
    top_arms = [n for n in M.arms if M.parent.get(n) not in M.arms and M.side(n)]
    for n in top_arms:
        chain = [n] + [c for c in M.arms if M.parent.get(c) == n]
        endb = chain[-1]
        tip = far(endb, P.pivot_c[n])
        if tip is not None:
            put("Claw" + M.side(n), endb, tip)
    claw_legs = M.fore or ([lg.name for lg in P.legs if lg.idx == 1] if not top_arms else [])
    if not top_arms and claw_legs:
        for n in claw_legs:
            lg = M.legs[n]
            bone = lg.lower if isinstance(lg, K.IKLeg) else n
            foot = lg.F if isinstance(lg, K.IKLeg) else lg.pivot + lg.foot
            put("Claw" + M.side(n), bone, foot)
    if M.body in ("Spider", "Orbweaver"):
        ab = "Abdomen" if "Abdomen" in pts else main
        put("Spinner", ab, max(pts[ab], key=lambda q: q.z))
    feet = []
    for lg in P.legs:
        feet.append(lg.F if isinstance(lg, K.IKLeg) else lg.pivot + lg.foot)
    if feet:
        c = sum(feet, Vector()) / len(feet)
        put("FeetCentre", "Root", Vector((0, 0, c.z)))
    else:
        put("FeetCentre", "Root", Vector((0, 0, (M.bmin.z + M.bmax.z) / 2)))
    if M.attack == "Sword":
        arm = G.weapon_arm(M)
        ps = pts.get(arm, [])
        if M.body == "Reaper" and ps:
            tip = max(ps, key=lambda q: q.y)
            put("WeaponTip", arm, tip)
            low = sorted(ps, key=lambda q: q.y)[: max(3, len(ps) // 12)]
            put("WeaponGrip", arm, sum(low, Vector()) / len(low))
        elif ps:
            low = sorted(ps, key=lambda q: q.y)[: max(3, len(ps) // 10)]
            put("WeaponGrip", arm, sum(low, Vector()) / len(low))
    return out


# ------------------------------------------------------------------------------------------------ checks
def checks(M, spec, keys):
    rep = {}
    worst = 0.0
    wb = None
    for i in range(1, len(keys)):
        a, b = keys[i - 1][1], keys[i][1]
        for n in a:
            qa = Matrix(a[n][0]).to_quaternion()
            qb = Matrix(b[n][0]).to_quaternion()
            ang = math.degrees(qa.rotation_difference(qb).angle)
            if ang > 180:
                ang = 360 - ang
            dt = keys[i][0] - keys[i - 1][0]
            if dt > 1e-6 and ang / dt > worst:
                worst, wb = ang / dt, "%s@%d(%.0fdeg)" % (n, i, ang)
    rep["maxDegPerSec"] = round(worst, 1)
    rep["worst"] = wb
    if spec.name in ("Idle", "Run", "Walk", "Fidget", "Land", "Hit", "Dodge") and M.feet_bones:
        lo = min(K.lowest(M, kp, M.feet_bones) for _, kp in keys)
        rep["feetBelow"] = round(max(0.0, M.feet_ground - lo), 3)
    if spec.name == "Death":
        rep["deathRest"] = round(K.lowest(M, keys[-1][1]) - M.ground, 3)
    lo_all = min(K.lowest(M, kp) for _, kp in keys)
    rep["minBelowGround"] = round(max(0.0, M.ground - lo_all), 3)
    if spec.loop:
        a, b = keys[0][1], keys[-1][1]
        rep["loopGap"] = round(max((Vector(a[n][1]) - Vector(b[n][1])).length for n in a), 5)
    return rep


# ------------------------------------------------------------------------------------------------ main
def export_body(core, mm, body, out):
    t0 = time.time()
    coll = bpy.data.collections.new(body)
    bpy.context.scene.collection.children.link(coll)
    rig = build_rig(core, mm, body, coll, traits=True)
    M = K.Mut(rig, rig.ctx)
    att = attach_points(M, rig)
    seqs, luas, index_anims, chk = [], [], [], {}
    for spec in G.specs(M):
        keys = K.sample(M, spec)
        chk[spec.name] = checks(M, spec, keys)
        kkeys = [(t, to_kit(kp)) for t, kp in keys]
        bones = animated(M, kkeys) if spec.name != "Walk" else set(M.names)
        ease = EASE[spec.easing]
        # rbxmx: the keys, plus a key at each marker
        marks = sorted(spec.markers, key=lambda m: m[1])
        times = [t for t, _ in kkeys]
        frames = list(kkeys)
        mk_at = {}
        for mk in marks:
            tm = mk[1]
            j = min(range(len(times)), key=lambda i: abs(times[i] - tm))
            if abs(times[j] - tm) < 1e-4:
                mk_at.setdefault(j, []).append(mk)
            else:
                frames.append((tm, to_kit(K.pose_at(M, spec, tm)), mk))
        kf_xml = []
        allf = [(t, kp, mk_at.get(i, [])) for i, (t, kp) in enumerate(kkeys)]
        allf += [(f[0], f[1], [f[2]]) for f in frames[len(kkeys):]]
        allf.sort(key=lambda f: f[0])
        for t, kp, mks in allf:
            kf_xml.append(keyframe_xml(M, kp, t, ease, bones, mks))
        seqs.append('<Item class="KeyframeSequence" referent="%s"><Properties><string name="Name">%s</string>'
                    '<bool name="Loop">%s</bool><token name="Priority">%d</token></Properties>%s</Item>' % (
                        EW.Ref.next(), spec.name, "true" if spec.loop else "false", PRIO[spec.priority],
                        "".join(kf_xml)))
        luas.append(anim_lua(spec.name, spec, kkeys, bones, M))
        index_anims.append(dict(name=spec.name, length=round(spec.length, 4), loop=spec.loop,
                                priority=spec.priority, keys=len(kkeys), easing=spec.easing,
                                markers=[dict(name=m[0], time=round(m[1], 3), **({"value": m[2]} if len(m) > 2
                                                                                   else {})) for m in marks]))
    os.makedirs(os.path.join(out, "rbxmx"), exist_ok=True)
    with open(os.path.join(out, "rbxmx", "MutantAnims_%s.rbxmx" % body), "w") as fh:
        fh.write('<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" '
                 'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
                 'xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">\n'
                 '<Item class="Folder" referent="%s"><Properties><string name="Name">MutantAnims_%s</string>'
                 '</Properties>\n%s\n</Item>\n</roblox>\n' % (EW.Ref.next(), body, "\n".join(seqs)))
    dd = os.path.join(out, "data", "MutantAnimData")
    os.makedirs(dd, exist_ok=True)
    with open(os.path.join(dd, "%s.lua" % body), "w") as fh:
        fh.write("--[[\n\tGrow a Mutant - Update 3 mutant animations: %s. Data only (blender/u3/manim_export.py).\n"
                 "\tKeys are evenly spaced: key i (from 0) is at time i * dt, n keys from 0 to length.\n"
                 "\tq = rotations as quaternions x, y, z, w (4 numbers a key); p = positions x, y, z (3 a key),\n"
                 "\tonly for bones that move. Each key is the Motor6D Transform of joint Rig_<Bone>\n"
                 "\t(kit frame: X = left, Y = up, Z = forward, studs at model scale 1). Bones not listed stay at rest.\n"
                 "]]\nreturn {\n\tbody = \"%s\",\n\tanims = {\n%s\n\t},\n}\n" % (body, body, "\n".join(luas)))
    idx = dict(family=M.fam, bodyType=M.type, attack=M.attack,
               walkSpeed=round(M.plan.speed, 3), runSpeed=round(M.run.speed, 3),
               hoverHeight=M.hover_h, anims=index_anims, attach=att, checks=chk,
               weaponArm=G.weapon_arm(M) if M.attack == "Sword" else None,
               joints={n: [r3(v) for v in S @ M.plan.pivot_c[n]] for n in M.names})
    os.makedirs(os.path.join(out, "data", "_index"), exist_ok=True)
    with open(os.path.join(out, "data", "_index", "%s.json" % body), "w") as fh:
        json.dump(idx, fh, indent=1)
    print("export %-11s %-8s %-9s walk %.2f run %.2f  %d anims  %.0fs" % (
        body, M.fam, M.type, M.plan.speed, M.run.speed, len(index_anims), time.time() - t0), flush=True)
    for ob in list(coll.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.collections.remove(coll)
    for me in list(bpy.data.meshes):
        if me.users == 0:
            bpy.data.meshes.remove(me)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = args[0]
    only = args[1].split(",") if len(args) > 1 else None
    C.fresh_scene()
    core, mm = C.load_mutants()
    for body in (only or C.body_order()):
        export_body(core, mm, body, out)


if __name__ == "__main__":
    main()
