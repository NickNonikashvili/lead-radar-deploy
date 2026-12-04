"""VFX recipes for every v3 constellation ability (particles, slashes, rings, beams...).

Every ability already plays one of 25 base animations (powers_v3_build.py). This script gives each ability a
renderer-agnostic effect recipe built the same way:

  1. the base type supplies a default set of effect layers, each keyed to a marker in the ability's clip
     (charge on VFX_Windup, projectile on Release, shockwave on VFX_Impact, ...);
  2. the ability's own `vfx` text (and the kit's signature_color) supplies the palette, the element, the particle
     motif (maple leaves, feathers, coins, notes...), and extra shapes it names (a beam, chains, a dome, meteors...);
  3. range_studs and damage_tier set the sizes; M1 strings and Awakenings get their own recipes.

v2 makes it epic: every size is scaled to the ability's real range (a 60-stud cone reaches 60 studs), big moves get
a hero set-piece picked from their description (a serpent, a colossus, a lightning crown, a falling peak, an army...),
ultimates gather for their whole wind-up (lift, light rays, a ground field) before they detonate, and each ability
carries `Strike` (hit shape, reach, knock-back/launch) and `Motion` (dash, blink, leap, rise) data that the runtime and
the showcase reels (vfx_reel.py) use.

Outputs (under $AK_OUT, default the AFTERSKY_Assets folder):
  Animations/Spec/Powers_VFX.json         -- the recipes (read by the preview renderer, handy for other engines)
  Animations/Roblox/PowerVFXMap.lua       -- the same recipes as a Luau table, played by PowerVFX.lua
  Animations/Spec/Powers_VFX.md           -- what each effect type is, plus a per-ability summary table

    python3 _Source/animation/authoring/powers_vfx_build.py [--table]
"""
import json
import math
import os
import re
import sys
import zlib

ROOT = os.environ.get("AK_OUT", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
DATA = os.path.join(ROOT, "Redesign_v3", "data", "constellations_v3.json")
MANIFEST = os.path.join(ROOT, "Animations", "Spec", "Powers_Manifest.json")
CLIPS = os.path.join(ROOT, "Animations", "Data")
OUT_JSON = os.path.join(ROOT, "Animations", "Spec", "Powers_VFX.json")
OUT_LUA = os.path.join(ROOT, "Animations", "Roblox", "PowerVFXMap.lua")
OUT_MD = os.path.join(ROOT, "Animations", "Spec", "Powers_VFX.md")

# ----------------------------------------------------------------------------------------------- colours
COLOR = {
    "white": (246, 246, 255), "gold": (255, 196, 64), "golden": (255, 196, 64), "amber": (255, 168, 40),
    "green": (70, 220, 100), "blue": (60, 130, 255), "orange": (255, 130, 30), "bronze": (214, 132, 54),
    "violet": (160, 80, 255), "red": (240, 40, 40), "silver": (205, 214, 230), "grey": (150, 152, 165),
    "gray": (150, 152, 165), "crimson": (225, 20, 60), "jade": (40, 200, 130), "teal": (0, 190, 175),
    "black": (14, 12, 20), "ink": (22, 20, 30), "brass": (220, 182, 80), "indigo": (90, 60, 230),
    "lapis": (40, 90, 225), "rose": (255, 100, 150), "pink": (255, 130, 200), "emerald": (30, 210, 110),
    "purple": (150, 50, 230), "cyan": (30, 230, 255), "pearl": (240, 236, 226), "lilac": (200, 160, 255),
    "ivory": (255, 250, 228), "peach": (255, 186, 140), "yellow": (255, 230, 50), "turquoise": (60, 225, 205),
    "brown": (150, 95, 50), "copper": (210, 110, 55), "midnight": (34, 34, 110), "garnet": (185, 25, 60),
    "vermilion": (235, 60, 30), "obsidian": (28, 22, 40), "steel": (185, 195, 210), "cream": (255, 244, 205),
    "ochre": (210, 140, 40), "sepia": (165, 112, 70), "verdigris": (70, 185, 150), "marble": (232, 230, 225),
    "sapphire": (30, 80, 230), "ruby": (225, 20, 70), "scarlet": (250, 36, 30), "magenta": (240, 40, 200),
    "lavender": (190, 160, 255), "mint": (140, 255, 190), "coral": (255, 120, 100), "aqua": (40, 240, 230),
    "navy": (30, 40, 120), "charcoal": (45, 45, 52), "azure": (40, 150, 255), "sakura": (255, 180, 200),
    "rust": (185, 80, 35), "lime": (170, 255, 60), "honey": (255, 190, 60), "plum": (140, 50, 140),
    "sunrise": (255, 140, 60), "dawn": (255, 175, 120), "sky": (120, 190, 255), "sea": (40, 130, 210),
    "storm": (110, 122, 145), "sand": (230, 200, 125), "sun": (255, 190, 40), "candle": (255, 205, 110),
    "glacier": (210, 240, 255), "woad": (60, 90, 205), "blood": (200, 20, 30), "laurel": (190, 200, 90),
    "fire": (255, 110, 30), "ember": (255, 90, 30), "frost": (200, 235, 255), "moss": (110, 160, 60),
    "night": (24, 24, 60), "starlight": (225, 232, 255), "snow": (240, 248, 255), "flame": (255, 120, 30),
    "lily": (250, 250, 255), "wine": (130, 20, 50), "olive": (130, 140, 50), "tan": (210, 170, 120),
}
# words that are only colours when they sit right before (or hyphenated with) another colour word
MODIFIER_ONLY = {"sky", "sea", "storm", "sand", "sun", "candle", "glacier", "woad", "blood", "laurel", "fire",
                 "ember", "frost", "moss", "night", "starlight", "snow", "flame", "lily", "sunrise", "dawn",
                 "midnight", "wine", "honey", "rose"}
DARK_WORDS = {"black", "ink", "obsidian", "charcoal", "night", "midnight", "navy", "starless", "shadow"}
GRADE_RIM = {"Historical": (255, 179, 71), "Fable": (156, 199, 255), "God Tier": (255, 241, 193),
             "Outer God": (240, 240, 255)}


def mix(a, b, t):
    return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))


def lum(c):
    return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255


def dist(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def colors_in(text):
    """Colour words in reading order. Hyphenated or paired colours ('silver-blue', 'sky blue') blend, leaning to
    the last word; 'pale'/'deep'/'bright' shift the next colour. 'starless' counts as black."""
    toks = re.findall(r"[a-z]+(?:-[a-z]+)*", text.lower())
    out, i, mod = [], 0, None
    while i < len(toks):
        tk = toks[i]
        if tk in ("pale", "soft", "faint"):
            mod, i = "pale", i + 1
            continue
        if tk in ("deep", "dark", "deeper"):
            mod, i = "deep", i + 1
            continue
        if tk in ("bright", "blazing", "brilliant", "vivid"):
            mod, i = "bright", i + 1
            continue
        parts = [p for p in tk.split("-") if p not in ("and", "to")]
        cols = [p for p in parts if p in COLOR]
        c = None
        if tk == "starless":
            c = COLOR["black"]
        elif tk == "white-hot":
            c = (255, 250, 235)
        elif cols and (len(parts) > 1 or tk not in MODIFIER_ONLY):
            if len(cols) == 1 and (len(parts) == 1 or cols[0] not in MODIFIER_ONLY or parts[-1] == cols[0]):
                c = COLOR[cols[0]]
                if len(parts) > 1 and parts[-1] == cols[0] and parts[0] not in COLOR:
                    pass
            if c is None or len(cols) > 1:
                c = COLOR[cols[0]]
                for p in cols[1:]:
                    c = mix(c, COLOR[p], 0.6)
        elif tk in MODIFIER_ONLY and i + 1 < len(toks) and toks[i + 1] in COLOR and toks[i + 1] not in MODIFIER_ONLY:
            c = mix(COLOR[tk], COLOR[toks[i + 1]], 0.6)
            i += 1
        if c is not None:
            if mod == "pale":
                c = mix(c, (255, 255, 255), 0.4)
            elif mod == "deep":
                c = tuple(int(x * 0.72) for x in c)
            elif mod == "bright":
                c = mix(c, (255, 255, 255), 0.15)
            out.append((tk, c))
        mod = None
        i += 1
    return out


def split_rim(sig):
    """'steel white blades and sumi-ink black brushwork, amber rim' -> (body text, rim colour or None)."""
    m = re.search(r"(?:,|with|and)?\s*(?:a\s+)?([a-z-]+)(?:\s+fable)?\s+rim\b", sig.lower())
    rim = None
    body = sig
    if m:
        cs = colors_in(m.group(1))
        rim = cs[0][1] if cs else None
        body = sig[: m.start()]
    return body, rim


def palette(texts, sig, grade):
    body, rim = split_rim(sig)
    found = []
    for t in texts:
        found += colors_in(t)
    sig_cols = colors_in(body)
    dark = next((c for w, c in found + sig_cols if lum(c) < 0.12), None)
    vivid = []
    for w, c in found + sig_cols:
        if lum(c) >= 0.12 and all(dist(c, v) > 70 for v in vivid):
            vivid.append(c)
    rim = rim or GRADE_RIM[grade]
    while len(vivid) < 3:
        vivid.append(rim if rim not in vivid else mix(vivid[0] if vivid else rim, (255, 255, 255), 0.5))
    first_dark = bool(found) and lum(found[0][1]) < 0.12
    main, second, accent = vivid[:3]
    inverted = grade == "Outer God" or (first_dark and dark is not None)
    if grade == "Outer God":           # starless black, hairline white rim, faint unknown stars deep inside
        main, second, accent, rim = (246, 246, 255), (196, 200, 255), (150, 132, 255), (240, 240, 255)
    return {
        "main": main, "second": second, "accent": accent, "rim": rim,
        "core": mix(main, (255, 255, 255), 0.7),
        "dark": dark or (12, 10, 18),
    }, inverted


# ----------------------------------------------------------------------------------------------- element & motif
ELEMENT_WORDS = {
    "fire": "fire flame flames flaming ember embers blaze blazing burning burn burns molten wildfire lava magma "
            "inferno pyre torch torches scorch scorched smoulder smoulders forge furnace kiln candle candles sun-hot",
    "lightning": "lightning bolt bolts thunder thunderclap thunders electric electricity crackle crackles crackling "
                 "storm forked jagged volt static arcs",
    "ice": "ice icy frost frosted frozen freezes freeze snow snowflake snowflakes glacier icicle icicles sleet "
           "blizzard rime winter",
    "water": "water river rivers wave waves splash splashes droplets sea tide tides rain bubbles foam flood floods "
             "lake ocean waterfall geyser wet",
    "wind": "wind winds gale gust gusts whirl whirls whirlwind cyclone tornado breeze whoosh draft updraft",
    "earth": "dust stone stones rock rocks boulder boulders crater cracks crack quake earthquake sand pebbles "
             "splinters debris mud clay granite bricks brick mountain",
    "shadow": "shadow shadows black ink void night darkness starless obsidian eclipse hole gutters snuffs",
    "light": "light holy halo radiant radiance choir angel angels beams ray rays sunrise dawn sun starlight "
             "shining blinding glory heavenly",
    "nature": "leaves leaf petals petal blossoms blossom vines vine flowers flower lilies lily lotus seeds seed "
              "sakura tree trees roots thorns bloom blooms blooming moss grass beanstalk stalk pine oak laurel "
              "garden apple apples pumpkin straw",
    "wealth": "coins coin treasure glitter glittering jewels gems gem cowrie riches gilded",
    "sound": "note notes chord bell bells chime chimes gong drum drums roar song music harp trumpet horn "
             "whistle pipe flute melody lullaby organ taiko",
    "venom": "venom poison toxic acid",
    "mist": "smoke mist fog steam haze puff puffs vapour vapor",
    "arcane": "runes rune glyphs glyph sigil letters threads thread cards card stars star constellation magic "
              "spell scroll calligraphy clockwork gears gear blueprint",
}
ELEMENT_WORDS = {k: set(v.split()) for k, v in ELEMENT_WORDS.items()}

MOTIF_WORDS = [  # (motif, words) -- the first motif named in the text wins, the second becomes motif2
    ("leaf", "leaves leaf maple"), ("petal", "petals petal blossoms blossom sakura lotus lilies lily flowers"),
    ("feather", "feathers feather"), ("coin", "coins coin treasure cowrie"),
    ("note", "notes music melody song lullaby harp"),
    ("snow", "snow snowflakes snowflake frost sleet"), ("shard", "shards shard glass crystal ice icicles scales"),
    ("ember", "embers ember sparks-of-fire flame flames fire blaze"), ("spark", "sparks spark glints glint flint"),
    ("star", "stars star starlight sparkles sparkling glitter glittering motes twinkle"),
    ("glyph", "runes rune glyphs glyph letters calligraphy sigil numbers"), ("bolt", "lightning bolt bolts"),
    ("drop", "drops droplets water rain splash spray tears venom honey"), ("bubble", "bubbles bubble"),
    ("ink", "ink brushstrokes brushwork"), ("card", "cards card paper parchment pages page"),
    ("rock", "rocks rock stones stone splinters debris bricks boulders gravel"),
    ("dust", "dust sand ash flour"), ("smoke", "smoke mist fog steam haze puff cloud clouds"),
]
MOTIF_INDEX = {}
for _m, _ws in MOTIF_WORDS:
    for _w in _ws.split():
        MOTIF_INDEX.setdefault(_w, _m)
ELEMENT_MOTIF = {"fire": "ember", "lightning": "spark", "ice": "shard", "water": "drop", "wind": "feather",
                 "earth": "rock", "shadow": "smoke", "light": "star", "nature": "leaf", "wealth": "coin",
                 "sound": "note", "venom": "drop", "mist": "smoke", "arcane": "glyph"}
SOLID_MOTIFS = {"leaf", "rock", "dust", "smoke", "ink", "card"}   # drawn opaque; everything else glows (additive)

SHAPE_WORDS = [  # extra shapes the text names -> layer kind
    ("beam", r"\b(beams?|rays?|lances? of light|laser)\b"),
    ("lightning", r"\b(lightning|bolts?|forked)\b"),
    ("meteor", r"\b(meteors?|comets?|falling stars?|rain(?:s)? of|hail)\b"),
    ("summon", r"\b(ghost(?:ly)?|spectral|phantom|wolves|hoplites|soldiers|riders|horsemen|army|warriors|spirits?)\b"),
    ("tether", r"\b(chains?|threads?|ropes?|tethers?|ribbons?|vines?|nets?|leash)\b"),
    ("pillar", r"\b(pillars?|columns?|geysers?|fountains?|towers?|spire)\b"),
    ("zone", r"\b(domes?|roof|circle|field|hemisphere|ring of (?:\w+ ){0,2}(?:flame|fire|light))\b"),
    ("cyclone", r"\b(whirls?|whirlwind|whirling|cyclone|tornado|vortex|spirals?|spins?|spinning)\b"),
    ("cracks", r"\b(cracks?|crater|quake|earthquake|splits)\b"),
    ("ring", r"\b(rings?|ripples?|shockwaves?|waves?)\b"),
    ("slash", r"\b(crescents?|slash(?:es)?|arcs?|cuts?|blades?)\b"),
    ("flash", r"\b(flash(?:es)?|blinding|flare)\b"),
    ("darken", r"\b(goes? black|starless black|darkness|winks? out|gutters|eclipse|night falls|sky goes)\b"),
    ("spikes", r"\b(spikes?|stalagmites?|thorns?|roots|spears? (?:burst|stab|rise))\b"),
]


def clean(text):
    """Phrases whose words would be misread as an element or particle."""
    t = text.lower()
    for a, b in (("crossbow bolt", "crossbow quarrel"), ("bolt from", "quarrel from"), ("struck stone", "struck flint"),
                 ("stone lion", "lion statue"), ("rose window", "round window")):
        t = t.replace(a, b)
    return t


def element_of(texts_weighted):
    score = {k: 0.0 for k in ELEMENT_WORDS}
    for text, w in texts_weighted:
        for tok in re.findall(r"[a-z]+(?:-[a-z]+)*", clean(text)):
            for k, ws in ELEMENT_WORDS.items():
                if tok in ws:
                    score[k] += w * (0.4 if k == "sound" else 1.0)   # sounds are mostly SFX cues, not visuals
    best = max(score, key=lambda k: (score[k], k == "light"))
    return best if score[best] > 0 else None


def motifs_of(text):
    seen = []
    for tok in re.findall(r"[a-z]+", clean(text)):
        m = MOTIF_INDEX.get(tok)
        if m and m not in seen:
            seen.append(m)
    return seen


def shapes_of(text):
    hits = []
    low = clean(text)
    for kind, rx in SHAPE_WORDS:
        m = re.search(rx, low)
        if m:
            hits.append((m.start(), kind))
    return [k for _, k in sorted(hits)]


# ----------------------------------------------------------------------------------------------- layers
def L(fx, at, **kw):
    d = {"fx": fx, "at": at}
    d.update({k: (round(v, 2) if isinstance(v, float) else v) for k, v in kw.items() if v is not None})
    return d


def clamp(x, a, b):
    return max(a, min(b, x))


class Ctx:
    def __init__(self, kit, mv, man_mv, el, motif, motif2, inverted, weapon):
        self.r = float(min(mv.get("range_studs") or 12, 150))
        self.T = int(mv.get("damage_tier") or 2)
        self.kind = mv.get("kind", "aoe")
        self.el = el
        self.motif, self.motif2 = motif, motif2
        self.inv = inverted
        self.weapon = weapon
        self.armed = weapon != "none"
        self.long = weapon in ("spear", "staff", "scythe", "musket")
        self.hand = "tip" if self.armed else "hand_r"
        self.aerial = bool(man_mv.get("aerial"))


def base_layers(base, c, marks):
    """Default layers for each base animation type. Sizes are in studs (Roblox), times in seconds."""
    r, T = c.r, c.T
    ps = 1.0 + 0.3 * T                              # particle/orb size
    ring_r = clamp(r * 0.6, 8, 70)
    shake = clamp(0.15 + 0.12 * T, 0.2, 1.0)
    hit = None
    Ls = []
    gap = lambda a, b, d=0.4: round(max(0.08, marks.get(b, marks.get(a, 0) + d) - marks.get(a, 0)), 2)
    if base == "PALM_BLAST":
        hit = "Release"
        Ls += [L("charge", "VFX_Windup", anchor=c.hand, size=ps, dur=gap("VFX_Windup", "Release"), color="main"),
               L("burst", "Release", anchor=c.hand, size=ps * 1.2, count=10, dur=0.3, color="core")]
        if c.kind in ("projectile", "trap", "construct", "grab"):
            Ls.append(L("projectile", "Release", anchor=c.hand, size=ps, range=r, speed=clamp(r * 2.2, 60, 160),
                        trail=True, impact=True, color="main"))
        else:
            Ls.append(L("cone", "Release", anchor=c.hand, length=clamp(r, 8, 60), angle=50, dur=0.45, color="main"))
    elif base == "TWIN_BEAM":
        hit = "Release"
        Ls += [L("charge", "VFX_Windup", anchor="hands", size=ps * 1.2, dur=gap("VFX_Windup", "Release"), color="main"),
               L("beam", "Release", anchor="hands", length=clamp(r, 10, 120), width=0.8 + 0.4 * T,
                 dur=0.45 + 0.08 * T, impact=True, color="main"),
               L("burst", "Release", anchor="hands", size=ps * 1.4, count=12, dur=0.3, color="core"),
               L("shake", "Release", intensity=shake * 0.6, dur=0.35)]
    elif base == "HURL_OVERHEAD":
        hit = "Release"
        Ls += [L("charge", "VFX_Windup", anchor="hand_r", size=ps * 1.4, dur=gap("VFX_Windup", "Release"), color="main"),
               L("projectile", "Release", anchor="hand_r", size=ps * 1.5, range=clamp(r, 10, 80),
                 speed=clamp(r * 1.6, 45, 110), lob=True, trail=True, impact=True, color="main"),
               L("ring", "Release", anchor="front", dist=clamp(r, 10, 80), delay=clamp(r, 10, 80) / clamp(r * 1.6, 45, 110),
                 radius=clamp(r * 0.35, 6, 24), dur=0.5, color="second")]
    elif base == "SWEEP_ARC":
        hit = "HitStart"
        Ls += [L("slash", "HitStart", anchor="root", radius=clamp(r * 0.55, 6, 26), arc=210, tilt=12, spin=-1,
                 width=0.8 + 0.3 * T, dur=0.28, color="main", particles=True),
               L("burst", "HitStart", anchor="front", dist=clamp(r * 0.4, 4, 14), size=ps, count=8, dur=0.35,
                 color="second")]
    elif base == "RISING_LAUNCH":
        hit = "HitStart"
        Ls += [L("slash", "HitStart", anchor="root", radius=clamp(r * 0.5, 6, 16), arc=170, tilt=82, spin=-1,
                 width=0.8 + 0.3 * T, dur=0.3, color="main", particles=True),
               L("pillar", "HitStart", anchor="front", dist=4, radius=2.0 + 0.3 * T, height=14 + 2 * T, dur=0.5,
                 color="second"),
               L("ring", "HitStart", anchor="feet", radius=clamp(r * 0.35, 5, 14), dur=0.4, color="main")]
    elif base == "LUNGE_DASH":
        hit = "HitStart"
        Ls += [L("burst", "HitStart", anchor="feet", size=ps, count=8, dur=0.35, color="second", motif="dust"),
               L("trail", "HitStart", anchor="root", dur=gap("HitStart", "HitEnd") + 0.15, width=1.6 + 0.3 * T,
                 afterimages=3, color="main"),
               L("slash", "HitEnd", anchor="root", radius=7, arc=150, tilt=-20, spin=1, width=0.7 + 0.25 * T,
                 dur=0.22, color="core")]
    elif base == "LEAP_SLAM":
        hit = "VFX_Impact"
        Ls += [L("trail", "SFX_Jump", anchor="root", dur=gap("SFX_Jump", "HitStart"), width=1.2, afterimages=0,
                 color="main"),
               L("ring", "VFX_Impact", anchor="feet", radius=ring_r, dur=0.5, width=1 + 0.3 * T, color="main"),
               L("cracks", "VFX_Impact", anchor="feet", radius=clamp(r * 0.4, 6, 30), dur=1.2, color="second"),
               L("debris", "VFX_Impact", anchor="feet", count=8 + T, size=0.8 + 0.2 * T, dur=0.9),
               L("burst", "VFX_Impact", anchor="feet", size=ps * 1.3, count=14, dur=0.4, color="core"),
               L("shake", "VFX_Impact", intensity=shake, dur=0.4)]
    elif base == "GROUND_POUND":
        hit = "VFX_Impact"
        Ls += [L("charge", "VFX_Windup", anchor=c.hand, size=ps, dur=gap("VFX_Windup", "VFX_Impact"), color="main"),
               L("ring", "VFX_Impact", anchor="front", dist=3, radius=ring_r, dur=0.5, width=1 + 0.3 * T, count=2,
                 color="main"),
               L("cracks", "VFX_Impact", anchor="front", dist=3, radius=clamp(r * 0.4, 6, 30), dur=1.2, color="second"),
               L("debris", "VFX_Impact", anchor="front", dist=3, count=8 + T, size=0.8 + 0.2 * T, dur=0.9),
               L("burst", "VFX_Impact", anchor="front", dist=3, size=ps * 1.3, count=14, dur=0.4, color="core"),
               L("shake", "VFX_Impact", intensity=shake, dur=0.45)]
    elif base == "CYCLONE_SPIN":
        hit = "HitStart"
        Ls += [L("cyclone", "HitStart", anchor="root", radius=clamp(r * 0.35, 5, 18), height=7, dur=gap("HitStart", "HitEnd") + 0.2,
                 color="main"),
               L("slash", "HitStart", anchor="root", radius=clamp(r * 0.35, 5, 18), arc=360, tilt=0, spin=1,
                 width=0.8 + 0.25 * T, dur=gap("HitStart", "HitEnd"), color="second", particles=True)]
    elif base == "GRAB_HAUL":
        hit = "VFX_Grab"
        d = clamp(r * 0.6, 6, 40)
        Ls += [L("charge", "VFX_Windup", anchor="hand_r", size=ps, dur=gap("VFX_Windup", "VFX_Grab"), color="main"),
               L("tether", "VFX_Grab", anchor="hand_r", dist=d, width=0.4 + 0.1 * T, dur=gap("VFX_Grab", "Release", 0.5),
                 hand=True, color="main"),
               L("burst", "VFX_Grab", anchor="front", dist=d, size=ps, count=10, dur=0.35, color="core"),
               L("burst", "Release", anchor="front", dist=6, size=ps * 1.2, count=12, dur=0.4, color="second"),
               L("ring", "Release", anchor="front", dist=6, radius=8, dur=0.4, color="main")]
    elif base == "POWER_SURGE":
        hit = "VFX_Aura"
        Ls += [L("charge", "VFX_Windup", anchor="root", size=ps * 1.6, dur=gap("VFX_Windup", "VFX_Aura"), color="main"),
               L("burst", "VFX_Aura", anchor="root", size=ps * 1.8, count=18, dur=0.5, color="core"),
               L("ring", "VFX_Aura", anchor="feet", radius=clamp(r * 0.3, 8, 24), dur=0.5, color="main"),
               L("pillar", "VFX_Aura", anchor="feet", radius=3.0, height=16, dur=0.5, color="second"),
               L("aura", "VFX_Aura", anchor="root", size=1.0 + 0.15 * T, dur=3.0, color="main")]
    elif base == "SKY_CALL":
        hit = "Release"
        d = clamp(r * 0.5, 8, 40)
        Ls += [L("charge", "VFX_Windup", anchor="hand_r", size=ps * 1.2, dur=gap("VFX_Windup", "Release"), color="main"),
               L("pillar", "Release", anchor="front", dist=d, radius=2.5 + 0.5 * T, height=60, dur=0.6, sky=True,
                 color="main"),
               L("ring", "Release", anchor="front", dist=d, delay=0.08, radius=clamp(r * 0.4, 8, 30), dur=0.5,
                 color="second"),
               L("burst", "Release", anchor="front", dist=d, delay=0.08, size=ps * 1.4, count=14, dur=0.4, color="core"),
               L("shake", "Release", delay=0.08, intensity=shake, dur=0.4)]
    elif base == "EARTH_RAISE":
        hit = "VFX_Erupt"
        Ls += [L("spikes", "VFX_Erupt", anchor="feet", length=clamp(r, 10, 50), count=5 + T // 2, height=3 + T,
                 dur=1.2, pattern="line", color="main"),
               L("debris", "VFX_Erupt", anchor="front", dist=6, count=6 + T, size=0.7 + 0.2 * T, dur=0.9),
               L("ring", "VFX_Erupt", anchor="feet", radius=8, dur=0.4, color="second"),
               L("shake", "VFX_Erupt", intensity=shake * 0.8, dur=0.4)]
    elif base == "PLANT_SIGIL":
        hit = "VFX_Impact"
        Ls += [L("charge", "VFX_Windup", anchor=c.hand, size=ps, dur=gap("VFX_Windup", "VFX_Impact"), color="main"),
               L("zone", "VFX_Impact", anchor="feet", radius=clamp(r * 0.5, 8, 40), dur=2.6, runes=True,
                 color="main"),
               L("pillar", "VFX_Impact", anchor="feet", radius=1.6, height=18, dur=0.5, color="core"),
               L("burst", "VFX_Impact", anchor="feet", size=ps, count=12, dur=0.4, color="second")]
    elif base == "COUNTER_GUARD":
        hit = "HitStart"
        Ls += [L("shield", "VFX_Guard", anchor="root", radius=4.5, dur=gap("VFX_Guard", "ParryEnd"), color="main"),
               L("slash", "HitStart", anchor="root", radius=8, arc=170, tilt=-25, spin=1, width=0.8 + 0.25 * T,
                 dur=0.22, color="core", particles=True),
               L("burst", "HitStart", anchor="front", dist=5, size=ps, count=10, dur=0.35, color="second"),
               L("flash", "HitStart", intensity=0.25, dur=0.12, color="core")]
    elif base == "FLASH_STEP":
        hit = "VFX_Appear"
        Ls += [L("burst", "VFX_Vanish", anchor="root", size=ps * 1.2, count=14, dur=0.35, color="main"),
               L("trail", "Teleport", anchor="root", dur=0.2, width=2.0, afterimages=2, color="second"),
               L("burst", "VFX_Appear", anchor="root", size=ps * 1.2, count=14, dur=0.35, color="core"),
               L("slash", "HitStart", anchor="root", radius=8, arc=160, tilt=20, spin=-1, width=0.8 + 0.25 * T,
                 dur=0.2, color="main")]
    elif base == "TRANSFORM_BURST":
        hit = "VFX_Transform"
        Ls += [L("charge", "VFX_Windup", anchor="root", size=ps * 1.8, dur=gap("VFX_Windup", "VFX_Transform"),
                 color="main"),
               L("flash", "VFX_Transform", intensity=0.6, dur=0.25, color="core"),
               L("burst", "VFX_Transform", anchor="root", size=ps * 2.2, count=26, dur=0.6, color="core"),
               L("pillar", "VFX_Transform", anchor="feet", radius=4.5, height=40, dur=0.7, color="main"),
               L("ring", "VFX_Transform", anchor="feet", radius=clamp(r * 0.5, 12, 40), dur=0.6, count=2,
                 color="second"),
               L("aura", "VFX_Transform", anchor="root", size=1.3 + 0.15 * T, dur=3.5, color="main"),
               L("shake", "VFX_Transform", intensity=shake, dur=0.5)]
    elif base == "WAR_CRY":
        hit = "Release"
        Ls += [L("ring", "Release", anchor="head", radius=clamp(r * 0.5, 10, 50), dur=0.6, count=3, air=True,
                 color="main"),
               L("ring", "Release", anchor="feet", radius=clamp(r * 0.5, 10, 50), dur=0.6, color="second"),
               L("aura", "Release", anchor="root", size=1.0 + 0.1 * T, dur=1.4, color="main"),
               L("shake", "Release", intensity=shake * 0.8, dur=0.45)]
    elif base == "SUMMON_COMMAND":
        hit = "Release"
        Ls += [L("charge", "VFX_Windup", anchor="hand_r", size=ps, dur=gap("VFX_Windup", "Release"), color="main"),
               L("summon", "Release", anchor="front", dist=6, count=3, size=1.0, dur=1.6, color="main"),
               L("burst", "Release", anchor="front", dist=6, size=ps * 1.3, count=14, dur=0.4, color="core"),
               L("ring", "Release", anchor="front", dist=6, radius=10, dur=0.5, color="second")]
    elif base == "MOUNT_CHARGE":
        hit = "HitStart"
        Ls += [L("burst", "VFX_Mount", anchor="root", size=ps * 1.4, count=16, dur=0.45, color="main", motif="smoke"),
               L("trail", "HitStart", anchor="root", dur=gap("HitStart", "HitEnd") + 0.2, width=2.6 + 0.3 * T,
                 afterimages=4, color="main"),
               L("burst", "HitStart", anchor="feet", size=ps, count=10, dur=0.5, color="second", motif="dust"),
               L("burst", "VFX_Dismount", anchor="root", size=ps * 1.4, count=16, dur=0.45, color="core")]
    elif base in ("ULT_ASCEND", "ULT_GROUND"):
        hit = "VFX_Ultimate"
        big = clamp(r * 0.6, 20, 90)
        Ls += [L("charge", "VFX_Windup", anchor="root", size=ps * 2.0, dur=gap("VFX_Windup", "VFX_Gather"), color="main"),
               L("darken", "VFX_Gather", intensity=0.45, dur=gap("VFX_Gather", "VFX_Ultimate") + 1.4),
               L("charge", "VFX_Gather", anchor="hand_r" if base == "ULT_ASCEND" else "root", size=ps * 2.6,
                 dur=gap("VFX_Gather", "VFX_Ultimate"), color="core"),
               L("flash", "VFX_Ultimate", intensity=0.8, dur=0.3, color="core"),
               L("ring", "VFX_Ultimate", anchor="front" if base == "ULT_ASCEND" else "feet",
                 dist=12 if base == "ULT_ASCEND" else None, radius=big, dur=0.8, width=2 + 0.4 * T, count=3,
                 color="main"),
               L("burst", "VFX_Ultimate", anchor="front" if base == "ULT_ASCEND" else "feet",
                 dist=12 if base == "ULT_ASCEND" else None, size=ps * 2.4, count=30, dur=0.7, color="core"),
               L("shake", "VFX_Ultimate", intensity=1.0, dur=0.8)]
        if base == "ULT_ASCEND":
            Ls += [L("pillar", "VFX_Ultimate", anchor="front", dist=12, radius=5 + 0.6 * T, height=90, dur=0.9,
                     sky=True, color="main")]
        else:
            Ls += [L("zone", "VFX_Ultimate", anchor="feet", radius=big, dur=1.6, dome=True, color="second"),
                   L("cracks", "VFX_Ultimate", anchor="feet", radius=big * 0.7, dur=1.6, color="main"),
                   L("pillar", "VFX_Ultimate", anchor="feet", radius=5, height=70, dur=0.8, color="core")]
    if hit is None:
        raise ValueError("no recipe for base %s" % base)
    return Ls, hit


def extra_layer(kind, c, hit, marks, base):
    """A layer for a shape the ability's text names that its base does not already draw."""
    r, T = c.r, c.T
    ps = 1.0 + 0.3 * T
    d = clamp(r * 0.5, 6, 40)
    if kind == "beam":
        return L("beam", hit, anchor="hands" if not c.armed else c.hand, length=clamp(r, 10, 100), width=0.6 + 0.3 * T,
                 dur=0.45, impact=True, color="second")
    if kind == "lightning":
        sky = base in ("SKY_CALL", "ULT_ASCEND", "ULT_GROUND", "WAR_CRY", "POWER_SURGE", "AWAKEN")
        return L("lightning", hit, anchor="front", dist=d, count=3 if sky else 2, sky=sky, dur=0.35, color="core")
    if kind == "meteor":
        return L("meteor", hit, anchor="front", dist=d, radius=clamp(r * 0.3, 6, 30), count=5 + T, size=ps,
                 dur=1.0, color="main")
    if kind == "summon":
        return L("summon", hit, anchor="front", dist=6, count=3, size=1.0, dur=1.4, color="second")
    if kind == "tether":
        return L("tether", hit, anchor="hand_r", dist=d, width=0.35, dur=0.7, color="second")
    if kind == "pillar":
        return L("pillar", hit, anchor="front", dist=d, radius=2.0 + 0.3 * T, height=24 + 3 * T, dur=0.7,
                 color="second")
    if kind == "zone":
        return L("zone", hit, anchor="feet" if base in ("PLANT_SIGIL", "WAR_CRY", "POWER_SURGE") else "front",
                 dist=None if base in ("PLANT_SIGIL", "WAR_CRY", "POWER_SURGE") else d,
                 radius=clamp(r * 0.4, 8, 40), dur=1.8, color="second")
    if kind == "cyclone":
        return L("cyclone", hit, anchor="root", radius=clamp(r * 0.3, 5, 14), height=8, dur=0.8, color="second")
    if kind == "cracks":
        return L("cracks", hit, anchor="front", dist=4, radius=clamp(r * 0.35, 6, 24), dur=1.2, color="second")
    if kind == "ring":
        return L("ring", hit, anchor="front", dist=4, radius=clamp(r * 0.4, 6, 30), dur=0.5, color="second")
    if kind == "slash":
        return L("slash", hit, anchor="root", radius=clamp(r * 0.4, 6, 18), arc=150, tilt=-35, spin=1,
                 width=0.7 + 0.25 * T, dur=0.25, color="core")
    if kind == "flash":
        return L("flash", hit, intensity=0.35, dur=0.15, color="core")
    if kind == "darken":
        return L("darken", hit, intensity=0.55, dur=1.6)
    if kind == "spikes":
        return L("spikes", hit, anchor="feet", length=clamp(r * 0.7, 8, 40), count=5, height=3 + T, dur=1.0,
                 pattern="ring" if base in ("GROUND_POUND", "PLANT_SIGIL", "LEAP_SLAM") else "line", color="second")
    return None


def m1_layers(c, hits, motif):
    """One recipe per hit of the basic string: a weapon trail/slash (armed) or a punch burst (bare-handed),
    alternating direction; the finisher is bigger with a small shockwave."""
    out = []
    pattern = [(15, -1), (-20, 1), (75, -1), (5, 1), (-40, -1)]
    for i in range(hits):
        tilt, spin = pattern[i % len(pattern)]
        last = i == hits - 1
        ls = []
        if c.armed:
            reach = 11 if c.long else 9
            ls.append(L("slash", "HitStart", anchor="root", radius=reach * (1.15 if last else 0.85), arc=150 if not last else 200,
                        tilt=tilt, spin=spin, width=0.7 if not last else 1.2, dur=0.16 if not last else 0.22,
                        color="main" if i % 2 == 0 else "second", particles=last,
                        fly=(18.0 if c.long else 15.0) if last else None))
        else:
            ls.append(L("burst", "HitStart", anchor="hand_r" if i % 2 == 0 else "hand_l", size=1.1 if not last else 1.8,
                        count=6 if not last else 14, dur=0.22, color="main" if i % 2 == 0 else "second"))
        ls.append(L("burst", "HitStart", anchor="front", dist=4, size=0.8 if not last else 1.4,
                    count=5 if not last else 12, dur=0.25, color="core", motif=motif if last else "spark"))
        if last:
            ls.append(L("ring", "HitStart", anchor="front", dist=4, radius=7, dur=0.35, color="main"))
            ls.append(L("shake", "HitStart", intensity=0.3, dur=0.2))
        out.append(ls)
    return out


def awaken_layers(c):
    return [L("charge", "VFX_Windup", anchor="root", size=3.0, dur=0.85, color="main"),
            L("flash", "VFX_Awaken", intensity=0.9, dur=0.35, color="core"),
            L("pillar", "VFX_Awaken", anchor="feet", radius=5, height=80, dur=1.0, color="main"),
            L("ring", "VFX_Awaken", anchor="feet", radius=30, dur=0.8, count=3, width=2.5, color="second"),
            L("burst", "VFX_Awaken", anchor="root", size=3.4, count=36, dur=0.8, color="core"),
            L("burst", "VFX_Awaken", anchor="root", delay=0.1, size=2.0, count=18, dur=1.2, color="accent",
              motif="star"),
            L("aura", "VFX_Awaken", anchor="root", size=1.8, dur=4.0, persist=True, color="main"),
            L("shake", "VFX_Awaken", intensity=0.9, dur=0.7)]


# ----------------------------------------------------------------------------------------------- v2: scale, set-pieces
# Recipes v2 (after "too small, too repetitive, not epic"): every effect reaches the ability's full range and
# overshoots it, each ability gets a hero set-piece drawn from its own description (a dragon, a giant falling blade,
# a tidal wave, a mountain-sized eye...), ultimates play gather -> detonation -> aftermath, and each recipe carries
# the caster's movement (dash, leap, teleport, rise) and what the hit does to targets (for previews and game code).
def epic(layers, c):
    R, T = min(c.r, 160.0), c.T
    for l in layers:
        fx = l["fx"]

        def g(k, f):
            if k in l:
                v = f(l[k])
                l[k] = int(v) if isinstance(l[k], int) and not isinstance(l[k], bool) else round(float(v), 2)

        if fx == "ring":
            g("radius", lambda v: max(v * 1.5, 0.95 * R, 10))
            g("width", lambda v: v * 1.8)
            l.setdefault("width", round(1.8 + 0.4 * T, 2))
        elif fx == "zone":
            g("radius", lambda v: max(v * 1.4, 0.85 * R))
        elif fx == "cracks":
            g("radius", lambda v: max(v * 1.5, 0.6 * R))
        elif fx == "slash":
            g("radius", lambda v: min(max(v * 1.6, 8), 48))
            g("width", lambda v: v * 2.0)
        elif fx == "beam":
            g("length", lambda v: max(v, R * 1.1))
            l["width"] = round(2 + 0.8 * T, 2)
        elif fx == "projectile":
            g("size", lambda v: v * 1.8)
            g("speed", lambda v: v * 1.4)
            g("range", lambda v: max(v, R))
        elif fx == "pillar":
            g("radius", lambda v: v * 1.6)
            g("height", lambda v: v * 1.8)
        elif fx == "burst":
            g("size", lambda v: v * 1.6)
            g("count", lambda v: v * 1.5)
        elif fx == "debris":
            g("count", lambda v: v * 1.6)
            g("size", lambda v: v * 1.5)
        elif fx == "cone":
            g("length", lambda v: max(v, R))
            l["angle"] = 60
        elif fx == "cyclone":
            g("radius", lambda v: v * 1.7)
            g("height", lambda v: v * 2)
        elif fx == "spikes":
            g("length", lambda v: max(v, R * 0.9))
            g("height", lambda v: v * 1.6)
            g("count", lambda v: v + 3)
        elif fx == "trail":
            g("width", lambda v: v * 1.8)
        elif fx == "shake":
            g("intensity", lambda v: min(1.2, v * 1.3))
        elif fx == "tether":
            g("width", lambda v: v * 2)
        elif fx == "meteor":
            g("radius", lambda v: v * 1.6)
            g("size", lambda v: v * 2)
            g("count", lambda v: v + 4)
        elif fx == "summon":
            g("size", lambda v: v * 1.5)
            g("count", lambda v: v + 2)
        elif fx == "lightning":
            g("count", lambda v: v + 2)
        elif fx == "charge":
            g("size", lambda v: v * 1.4)
        elif fx == "aura":
            g("size", lambda v: v * 1.2)
        elif fx == "shield":
            g("radius", lambda v: v * 1.3)
    return layers


HERO_RULES = [  # (priority group, shape, regex); group 0 = creatures/figures, 1 = big objects, 2 = structures
    (0, "serpent", r"\b(dragons?|wyrms?|serpents?|snakes?|eels?|hydra|naga)\b"),
    (0, "bird", r"\b(phoenix|firebird|eagles?|hawks?|falcons?|owls?|ravens?|crows?|swans?|birds?|cranes? of|pigeons?"
                r"|doves?|sparrows?|nightingales?|songbirds?|hummingbirds?|herons?|storks?|gulls?|magpies?|vultures?"
                r"|condors?|peacocks?|roosters?)\b"),
    (0, "beast", r"\b(wolf|wolves|hounds?|lions?|tigers?|fox|foxes|horses?|steeds?|stallions?|boars?|elephants?|bears?"
                 r"|oxen|ox|bulls?|stags?|rams?|monkeys?|apes?|frogs?|toads?|tortoise|turtles?|beasts?|cats?)\b"),
    (0, "giant", r"\b(colossus|colossi|titans?|giants|(?:giant|towering|huge) (?:stone |shadow |ghost |ghostly )?"
                 r"(?:warrior|figure|hoplite|knight|samurai|shadow|ghost|statue|king|soldier|man|woman|guardian))\b"),
    (1, "blade", r"\b(?:giant|huge|enormous|colossal|towering|massive|vast|titanic|mountain-sized|falling|great) "
                 r"(?:[\w-]+ ){0,2}?([\w-]*(?:swords?|blades?|katanas?|spears?|lances?|axes?|hammers?|oars?))\b"),
    (1, "hand", r"\b(hands?|fists?|claws?|palms?)\b"),
    (1, "eye", r"\b((?:giant|huge|vast|great|enormous|single|third|all-seeing|burning|glowing|watching) eyes?|an eye"
               r"|eyes? (?:opens?|of the|the size)|eye the size)\b"),
    (1, "meteor", r"\b(meteors?|comets?|falling stars?|peak|mountain)\b"),
    (1, "rain", r"\b(rain of|rains? down|volleys?|hail of|shower of|arrows)\b"),
    (1, "wave", r"\b(tidal|waves?|tides?|tsunami|floods?)\b"),
    (1, "tornado", r"\b(tornado|whirlwind|cyclone|twister|vortex|waterspout)\b"),
    (1, "army", r"\b(army|soldiers|hoplites|legion|warriors|riders|horsemen|phalanx|ghosts|spirits|knights|host of)\b"),
    (1, "storm", r"\b(thunderheads?|storm ?clouds?|thunderclouds?)\b"),
    (2, "wings", r"\b((?:feathered|angel|angelic|burning|golden|great|giant|huge|fiery|flaming|blazing|bright|"
                 r"spectral|ghostly) wings|wings? (?:spread|unfurl|open|burst|flare|of (?:fire|flame|light|feathers)))\b"),
    (2, "cage", r"\b(cages?|birdcage)\b"),
    (2, "chains", r"\b(chains?|shackles?|fetters?)\b"),
    (2, "tree", r"\b(trees?|beanstalk|vines?|roots|pine|oak)\b"),
    (2, "wall", r"\b(walls?|gates?|ramparts?|barricades?|palisades?)\b"),
    (2, "tower", r"\b(towers?|spires?|pillars?|columns?|obelisks?|lighthouse)\b"),
    (2, "emblem", r"\b(sigils?|seals?|circles?|clocks?|clock-faces?|wheels?|gears?|cogs?|crowns?|mandalas?|glyph|"
                  r"calligraphy|halo|compass)\b"),
    (2, "orb", r"\b(suns?|moons?|planets?|sunrise|egg)\b"),
]
SPECIES = {  # matched word stem -> species the renderer/runtime draws
    "dragon": "dragon", "wyrm": "dragon", "hydra": "dragon", "phoenix": "phoenix", "firebird": "phoenix",
    "eagle": "eagle", "hawk": "eagle", "falcon": "eagle", "owl": "owl", "raven": "raven", "crow": "raven",
    "swan": "swan", "pigeon": "dove", "dove": "dove", "sparrow": "dove", "nightingale": "dove",
    "songbird": "dove", "hummingbird": "dove", "heron": "swan", "stork": "swan", "gull": "swan", "peacock": "swan",
    "magpie": "raven", "vulture": "eagle", "condor": "eagle", "rooster": "eagle", "wolf": "wolf", "wolves": "wolf", "hound": "wolf", "lion": "lion", "tiger": "lion",
    "fox": "fox", "foxes": "fox", "cat": "fox", "horse": "horse", "steed": "horse", "stallion": "horse",
    "stag": "horse", "boar": "boar", "elephant": "elephant", "bear": "bear", "ox": "ox", "oxen": "ox", "bull": "ox",
    "ram": "ox", "monkey": "monkey", "ape": "monkey", "frog": "frog", "toad": "frog", "tortoise": "tortoise",
    "turtle": "tortoise", "spear": "spear", "lance": "spear", "axe": "axe", "hammer": "hammer", "oar": "sword",
    "arrow": "spear", "katana": "sword", "claw": "claw", "fist": "fist", "clock": "clock", "clock-face": "clock",
    "wheel": "gear", "gear": "gear", "cog": "gear", "crown": "crown", "halo": "halo", "moon": "moon",
    "planet": "moon", "egg": "egg", "peak": "mountain", "mountain": "mountain", "arrows": "arrows",
}
ELEMENT_HERO = {  # ultimate/awakening fallback when the text names no set-piece (picked per kit, for variety)
    "fire": [("bird", "phoenix"), ("meteor", "meteor"), ("serpent", "dragon"), ("orb", "sun")],
    "lightning": [("storm", "storm"), ("serpent", "dragon"), ("blade", "spear")],
    "ice": [("tower", "crystal"), ("blade", "sword"), ("wall", "glacier")],
    "water": [("wave", "wave"), ("serpent", "serpent"), ("tornado", "waterspout")],
    "wind": [("tornado", "tornado"), ("bird", "eagle")],
    "earth": [("hand", "fist"), ("giant", "colossus"), ("meteor", "mountain")],
    "shadow": [("hand", "claw"), ("eye", "eye"), ("serpent", "serpent")],
    "light": [("blade", "sword"), ("wings", "wings"), ("orb", "sun")],
    "nature": [("tree", "tree"), ("serpent", "vine")],
    "wealth": [("emblem", "coin"), ("rain", "coins")],
    "sound": [("emblem", "sigil"), ("wave", "wave")],
    "venom": [("serpent", "serpent")],
    "mist": [("army", "ghosts"), ("hand", "claw")],
    "arcane": [("emblem", "sigil"), ("eye", "eye"), ("rain", "stars")],
}


def hero_pick(text, kit_name=None):
    """The set-piece an ability's description names: (shape, species) or None. Creatures beat objects beat
    structures; within a group the first one named wins."""
    low = clean(text)
    best = None
    for grp, shape, rx in HERO_RULES:
        m = re.search(rx, low)
        if m and (best is None or (grp, m.start()) < best[0]):
            word = (m.group(m.lastindex) if m.lastindex else m.group(0)).split()[-1]
            stem = word.split("-")[-1]
            stem = stem if stem in SPECIES else stem.rstrip("s") if stem.rstrip("s") in SPECIES else stem
            sp = SPECIES.get(stem) or {"blade": "sword", "hand": "hand", "eye": "eye", "meteor": "meteor",
                                       "rain": "arrows" if "arrow" in low else "stars", "emblem": "sigil",
                                       "orb": "sun", "tree": "tree", "tower": "tower", "giant": "colossus",
                                       "serpent": "serpent", "bird": "eagle", "beast": "wolf"}.get(shape, shape)
            if shape == "beast" and stem in ("beast", "beasts"):
                sp = "wolf"
            best = ((grp, m.start()), shape, sp)
    if best is None and kit_name:
        return hero_pick(kit_name) if kit_name != text else None
    return best and (best[1], best[2])


def hero_layer(shape, species, c, at, strike, ult=False):
    """One hero set-piece. `dist` = studs ahead where it strikes (0 = on the caster), `strike` = seconds after `at`
    when it hits, `size` = its main dimension in studs."""
    R, T = min(c.r, 160.0), c.T
    tf = 0.75 + 0.09 * T + (0.25 if ult else 0.0)
    self_centred = c.kind in ("zone", "buff", "transform", "stance") or c.base in (
        "GROUND_POUND", "LEAP_SLAM", "POWER_SURGE", "WAR_CRY", "TRANSFORM_BURST", "ULT_GROUND", "PLANT_SIGIL",
        "CYCLONE_SPIN", "AWAKEN")
    dist = 0.0 if self_centred else round(clamp(R * 0.6, 8, 90), 1)
    if self_centred and shape in ("blade", "meteor", "hand", "cage", "giant", "tower", "tree", "chains", "wall"):
        dist = round(clamp(R * 0.4, 10, 50), 1)       # lands in front of the caster, not on him
    size = {
        "serpent": clamp(R * 1.4, 40, 220), "bird": clamp(R * 0.7, 24, 110), "beast": clamp(R * 0.22, 9, 36),
        "giant": clamp(R * 0.6, 30, 90), "hand": clamp(R * 0.35, 12, 50), "eye": clamp(R * 0.5, 16, 80),
        "blade": clamp(R * 0.7, 24, 90), "meteor": clamp(R * 0.18, 7, 30), "rain": clamp(R * 0.5, 12, 60),
        "wave": clamp(R * 0.8, 24, 120), "tornado": clamp(R * 0.8, 40, 140), "army": clamp(R * 0.5, 14, 60),
        "storm": clamp(R * 0.6, 24, 110), "wings": clamp(14 + 5 * T, 20, 56), "cage": clamp(R * 0.25, 10, 30),
        "chains": clamp(R * 0.4, 10, 40), "tree": clamp(R * 0.6, 25, 90), "wall": clamp(R * 0.8, 20, 90),
        "tower": clamp(R * 0.6, 30, 100), "emblem": clamp(R * 0.7, 16, 120), "orb": clamp(R * 0.25, 10, 40),
    }[shape] * tf
    if shape in ("wave", "army", "beast"):        # travel from the caster to the far edge of the range
        dist = round(clamp(R, 12, 150), 1)
    if shape == "wings" or species == "avatar":   # the avatar stands behind the caster
        dist = 0.0
    dur = {"serpent": 1.8, "bird": 1.6, "beast": 1.4, "giant": 2.2, "hand": 1.6, "eye": 2.6, "blade": 1.9,
           "meteor": 1.6, "rain": 1.8, "wave": 1.8, "tornado": 2.4, "army": 1.9, "storm": 2.6, "wings": 2.4,
           "cage": 1.8, "chains": 1.8, "tree": 2.4, "wall": 2.4, "tower": 2.2, "emblem": 2.4, "orb": 2.4}[shape]
    lead = {"serpent": 0.55, "bird": 0.5, "beast": 0.45, "giant": 0.7, "hand": 0.45, "eye": 0.6, "blade": 0.4,
            "meteor": 0.5, "rain": 0.35, "wave": 0.5, "tornado": 0.3, "army": 0.55, "storm": 0.5, "wings": 0.25,
            "cage": 0.3, "chains": 0.3, "tree": 0.35, "wall": 0.35, "tower": 0.35, "emblem": 0.3, "orb": 0.6}[shape]
    s = lead if strike is None else max(strike, 0.2)
    return L("hero", at, shape=shape, species=species, anchor="feet", dist=dist, size=round(size, 1),
             strike=round(s, 2), dur=round(dur + (0.8 if ult else 0.0) + s, 2), color="main", color2="second",
             from_text=True)


def ult_extras(c, at_gather, at_hit, gather, big):
    """Gather -> detonation -> aftermath for ultimates and awakenings."""
    return [L("lift", at_gather, anchor="feet", radius=round(big * 0.6, 1), count=24 + 2 * c.T, dur=round(gather, 2),
              color="second"),
            L("rays", at_hit, anchor="feet", radius=round(big * 0.5, 1), count=7, height=160, dur=1.6, color="core"),
            L("field", at_hit, anchor="feet", radius=round(big, 1), dur=3.2, color="main")]


def knock_of(cc, base, kind):
    t = (cc or "").lower()
    m = re.search(r"(launch|lift|carried up|knock ?up)\D{0,12}(\d+)", t)
    if m:
        return "up", float(m.group(2))
    m = re.search(r"(knockback|knock back|push|repel|shove|throw|blast back)\D{0,12}(\d+)", t)
    if m:
        return "back", float(m.group(2))
    m = re.search(r"(pull|drag|draw|reel)\D{0,12}(\d+)", t)
    if m:
        return "pull", float(m.group(2))
    if re.search(r"knockdown|knocked down|slam", t):
        return "down", 6.0
    if kind in ("buff", "stance") or t.startswith("none"):
        return "none", 0.0
    return {"RISING_LAUNCH": ("up", 10.0), "LEAP_SLAM": ("up", 8.0), "GROUND_POUND": ("up", 8.0),
            "GRAB_HAUL": ("pull", 10.0), "CYCLONE_SPIN": ("pull", 6.0), "ULT_GROUND": ("up", 14.0),
            "ULT_ASCEND": ("up", 14.0), "EARTH_RAISE": ("up", 9.0), "SKY_CALL": ("down", 6.0)}.get(base, ("back", 10.0))


def motion_of(base, c, marks, gap):
    """How the caster's root moves during the ability (the game moves the HumanoidRootPart; previews follow it)."""
    R = min(c.r, 160.0)
    if base in ("LUNGE_DASH", "MOUNT_CHARGE"):
        return {"type": "dash", "from": "HitStart", "to": "HitEnd", "dist": round(clamp(R, 10, 90), 1)}
    if base == "FLASH_STEP":
        return {"type": "teleport", "from": "Teleport", "dist": round(clamp(R * 0.8, 10, 70), 1)}
    if base == "LEAP_SLAM":
        return {"type": "leap", "from": "SFX_Jump", "to": "VFX_Impact", "dist": round(clamp(R * 0.5, 6, 40), 1),
                "height": round(clamp(6 + R * 0.25, 8, 26), 1)}
    if base == "RISING_LAUNCH":
        return {"type": "hop", "from": "HitStart", "height": 7.0, "dur": 0.7}
    if base == "ULT_ASCEND":
        return {"type": "rise", "from": "VFX_Windup", "to": "VFX_Ultimate", "height": 16.0, "hold": 1.0}
    if base == "AWAKEN":
        return {"type": "rise", "from": "VFX_Windup", "to": "VFX_Awaken", "height": 5.0, "hold": 0.8}
    if c.kind == "dash" and base in ("SWEEP_ARC", "CYCLONE_SPIN", "COUNTER_GUARD"):
        return {"type": "dash", "from": "HitStart", "to": "HitEnd", "dist": round(clamp(R * 0.8, 8, 60), 1)}
    return None


def strike_of(base, c, hit, layers, mv, motion):
    """What the hit does to targets: where (shape/reach), when (seconds after `at`, one per hit) and how hard."""
    R = min(c.r, 160.0)
    knock, power = knock_of(mv.get("cc"), base, c.kind)
    times = [0.0]
    shape, reach, centre, radius, width = "cone", R, 0.0, 0.0, 0.0
    for l in layers:
        if l["at"] != hit:
            continue
        if l["fx"] == "projectile":
            times = [round(l["range"] / max(l["speed"], 1) * 0.6, 2)]
            shape, reach, width = "line", l["range"], max(6.0, l["size"] * 2.5)
        elif l["fx"] == "beam":
            shape, reach, width = "line", l["length"], max(6.0, l["width"] * 2.5)
            times = [0.05, 0.2, 0.35]
    if base in ("LEAP_SLAM", "GROUND_POUND", "POWER_SURGE", "WAR_CRY", "TRANSFORM_BURST", "ULT_GROUND", "PLANT_SIGIL",
                "CYCLONE_SPIN", "AWAKEN") or c.kind in ("zone",):
        shape, radius = "circle", clamp(R, 10, 160)
        if base == "CYCLONE_SPIN" or c.kind == "zone":
            times = [0.0, 0.3, 0.6]
    elif base in ("SKY_CALL", "HURL_OVERHEAD", "GRAB_HAUL", "SUMMON_COMMAND", "ULT_ASCEND"):
        shape = "point"
        centre = clamp(R * (0.7 if base == "HURL_OVERHEAD" else 0.6), 8, 90)
        radius = clamp(R * 0.35, 6, 50)
        for l in layers:
            if l["at"] == hit and l.get("anchor") == "front" and l.get("dist"):
                centre = l["dist"]
                break
        if base == "HURL_OVERHEAD":
            times = [round(centre / clamp(R * 2.24, 63, 154), 2)]
        if base == "SUMMON_COMMAND":
            times = [0.4, 0.8]
    elif base in ("LUNGE_DASH", "MOUNT_CHARGE", "FLASH_STEP", "EARTH_RAISE") or (motion and motion["type"] == "dash"):
        shape, width = "line", 8.0
        reach = motion["dist"] if motion else clamp(R * 1.1, 14, 80)
    elif base in ("SWEEP_ARC", "RISING_LAUNCH", "COUNTER_GUARD"):
        shape, reach = "cone", clamp(R, 8, 40)
    for l in layers:   # a hero set-piece lands later: one more hit
        if l["fx"] == "hero" and l["at"] == hit and l["strike"] > 0.15:
            times.append(l["strike"])
    out = {"at": hit, "times": sorted(set(round(t, 2) for t in times)), "shape": shape, "knock": knock,
           "power": power}
    if shape in ("cone", "line"):
        out["reach"] = round(reach, 1)
    if shape == "cone":
        out["angle"] = 70
    if shape == "line":
        out["width"] = round(width, 1)
    if shape in ("circle", "point"):
        out["radius"] = round(radius, 1)
    if shape == "point":
        out["centre"] = round(centre, 1)
    return out


def markers(folder, clip):
    a = json.load(open(os.path.join(CLIPS, folder, clip + ".json")))
    out = {}
    for m in a.get("markers", []):
        out.setdefault(m["name"], float(m["t"]))
    return out, float(a["length"])


def gap_of(marks, a, b, d=0.4):
    return round(max(0.08, marks.get(b, marks.get(a, 0) + d) - marks.get(a, 0)), 2)


def seed_of(*parts):
    return zlib.crc32("|".join(parts).encode()) & 0xFFFF


def build():
    kits = json.load(open(DATA))
    man = json.load(open(MANIFEST))["kits"]
    out = {"about": ("AFTERSKY v3 constellation VFX recipes, generated by _Source/animation/authoring/powers_vfx_build.py. "
                     "Sizes in studs, times in seconds after the named animation marker. See Animations/Spec/Powers_VFX.md."),
           "kits": {}}
    warnings = []
    for k in kits:
        e = man[k["name"]]
        folder = e["folder"]
        weapon = e["weapon"]
        aw_text = re.split(r"(?<=\.)\s", k["awakening"]["effect"])[0]
        kit_texts = [m["vfx"] for m in k["moves"]]
        kit_el = element_of([(t, 1.0) for t in kit_texts] + [(k["signature_color"], 1.5)]) or "light"
        kit_pal, kit_inv = palette(kit_texts[:1] + [k["signature_color"]], k["signature_color"], k["grade"])
        kit_motifs = motifs_of(" ".join(kit_texts) + " " + k["signature_color"]) or [ELEMENT_MOTIF[kit_el]]
        entry = {"grade": k["grade"], "element": kit_el, "inverted": kit_inv, "palette": kit_pal,
                 "motif": kit_motifs[0], "abilities": {}}
        kit_hero = hero_pick(k["name"].replace("???", "") + " " + k["signature_color"])
        fallback = ELEMENT_HERO[kit_el]
        fallback = fallback[seed_of(k["name"]) % len(fallback):] + fallback[:seed_of(k["name"]) % len(fallback)]
        used = set()
        for mv in k["moves"]:
            mm = e["moves"][mv["key"]]
            marks, length = markers(folder, mm["tap"])
            text = mv["vfx"]
            el = element_of([(text, 1.0), (k["signature_color"], 0.4)]) or kit_el
            pal, inv = palette([text], k["signature_color"], k["grade"])
            mot = motifs_of(text) or [ELEMENT_MOTIF[el]]
            motif, motif2 = mot[0], (mot[1] if len(mot) > 1 else ELEMENT_MOTIF[el] if ELEMENT_MOTIF[el] != mot[0] else "spark")
            c = Ctx(k, mv, mm, el, motif, motif2, inv or kit_inv, weapon)
            layers, hit = base_layers(mm["base"], c, marks)
            have = {l["fx"] for l in layers}
            extras = []
            for kind in shapes_of(text):
                if kind in have or kind in extras:
                    continue
                if kind == "darken" and not (inv or kit_inv or mv["damage_tier"] >= 5):
                    continue
                extras.append(kind)
                if len(extras) == 2:
                    break
            for kind in extras:
                lay = extra_layer(kind, c, hit, marks, mm["base"])
                if lay:
                    lay["from_text"] = True
                    layers.append(lay)
            layers = epic(layers, c)
            c.base = mm["base"]
            ult = mv["key"] == "F" or mm["base"] in ("ULT_ASCEND", "ULT_GROUND")
            hp = hero_pick(text)
            if hp is None and ult:
                hp = kit_hero if kit_hero and kit_hero[0] not in used else next(
                    (o for o in fallback if o[0] not in used), fallback[0])
            if hp and hp[0] == "bird" and el == "fire":
                hp = ("bird", "phoenix")
            if hp:
                used.add(hp[0])
                if ult and ("VFX_Windup" in marks or "VFX_Gather" in marks):
                    h_at = "VFX_Windup" if "VFX_Windup" in marks else "VFX_Gather"
                    h_s = marks[hit] - marks[h_at]
                elif "VFX_Windup" in marks and marks[hit] - marks["VFX_Windup"] >= 0.3:
                    h_at, h_s = "VFX_Windup", marks[hit] - marks["VFX_Windup"]
                else:
                    h_at, h_s = hit, None
                layers.append(hero_layer(hp[0], hp[1], c, h_at, h_s, ult))
            if ult:
                big = clamp(min(c.r, 160.0) * 0.9, 30, 150)
                g0 = "VFX_Windup" if "VFX_Windup" in marks else "VFX_Gather" if "VFX_Gather" in marks else hit
                layers += ult_extras(c, g0, hit, max(0.3, marks[hit] - marks[g0]), big)
            motion = motion_of(mm["base"], c, marks, None)
            strike = strike_of(mm["base"], c, hit, layers, mv, motion)
            if k["grade"] == "Outer God" and mv["key"] == "Z":      # Emperor's Night: the 100-stud blinding dome
                layers = [l for l in layers if l["fx"] not in ("zone", "darken")]
                layers += [L("darken", "Release", intensity=0.75, dur=3.0),
                           L("zone", "Release", anchor="feet", radius=float(mv["range_studs"]), dur=3.0, dome=True,
                             color="dark", from_text=True)]
            for l in layers:
                if l["at"] not in marks:
                    warnings.append("%s %s: marker %s missing from %s" % (k["name"], mv["key"], l["at"], mm["tap"]))
            hold = [L("charge", "VFX_ChargeLoop", anchor="root" if mm["base"] in ("POWER_SURGE", "TRANSFORM_BURST", "WAR_CRY",
                                                                                     "ULT_ASCEND", "ULT_GROUND") else c.hand,
                      size=1.4 + 0.35 * c.T, dur=0.4, loop=True, color="main"),
                    L("aura", "VFX_ChargeLoop", anchor="root", size=0.9 + 0.1 * c.T, dur=0.4, loop=True, color="second")]
            entry["abilities"][mv["key"]] = {
                "name": mv["name"], "base": mm["base"], "clip": mm["tap"], "element": el, "palette": pal,
                "inverted": inv or kit_inv, "motif": motif, "motif2": motif2, "seed": seed_of(k["name"], mv["key"]),
                "hit": hit, "layers": layers, "hold": hold, "text": text, "strike": strike,
            }
            if motion:
                entry["abilities"][mv["key"]]["motion"] = motion
        c = Ctx(k, {"range_studs": 10, "damage_tier": 1, "kind": "m1"}, {}, kit_el, kit_motifs[0], "spark", kit_inv, weapon)
        m1 = e["moves"]["M1"]
        entry["abilities"]["M1"] = {"name": "M1 string", "base": m1["base"], "clips": m1["clips"], "element": kit_el,
                                    "palette": kit_pal, "inverted": kit_inv, "motif": kit_motifs[0], "motif2": "spark",
                                    "seed": seed_of(k["name"], "M1"), "hits": m1_layers(c, m1["hits"], kit_motifs[0]),
                                    "strikes": [{"at": "HitStart", "times": [0.0], "shape": "cone",
                                                 "reach": 11.0 if c.long else 9.0, "angle": 80,
                                                 "knock": ("up" if i == 2 else "back") if i == m1["hits"] - 1 or i == 2
                                                 else "none", "power": 14.0 if i == m1["hits"] - 1 else 6.0}
                                                for i in range(m1["hits"])]}
        aw_el = element_of([(aw_text, 1.0), (k["signature_color"], 0.6)]) or kit_el
        aw_pal, aw_inv = palette([aw_text], k["signature_color"], k["grade"])
        aw_mot = motifs_of(aw_text) or [kit_motifs[0]]
        c = Ctx(k, {"range_studs": 40, "damage_tier": 5, "kind": "awaken"}, {}, aw_el, aw_mot[0], "star", aw_inv or kit_inv, weapon)
        aw = e["moves"]["Awaken"]
        aw_marks, _ = markers(folder, aw["clips"][0])
        c.base = "AWAKEN"
        aw_layers = epic(awaken_layers(c), c)
        # an Awakening's set-piece is what its own text names; otherwise the caster's giant spirit avatar rises behind
        # them and copies the move (kit-coloured, holding the kit's weapon) - per kit, never a borrowed element prop
        hp = hero_pick(aw_text) or ("giant", "avatar")
        if hp[0] == "bird" and aw_el == "fire":
            hp = ("bird", "phoenix")
        aw_layers.append(hero_layer(hp[0], hp[1], c, "VFX_Windup", aw_marks["VFX_Awaken"] - aw_marks["VFX_Windup"],
                                    True))
        aw_layers += ult_extras(c, "VFX_Windup", "VFX_Awaken", aw_marks["VFX_Awaken"] - aw_marks["VFX_Windup"], 60)
        entry["abilities"]["Awaken"] = {"name": aw["name"], "base": "AWAKEN", "clip": aw["clips"][0], "element": aw_el,
                                        "palette": aw_pal, "inverted": aw_inv or kit_inv, "motif": aw_mot[0],
                                        "motif2": "star", "seed": seed_of(k["name"], "Awaken"), "hit": "VFX_Awaken",
                                        "layers": aw_layers, "text": aw_text,
                                        "motion": motion_of("AWAKEN", c, aw_marks, None),
                                        "strike": {"at": "VFX_Awaken", "times": [0.0], "shape": "circle",
                                                   "radius": 40.0, "knock": "back", "power": 16.0}}
        out["kits"][k["name"]] = entry
    return out, warnings


# ----------------------------------------------------------------------------------------------- writers
FX_DOC = [
    ("charge", "Particles pulled in to a growing glow at the anchor (hand, weapon tip or body) during the wind-up."),
    ("projectile", "A glowing orb (with the ability's motif trailing behind) flying forward `range` studs at "
                   "`speed`; `lob` arcs it; `impact` bursts where it lands."),
    ("beam", "A straight beam from the hands/weapon, `length` x `width`, with a white-hot core and an impact burst."),
    ("cone", "A fan-shaped blast in front: a translucent wedge on the ground plus a spray of motif particles."),
    ("slash", "A crescent arc around the body: `radius`, `arc` degrees, `tilt` (0 = flat, 90 = vertical), `spin` "
              "direction; `particles` sheds motif particles along the arc."),
    ("ring", "An expanding shockwave ring on the ground (or in the air with `air`), `count` rings in a row."),
    ("pillar", "A column of light rising from the ground, or crashing down from the sky with `sky`."),
    ("zone", "A glowing circle on the ground with a bright rim (`runes` adds orbiting glyphs, `dome` a half-sphere)."),
    ("shield", "A translucent bubble round the body for the guard window."),
    ("aura", "Flames/motes clinging to the body for `dur` seconds (`persist` keeps it until the form ends)."),
    ("burst", "A flash sphere plus an outward spray of `count` motif particles."),
    ("trail", "A dash ribbon behind the body plus `afterimages` fading silhouettes."),
    ("tether", "A line from the hand to a point `dist` studs ahead (`hand` adds a grasping hand at the end)."),
    ("summon", "A portal on the ground and `count` ghostly figures rising out of it."),
    ("meteor", "`count` fireballs/shapes falling from the sky onto an area of `radius`."),
    ("lightning", "Jagged bolts, from the sky (`sky`) or from the hand to the target point."),
    ("cracks", "Glowing cracks spreading across the ground from the impact."),
    ("debris", "Chunks of ground thrown up and falling back."),
    ("spikes", "Spikes/crystals bursting up in a `line` ahead or a `ring` around."),
    ("cyclone", "A spinning funnel of streaks round the body."),
    ("flash", "A brief full-screen colour flash (local player's screen)."),
    ("darken", "The screen/sky darkens (ultimates, the ??? dome)."),
    ("shake", "Camera shake of `intensity` (0-1) for `dur` seconds."),
    ("hero", "**Set-piece** picked from the description: `shape` is one of serpent, bird, beast, giant, hand, eye, "
             "blade, meteor, rain, wave, tornado, army, storm, wings, cage, chains, tree, wall, tower, emblem, orb; "
             "`species` refines it (dragon, phoenix, wolf, stone giant, crown, sun...). It forms at `at`, lands at "
             "`at + strike` `dist` studs ahead, `size` studs big."),
    ("lift", "Ultimate gather: rocks and motes float up off the ground in a `radius` round the caster."),
    ("rays", "Ultimate gather: god-rays fan out from above the caster."),
    ("field", "Ultimate gather: a huge glowing ground sigil that grows under the caster until the detonation."),
]


def lua_val(v, ind=""):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return ("%g" % v) if isinstance(v, float) else str(v)
    if isinstance(v, str):
        return json.dumps(v)
    if isinstance(v, (list, tuple)) and len(v) == 3 and all(isinstance(x, int) for x in v):
        return "C(%d,%d,%d)" % tuple(v)
    if isinstance(v, (list, tuple)):
        return "{" + ",".join(lua_val(x, ind) for x in v) + "}"
    if isinstance(v, dict):
        items = []
        for k, x in v.items():
            key = k if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", k) else "[%s]" % json.dumps(k)
            items.append("%s=%s" % (key, lua_val(x, ind)))
        return "{" + ",".join(items) + "}"
    raise TypeError(v)


def write_lua(rec):
    lines = [
        "-- AFTERSKY v3 PowerVFXMap (ModuleScript, ReplicatedStorage.AFTERSKY_Animations.PowerVFXMap)",
        "-- GENERATED by _Source/animation/authoring/powers_vfx_build.py from Redesign_v3/data/constellations_v3.json.",
        "-- The effect recipe of every constellation ability, played by PowerVFX.lua on the animation's markers.",
        "-- Each layer: fx = effect type, at = marker name, delay/dur in seconds, sizes in studs,",
        "-- color = a key of the ability's Palette (main, second, accent, rim, core, dark). See Spec/Powers_VFX.md.",
        "--   Map.Get(kitName, key) -> recipe for \"Z\" \"X\" \"C\" \"V\" \"F\" \"Awaken\"   (Layers, Hold, Palette, ...)",
        "--   Map.M1(kitName, hitIndex) -> recipe for one hit of the M1 string (wraps)",
        "--   Map.ForClip(clipName) -> recipe, kitName, key, phase   (phase \"Tap\" \"Charge\" \"Release\" \"M1\" \"Awaken\")",
        "-- v2: Layers include fx = \"hero\" set-pieces (shape/species/size/dist/strike) and \"lift\"/\"rays\"/\"field\";",
        "-- Strike = what the hit does to targets {at, times, shape, reach/radius/centre, knock, power};",
        "-- Motion = how the caster's root moves {type = dash|teleport|leap|hop|rise, from, to, dist, height}.",
        "local C = Color3.fromRGB",
        "local Map = {}",
        "Map.Kits = {",
    ]
    for kname, e in rec["kits"].items():
        lines.append("\t[%s] = {" % json.dumps(kname))
        lines.append("\t\tGrade = %s, Element = %s, Motif = %s, Inverted = %s," % (
            json.dumps(e["grade"]), json.dumps(e["element"]), json.dumps(e["motif"]), lua_val(e["inverted"])))
        for key, a in e["abilities"].items():
            head = "\t\t%s = { Name = %s, Base = %s, Element = %s, Motif = %s, Motif2 = %s, Inverted = %s, Seed = %d," % (
                key, json.dumps(a["name"]), json.dumps(a["base"]), json.dumps(a["element"]), json.dumps(a["motif"]),
                json.dumps(a["motif2"]), lua_val(a["inverted"]), a["seed"])
            lines.append(head)
            lines.append("\t\t\tPalette = %s," % lua_val(a["palette"]))
            if "hits" in a:
                lines.append("\t\t\tHits = {")
                for h in a["hits"]:
                    lines.append("\t\t\t\t{")
                    for l in h:
                        lines.append("\t\t\t\t\t%s," % lua_val({x: y for x, y in l.items() if x != "from_text"}))
                    lines.append("\t\t\t\t},")
                lines.append("\t\t\t},")
                if a.get("strikes"):
                    lines.append("\t\t\tStrikes = %s," % lua_val(a["strikes"]))
            else:
                lines.append("\t\t\tLayers = {")
                for l in a["layers"]:
                    lines.append("\t\t\t\t%s," % lua_val({x: y for x, y in l.items() if x != "from_text"}))
                lines.append("\t\t\t},")
                if a.get("strike"):
                    lines.append("\t\t\tStrike = %s," % lua_val(a["strike"]))
                if a.get("motion"):
                    lines.append("\t\t\tMotion = %s," % lua_val(a["motion"]))
                if a.get("hold"):
                    lines.append("\t\t\tHold = {")
                    for l in a["hold"]:
                        lines.append("\t\t\t\t%s," % lua_val(l))
                    lines.append("\t\t\t},")
            lines.append("\t\t},")
        lines.append("\t},")
    lines += ["}", "", "-- animation clip name -> { kitName, key, phase, hitIndex }", "Map.Clips = {"]
    man = json.load(open(MANIFEST))["kits"]
    for kname in rec["kits"]:
        e = man[kname]
        for key in ("Z", "X", "C", "V", "F"):
            mv = e["moves"][key]
            for ph, cl in (("Tap", mv["tap"]), ("Charge", mv["charge"]), ("Release", mv["release"])):
                lines.append("\t[%s]={%s,%s,%s}," % (json.dumps(cl), json.dumps(kname), json.dumps(key), json.dumps(ph)))
        for i, cl in enumerate(e["moves"]["M1"]["clips"]):
            lines.append("\t[%s]={%s,\"M1\",\"M1\",%d}," % (json.dumps(cl), json.dumps(kname), i + 1))
        for cl in e["moves"]["Awaken"]["clips"]:
            lines.append("\t[%s]={%s,\"Awaken\",\"Awaken\"}," % (json.dumps(cl), json.dumps(kname)))
    lines += [
        "}",
        "",
        "function Map.Get(kitName, key)",
        "\tlocal kit = Map.Kits[kitName]",
        "\treturn kit and kit[key]",
        "end",
        "",
        "function Map.M1(kitName, hitIndex)",
        "\tlocal kit = Map.Kits[kitName]",
        "\tif not kit or not kit.M1 then",
        "\t\treturn nil",
        "\tend",
        "\tlocal hits = kit.M1.Hits",
        "\tlocal hit = hits[((hitIndex - 1) % #hits) + 1]",
        "\treturn { Name = kit.M1.Name, Palette = kit.M1.Palette, Motif = kit.M1.Motif, Motif2 = kit.M1.Motif2,",
        "\t\tElement = kit.M1.Element, Inverted = kit.M1.Inverted, Seed = kit.M1.Seed + hitIndex, Layers = hit,",
        "\t\tStrike = kit.M1.Strikes and kit.M1.Strikes[((hitIndex - 1) % #kit.M1.Strikes) + 1] }",
        "end",
        "",
        "function Map.ForClip(clipName)",
        "\tlocal c = Map.Clips[clipName]",
        "\tif not c then",
        "\t\treturn nil",
        "\tend",
        "\tlocal recipe",
        "\tif c[3] == \"M1\" then",
        "\t\trecipe = Map.M1(c[1], c[4])",
        "\telse",
        "\t\trecipe = Map.Get(c[1], c[2])",
        "\tend",
        "\treturn recipe, c[1], c[2], c[3]",
        "end",
        "",
        "return Map",
        "",
    ]
    open(OUT_LUA, "w").write("\n".join(lines))


def hexc(c):
    return "#%02x%02x%02x" % tuple(c)


def write_md(rec, warnings):
    md = ["# Constellation powers: particles & effects (v3, recipes v2)", "",
          "Every ability's animation already carries markers (`VFX_Windup`, `Release`, `HitStart`, `VFX_Impact`, "
          "`VFX_Ultimate`...). This adds the effects that fire on them: one **recipe** per ability, built from its "
          "base animation type plus its own VFX description.", "",
          "* **Recipes:** `Animations/Spec/Powers_VFX.json` and `Animations/Roblox/PowerVFXMap.lua` (generated).",
          "* **Runtime:** `Animations/Roblox/PowerVFX.lua` builds every layer from Neon parts, ParticleEmitters (built-in "
          "Roblox textures, swappable), Beams and Tweens, and plays a recipe on a DataAnimator track's markers.",
          "* **Showcase reels:** `Animations/Previews/Constellations/<Grade>/<Kit>/<Kit>_Showcase.mp4`, about 30 "
          "seconds per kit at 24 fps: the caster in an arena with training dummies, a game camera, and every move at "
          "its real range (floor grid 10 studs, rings every 25). Dummies are hit, launched and knocked back as the "
          "move's `Strike` says, with damage numbers. `<Kit>_Abilities.gif` is the plain animation sheet.",
          "* **Regenerate:** `python3 _Source/animation/authoring/powers_vfx_build.py`, then `json2luau.py`. Reels: "
          "`python3 _Source/animation/vfx_reel.py <out_dir> [kit names...]` (numpy + OpenCV + ffmpeg, no Blender; "
          "`AK_JOBS` workers, `AK_CRF` quality); it also writes `chapters.json` with each move's start time.", "",
          "![Showcase reel frames](Powers_VFX_Samples.png)", "",
          "## How a recipe is made", "",
          "1. **Base layers.** Each of the 25 base animation types has a default set of layers on its markers: "
          "PALM_BLAST charges in the hand on `VFX_Windup` and fires a projectile on `Release`; GROUND_POUND throws a "
          "shockwave, cracks, debris and camera shake on `VFX_Impact`; ULT types darken the sky on `VFX_Gather` and "
          "detonate on `VFX_Ultimate`; and so on.",
          "2. **Palette** from the colour words in the ability's VFX text (\"red and gold maple leaves\"), then the "
          "kit's signature colour; the grade rim (amber / silver-blue / white-gold / hairline white) is the accent. "
          "Black-first descriptions (and the ??? kit) are **inverted**: black cores with a bright rim.",
          "3. **Element** (fire, lightning, ice, water, wind, earth, shadow, light, nature, wealth, sound, venom, mist, "
          "arcane) from keyword scores, which picks particle behaviour and the default texture.",
          "4. **Motif:** the first particle the text names (maple leaves, feathers, coins, notes, snow, shards, "
          "embers, stars, glyphs, ink...), else the element's default.",
          "5. **Extra shapes** the text names that the base doesn't already draw (beams, chains, meteors, ghostly "
          "soldiers, pillars, domes, cracks, lightning, spikes...), up to two, on the ability's hit marker.",
          "6. **Sizes** from `range_studs` and `damage_tier`, at full scale: rings and zones reach the ability's "
          "range, beams run its full length, slashes are 8-48 studs across. M1 strings get one slash/punch per hit "
          "with a bigger finisher that flies; Awakenings get flash + pillar + rings + a lasting aura.",
          "7. **Hero set-piece** (v2). The ability's text is matched against shape rules (\"a serpent of water\", "
          "\"a colossus\", \"a crown of lightning\", \"the peak falls\"...); ultimates and F moves always get one, "
          "falling back to the kit's signature or its element. It forms on `VFX_Windup` (ultimates) or `VFX_Gather` "
          "and strikes on the hit marker.",
          "8. **Gather** (v2). Ultimates add `lift`, `rays` and `field` from the wind-up to the detonation, so the "
          "move builds up for its whole charge before it goes off.",
          "9. **Strike and Motion** (v2). `Strike` = `{at, times, shape = cone|line|circle|point, reach, angle, width, "
          "radius, knock = up|back|pull|down|none, power}` from the base type, range and crowd control "
          "(\"launch 12\", \"knockback 20\"...). `Motion` = dash / teleport / leap / hop / rise with distance and "
          "height. `PowerVFX.GetStrike` and `GetMotion` return them for hit detection and root motion.", "",
          "## Effect types", "", "| fx | what it draws |", "|---|---|"]
    md += ["| `%s` | %s |" % (k, v) for k, v in FX_DOC]
    md += ["", "Common fields: `at` (marker), `delay`, `dur`, `anchor` (`hand_r`, `hand_l`, `hands`, `tip` = weapon tip, "
           "`root`, `head`, `feet` = ground under the root, `front` = ground point `dist` studs ahead), `color` (palette "
           "key), `motif` (override).", "",
           "## Per ability", "", "| Kit | Key | Ability | Base | Element | Motif | Palette | Layers |",
           "|---|---|---|---|---|---|---|---|"]
    for kname, e in rec["kits"].items():
        for key, a in e["abilities"].items():
            lay = a.get("layers") or [l for h in a["hits"] for l in h]
            fx = []
            for l in lay:
                n = l["fx"] + ("(%s)" % (l.get("species") or l["shape"]) if l["fx"] == "hero" else "") + \
                    ("*" if l.get("from_text") else "")
                if n not in fx:
                    fx.append(n)
            pal = " ".join("`%s`" % hexc(a["palette"][p]) for p in ("main", "second", "accent"))
            md.append("| %s | %s | %s | %s | %s%s | %s | %s | %s |" % (
                kname, key, a["name"], a["base"], a["element"], " (inv.)" if a["inverted"] else "", a["motif"], pal,
                ", ".join(fx)))
    md += ["", "`*` = shape added because the ability's own description names it.", ""]
    if warnings:
        md += ["## Build warnings", ""] + ["* " + w for w in warnings] + [""]
    open(OUT_MD, "w").write("\n".join(md))


def main():
    rec, warnings = build()
    json.dump(rec, open(OUT_JSON, "w"), indent=1)
    write_lua(rec)
    write_md(rec, warnings)
    n = sum(len(e["abilities"]) for e in rec["kits"].values())
    nl = sum(len(a.get("layers") or [l for h in a["hits"] for l in h]) for e in rec["kits"].values()
             for a in e["abilities"].values())
    print("[vfx] %d kits, %d recipes, %d layers -> %s, %s" % (len(rec["kits"]), n, nl, OUT_JSON, OUT_LUA))
    for w in warnings:
        print("  warn:", w)
    if "--table" in sys.argv:
        for kname, e in rec["kits"].items():
            for key, a in e["abilities"].items():
                lay = a.get("layers") or a["hits"][-1]
                print("%-24s %-6s %-15s %-9s %-7s %-8s %s | %s" % (
                    kname[:24], key, a["base"], a["element"], a["motif"], a["motif2"],
                    " ".join(hexc(a["palette"][p]) for p in ("main", "second", "accent")),
                    " ".join(l["fx"] + ("*" if l.get("from_text") else "") for l in lay)))


if __name__ == "__main__":
    main()
