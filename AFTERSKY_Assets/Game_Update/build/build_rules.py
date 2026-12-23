"""Fill the size table of UPDATE_RULES.md from REAL_SCALE_TABLE.csv."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..", "1_UPDATE_RULES")
rows = [r for r in csv.DictReader(open(os.path.join(D, "REAL_SCALE_TABLE.csv"))) if r["action"] == "scale"]
kit = lambda n: next((k for k in ("Shanty_", "Sky_Resi_") if n.startswith(k)), None)
def block(title, sel):
    out = [f"\n**{title}**\n", "| Model | Compared with | Factor | Before (studs) | After | Group |", "|---|---|---|---|---|---|"]
    for r in sel:
        now = float(r["now_studs"]); f = float(r["factor"])
        out.append(f"| {r['name'].replace('_', ' ')} | {r['real_reference']} | {f:g} | {now:g} {r['measured']} | {now * f:.1f} ({float(r['real_metres']):g} m) | {r['group_size']} |")
    return out
o = block("Beasts and monsters", [r for r in rows if r["category"].startswith("Monsters")])
o += block("Mission creatures, people and props", [r for r in rows if r["category"].startswith("Missions")])
o += block("Map pieces", [r for r in rows if r["category"].startswith("Environment") and not kit(r["name"])])
o += ["\n**Kits, scaled as one finished building:** all `Shanty_` pieces 0.8, all `Sky_Resi_` pieces 0.8 "
      f"({sum(1 for r in rows if kit(r['name']))} models)."]
s = open(os.path.join(H, "UPDATE_RULES.src.md"), encoding="utf8").read()
s = s.replace("{TABLE}", "\n".join(o).strip()).replace("{N}", str(len(rows)))
open(os.path.join(D, "UPDATE_RULES.md"), "w", encoding="utf8").write(s); print(len(rows), "resized models,", len(s), "characters")
