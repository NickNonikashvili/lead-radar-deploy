"""
Export the Update 3 player animations.
    python3 r15_export.py OUT_DIR
Writes OUT_DIR/PlayerAnims.rbxmx (Folder of KeyframeSequences), OUT_DIR/PlayerAnimData.lua (numbers only) and
OUT_DIR/player_anims.json. Poses are sampled at 30 fps with Linear easing, so Roblox plays exactly what the
previews show.
"""
import json
import os
import sys
from xml.sax.saxutils import escape

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r15_anims as AN  # noqa: E402
import r15_rig as R  # noqa: E402

PRIORITY = {"Idle": 0, "Movement": 1, "Action": 2, "Action2": 3, "Action3": 4, "Action4": 5, "Core": 1000}
EASE_LINEAR, EASE_IN = 0, 0

# pose tree: Part name -> children (Part names); the joint is the Motor6D whose Part1 is that part
TREE = {}
for j, p0, p1, _ in R.JOINTS:
    TREE.setdefault(p0, []).append(p1)
UPPER_PARTS = {"UpperTorso", "Head"} | {s + p for s in ("Left", "Right") for p in ("UpperArm", "LowerArm", "Hand")}


def fnum(x):
    x = 0.0 if abs(x) < 5e-7 else float(x)
    s = ("%.5f" % x).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Ref:
    n = 0

    @classmethod
    def next(cls):
        cls.n += 1
        return "RBX%08X" % cls.n


def cframe_xml(Rm, t):
    vals = [("X", t[0]), ("Y", t[1]), ("Z", t[2])]
    for i in range(3):
        for j in range(3):
            vals.append(("R%d%d" % (i, j), Rm[i][j]))
    return "".join("<%s>%s</%s>" % (k, fnum(v), k) for k, v in vals)


def pose_xml(name, Rm, t, weight, kids, ind):
    pad = "\t" * ind
    out = [pad + '<Item class="Pose" referent="%s">' % Ref.next(),
           pad + "\t<Properties>",
           pad + '\t\t<CoordinateFrame name="CFrame">%s</CoordinateFrame>' % cframe_xml(Rm, t),
           pad + '\t\t<token name="EasingDirection">%d</token>' % EASE_IN,
           pad + '\t\t<token name="EasingStyle">%d</token>' % EASE_LINEAR,
           pad + '\t\t<float name="MaskWeight">0</float>',
           pad + '\t\t<string name="Name">%s</string>' % escape(name),
           pad + '\t\t<float name="Weight">%s</float>' % fnum(weight),
           pad + "\t</Properties>"]
    out += kids
    out.append(pad + "</Item>")
    return out


def keyframe_xml(pose, time, upper, markers, ind):
    def build(part, depth):
        kids = []
        for c in TREE.get(part, []):
            if upper and c not in UPPER_PARTS and c != "LowerTorso":
                continue
            kids += build(c, depth + 1)
        if part == "HumanoidRootPart":
            return pose_xml(part, np.eye(3), np.zeros(3), 0, kids, depth)
        j = R.PART_JOINT[part]
        if upper and part == "LowerTorso":       # placeholder parent: not animated
            return pose_xml(part, np.eye(3), np.zeros(3), 0, kids, depth)
        Rm, t = pose[j]
        return pose_xml(part, Rm, t, 1, kids, depth)

    pad = "\t" * ind
    out = [pad + '<Item class="Keyframe" referent="%s">' % Ref.next(),
           pad + "\t<Properties>",
           pad + '\t\t<string name="Name">Keyframe</string>',
           pad + '\t\t<float name="Time">%s</float>' % fnum(time),
           pad + "\t</Properties>"]
    out += build("HumanoidRootPart", ind + 1)
    for m in markers:
        out += [pad + '\t<Item class="KeyframeMarker" referent="%s">' % Ref.next(),
                pad + "\t\t<Properties>",
                pad + '\t\t\t<string name="Name">%s</string>' % escape(m),
                pad + '\t\t\t<string name="Value"></string>',
                pad + "\t\t</Properties>",
                pad + "\t</Item>"]
    out.append(pad + "</Item>")
    return out


def frames_of(a):
    fr = R.sample(a, AN.FPS)
    if a.upper:
        fr = [(t, R.upper_only(p)) for t, p in fr]
    return fr


def sequence_xml(a, ind):
    pad = "\t" * ind
    out = [pad + '<Item class="KeyframeSequence" referent="%s">' % Ref.next(),
           pad + "\t<Properties>",
           pad + '\t\t<bool name="Loop">%s</bool>' % ("true" if a.loop else "false"),
           pad + '\t\t<string name="Name">%s</string>' % a.name,
           pad + '\t\t<token name="Priority">%d</token>' % PRIORITY[a.priority],
           pad + "\t</Properties>"]
    marks = {}
    for name, t in a.markers:
        marks.setdefault(int(round(t * AN.FPS)), []).append(name)
    for t, p in frames_of(a):
        out += keyframe_xml(p, t, a.upper, marks.get(int(round(t * AN.FPS)), []), ind + 1)
    out.append(pad + "</Item>")
    return out


def lua_value(v, ind=0):
    pad = "\t" * ind
    if isinstance(v, dict):
        items = []
        for k2, v2 in v.items():
            key = k2 if str(k2).isidentifier() else '["%s"]' % k2
            items.append("%s\t%s = %s," % (pad, key, lua_value(v2, ind + 1)))
        return "{\n" + "\n".join(items) + "\n" + pad + "}"
    if isinstance(v, (list, tuple)):
        if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v):
            return "{ " + ", ".join(fnum(x) for x in v) + " }"
        if all(isinstance(x, str) for x in v):
            return "{ " + ", ".join('"%s"' % x for x in v) + " }"
        return "{\n" + "\n".join("%s\t%s," % (pad, lua_value(x, ind + 1)) for x in v) + "\n" + pad + "}"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return fnum(v)
    if v is None:
        return "nil"
    return '"%s"' % str(v).replace('"', '\\"')


def data(anims):
    by = {a.name: a for a in anims}
    entries = {}
    for a in anims:
        e = {"animationId": "", "length": round(a.length, 4), "looped": a.loop, "priority": a.priority,
             "upperBodyOnly": a.upper,
             "markers": [{"name": n, "time": round(t, 4)} for n, t in a.markers],
             "usedBy": a.uses}
        if a.ability:
            e["ability"] = a.ability
        if a.name + "_Upper" in by:
            e["whileMoving"] = a.name + "_Upper"
        e["note"] = a.desc
        entries[a.name] = e
    abilities = {}
    for el in ("Fire", "Lightning", "Water", "Acid"):
        for n in range(1, 6):
            aid = "%s_%d" % (el, n)
            d = {"key": AN.ABILITY_KEYS[n], "name": AN.ABILITY_NAMES[aid], "cast": "P_" + aid}
            for suffix, field in (("_Hold", "holdLoop"), ("_Channel", "holdLoop"), ("_Form", "formLoop"),
                                  ("_Fire", "onRelease")):
                if "P_" + aid + suffix in by:
                    d[field] = "P_" + aid + suffix
            abilities[aid] = d
    sets = {
        "Sword": {"equip": "P_Sword_Equip", "idle": "P_Sword_Idle",
                  "combo": ["P_Sword_Slash1", "P_Sword_Slash2", "P_Sword_Slash3"],
                  "comboWhileMoving": ["P_Sword_Slash1_Upper", "P_Sword_Slash2_Upper", "P_Sword_Slash3_Upper"],
                  "heavyCharge": "P_Sword_HeavyCharge", "heavyRelease": "P_Sword_HeavyRelease"},
        "Pistol": {"equip": "P_Pistol_Equip", "idle": "P_Pistol_Hold", "shoot": "P_Pistol_Shoot",
                   "reload": "P_Pistol_Reload"},
        "Essence": {"idle": "P_Essence_Hold", "abilities": abilities},
    }
    rig = {"note": "R15 dummy the animations were made on (studs). Motor6D C0/C1 have no rotation.",
           "parts": {n: {"centre": [round(v, 3) for v in R.PARTS[n][0]], "size": [round(v, 3) for v in R.PARTS[n][1]]}
                     for n in R.PARTS},
           "motors": {}}
    for j, p0, p1, piv in R.JOINTS:
        c0 = np.array(piv, float) - np.array(R.PARTS[p0][0], float)
        c1 = np.array(piv, float) - np.array(R.PARTS[p1][0], float)
        rig["motors"][j] = {"part0": p0, "part1": p1, "C0": [round(v, 3) for v in c0], "C1": [round(v, 3) for v in c1]}
    return {
        "version": "Update3",
        "fadeIn": 0.12, "fadeOut": 0.15, "comboFade": 0.08,
        "grips": {
            "Sword": {"pos": [0, -0.05, 0], "rotDeg": [0, 0, 0],
                      "note": "weapon grip CFrame = RightHand.CFrame * CFrame.new(pos) * CFrame.Angles(rad(rot)); "
                              "blade along the model's -Z"},
            "Pistol": {"pos": [0, -0.1, 0], "rotDeg": [-90, 0, 0],
                       "note": "barrel (-Z of the model) runs along the forearm, top of the gun toward the thumb"},
        },
        "sets": sets,
        "anims": entries,
        "rig": rig,
    }


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    anims = AN.all_anims()
    body = []
    for a in anims:
        body += sequence_xml(a, 2)
        print("rbxmx %-24s %.3fs %s%s" % (a.name, a.length, a.priority, " upper" if a.upper else ""), flush=True)
    head = ['<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
            'xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">',
            '\t<Item class="Folder" referent="%s">' % Ref.next(),
            "\t\t<Properties>",
            '\t\t\t<string name="Name">PlayerAnims</string>',
            "\t\t</Properties>"]
    with open(os.path.join(out, "PlayerAnims.rbxmx"), "w") as fh:
        fh.write("\n".join(head + body + ["\t</Item>", "</roblox>", ""]))
    d = data(anims)
    with open(os.path.join(out, "player_anims.json"), "w") as fh:
        json.dump(d, fh, indent=1)
    with open(os.path.join(out, "PlayerAnimData.lua"), "w") as fh:
        fh.write("--[[\n\tGrow a Mutant - Update 3 player animations (R15). Numbers only, generated by "
                 "blender/u3/r15_export.py.\n"
                 "\tPublish each KeyframeSequence from PlayerAnims.rbxmx and paste its id into animationId.\n"
                 "\tmarkers: Show (weapon appears), Hit (sword damage frame), Release (shot or ability effect "
                 "spawns),\n\tEnd (the player gets control back / the next combo hit may start), plus reload "
                 "sound cues.\n]]\n\nreturn " + lua_value(d) + "\n")
    print("wrote", len(anims), "animations", flush=True)


if __name__ == "__main__":
    main()
