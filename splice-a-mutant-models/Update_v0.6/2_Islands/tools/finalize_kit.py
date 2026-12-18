"""Copy a v0.6 kit build into 2_Islands (fbx/, previews/) and write manifest.json.

    python tools/finalize_kit.py BUILD_OUT 2_Islands       (BUILD_OUT = the --out of build_v06.py, with manifest_raw.json)
"""
import json
import os
import shutil
import sys

GEAR_ATTACH = {
    "BossGear_Ice_FrostCrown": ("hat", "HatAttachment", "top of Trait_Crown"),
    "BossGear_Ice_SnowCap": ("hat", "HatAttachment", "top of Trait_Crown"),
    "BossGear_Abyss_CoralCrown": ("hat", "HatAttachment", "top of Trait_Crown"),
    "BossGear_Abyss_BubbleHelm": ("hat", "HatAttachment", "bottom of the head (head inside the bubble)"),
    "BossGear_Final_BlizzardWyrmCrown": ("hat", "HatAttachment", "top of Trait_Crown"),
    "BossGear_Final_AbyssSovereignCrown": ("hat", "HatAttachment", "top of Trait_Crown"),
    "BossGear_Ice_IcicleSpikes": ("back", "BodyBackAttachment", "front end of Trait_Spikes (Body)"),
    "BossGear_Abyss_ShellArmour": ("back", "BodyBackAttachment", "front end of Trait_Shell, tilted 25 deg down"),
    "BossGear_Abyss_KelpDrape": ("back", "BodyBackAttachment", "top middle of the body"),
    "BossGear_Ice_ShoulderPlates": ("shoulders", "NeckAttachment", "top of Trait_Armor, front third"),
    "BossGear_Abyss_BarnaclePatch": ("patch", "BodyBackAttachment / sides", "body side or back, +Z facing out"),
    "BossGear_Abyss_GlowSpots": ("patch", "BodyBackAttachment / sides", "Trait_Glow or body sides, +Z facing out"),
    "BossGear_Abyss_AnglerLure": ("lure", "FaceFrontAttachment", "base of Trait_UnicornHorn"),
    "BossGear_Ice_FrostRing": ("ring", "RootAttachment", "body pivot, on the ground"),
}
CODE_GROUPS = ("_Sign", "_Board", "_Barrier", "_Lamp", "_Egg", "_Spawn", "_BarMount", "__Locked", "__Open",
               "_Emitter", "_Pearl", "_Bulb")


def main():
    src, dst = sys.argv[1], sys.argv[2]
    raw = json.load(open(os.path.join(src, "manifest_raw.json")))
    man = []
    for e in raw:
        name, cat = e["name"], e["category"]
        os.makedirs(os.path.join(dst, "fbx", cat), exist_ok=True)
        shutil.copy2(os.path.join(src, "fbx", cat, name + ".fbx"), os.path.join(dst, "fbx", cat, name + ".fbx"))
        os.makedirs(os.path.join(dst, "previews"), exist_ok=True)
        ic = os.path.join(src, "previews", "icons", name + ".png")
        if os.path.exists(ic):
            shutil.copy2(ic, os.path.join(dst, "previews", name + ".png"))
        parts = [p["name"] for p in e["parts"]]
        groups = sorted(set(p.split("__Neon_")[0].split("__Glass_")[0] for p in parts
                            if any(g in p for g in CODE_GROUPS)) - {name})
        row = dict(name=name, folder=cat, fbx="fbx/%s/%s.fbx" % (cat, name), preview="previews/%s.png" % name,
                   size_studs=e["dims"], tris=e["tris"], description=e["desc"], parts=parts, code_groups=groups)
        if name in GEAR_ATTACH:
            slot, att, where = GEAR_ATTACH[name]
            row.update(slot=slot, attachment=att, anchor=where, pivot="attach point (see ISLANDS.md, Boss gear)")
        else:
            row.update(pivot="bottom-centre, front -Z")
        man.append(row)
    with open(os.path.join(dst, "manifest.json"), "w") as f:
        json.dump(man, f, indent=1)
    print("models:", len(man), "tris:", sum(m["tris"] for m in man))
    for m in man:
        print("%-36s %-10s %6d  %s" % (m["name"], m["folder"], m["tris"], "x".join("%g" % v for v in m["size_studs"])))


if __name__ == "__main__":
    main()
