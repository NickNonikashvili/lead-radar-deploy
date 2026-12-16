#!/usr/bin/env python3
"""Storyboards for the Mutant Reveal: one sheet per level with a frame at each beat.

Reads timelines.json (written by render_previews.js), renders the frames with
`node render_previews.js --stills ...`, and writes ../3_Storyboards/<n>_<Level>.png.

    python make_storyboards.py        (needs Pillow, Node + Playwright)
"""
import json
import os
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "3_Storyboards")
FONT = os.path.join(HERE, "fonts", "Nunito.ttf")
NAMES = {"pop": "1_Pop_Common", "shine": "2_Shine_Epic", "climb": "3_Climb_Mythic",
         "run": "4_Run_Chromatic", "legend": "5_Legend_Eternal", "glitch": "6_Glitch_Tier12"}
TITLES = {"pop": "Level 1 · Pop (Common, Uncommon)", "shine": "Level 2 · Shine (Rare, Epic)",
          "climb": "Level 3 · Climb (Legendary, Mythic)", "run": "Level 4 · The Run (Chromatic, Divine, Celestial)",
          "legend": "Level 5 · Legend (Cosmic, Eternal)", "glitch": "Tier 12 · ?@$73.gndkx! (the Legend, glitched)"}


def beats(level, T):
    if level == "pop":
        return [(0.3, "Egg in, POWER counter on top"), (0.72, "Two wobbles, counter climbs"), (1.08, "Squash"),
                (1.22, "Pop: puffs, shards, ring"), (1.5, "Mutant bounces in"), (2.6, "Plate: rarity, name, power")]
    if level == "shine":
        return [(0.5, "Egg in, POWER counter on top"), (1.25, "Each crack: counter enters a tier"), (2.05, "Charge: shake and glow"),
                (2.28, "Burst: shards, rings, sparkles"), (2.5, "Rarity word punches in"), (3.8, "Card and confetti")]
    if level == "climb":
        s, c = T["steps"], T["chain"]
        out = [(s[1] + 0.12, "Climb: a gate per tier"), (s[-1] + 0.1, "POWER counter reaches the tier")]
        out += [(t + 0.12, "Bonus popup stacks") for t in c[:2]]
        out += [(T["crack"][0] + 0.3, "Egg cracks, light leaks"), (T["burst"] + 0.06, "Burst: soft bloom, no flash"),
                (T["title"] + 0.25, "Rarity typed letter by letter"), (T["end"] - 0.6, "Card")]
        return out
    g = T["gates"]
    if level == "glitch":
        return [(0.35, "World fades into the tunnel"), (g[5] + 0.05, "Gate per tier, counter climbs"),
                (g[-3] + 0.11, "Ahead: the torn tier 12 gate"), (g[-1] + 0.05, "Counter digits and name scramble"),
                (T["chain"][0] + 0.06, "Bonus: cyan lightning"), (T["chain"][1] + 0.08, "Bonus: magenta lightning, slices jump"),
                (T["beats"][0] + 0.02, "Blackout: heartbeat ring"), (T["tear"][0] + 0.2, "The ring tears in two"),
                (T["screen"][0] + 0.8, "Glitch screen: name broke reality"), (T["open"][0] + 0.15, "The reveal tears in"),
                (T["title"] + 0.6, "Title scrambles, locks letter by letter"), (T["end"] - 0.5, "Card: counter keeps scrambling")]
    out = [(0.35, "World fades into the tunnel"), (g[1] + 0.05, "Gate per tier, counter climbs"),
           (g[len(g) // 2] + 0.05, "Faster, new zone colour"), (g[-1] - 0.08, "Last gate: the base tier"),
           (T["arrive"][1], "Lands in the arena")]
    out += [(t + 0.06, "Bonus: lightning + popup" + (" + TIER UP" if i else "")) for i, t in enumerate(T["chain"])]
    out += [(T["beats"][0] + 0.02, "Blackout: heartbeat ring"), (T["line"][1] - 0.04, "Ring becomes a line"),
            (T["open"][0] + 0.2, "The line opens"), (T["title"] + 0.3, "Rarity typed letter by letter"),
            (T["end"] - 0.5, "Card" + (" + world news" if level == "legend" else ""))]
    return out


def main():
    tl = json.load(open(os.path.join(HERE, "timelines.json")))
    plan = {lv: beats(lv, tl[lv]["T"]) for lv in NAMES}
    shutil.rmtree(os.path.join(HERE, "stills"), ignore_errors=True)
    args = ["%s:%s" % (lv, ",".join("%.2f" % t for t, _ in b)) for lv, b in plan.items()]
    subprocess.run(["node", os.path.join(HERE, "render_previews.js"), "--stills", *args], check=True, cwd=HERE)
    os.makedirs(OUT, exist_ok=True)
    f_title = ImageFont.truetype(FONT, 34)
    f_title.set_variation_by_axes([900])
    f_cap = ImageFont.truetype(FONT, 20)
    f_cap.set_variation_by_axes([800])
    for lv, b in plan.items():
        cols = 4
        cw, ch = 480, 270
        rows = (len(b) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (cw + 16) + 16, 80 + rows * (ch + 50) + 10), (24, 18, 52))
        d = ImageDraw.Draw(sheet)
        d.text((16, 20), TITLES[lv] + "  ·  preview: " + tl[lv]["name"], font=f_title, fill=(255, 246, 223))
        for i, (t, cap) in enumerate(b):
            im = Image.open(os.path.join(HERE, "stills", "%s_%.2f.png" % (lv, t))).convert("RGB").resize((cw, ch), Image.LANCZOS)
            x, y = 16 + (i % cols) * (cw + 16), 80 + (i // cols) * (ch + 50)
            sheet.paste(im, (x, y))
            d.text((x + 2, y + ch + 10), "%.2f s  ·  %s" % (t, cap), font=f_cap, fill=(220, 214, 255))
        path = os.path.join(OUT, NAMES[lv] + ".png")
        sheet.save(path, optimize=True)
        print("wrote", path)
    shutil.rmtree(os.path.join(HERE, "stills"), ignore_errors=True)


if __name__ == "__main__":
    main()
