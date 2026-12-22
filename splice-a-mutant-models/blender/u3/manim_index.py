"""
Merge the per-body export notes into the shared files.

    python3 u3/manim_index.py OUT_DIR

OUT_DIR/data/MutantAnimIndex.lua     per body: family, bodyType, attack, speeds, hover height, animations + markers
OUT_DIR/data/MutantAttachPoints.lua  per body: attachment points (bone + offset, kit frame)
OUT_DIR/attach_points.json           the same as JSON
OUT_DIR/checks.json                  automatic checks per animation (see ANIMATIONS.md)
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sam.roster_v04 import BODY_ORDER_V04 as ORDER  # noqa: E402


def num(x):
    if isinstance(x, bool):
        return "true" if x else "false"
    s = "%.4f" % x
    s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def lua(v, ind=1):
    pad = "\t" * ind
    if isinstance(v, dict):
        items = []
        for k, x in v.items():
            key = k if k.isidentifier() else '["%s"]' % k
            items.append("%s\t%s = %s," % (pad, key, lua(x, ind + 1)))
        return "{\n" + "\n".join(items) + "\n" + pad + "}"
    if isinstance(v, list):
        if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v):
            return "{ " + ", ".join(num(x) for x in v) + " }"
        if all(isinstance(x, dict) and len(x) <= 3 and all(not isinstance(y, (dict, list)) for y in x.values())
               for x in v):
            return "{ " + ", ".join("{ " + ", ".join("%s = %s" % (k, lua(y)) for k, y in x.items()) + " }"
                                    for x in v) + " }"
        return "{\n" + "\n".join("%s\t%s," % (pad, lua(x, ind + 1)) for x in v) + "\n" + pad + "}"
    if isinstance(v, bool) or isinstance(v, (int, float)):
        return num(v)
    if v is None:
        return "nil"
    return '"%s"' % str(v).replace('"', '\\"')


def main():
    out = sys.argv[1]
    files = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(out, "data", "_index", "*.json"))}
    bodies = [b for b in ORDER if b in files]
    idx, att, chk = {}, {}, {}
    for b in bodies:
        d = json.load(open(files[b]))
        anims = {}
        for a in d["anims"]:
            e = dict(length=a["length"], loop=a["loop"], priority=a["priority"])
            if a["easing"] != "Linear":
                e["easing"] = a["easing"]
            if a["markers"]:
                e["markers"] = a["markers"]
            anims[a["name"]] = e
        ent = dict(family=d["family"], bodyType=d["bodyType"], attack=d["attack"], walkSpeed=d["walkSpeed"],
                   runSpeed=d["runSpeed"], hoverHeight=d["hoverHeight"])
        if d.get("weaponArm"):
            ent["weaponArm"] = d["weaponArm"]
        ent["order"] = [a["name"] for a in d["anims"]]
        ent["anims"] = anims
        idx[b] = ent
        att[b] = d["attach"]
        chk[b] = d["checks"]
    head = ("--[[\n\tGrow a Mutant - Update 3 mutant animation index (blender/u3/manim_index.py). Data only.\n"
            "\twalkSpeed / runSpeed = studs per second at model scale 1 where the feet do not slide at playback\n"
            "\tspeed 1. hoverHeight = studs the body rises in Hover / Fly / air attacks (legged flyers).\n"
            "\tmarkers: Hit = deal damage now (several Hit markers split the damage), Release = launch the\n"
            "\tprojectile / beam now, Step = a foot lands (value = leg), Land = touchdown.\n]]\n")
    with open(os.path.join(out, "data", "MutantAnimIndex.lua"), "w") as fh:
        fh.write(head + "return " + lua(idx, 0) + "\n")
    with open(os.path.join(out, "attach_points.json"), "w") as fh:
        json.dump(att, fh, indent=1)
    with open(os.path.join(out, "data", "MutantAttachPoints.lua"), "w") as fh:
        fh.write("--[[\n\tGrow a Mutant - Update 3 attachment points per body (blender/u3/manim_index.py). "
                 "Data only.\n\tbone = the rig part it rides on (Rig_<bone>; Root = the model's root part);\n"
                 "\toffset = from that bone's joint, kit frame (X = left, Y = up, Z = forward), studs at scale 1;\n"
                 "\trest = the same point from the model origin in the rest pose.\n]]\nreturn "
                 + lua(att, 0) + "\n")
    with open(os.path.join(out, "checks.json"), "w") as fh:
        json.dump(chk, fh, indent=1)
    print("index:", len(bodies), "bodies")


if __name__ == "__main__":
    main()
