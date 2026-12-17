import sys, json
sys.argv = ["x"]
src = open("reveal3d.py").read().replace('if __name__ == "__main__":\n    main()', '')
exec(src)
LV = {1: "pop", 2: "pop", 3: "shine", 4: "shine", 5: "climb", 6: "climb", 7: "ascend", 8: "ascend", 9: "ascend",
      10: "legend", 11: "legend", 12: "glitch"}
rows = []
for R in range(1, 13):
    cfg = dict(LEVELS[LV[R]]); cfg["key"] = LV[R]; cfg["R"] = R
    cfg["X"] = TIERS[R][3] * 1.5
    T = build_timeline(cfg)
    rows.append(dict(R=R, tier=TIERS[R][0], level=LV[R], gates=len(T["hits"]), hits=T["hits"], lock=T["lock"],
                     burst=T["burst"], land=T["land"], card=T["card"], end=T["end"], arc=T["arc"], launch=T["launch"],
                     strain=T["strain"]))
    print(R, TIERS[R][0], LV[R], len(T["hits"]), T["hits"], "arc", T["arc"], "lock", T["lock"], "burst", T["burst"], "card", T["card"], "end", T["end"])
json.dump(rows, open("out/tier_table.json", "w"), indent=1)
