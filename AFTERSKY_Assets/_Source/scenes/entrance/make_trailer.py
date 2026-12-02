"""AFTERSKY entrance trailer (~2:15, 1080p): the narrated entrance scene cut like a trailer.
    python3 _Source/scenes/entrance/make_trailer.py [--frames t1,t2,...] [--res 1280x720]
Needs: VO/Narration_Full.ogg + vo_manifest.json (make_narration.py), Music/AFTERSKY_Entrance_Score.wav (make_music.py),
depth maps in the scratchpad (Depth Anything V2, see make_depth.py next to them).

Every shot is a painting from the asset pack moved with depth parallax (near things move more than far things),
plus procedural effects: meteors, embers, ash, rain, snow, glass rain, fireflies, sparks, light beams, flashes,
shake, bloom, grain. Subtitles sit in the letterbox. Region cards slide in. The logo slams in on the last word.
Writes Story/EntranceScene/AFTERSKY_Entrance_Trailer.mp4
"""
import os, sys, math, json, subprocess
import numpy as np
import cv2
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from entrance_script import BEATS, GRADES, PVP_COLORS
import entrance_timeline as ET

W, H = 1920, 1080
if "--res" in sys.argv:
    W, H = map(int, sys.argv[sys.argv.index("--res") + 1].split("x"))
K = W / 1920
FPS = 24
R = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
D = R + "Story/EntranceScene/"
LOC = R + "Location_Designs/"
SCR = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/"
DEPTH = SCR + "depth/"
FONTS = R + "_Source/scenes/map/fonts/"
OUT = D + "AFTERSKY_Entrance_Trailer.mp4"
BONE, DIM, WG, AMBER = (232, 226, 212), (170, 164, 152), (255, 241, 193), (255, 179, 71)
BAR = int(round((H - W / 2.39) / 2))          # 2.39:1 letterbox

ET.apply_durations()
MAN = json.load(open(ET.MANIFEST))
CUE = MAN["cues"]["Full"]
LINES = {l["id"]: l for b in BEATS for l in b["lines"]}
S0 = 1.0                                       # narration starts 1 s into the music
LAST_END = S0 + CUE["ENT31"][1]
TITLE_AT = LAST_END + 0.15
TOTAL = TITLE_AT + 6.2
NF = int(TOTAL * FPS)


def at(lid, frac=0.0, off=0.0):
    a, z = CUE[lid]
    return S0 + a + frac * (z - a) + off


# ------------------------------------------------------------------------------------------------ the edit
# move: s = zoom (start, end), o = pan (x0, y0, x1, y1), p = parallax (px, py), kz = dolly parallax, ease
def M(s=(1.08, 1.18), o=(0, 0, 0, 0), p=(0, 0), kz=0.0, ease="out"):
    return dict(s=s, o=o, p=p, kz=kz, ease=ease)


LD = lambda n, v: LOC + "%s/%s_%s.png" % (n, n, v)
KEYART = R + "UI/LoadingScreen/Loading_KeyArt.png"
SHOTS = [
    dict(t=0.0, img=None, fx=[("meteors", dict(n=1, t0=0.25, dur=1.6, seed=1))]),
    dict(t=at("ENT01", 0, -0.35), img=KEYART, mv=M((1.32, 1.12), (0, 0.14, 0, 0.02), (0, 0.035), 0.10, "inout"),
         fx=[("meteors", dict(n=2, t0=1.0, dur=2.0, seed=2)), ("ash", dict(n=70))], trans="fade"),
    dict(t=at("ENT03", 0, -0.1), img=KEYART, mv=M((1.55, 1.42), (-0.12, 0.17, -0.1, 0.15), (0.02, 0), 0.05),
         fx=[("meteors", dict(n=16, t0=0.0, dur=3.4, seed=3, big=True)), ("flash_end", dict(dur=0.5))]),
    dict(t=at("ENT03", 1.0, 0.45), img=LD("01_Graveyard_of_Trucks", "A"), mv=M((1.06, 1.18), (0, 0, 0, -0.02), (0, 0.02), 0.22),
         fx=[("ash", {}), ("shake", dict(a=10, dur=0.7))], card="woke", trans="flash"),
    dict(t=at("ENT05"), img=LD("01_Graveyard_of_Trucks", "B"), mv=M((1.10, 1.16), (0.03, 0, -0.03, 0), (-0.05, 0), 0.10),
         fx=[("ash", {}), ("embers", dict(x=0.53, y=0.6, spread=0.08))]),
    dict(t=at("ENT06", 0, -0.2), img=LD("12_Starfall_Rifts", "C"), mv=M((1.06, 1.22), (0, 0, 0, 0), (0, 0), 0.25),
         fx=[("motes", dict(color=WG))], trans="fade"),
    dict(t=at("ENT07", 0.45), img=LD("09_The_Wound", "C"), mv=M((1.20, 1.08), (0, 0.02, 0, 0), (0, 0.03), 0.15),
         fx=[("beam", dict(x=0.5)), ("sparks", dict(x=0.5, y=0.6)), ("flash_start", dict(dur=0.35)), ("shake", dict(a=6, dur=0.5))]),
    dict(t=at("ENT08", 0, -0.35), img="GRADES", trans="fade"),
    dict(t=at("ENT12", 0, -0.2), img=LD("02_Kindle", "C"), mv=M((1.14, 1.04), (0, 0.04, 0, 0), (0, 0.02), 0.12),
         fx=[("embers", dict(x=0.32, y=0.4, spread=0.1))], card="kindle", trans="fade"),
    dict(t=at("ENT12", 0.55), img=LD("02_Kindle", "A"), mv=M((1.08, 1.14), (0.03, 0, -0.03, 0), (-0.06, 0), 0.08),
         fx=[("embers", dict(x=0.5, y=0.55, spread=0.3))]),
    dict(t=at("ENT13", 0, -0.15), img=R + "Story/EntranceScene/Frames/Entrance_Forgotten.png", mv=M((1.04, 1.30), (0, 0, 0.03, 0.03), (0, 0), 0.35, "in"),
         fx=[("ash", dict(n=160)), ("flicker", {}), ("shake", dict(a=4, dur=99))]),
    dict(t=at("ENT14"), img=R + "Story/EntranceScene/Frames/Entrance_Forgotten.png", mv=M((1.7, 1.85), (-0.04, -0.04, -0.045, -0.05), (0, 0), 0.2),
         fx=[("flash_start", dict(dur=0.25)), ("shake", dict(a=16, dur=0.6)), ("ash", dict(n=200))]),
    dict(t=at("ENT14", 0.3), img=LD("10_The_Skyfall_Isles", "B"), mv=M((1.12, 1.24), (0, 0, 0, 0), (0, 0), 0.2),
         fx=[("dust_rise", dict(color=WG))]),
    dict(t=at("ENT14", 0.6), img=LD("02_Kindle", "B"), mv=M((1.10, 1.22), (0, 0, 0.02, 0), (0, 0), 0.25),
         fx=[("sparks", dict(x=0.62, y=0.75)), ("embers", dict(x=0.62, y=0.75, spread=0.12))]),
    dict(t=at("ENT15", 0, -0.1), img=LD("11_The_Endless_Descent", "B"), mv=M((1.04, 1.20), (0, 0, 0, 0), (0, 0), 0.25),
         fx=[("motes", dict(color=AMBER))], trans="fade"),
    # the regions: fast cuts
    dict(t=at("ENT16", 0, -0.1), img=LD("03_Old_Babel", "A"), mv=M((1.12, 1.16), (0.05, 0, -0.04, 0), (-0.09, 0), 0.1),
         fx=[("embers", dict(x=0.25, y=0.95, spread=0.2))], card="oldbabel", trans="flash"),
    dict(t=at("ENT17", 0, -0.1), img=LD("05_The_Rootwild", "A"), mv=M((1.06, 1.18), (0, 0.03, 0, -0.03), (0, 0.06), 0.2),
         fx=[("fireflies", {})], card="rootwild"),
    dict(t=at("ENT18", 0, -0.1), img=LD("06_The_Drowned_Coast", "B"), mv=M((1.06, 1.18), (0, 0, 0, 0), (0, 0), 0.22),
         fx=[("rain", {})], card="coast"),
    dict(t=at("ENT19", 0, -0.1), img=LD("04_The_Underway", "A"), mv=M((1.04, 1.32), (0, 0, 0, 0), (0, 0), 0.4, "in"),
         fx=[("motes", dict(color=(200, 190, 170))), ("flicker", dict(rate=0.6))], card="underway"),
    dict(t=at("ENT20", 0, -0.1), img=LD("07_The_Glasslands", "A"), mv=M((1.14, 1.16), (-0.04, 0, 0.04, 0), (0.08, 0), 0.1),
         fx=[("glassrain", {})], card="glass"),
    dict(t=at("ENT21", 0, -0.1), img=LD("08_The_Frostbound_Reach", "A"), mv=M((1.06, 1.18), (0, 0.03, 0, 0), (0, 0.05), 0.18),
         fx=[("snow", {}), ("aurora", {})], card="frost"),
    dict(t=at("ENT22", 0, -0.15), img=LD("09_The_Wound", "A"), mv=M((1.04, 1.22), (0, 0, 0, 0.02), (0, 0), 0.3),
         fx=[("pulse", {}), ("sparks_rise", {}), ("shake", dict(a=3, dur=99))], card="wound", trans="flash"),
    dict(t=at("ENT23", 0, -0.05), img=LD("09_The_Wound", "B"), mv=M((1.25, 1.35), (0, 0, 0, 0), (0, 0), 0.2),
         fx=[("pulse", {}), ("shake", dict(a=12, dur=0.6)), ("flash_start", dict(dur=0.2))]),
    dict(t=at("ENT24", 0, -0.1), img=LD("10_The_Skyfall_Isles", "A"), mv=M((1.08, 1.18), (0, -0.04, 0, 0.04), (0, -0.07), 0.15),
         fx=[("dust_rise", dict(color=(220, 220, 230)))], card="isles"),
    dict(t=at("ENT25", 0, -0.1), img=LD("11_The_Endless_Descent", "A"), mv=M((1.04, 1.55), (0, 0, 0, 0), (0, 0), 0.5, "in"),
         fx=[("motes", dict(color=(220, 200, 160)))], card="descent"),
    dict(t=at("ENT26", 0, -0.1), img=LD("12_Starfall_Rifts", "B"), mv=M((1.18, 1.06), (0, 0, 0, 0), (0, 0), 0.25),
         fx=[("rift", {}), ("shake", dict(a=8, dur=0.5)), ("flash_start", dict(dur=0.3))], card="rifts"),
    dict(t=at("ENT27", 0, -0.15), img=LD("12_Starfall_Rifts", "A"), mv=M((1.06, 1.16), (0, 0, 0, 0), (0, 0), 0.2),
         fx=[("motes", dict(color=WG))], trans="fade"),
    dict(t=at("ENT27", 0.62), img=LD("03_Old_Babel", "B"), mv=M((1.10, 1.20), (0.02, 0, -0.02, 0), (-0.05, 0), 0.15),
         fx=[("embers", dict(x=0.55, y=0.8, spread=0.1))]),
    dict(t=at("ENT28", 0, -0.2), img=LD("06_The_Drowned_Coast", "A"), mv=M((1.04, 1.12), (0, 0, 0, 0), (0, 0.02), 0.12, "inout"),
         fx=[("snow", dict(n=60, slow=True, color=(190, 190, 195)))], trans="fade"),
    dict(t=at("ENT29", 0, -0.2), img=KEYART, mv=M((1.12, 1.24), (0, 0.10, 0, 0.12), (0, 0.03), 0.1),
         fx=[("meteors", dict(n=14, t0=0.0, dur=2.2, seed=9, big=True)), ("flash_start", dict(dur=0.3))], trans="flash"),
    dict(t=at("ENT30", 0, -0.1), img=R + "Story/EntranceScene/Frames/Entrance_Cab.png", mv=M((1.06, 1.22), (0.04, 0, 0.09, 0.02), (0, 0), 0.25),
         fx=[("ash", dict(n=60))], trans="fade"),
    dict(t=at("ENT31", 0, -0.05), img=None, fx=[]),
    dict(t=TITLE_AT, img="TITLE", fx=[("shake", dict(a=14, dur=0.7)), ("flash_start", dict(dur=0.45))]),
]
for i, s_ in enumerate(SHOTS):
    s_["t1"] = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else TOTAL
    s_.setdefault("fx", [])
    s_.setdefault("trans", "cut")

# ------------------------------------------------------------------------------------------------ assets
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
U = (XX + 0.5) / W - 0.5
V = (YY + 0.5) / H - 0.5
IMG, DEP = {}, {}


def load(path):
    if path in IMG:
        return IMG[path], DEP[path]
    im = cv2.cvtColor(cv2.imread(path, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
    scale = min(1.0, W * 1.6 / im.shape[1])
    if abs(scale - 1) > 0.01:
        im = cv2.resize(im, (int(im.shape[1] * scale), int(im.shape[0] * scale)), interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_CUBIC)
    name = os.path.basename(path)[:-4]
    if os.path.exists(DEPTH + name + ".npy"):
        d = np.load(DEPTH + name + ".npy")
    else:
        d = np.full((540, 960), 0.5, np.float32)
    d = cv2.resize(d, (960, 540), interpolation=cv2.INTER_LINEAR)
    d = cv2.dilate(d, np.ones((5, 5), np.uint8))          # push foreground edges out (fewer halos)
    d = cv2.GaussianBlur(d, (0, 0), 4)
    IMG[path], DEP[path] = im, d.astype(np.float32)
    return IMG[path], DEP[path]


def ease(u, kind):
    u = min(1.0, max(0.0, u))
    if kind == "in":
        return u * u
    if kind == "inout":
        return 0.5 - 0.5 * math.cos(math.pi * u)
    return 1 - (1 - u) ** 2


def warp(path, mv, u):
    im, dep = load(path)
    e = ease(u, mv["ease"])
    s = mv["s"][0] + (mv["s"][1] - mv["s"][0]) * e
    ox = mv["o"][0] + (mv["o"][2] - mv["o"][0]) * e
    oy = mv["o"][1] + (mv["o"][3] - mv["o"][1]) * e
    px, py = mv["p"][0] * e, mv["p"][1] * e
    kz = mv["kz"] * e
    Hs, Ws = im.shape[:2]
    u0 = U / s - ox
    v0 = V / s - oy
    for _ in range(2):
        d = cv2.remap(dep, ((u0 + 0.5) * 960 - 0.5).astype(np.float32), ((v0 + 0.5) * 540 - 0.5).astype(np.float32),
                      cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) - 0.5
        z = s * (1 + kz * d)
        u0 = U / z - ox - px * d
        v0 = V / z - oy - py * d
    out = cv2.remap(im, ((u0 + 0.5) * Ws - 0.5).astype(np.float32), ((v0 + 0.5) * Hs - 0.5).astype(np.float32),
                    cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return out.astype(np.float32) / 255.0


# ------------------------------------------------------------------------------------------------ text
def font(name, size, wght=None):
    f = ImageFont.truetype(FONTS + name, max(8, int(size)))
    if wght:
        try:
            f.set_variation_by_axes([wght])
        except Exception:
            pass
    return f


def f_ui(size, bold=True):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), max(8, int(size)))


def rgba_layer(im, x, y):
    a = np.asarray(im, dtype=np.float32) / 255.0
    return (int(x), int(y), a[..., :3], a[..., 3])


def comp(base, layer, op, dx=0, dy=0):
    if op <= 0.003:
        return
    x0, y0, rgb, al = layer
    x0, y0 = x0 + int(dx), y0 + int(dy)
    h, w = al.shape
    xa, ya = max(0, x0), max(0, y0)
    xb, yb = min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb:
        return
    rgb_, al_ = rgb[ya - y0: yb - y0, xa - x0: xb - x0], al[ya - y0: yb - y0, xa - x0: xb - x0] * op
    reg = base[ya:yb, xa:xb]
    reg *= (1 - al_[..., None])
    reg += rgb_ * al_[..., None]


F_SUB = font("CormorantGaramond-Italic[wght].ttf", 40 * K, 500)
SUBS = {}
for lid, l in LINES.items():
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    words_, rows, line = l["text"].split(), [], ""
    for w_ in words_:
        t = (line + " " + w_).strip()
        if d.textlength(t, font=F_SUB) > 1500 * K and line:
            rows.append(line)
            line = w_
        else:
            line = t
    rows.append(line)
    lh = 46 * K
    wmax = max(d.textlength(r, font=F_SUB) for r in rows)
    im = Image.new("RGBA", (int(wmax + 20), int(lh * len(rows) + 16)), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    for i, r in enumerate(rows):
        dd.text(((wmax - dd.textlength(r, font=F_SUB)) / 2 + 10, 4 + i * lh), r, font=F_SUB, fill=BONE + (255,))
    SUBS[lid] = rgba_layer(im, (W - im.width) / 2, H - BAR + (BAR - im.height) / 2)

F_CARD = font("Cinzel[wght].ttf", 46 * K, 600)
CARDS = {}
for b in BEATS:
    if not b.get("card"):
        continue
    name, band, pvp = b["card"]
    im = Image.new("RGBA", (int(1100 * K), int(140 * K)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((2, 2), " ".join(name).replace("   ", "     "), font=F_CARD, fill=(0, 0, 0, 220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6 * K)))
    d.text((0, 0), " ".join(name).replace("   ", "     "), font=F_CARD, fill=BONE + (255,))
    ry = int(74 * K)
    for i in range(int(560 * K)):
        d.point((i, ry), fill=BONE + (int(230 * (1 - i / (560 * K))),))
    fb, fp = f_ui(19 * K, False), f_ui(16 * K)
    pc = PVP_COLORS.get(pvp, AMBER)
    wb, wp = d.textlength(band, font=fb), d.textlength(pvp, font=fp) + 26 * K
    yy = ry + 16 * K
    d.text((0, yy), band, font=fb, fill=BONE + (255,))
    px_ = wb + 16 * K
    d.rounded_rectangle((px_, yy - 2 * K, px_ + wp, yy + 26 * K), radius=int(14 * K), fill=(0, 0, 0, 170), outline=pc + (255,), width=max(1, int(1.5 * K)))
    d.text((px_ + 13 * K, yy + 2 * K), pvp, font=fp, fill=pc + (255,))
    CARDS[b["key"]] = rgba_layer(im, 110 * K, BAR + 54 * K)

logo = Image.open(R + "UI/LoadingScreen/Loading_Logo.png").convert("RGBA")
LOGO_W = int(1100 * K)
LOGO = logo.resize((LOGO_W, int(LOGO_W * logo.height / logo.width)), Image.LANCZOS)
F_TAG = font("CormorantGaramond-Italic[wght].ttf", 38 * K, 500)
tag = "The stars fell. You woke up. Remember them."
d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
timg = Image.new("RGBA", (int(d.textlength(tag, font=F_TAG) + 20), int(60 * K)), (0, 0, 0, 0))
ImageDraw.Draw(timg).text((10, 6), tag, font=F_TAG, fill=BONE + (255,))
TAG = rgba_layer(timg, (W - timg.width) / 2, H * 0.62)

STAR = Image.open(R + "UI/LoadingScreen/Loading_Star.png").convert("RGBA")


def star_sprite(col, size):
    st = STAR.resize((size, size), Image.LANCZOS)
    r_, g_, b_, a_ = st.split()
    lum = Image.merge("RGB", (r_, g_, b_)).convert("L")
    return Image.merge("RGBA", tuple(lum.point(lambda v, cc=cc: int(v / 255 * cc)) for cc in col) + (a_,))


GSTAR = {k: star_sprite(c, int(150 * K)) for k, _, c in GRADES if k != "Void"}
F_GL = f_ui(20 * K)
GLABEL = {}
for k, label, c in GRADES:
    t = " ".join(label)
    im = Image.new("RGBA", (int(d.textlength(t, font=F_GL) + 20), int(34 * K)), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 4), t, font=F_GL, fill=(BONE if k == "Void" else c) + (255,))
    GLABEL[k] = im

# ------------------------------------------------------------------------------------------------ effects
VIGNETTE = (1 - 0.55 * np.clip((U ** 2 + V ** 2 * 0.8) / 0.33, 0, 1) ** 1.6).astype(np.float32)[..., None]
rngg = np.random.default_rng(4)
GRAIN = [cv2.GaussianBlur(rngg.standard_normal((H, W)).astype(np.float32), (0, 0), 0.7)[..., None] * 0.018 for _ in range(6)]


def add_glow(base, layer, sigma=6 * K, gain=1.4):
    """Additive light with a soft halo; layer is HxWx3 float."""
    small = cv2.resize(layer, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    halo = cv2.resize(cv2.GaussianBlur(small, (0, 0), sigma / 4 * 3), (W, H), interpolation=cv2.INTER_LINEAR)
    base += layer + halo * gain
    return base


def meteors(base, lt, n=1, t0=0.0, dur=2.0, seed=1, big=False):
    r = np.random.default_rng(seed)
    lay = np.zeros((H, W, 3), np.float32)
    drew = False
    for i in range(n):
        st = t0 + (i / max(1, n)) * dur * 0.75 + r.uniform(0, 0.25)
        life = r.uniform(0.7, 1.2) * (0.8 if big else 1.0)
        x0, y0 = r.uniform(-0.1, 0.75) * W, r.uniform(-0.05, 0.25) * H
        ang = math.radians(r.uniform(22, 38))
        speed = r.uniform(0.9, 1.4) * W
        u = (lt - st) / life
        if not 0 <= u <= 1.15:
            continue
        hx, hy = x0 + math.cos(ang) * speed * u * life, y0 + math.sin(ang) * speed * u * life
        L = (0.22 if big else 0.16) * W * min(1, u * 4)
        fade = min(1.0, (1.15 - u) / 0.3)
        col = np.array(WG if r.random() < 0.7 else (220, 232, 255), np.float32) / 255
        for k_ in range(10):
            a = k_ / 10
            x1, y1 = hx - math.cos(ang) * L * a, hy - math.sin(ang) * L * a
            x2, y2 = hx - math.cos(ang) * L * (a + 0.1), hy - math.sin(ang) * L * (a + 0.1)
            c = tuple(float(v) * (1 - a) ** 1.5 * fade * (1.6 if big else 1.2) for v in col)
            cv2.line(lay, (int(x1), int(y1)), (int(x2), int(y2)), c, max(1, int((3 if big else 2) * K * (1 - a * 0.6))), cv2.LINE_AA)
        cv2.circle(lay, (int(hx), int(hy)), max(2, int(4 * K)), tuple(float(v) * 2.0 * fade for v in col), -1, cv2.LINE_AA)
        drew = True
    if drew:
        add_glow(base, lay, 10 * K, 1.6)


class Particles:
    def __init__(self, kind, n, seed, **kw):
        r = np.random.default_rng(seed)
        self.kind, self.kw = kind, kw
        self.x = r.uniform(0, 1, n)
        self.y = r.uniform(0, 1, n)
        self.sz = r.uniform(0.6, 1.6, n)
        self.ph = r.uniform(0, 6.28, n)
        self.sp = r.uniform(0.6, 1.4, n)

    def draw(self, base, lt):
        k, kw = self.kind, self.kw
        lay = np.zeros((H, W, 3), np.float32)
        if k == "ash":
            x = (self.x + 0.02 * lt * self.sp + 0.01 * np.sin(lt * 0.8 + self.ph)) % 1
            y = (self.y + 0.035 * lt * self.sp) % 1
            for xi, yi, s_ in zip(x, y, self.sz):
                cv2.circle(lay, (int(xi * W), int(yi * H)), max(1, int(1.6 * K * s_)), (0.55, 0.55, 0.56), -1, cv2.LINE_AA)
            base += cv2.GaussianBlur(lay, (0, 0), 0.8) * 0.5
            return
        if k == "embers":
            cx, cy, spread = kw.get("x", 0.5), kw.get("y", 0.9), kw.get("spread", 0.1)
            age = (lt * 0.25 * self.sp + self.ph / 6.28) % 1
            x = cx + (self.x - 0.5) * spread * 2 + 0.03 * np.sin(lt * 2 + self.ph) * age
            y = cy - age * 0.45
            for xi, yi, a, s_ in zip(x, y, age, self.sz):
                c = (1.0 * (1 - a), 0.55 * (1 - a), 0.15 * (1 - a))
                cv2.circle(lay, (int(xi * W), int(yi * H)), max(1, int(2.2 * K * s_)), c, -1, cv2.LINE_AA)
            add_glow(base, lay * 1.4, 5 * K, 1.2)
            return
        if k in ("snow",):
            slow = kw.get("slow", False)
            col = np.array(kw.get("color", (235, 238, 245)), np.float32) / 255
            x = (self.x + 0.015 * np.sin(lt * 0.9 + self.ph) + 0.01 * lt) % 1
            y = (self.y + (0.03 if slow else 0.08) * lt * self.sp) % 1
            for xi, yi, s_ in zip(x, y, self.sz):
                cv2.circle(lay, (int(xi * W), int(yi * H)), max(1, int(2.4 * K * s_)), tuple(float(c) for c in col), -1, cv2.LINE_AA)
            base += cv2.GaussianBlur(lay, (0, 0), 1.0) * 0.75
            return
        if k in ("rain", "glassrain"):
            glass = k == "glassrain"
            ang = 0.18
            y = (self.y + (0.9 if not glass else 0.7) * lt * self.sp) % 1
            x = (self.x + y * ang) % 1
            L = (0.05 if not glass else 0.035) * H
            for xi, yi, s_, ph in zip(x, y, self.sz, self.ph):
                b_ = 0.35 if not glass else (0.5 + 0.5 * math.sin(lt * 12 + ph * 3)) * 0.9
                c = (b_ * 0.8, b_ * 0.85, b_ * 0.95)
                p1 = (int(xi * W), int(yi * H))
                p2 = (int(xi * W - ang * L), int(yi * H - L))
                cv2.line(lay, p1, p2, c, max(1, int(1.2 * K)), cv2.LINE_AA)
            if glass:
                add_glow(base, lay, 4 * K, 0.8)
            else:
                base += lay * 0.6
            return
        if k == "fireflies":
            x = (self.x + 0.02 * np.sin(lt * 0.5 * self.sp + self.ph)) % 1
            y = 0.35 + self.y * 0.6 + 0.02 * np.cos(lt * 0.7 * self.sp + self.ph)
            bl = np.clip(np.sin(lt * 2.2 * self.sp + self.ph * 2), 0, 1) ** 2
            for xi, yi, b_, s_ in zip(x, y, bl, self.sz):
                cv2.circle(lay, (int(xi * W), int(yi * H)), max(1, int(2.5 * K * s_)), (1.0 * b_, 0.75 * b_, 0.35 * b_), -1, cv2.LINE_AA)
            add_glow(base, lay * 1.5, 7 * K, 1.4)
            return
        if k in ("motes", "dust_rise", "sparks_rise"):
            col = np.array(kw.get("color", WG), np.float32) / 255
            rise = {"motes": 0.012, "dust_rise": 0.06, "sparks_rise": 0.12}[k]
            x = (self.x + 0.01 * np.sin(lt * 0.6 + self.ph)) % 1
            y = (self.y - rise * lt * self.sp) % 1
            tw = 0.5 + 0.5 * np.sin(lt * 3 * self.sp + self.ph)
            if k == "sparks_rise":
                col = np.array((1.0, 0.85, 0.55), np.float32)
            for xi, yi, b_, s_ in zip(x, y, tw, self.sz):
                cv2.circle(lay, (int(xi * W), int(yi * H)), max(1, int(1.8 * K * s_)), tuple(float(c * b_) for c in col), -1, cv2.LINE_AA)
            add_glow(base, lay * 1.3, 5 * K, 1.0)
            return


PCACHE = {}


def particles(base, kind, lt, key, **kw):
    n = kw.pop("n", {"ash": 120, "embers": 70, "snow": 220, "rain": 260, "glassrain": 140, "fireflies": 45,
                     "motes": 90, "dust_rise": 120, "sparks_rise": 110}[kind])
    pk = (key, kind)
    if pk not in PCACHE:
        PCACHE[pk] = Particles(kind, n, hash(pk) % 10000, **kw)
    PCACHE[pk].draw(base, lt)


def sparks(base, lt, x=0.5, y=0.6, seed=7):
    r = np.random.default_rng(seed)
    lay = np.zeros((H, W, 3), np.float32)
    for i in range(70):
        st = r.uniform(0, 1.2)
        u = (lt - st) / 0.9
        if not 0 <= u <= 1:
            continue
        ang = r.uniform(-math.pi, 0)
        sp = r.uniform(0.15, 0.4) * W
        px_ = x * W + math.cos(ang) * sp * u
        py_ = y * H + math.sin(ang) * sp * u + 0.25 * H * u * u
        c = (1.0 * (1 - u), 0.7 * (1 - u), 0.3 * (1 - u))
        cv2.circle(lay, (int(px_), int(py_)), max(1, int(2.2 * K)), c, -1, cv2.LINE_AA)
    add_glow(base, lay * 1.6, 5 * K, 1.3)


def beam(base, lt, x=0.5):
    grow = min(1.0, lt / 0.6)
    fade = min(1.0, max(0.0, 1.2 - lt * 0.25))
    prof = np.exp(-((U + 0.5 - x) / (0.035 + 0.02 * grow)) ** 2)
    vert = np.clip((V + 0.5) / max(0.01, grow), 0, 1) ** 0.3
    lay = (prof * vert * 0.9 * fade)[..., None] * (np.array(WG, np.float32) / 255)
    add_glow(base, lay.astype(np.float32), 18 * K, 1.2)


def draw_grades(base, t):
    gap = 340 * K
    cx0, cy = W / 2 - gap * 1.5, H * 0.46
    for i, (k, label, col) in enumerate(GRADES):
        lid = ("ENT08", "ENT09", "ENT10", "ENT11")[i]
        st = at(lid, 0, 0.1)
        if t < st:
            continue
        u = t - st
        cx = cx0 + gap * i
        pop = 1 + 0.6 * math.exp(-u * 7)
        if k == "Void":
            lay = np.zeros((H, W, 3), np.float32)
            r_ = int(40 * K * pop)
            cv2.circle(base, (int(cx), int(cy)), r_, (0, 0, 0), -1, cv2.LINE_AA)
            cv2.circle(lay, (int(cx), int(cy)), r_, (1, 1, 1), max(1, int(2 * K)), cv2.LINE_AA)
            ring = int(r_ + 140 * K * max(0, 1 - u * 1.2))
            if u < 0.8:
                cv2.circle(lay, (int(cx), int(cy)), ring, (0.5, 0.5, 0.5), max(1, int(1.5 * K)), cv2.LINE_AA)
            add_glow(base, lay, 3 * K, 0.6)
        else:
            c = np.array(col, np.float32) / 255
            lay = np.zeros((H, W, 3), np.float32)
            cv2.circle(lay, (int(cx), int(cy)), int(60 * K * pop), tuple(float(v * 0.5) for v in c), -1, cv2.LINE_AA)
            ring = int(60 * K + 220 * K * min(1, u * 1.5))
            if u < 0.7:
                cv2.circle(lay, (int(cx), int(cy)), ring, tuple(float(v * (0.7 - u)) for v in c), max(1, int(3 * K)), cv2.LINE_AA)
            add_glow(base, cv2.GaussianBlur(lay, (0, 0), 14 * K), 30 * K, 1.0 + 1.5 * math.exp(-u * 4))
            sp = GSTAR[k]
            s_ = int(sp.width * pop)
            spr = sp.resize((s_, s_), Image.LANCZOS)
            comp(base, rgba_layer(spr, cx - s_ / 2, cy - s_ / 2), 1.0)
        gl = GLABEL[k]
        comp(base, rgba_layer(gl, cx - gl.width / 2, cy + 120 * K), min(1, u * 2))


# ------------------------------------------------------------------------------------------------ frame
def shot_at(t):
    for i, s_ in enumerate(SHOTS):
        if s_["t"] <= t < s_["t1"]:
            return i
    return len(SHOTS) - 1


def render_shot(i, t):
    s_ = SHOTS[i]
    lt = t - s_["t"]
    dur = s_["t1"] - s_["t"]
    img = s_["img"]
    if img is None:
        base = np.zeros((H, W, 3), np.float32)
    elif img == "GRADES":
        base = np.zeros((H, W, 3), np.float32)
        draw_grades(base, t)
    elif img == "TITLE":
        base = np.zeros((H, W, 3), np.float32)
        u = lt
        sc = 1 + 0.22 * math.exp(-u * 9)
        lw = int(LOGO.width * sc)
        lg = LOGO.resize((lw, int(LOGO.height * sc)), Image.LANCZOS)
        lay = np.zeros((H, W, 3), np.float32)
        cv2.ellipse(lay, (W // 2, int(H * 0.47)), (int(520 * K), int(110 * K)), 0, 0, 360, (0.35, 0.3, 0.2), -1)
        add_glow(base, cv2.GaussianBlur(lay, (0, 0), 60 * K), 40 * K, 0.8 * (0.6 + 0.4 * math.exp(-u * 2)))
        comp(base, rgba_layer(lg, (W - lw) / 2, H * 0.47 - lg.height / 2), 1.0)
        comp(base, TAG, min(1, max(0, (u - 1.0) / 0.8)))
        meteors(base, lt, n=3, t0=1.4, dur=3.0, seed=21)
    else:
        base = warp(img, s_["mv"], lt / max(0.1, dur))
        base = np.clip((base - 0.015) * 1.1, 0, 1)
    shake = (0.0, 0.0)
    for name, kw in s_["fx"]:
        kw = dict(kw)
        if name == "meteors":
            meteors(base, lt, **kw)
        elif name in ("ash", "embers", "snow", "rain", "glassrain", "fireflies", "motes", "dust_rise", "sparks_rise"):
            particles(base, name, lt, i, **kw)
        elif name == "sparks":
            sparks(base, lt, kw.get("x", 0.5), kw.get("y", 0.6), seed=i)
        elif name == "beam":
            beam(base, lt, kw.get("x", 0.5))
        elif name == "pulse":
            base *= 1 + 0.18 * (0.5 + 0.5 * math.sin(lt * 5.5))
        elif name == "aurora":
            band = np.exp(-((V + 0.32) / 0.12) ** 2) * (0.5 + 0.5 * np.sin(U * 9 + lt * 1.3))
            base += (band * 0.10)[..., None] * np.array((0.3, 1.0, 0.7), np.float32)
        elif name == "flicker":
            rate = kw.get("rate", 1.0)
            n_ = math.sin(lt * 23.0) * math.sin(lt * 7.3 + 1.0)
            if n_ > 0.75 / rate:
                base *= 0.55
        elif name == "rift":
            pul = max(0.0, math.sin(lt * 6.0)) ** 6
            base += pul * 0.35
        elif name == "flash_start":
            a = max(0.0, 1 - lt / kw["dur"])
            base += a * 0.9
        elif name == "flash_end":
            a = max(0.0, 1 - (dur - lt) / kw["dur"])
            base += a * a * 1.2
        elif name == "shake":
            amp = kw["a"] * K * max(0.0, 1 - lt / kw["dur"]) if kw["dur"] < 50 else kw["a"] * K
            rr = np.random.default_rng(int(t * FPS) * 7 + i)
            shake = (shake[0] + rr.uniform(-amp, amp), shake[1] + rr.uniform(-amp, amp))
    return base, shake, lt


def render_frame(t):
    i = shot_at(t)
    base, shake, lt = render_shot(i, t)
    s_ = SHOTS[i]
    # transitions in
    if s_["trans"] == "fade" and i > 0 and lt < 0.45:
        prev, _, _ = render_shot(i - 1, t)
        a = lt / 0.45
        base = base * a + prev * (1 - a)
    elif s_["trans"] == "flash" and lt < 0.3:
        base = base + (1 - lt / 0.3) ** 2 * 1.0
    if shake != (0.0, 0.0):
        Mx = np.float32([[1, 0, shake[0]], [0, 1, shake[1]]])
        base = cv2.warpAffine(base, Mx, (W, H), borderMode=cv2.BORDER_REFLECT)
    # bloom, vignette, grain
    small = cv2.resize(base, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bright = np.clip(small - 0.62, 0, None)
    base += cv2.resize(cv2.GaussianBlur(bright, (0, 0), 6), (W, H)) * 0.7
    base = base * VIGNETTE + GRAIN[int(t * FPS) % len(GRAIN)]
    # region card
    if s_.get("card") and s_["card"] in CARDS:
        a = min(1, lt / 0.4) * min(1, max(0, (s_["t1"] - t) / 0.3))
        comp(base, CARDS[s_["card"]], a, dx=-40 * K * (1 - min(1, lt / 0.4)) ** 2)
    # letterbox + subtitles
    base[:BAR] = 0
    base[H - BAR:] = 0
    for lid, (a0, z0) in CUE.items():
        a0, z0 = S0 + a0, S0 + z0
        if a0 - 0.1 <= t <= z0 + 0.3:
            comp(base, SUBS[lid], min(1, (t - a0 + 0.1) / 0.25) * min(1, (z0 + 0.3 - t) / 0.3))
    # global fade in / out
    if t < 0.4:
        base *= t / 0.4
    if t > TOTAL - 1.2:
        base *= max(0, (TOTAL - t) / 1.2)
    return base


if "--frames" in sys.argv:
    for T in map(float, sys.argv[sys.argv.index("--frames") + 1].split(",")):
        fr = render_frame(T)
        Image.fromarray((np.clip(fr, 0, 1) * 255 + 0.5).astype(np.uint8)).save(SCR + "tr_%06.1f.jpg" % T, quality=90)
    print("total %.1f s; title at %.1f" % (TOTAL, TITLE_AT))
    sys.exit(0)

# ------------------------------------------------------------------------------------------------ audio
ASR_ = 48000
N = int((TOTAL + 1) * ASR_)
tt = np.arange(N) / ASR_


def load_mono(path, sr_to):
    x, sr = sf.read(path, dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    if sr != sr_to:
        from scipy.signal import resample_poly
        g = math.gcd(sr, sr_to)
        x = resample_poly(x, sr_to // g, sr // g).astype(np.float32)
    return x


from scipy.signal import lfilter, butter, sosfilt
voice = np.zeros(N, np.float32)
nar = load_mono(ET.VO_DIR + "Narration_Full.ogg", ASR_)
i0 = int(S0 * ASR_)
voice[i0:i0 + len(nar)] = nar[: N - i0]

music = np.zeros(N, np.float32)
score_path = D + "Music/AFTERSKY_Entrance_Score.wav"
if os.path.exists(score_path):
    sc = load_mono(score_path, ASR_)
    sc = sc[: N]
    music[: len(sc)] = sc
    # end on the title: the score's tail fades out over the last seconds
    env = np.ones(N, np.float32)
    fo0 = int((TOTAL - 2.5) * ASR_)
    env[fo0:] = np.linspace(1, 0, N - fo0)
    music *= env
    music /= max(1e-6, np.abs(music).max())
# duck the music under the voice (gently: it's a trailer, the score stays present)
venv = lfilter([0.002], [1, -0.998], np.abs(voice))
duck = 1 - 0.38 * np.clip(venv / 0.04, 0, 1)
music_l = music * duck * 0.62
# a little width for the score
dl = int(0.011 * ASR_)
mL = music_l
mR = np.concatenate([np.zeros(dl, np.float32), music_l[:-dl]])

# a few impacts only (no sounds on every line)
sfx = np.zeros(N, np.float32)


def boom(t0, gain=0.8, low=45):
    n = int(2.6 * ASR_)
    x = np.arange(n) / ASR_
    body = np.sin(2 * np.pi * (low + 40 * np.exp(-x * 9)) * x) * np.exp(-x * 2.2)
    nz = sosfilt(butter(2, 900, "low", fs=ASR_, output="sos"), np.random.default_rng(int(t0 * 10)).standard_normal(n)) * np.exp(-x * 6) * 0.6
    s = (body + nz) * np.clip(x / 0.004, 0, 1)
    i = int(t0 * ASR_)
    sfx[i:i + n] += (s[: N - i] * gain).astype(np.float32)


def riser(t_end, length=2.2, gain=0.35):
    n = int(length * ASR_)
    x = np.arange(n) / ASR_
    nz = np.random.default_rng(5).standard_normal(n)
    nz = sosfilt(butter(2, [400, 6000], "band", fs=ASR_, output="sos"), nz)
    s = nz * (x / length) ** 2.5
    i = int((t_end - length) * ASR_)
    sfx[i:i + n] += (s[: N - i] * gain).astype(np.float32)


boom(at("ENT03", 1.0, 0.42), 0.75)       # the stars fall
boom(at("ENT14"), 0.55, 55)              # "Break them."
boom(at("ENT23", 0, -0.05), 0.5, 40)     # "There are no rules there."
riser(TITLE_AT, 2.4, 0.3)
boom(TITLE_AT, 1.0, 38)                  # the title

L_ = voice * 0.92 + mL + sfx
R_ = voice * 0.92 + mR + sfx
mix = np.stack([L_, R_], 1)
mix = np.tanh(mix * 1.15) / np.tanh(1.15) * 0.95
TMPA = SCR + "trailer_audio.wav"
sf.write(TMPA, mix, ASR_)

# ------------------------------------------------------------------------------------------------ encode
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
       "-i", TMPA, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-tune", "film",
       "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for n in range(NF):
    fr = render_frame(n / FPS)
    p.stdin.write((np.clip(fr, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
    if n % (FPS * 15) == 0:
        print("frame %d / %d" % (n, NF), flush=True)
p.stdin.close()
p.wait()
print("wrote", OUT, "%.1f s" % TOTAL)
