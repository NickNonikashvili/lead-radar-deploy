"""
Export the walk animations for Roblox.

    python anim/export_walks.py OUT_DIR [Body,Body,...] [--no-fbx]

Writes
    OUT_DIR/2_Rigged_Kits/Kit_<Body>.fbx      the full kit (every trait, aura, element, mutation, Feral), cut at the joints:
                                              parts are named <Group>@<Bone>[__Neon_..], plus Rig_* joint markers
    OUT_DIR/3_Animations/MutantWalks.rbxmx    a Folder with one looping KeyframeSequence Walk_<Body> per body (64)
    OUT_DIR/3_Animations/walk_data.json       per body: family, cycle time, natural speed, bones (name, parent, joint)
    OUT_DIR/3_Animations/MutantWalkData.lua   the same numbers as a Luau table (data only)

Frames. walks.py poses in the creature frame C (X right, Y up, Z back). The kit after import, and every rig part after
RigSetup, uses the kit frame K = (Blender x, Blender z, -Blender y): X = creature left, Y up, Z = forward.
K = S C with S = diag(-1, 1, -1), so a joint transform T(t) R becomes T(S t) (S R S).
Motor6D: Part1 = Part0 * C0 * Transform * C1^-1 with C1 = identity and C0 = the joint in Part0's frame, so the pose's
CFrame is exactly the joint transform T(t) R.
"""
import json
import math
import os
import sys
from xml.sax.saxutils import escape

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
from rigbuild import build_rig  # noqa: E402
import walks as W  # noqa: E402

S = Matrix(((-1, 0, 0), (0, 1, 0), (0, 0, -1)))

# Roblox enums (numeric token values in rbxmx)
PRIORITY_MOVEMENT = 1          # Enum.AnimationPriority.Movement
EASE_LINEAR, EASE_CONSTANT = 0, 1   # Enum.PoseEasingStyle
EASE_IN = 0                    # Enum.PoseEasingDirection.In (ignored by Linear / Constant)


def k_of_c(v):
    return S @ Vector(v)


def to_k(Rc, tc):
    return S @ Rc @ S, S @ tc


def fnum(x):
    x = 0.0 if abs(x) < 5e-7 else x
    s = "%.6f" % x
    s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Ref:
    n = 0

    @classmethod
    def next(cls):
        cls.n += 1
        return "RBX%08X" % cls.n


def cframe_xml(R, t):
    vals = [("X", t.x), ("Y", t.y), ("Z", t.z)]
    for i in range(3):
        for j in range(3):
            vals.append(("R%d%d" % (i, j), R[i][j]))
    return "".join("<%s>%s</%s>" % (k, fnum(v), k) for k, v in vals)


def pose_xml(name, R, t, weight, ease, children, ind):
    pad = "\t" * ind
    out = [pad + '<Item class="Pose" referent="%s">' % Ref.next(),
           pad + "\t<Properties>",
           pad + '\t\t<CoordinateFrame name="CFrame">%s</CoordinateFrame>' % cframe_xml(R, t),
           pad + '\t\t<token name="EasingDirection">%d</token>' % EASE_IN,
           pad + '\t\t<token name="EasingStyle">%d</token>' % ease,
           pad + '\t\t<float name="MaskWeight">0</float>',
           pad + '\t\t<string name="Name">%s</string>' % escape(name),
           pad + '\t\t<float name="Weight">%s</float>' % fnum(weight),
           pad + "\t</Properties>"]
    out += children
    out.append(pad + "</Item>")
    return out


def keyframe_xml(plan, p, time, ease, ind):
    res = W.matrices(plan, p)
    kids = {}
    for n, par in plan.parent.items():
        kids.setdefault(par, []).append(n)

    def build(n, depth):
        sub = []
        for c in kids.get(n, []):
            sub += build(c, depth + 1)
        if n == "Root":
            return pose_xml("Rig_Root", Matrix.Identity(3), Vector((0, 0, 0)), 0, ease, sub, depth)
        R, t = to_k(*res[n])
        return pose_xml("Rig_" + n, R, t, 1, ease, sub, depth)

    pad = "\t" * ind
    out = [pad + '<Item class="Keyframe" referent="%s">' % Ref.next(),
           pad + "\t<Properties>",
           pad + '\t\t<string name="Name">Keyframe</string>',
           pad + '\t\t<float name="Time">%s</float>' % fnum(time),
           pad + "\t</Properties>"]
    out += build("Root", ind + 1)
    out.append(pad + "</Item>")
    return out


def sequence_xml(plan, ind):
    k = plan.k
    T = k["T"]
    ease = EASE_CONSTANT if k["step"] == "constant" else EASE_LINEAR
    pad = "\t" * ind
    out = [pad + '<Item class="KeyframeSequence" referent="%s">' % Ref.next(),
           pad + "\t<Properties>",
           pad + '\t\t<string name="Name">Walk_%s</string>' % plan.body,
           pad + '\t\t<bool name="Loop">true</bool>',
           pad + '\t\t<token name="Priority">%d</token>' % PRIORITY_MOVEMENT,
           pad + "\t</Properties>"]
    for p in W.key_times(plan):
        out += keyframe_xml(plan, p % 1.0, p * T, ease, ind + 1)
    out.append(pad + "</Item>")
    return out


def rbxmx(seqs):
    head = ['<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
            'xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">',
            '\t<Item class="Folder" referent="%s">' % Ref.next(),
            "\t\t<Properties>",
            '\t\t\t<string name="Name">MutantWalks</string>',
            "\t\t</Properties>"]
    body = []
    for s in seqs:
        body += s
    return "\n".join(head + body + ["\t</Item>", "</roblox>", ""])


def bone_table(plan):
    feet = {}
    for lg in getattr(plan, "legs", []):     # stepping limbs: the bone that carries the foot
        fb = getattr(lg, "foot_bone", lg.name)
        feet[fb] = (lg.F if isinstance(lg, W.IKLeg) else lg.pivot + lg.foot, lg.phase)
    out = []
    for n in plan.names:
        par = plan.parent[n]
        e = dict(name=n, parent=par, joint=[round(v, 4) for v in k_of_c(plan.pivot_c[n])],
                 tags=sorted(plan.tags[n]))
        if n in feet:                      # where its foot meets the ground at rest, and its step phase
            e["foot"] = [round(v, 4) for v in k_of_c(feet[n][0])]
            e["phase"] = round(feet[n][1], 4)
        out.append(e)
    return out


def lua_value(v, ind=0):
    pad = "\t" * ind
    if isinstance(v, dict):
        items = []
        for k2, v2 in v.items():
            key = k2 if k2.isidentifier() else '["%s"]' % k2
            items.append("%s\t%s = %s," % (pad, key, lua_value(v2, ind + 1)))
        return "{\n" + "\n".join(items) + "\n" + pad + "}"
    if isinstance(v, (list, tuple)):
        if all(isinstance(x, (int, float)) for x in v):
            return "{ " + ", ".join(fnum(x) for x in v) + " }"
        return "{\n" + "\n".join("%s\t%s," % (pad, lua_value(x, ind + 1)) for x in v) + "\n" + pad + "}"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return fnum(v)
    return '"%s"' % str(v).replace('"', '\\"')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = args[0]
    only = args[1].split(",") if len(args) > 1 else None
    do_fbx = "--no-fbx" not in sys.argv
    C.fresh_scene()
    core, mm = C.load_mutants()
    seqs, data = [], {}
    for body in (only or C.body_order()):
        coll = bpy.data.collections.new(body)
        bpy.context.scene.collection.children.link(coll)
        rig = build_rig(core, mm, body, coll, traits=True)
        plan = W.make_plan(rig)              # before the join: it reads the primitives
        rig.apply()
        rig.add_markers()
        objs = rig.b.finalize()
        nparts = len([o for o in objs if not o.name.startswith("Rig_")])
        if do_fbx:
            core.export_fbx(objs, os.path.join(out, "2_Rigged_Kits", "Kit_%s.fbx" % body))
        seqs.append(sequence_xml(plan, 2))
        k = plan.k
        data[body] = dict(
            animationId="",                  # rbxassetid://... once Walk_<Body> is published
            family=plan.family,
            cycle=round(k["T"], 4),
            naturalSpeed=round(plan.speed, 4),
            stride=round(getattr(plan, "stride", plan.speed * k["T"]), 4),
            keys=k["keys"],
            easing="Constant" if k["step"] == "constant" else "Linear",
            stepping=bool(k.get("swing") and plan.legs),
            crouch=round(getattr(plan, "crouch", 0.0), 4),
            bones=bone_table(plan),
        )
        if plan.family == "roll":
            data[body]["rollRadius"] = round(plan.ring_radius, 4)
        print("export %-10s %-9s T=%.2f speed=%.2f bones=%d parts=%d" % (
            body, plan.family, k["T"], plan.speed, len(plan.names), nparts), flush=True)
        for ob in list(coll.objects):
            bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.collections.remove(coll)
        for me in list(bpy.data.meshes):
            if me.users == 0:
                bpy.data.meshes.remove(me)
    ad = os.path.join(out, "3_Animations")
    os.makedirs(ad, exist_ok=True)
    with open(os.path.join(ad, "MutantWalks.rbxmx"), "w") as fh:
        fh.write(rbxmx(seqs))
    with open(os.path.join(ad, "walk_data.json"), "w") as fh:
        json.dump(data, fh, indent=1)
    with open(os.path.join(ad, "MutantWalkData.lua"), "w") as fh:
        fh.write("--[[\n\tGrow a Mutant - walk data (generated by blender/anim/export_walks.py). Numbers only.\n"
                 "\tcycle = seconds per loop at speed 1, naturalSpeed = studs per second at model scale 1 "
                 "where the feet do not slide,\n\tbones = joints in kit space (X = left, Y = up, Z = forward)."
                 "\n]]\n\nreturn " + lua_value(data) + "\n")


if __name__ == "__main__":
    main()
