"""Update 3: write weapons_art.json (art data per weapon and prop) from weapons_data_u3 and models_u3.json.

    python u3/weapons_json_u3.py OUT_DIR
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from weapons_data_u3 import WEAPONS, STANDS, RARITY_COLOURS  # noqa: E402


def mk(off):
    """Blender (x, y, z) -> distances the code can read without frame guessing."""
    x, y, z = off
    return {"forward": round(-y, 3) + 0.0, "up": round(z, 3) + 0.0, "right": round(x, 3) + 0.0}


def main(out):
    models = json.load(open(os.path.join(out, "models_u3.json")))
    w_out = {}
    for w in WEAPONS:
        m = models[w["id"]]
        e = dict(name=w["name"], kind=w["kind"], stand=w["stand"], rarity=w["rarity"],
                 rarityColour=RARITY_COLOURS[w["rarity"]], look=m["desc"].split(". ", 1)[-1],
                 fbx="fbx/%ss/%s.fbx" % (w["kind"], w["id"]), icon="icons/Icon_%s.png" % w["id"],
                 sizeStuds=dict(width=m["size_studs"][0], length=m["size_studs"][1], height=m["size_studs"][2]),
                 tris=m["tris"], hitSpark=w["hit"],
                 markers={k: mk(v) for k, v in m["markers"].items()})
        if w["kind"] == "Sword":
            e["trail"] = dict(start=w["trail"][0], finish=w["trail"][1])
        else:
            e["muzzleFlash"] = w["muzzle"]
            e["tracer"] = dict(start=w["tracer"][0], finish=w["tracer"][1])
        w_out[w["id"]] = e
    props = {}
    for k, m in models.items():
        if m["category"] != "WeaponProps":
            continue
        props[k] = dict(desc=m["desc"], fbx="fbx/WeaponProps/%s.fbx" % k, preview="previews/%s.png" % k,
                        sizeStuds=dict(width=m["size_studs"][0], depth=m["size_studs"][1],
                                       height=m["size_studs"][2]),
                        tris=m["tris"], parts=[p["name"] for p in m["parts"]],
                        slots={s: {"right": v[0], "back": v[1], "up": v[2]} for s, v in m["markers"].items()})
    doc = {
        "about": "Update 3 weapon art. Numbers are studs. Weapon markers are measured from the grip: forward = "
                 "along the blade or barrel, up = towards the blade's back edge / the top of the gun. Use the "
                 "_Att_ parts in the FBX as the truth (put Attachments at their centres, then hide them); these "
                 "numbers are for checking. Prop slots are measured from the prop's pivot (bottom centre): right "
                 "as you face its front, back = away from the front, up. Colours are hex. Rarity frame colours "
                 "match the egg and Upgrader UI.",
        "stands": STANDS,
        "weapons": w_out,
        "props": props,
    }
    with open(os.path.join(out, "weapons_art.json"), "w") as f:
        json.dump(doc, f, indent=1)
    print("weapons", len(w_out), "props", len(props))


if __name__ == "__main__":
    main(sys.argv[1])
