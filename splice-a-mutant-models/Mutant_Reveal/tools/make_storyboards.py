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
NAMES = {"pop": "1_Pop_Uncommon", "shine": "2_Shine_Epic", "climb": "3_Climb_Mythic",
         "run": "4_Run_Chromatic", "legend": "5_Legend_Eternal", "glitch": "6_Glitch_Tier12"}
TITLES = {"pop": "Level 1 · Pop (Common, Uncommon)", "shine": "Level 2 · Shine (Rare, Epic)",
          "climb": "Level 3 · Climb (Legendary, Mythic)", "run": "Level 4 · The Run (Chromatic, Divine, Celestial)",
          "legend": "Level 5 · Legend (Cosmic, Eternal)", "glitch": "Tier 12 · ?@$73.gndkx! (the Legend, glitched)"}


def beats(level, T):
    if level in ("pop", "shine", "climb"):
        f = T["flips"]
        out = [(0.62, "Egg drops onto the pedestal"), (T["land"] + 0.05, "Lands: squash, dust ring")]
        out += [(f[0] + 0.1, "Flip: egg turns to the next tier"), (f[-1] - 0.2 if len(f) > 1 else f[0] + 0.5, "The number climbs: 0.0x up")]
        if len(f) > 2:
            out.insert(3, (f[len(f) // 2] + 0.45, "Each tier: hop, flip, ring"))
        out += [(b + 0.3, "Bonus bursts out of the egg") for b in T["bonus"][:1]]
        out += [(b + 0.75, "...and flies into the counter") for b in T["bonus"][:1]]
        out += [(T["charge"][0] + (T["charge"][1] - T["charge"][0]) * 0.75, "Charge: sparks pulled in" + (", crack beams" if level != "pop" else "")),
                (T["burst"] + 0.12, "Burst: cap flies, shards bounce"), (T["mutantIn"][0] + 0.3, "Mutant leaps out, spinning"),
                (T["title"] + 0.3, "Lands; title slams onto the ribbon"), (T["end"] - 0.6, "Card: number, name, chips")]
        return out
    g, c = T["gates"], T["chain"]
    out = [(0.7, "World fades into the tunnel"), (g[1] + 0.12, "Gate shatters, egg flips"),
           (g[len(g) // 2] + 0.3, "Faster: props, speed lines"), (g[-1] + 0.12, "Last gate: the base tier"),
           (T["arrive"][1] + 0.05, "Lands in the arena")]
    out += [(c[0] + 0.06, "Bonus: lightning strikes"), (c[0] + 0.7, "Bonus flies into the counter")]
    if T["tierUps"]:
        out.append((T["tierUps"][0]["t"] + 0.25, "TIER UP banner slams in"))
    elif len(c) > 1:
        out.append((c[1] + 0.06, "Bonus: lightning strikes"))
    out.append((T["beats"][0] + 0.02, "Blackout: heartbeat ring"))
    if level == "glitch":
        out += [(T["tear"][0] + 0.2, "The ring tears in two"), (T["screen"][0] + 0.8, "Glitch screen: name broke reality"),
                (T["open"][0] + 0.15, "The reveal tears in")]
    else:
        out += [(T["line"][1] - 0.04, "Ring becomes a line"), (T["open"][0] + 0.2, "The line opens")]
    out += [(T["mutantIn"][0] + 0.4, "Mutant drops in, spinning"), (T["title"] + 0.35, "Title slams onto the ribbon"),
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
