"""Fills spec_template.md with the generated tables -> Mutant_Reveal_v3_Spec.md"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from beats_md import level
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
TL = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "out")   # folder holding final_<level>/timeline.json
NAMES = [("pop", "1_Pop_Uncommon", "Pop", "Crab, 1 in 25, Uncommon, from Sprout Stand"),
         ("shine", "2_Shine_Epic", "Shine", "Horned Wolf, 1 in 1.6K, Epic, from Bloom Stand"),
         ("climb", "3_Climb_Mythic", "Climb", "Gold Dragon, 1 in 125K, Mythic, from a Mythic Egg"),
         ("ascend", "4_Ascend_Celestial", "Ascend", "Moonmoth, 1 in 400M, Celestial, spliced"),
         ("legend", "5_Legend_Eternal", "Legend", "Ouroboros (Huge), 1 in 1.5T, Eternal, spliced"),
         ("glitch", "6_Glitch_Tier12", "Glitch", "Glitch, 1 in 7.3Qa, tier 12, spliced")]
LEVEL_TIERS = {"pop": "Common, Uncommon", "shine": "Rare, Epic", "climb": "Legendary, Mythic",
               "ascend": "Chromatic, Divine, Celestial", "legend": "Cosmic, Eternal", "glitch": "tier 12"}
s = open(os.path.join(HERE, "spec_template.md")).read()
rows = json.load(open(os.path.join(HERE, "out", "tier_table.json")))
tt = ["| Tier | Level | Gates | Last gate at | Number locks at | Burst | Card at | Length |", "|---|---|---|---|---|---|---|---|"]
for r in rows:
    nm = r["tier"] if r["R"] < 12 else "`?@$73.gndkx!`"
    tt.append("| %d %s | %s | %d | %s | %.2f | %.2f | %.2f | **%.2f s** |" % (
        r["R"], nm, r["level"].capitalize(), r["gates"], ("%.2f" % r["hits"][-1]) if r["hits"] else "—",
        r["lock"], r["burst"], r["card"], r["end"]))
s = s.replace("{{TIER_TABLE}}", "\n".join(tt))
src = open(os.path.join(HERE, "reveal3d.py")).read()
ns = {}
start = src.index("LEVELS = {")
end = src.index("\n}\n", start) + 3
exec(src[start:end], ns)
lt = []
for key, _, title, _ in NAMES:
    c = ns["LEVELS"][key]
    lt.append("| %s (%s) | %s | %.2f | %.2f | %.2f | %.2f | %.2f |" % (title, LEVEL_TIERS[key], ", ".join("%.2f" % g for g in c["gaps"]),
              c["launch"], c["arc"], c["roll"], c["crack"], c["hold"]))
s = s.replace("{{LEVEL_TABLE}}", "\n".join(lt))
bl = []
for key, fn, title, who in NAMES:
    T = json.load(open(os.path.join(TL, "final_" + key, "timeline.json")))
    bl.append("### %s — `%s.mp4` (%.2f s)\n\n%s.\n\n%s\n" % (title, fn, T["end"], who, level(key, title, os.path.join(TL, "final_" + key, "timeline.json"))))
s = s.replace("{{BEATS}}", "\n".join(bl))
DESC = {
 "Reveal_GateRing": "one gate: 16 segments (`_Seg01`…`_Seg16`), each a metal arc + a `__Neon_NeonWhite` inner strip; radius 6",
 "Reveal_GateSkin": "the dome the core presses into (`__Glass_EyeWhite_25`), radius 5.5",
 "Reveal_GateChunk": "a chunk flung out when a gate breaks",
 "Reveal_Core": "the core: 14 shell shards (`_Shard01`…`_Shard14`), `_Heart` (Neon), `_Cage` (3 Neon rings + beads)",
 "Reveal_Shockwave": "flat Neon ring, radius 1 (scale it); used for the pad, gate and landing waves",
 "Reveal_LaunchPad": "the launch pad with 3 Neon rings",
 "Reveal_Platform": "the summit platform with 3 Neon rings and 12 rim lamps",
 "Reveal_Beam": "open Neon tube, 1 tall (scale its height), for the back beams",
 "Reveal_SunburstBlade": "one sunburst blade, 22 long (20 of them make the sunburst)",
 "Reveal_ShaftBits": "`Reveal_ShaftRail`, `Reveal_ShaftHoop` (radius 8.6), `Reveal_Rock`, `Reveal_Crystal`",
 "Reveal_CounterPlate": "the 1-in-X plate with a Neon rim and a `_Screen` face for the SurfaceGui",
 "Reveal_Glyphs": "3D letters, Fredoka Bold, 2 studs tall: A–Z, 0–9, a d g k n x, ! ? @ $ . # % & (`Reveal_Glyph_A`, `Reveal_Glyph_Low_a`, `Reveal_Glyph_Excl` …)",
}
mt = ["| File | What | Parts | Triangles | Size (studs) |", "|---|---|---|---|---|"]
props = {}
for line in open(os.path.join(HERE, "out", "props", "props.txt")):
    p = line.split()
    props[p[0]] = (p[1], p[3], p[5])
for k, d in DESC.items():
    n, tr, sz = props[k]
    mt.append("| `%s.fbx` | %s | %s | %s | %s |" % (k, d, n, tr, sz))
s = s.replace("{{MODEL_TABLE}}", "\n".join(mt))
open(OUT, "w").write(s)
print("spec ->", OUT, len(s.splitlines()), "lines")
