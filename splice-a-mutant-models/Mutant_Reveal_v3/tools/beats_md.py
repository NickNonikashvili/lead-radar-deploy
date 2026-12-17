"""Writes the per-level beat tables (markdown) from the timeline.json files."""
import json, sys
TN = [None, "Common", "Uncommon", "Rare", "Epic", "Legendary", "Mythic", "Chromatic", "Divine", "Celestial", "Cosmic",
      "Eternal", "`?@$73.gndkx!`"]
V = [None, "1", "10", "100", "1K", "10K", "100K", "1M", "10M", "100M", "10B", "1T", "1Qa"]
SHOT = {"launch": "Launch: low orbit round the pad", "chase": "Chase: inside the shaft, under the core, looking up",
        "orbit": "Orbit: swirl round the gate", "flyby": "Fly-by: wide, beside the gate", "top": "Top: above the gate, looking down",
        "glitch": "Glitch fly-by: wide, jumps in blocks", "summit": "Summit: wide, then the hero shot"}
def f(x): return "%.2f" % x
def level(key, name, path):
    T = json.load(open(path))
    rows = []
    add = lambda t, beat, what, snd: rows.append((t, beat, what, snd))
    add(0.0, "Open", "Camera low on the launch pad. The core sits on the pad, humming. Counter drops in: **1 in 1 · COMMON**.", "drone starts (low, quiet)")
    add(max(0.05, T["launch"] - 0.5), "Charge", "Pad rings brighten, specks get sucked into the core, the core shakes.", "whoosh rising into the launch")
    add(T["launch"], "LAUNCH", "The core blasts up the shaft. Shockwave ring and smoke puffs on the pad. Counter starts climbing.", "launch boom; counter ticks start")
    prev = T["launch"]
    for i, h in enumerate(T["hits"]):
        k = i + 2
        sd = T["strain"][i]
        if sd > 0 and k == 12:
            add(h - sd, "TEAR", "The core jams in the last gate's skin. The world tears: rocks, streaks and hoops jump in blocks, the camera jumps, torn cyan/magenta bars slide across (slow pulse 1 of 3), the counter's digits scramble.", "heartbeat + torn square-wave blips")
        elif sd > 0:
            add(h - sd, "Strain", "The core slows and presses into gate %d's skin; the dome bulges, everything trembles." % (i + 1), "heartbeat")
        add(h, "GATE %d → %s" % (i + 1, TN[k].upper() if k < 12 else TN[k]),
            ("Ring shatters (16 pieces fly out), shockwave, sparks. Zone turns %s. Counter hits **1 in %s**, tier word flips to **%s**, number pops." % (TN[k], V[k], TN[k].upper()) if k < 12 else
             "The ring tears apart (cyan/magenta pieces), torn bars pulse (2 of 3). Zone turns cyan/magenta. Counter hits **1 in 1Qa**, tier word becomes %s, scrambling." % TN[k]),
            ("slam (sub kick + crash + glass) + gong on %s's note" % TN[k]) if k < 12 else "slam + out-of-tune gong + glitch blips")
        prev = h
    a0, a1 = T["arc"]
    add(a0, "Arc", "The core flies out of the top of the shaft and arcs over to the summit platform.", "long whoosh")
    add(a1, "Roll", "The core hovers over the platform. The number keeps rolling from %s toward **%s**, slower and slower." % (V[len(T["hits"]) + 1] if T["hits"] else "1", T["X_text"]), "riser; ticks slow down")
    add(T["lock"], "LOCK", "Number stops on **1 in %s** and pops. Feed beams lock onto the core." % T["X_text"], "slam + war horn" + (" (two blasts)" if T["R"] >= 6 else ""))
    add(T["lock"] + 0.05, "Crack", "Cracks open in the shell, light leaks out, the core shakes harder.", "cracks, closer together; fast heartbeat")
    add(T["burst"], "BURST", "The shell bursts into 14 shards. Sunburst and back beams open, glow disc, camera pushes in.", "huge boom + low gong")
    add(T["burst"] + 0.05, "Drop", "The mutant pops out above the platform, spins 1.5 turns and falls.", "")
    add(T["land"], "LAND", "Squash-lands on the platform. Landing ring, dust, floor bits%s." % (", confetti" if T["R"] >= 4 else ""), "landing slam")
    add(T["card"] - 0.1, "Card", "Counter shrinks to the top (scale 1.25 → 0.82). Camera settles into the hero shot.", "")
    add(T["card"] + 0.05, "Title", "3D title letters slam in one by one, 0.055 s apart: **%s**" % T["title"].replace("|", "\\|"), "a punch per letter, then the horn chord")
    add(T["card"] + 0.3, "Info", "Name + NEW! badge and chips slide up; buttons pop at +0.65 s.", "")
    if T.get("news"):
        add(T["card"] + 0.5, "News", "World-news chip slides down at the top right: *%s*" % T["news"], "chime")
    add(T["end"], "End", "Card waits for a tap (the preview stops here).", "drone fades")
    rows.sort(key=lambda r: r[0])
    out = ["| Time (s) | Beat | What happens | Sound |", "|---|---|---|---|"]
    for t, b, w, s in rows:
        out.append("| %s | %s | %s | %s |" % (f(t), b, w, s))
    shots = ["", "Camera shots:", "", "| From | To | Shot |", "|---|---|---|"]
    for sh in T["shots"]:
        shots.append("| %s | %s | %s |" % (f(sh["t0"]), f(min(sh["t1"], T["end"])), SHOT[sh["kind"]]))
    return "\n".join(out + shots)
if __name__ == "__main__":
    print(level(sys.argv[1], "", sys.argv[2]))
