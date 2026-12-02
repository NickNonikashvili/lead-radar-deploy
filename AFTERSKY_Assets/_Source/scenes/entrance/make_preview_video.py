"""Preview video of the entrance scene: the same plates, pans, cards, grade lights and subtitle timings the
Luau player uses (Full cut), with placeholder sound (wind, heartbeat, truck horn, chimes). No voice yet.
    python3 _Source/scenes/entrance/make_preview_video.py [short] [--res 1280x720]
Writes Story/EntranceScene/AFTERSKY_Entrance_Preview.mp4 (or _Short.mp4)."""
import os, sys, math, wave, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from entrance_script import BEATS, GRADES, PVP_COLORS
import entrance_timeline as ET
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CUT = "Short" if "short" in sys.argv else "Full"
W, H = 1280, 720
if "--res" in sys.argv:
    W, H = map(int, sys.argv[sys.argv.index("--res") + 1].split("x"))
FPS = 24
k = W / 1920
ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
D = ROOT + "Story/EntranceScene/"
FONTS = ROOT + "_Source/scenes/map/fonts/"
OUT = D + ("AFTERSKY_Entrance_Preview.mp4" if CUT == "Full" else "AFTERSKY_Entrance_Preview_Short.mp4")
TMP = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/preview_audio.wav"
BONE, DIM, WG = (232, 226, 212), (170, 164, 152), (255, 241, 193)

# same timing model as EntranceScene.lua / make_entrance.py (real voice-line lengths)
FADE_IN, LEAD_IN, GAP, SUB_OUT, CROSS = ET.FADE_IN, ET.LEAD_IN, ET.GAP, ET.SUB_OUT, 1.4
VOICED = ET.apply_durations()
SUB_FADE_IN = 0.45
TITLE_END = 3.0           # preview title card
HEARTS = (3.6, 4.5)       # the loading screen's two heartbeats
HORN = 5.4
S0 = 7.4                  # scene starts (horn still dying away)

TL, SCENE_END = ET.timeline(CUT)
FADE_OUT_AT = SCENE_END          # Luau: tween fader to black 0.25 s, wait 1 s
END_CARD = (S0 + SCENE_END + 1.4, S0 + SCENE_END + 6.4)
TOTAL = END_CARD[1] + 0.6
NF = int(TOTAL * FPS)


def font(name, size, wght=None):
    f = ImageFont.truetype(FONTS + name, max(8, int(size)))
    if wght:
        try:
            f.set_variation_by_axes([wght])
        except Exception:
            pass
    return f


f_sub = font("CormorantGaramond-Italic[wght].ttf", 40 * k, 500)
f_title = font("Cinzel[wght].ttf", 40 * k, 600)


def f_ui(size, bold=True):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), max(8, int(size)))


def to_layer(im, x0, y0):
    a = np.asarray(im, dtype=np.float32) / 255.0
    return (int(x0), int(y0), a[..., :3], a[..., 3])


def comp(base, layer, op):
    if op <= 0.003:
        return
    x0, y0, rgb, al = layer
    h, w = al.shape
    x1, y1 = min(W, x0 + w), min(H, y0 + h)
    if x0 >= W or y0 >= H:
        return
    rgb, al = rgb[: y1 - y0, : x1 - x0], al[: y1 - y0, : x1 - x0] * op
    reg = base[y0:y1, x0:x1]
    reg *= (1 - al[..., None])
    reg += rgb * al[..., None]


def text_layer(lines, fnt, fill, cx=None, x=None, y=0, lh=None, shadow=True, center=True):
    lh = lh or fnt.size * 1.15
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    wmax = max(tmp.textlength(s, font=fnt) for s in lines)
    pad = int(10 * k) + 4
    im = Image.new("RGBA", (int(wmax + pad * 2), int(lh * len(lines) + pad * 2)), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ds = ImageDraw.Draw(sh)
        for i, s in enumerate(lines):
            ox = (wmax - tmp.textlength(s, font=fnt)) / 2 if center else 0
            ds.text((pad + ox, pad + i * lh), s, font=fnt, fill=(0, 0, 0, 200))
        sh = sh.filter(ImageFilter.GaussianBlur(max(1.5, 3 * k)))
        im.alpha_composite(sh)
    d = ImageDraw.Draw(im)
    for i, s in enumerate(lines):
        ox = (wmax - tmp.textlength(s, font=fnt)) / 2 if center else 0
        d.text((pad + ox, pad + i * lh), s, font=fnt, fill=fill + (255,))
    if cx is not None:
        x = cx - im.width / 2
    return to_layer(im, x, y - pad)


def wrap(text, fnt, width):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    out, line = [], ""
    for w_ in text.split():
        t = (line + " " + w_).strip()
        if d.textlength(t, font=fnt) > width and line:
            out.append(line)
            line = w_
        else:
            line = t
    out.append(line)
    return out


# ------------------------------------------------------------------------------------------------ precomputed layers
BAR = int(92 * k)
# shade + letterbox as one alpha mask (multiplies the frame towards black)
ys = np.arange(H, dtype=np.float32)
top = np.clip(1 - ys / (360 * k), 0, 1) * 0.9
bot = np.clip(1 - (H - ys) / (420 * k), 0, 1) * 0.9
shade = np.clip(top + bot, 0, 1)
shade[:BAR] = 1
shade[H - BAR:] = 1
KEEP = (1 - shade)[:, None, None].astype(np.float32)

PLATES = {}
for i, b in enumerate(BEATS):
    if b.get("image"):
        PLATES[b["key"]] = Image.open(D + "Images/Entrance_%02d_%s.jpg" % (i, b["key"])).convert("RGB")


def plate_at(img, s, x, y):
    sw, sh = img.size
    box = ((0.5 - (0.5 + x) / s) * sw, (0.5 - (0.5 + y) / s) * sh, (0.5 + (0.5 - x) / s) * sw, (0.5 + (0.5 - y) / s) * sh)
    return np.asarray(img.transform((W, H), Image.EXTENT, box, Image.BILINEAR), dtype=np.float32) / 255.0


SUBS = {}
for seg in TL:
    for a, z, l in seg["rows"]:
        rows = wrap(l["text"], f_sub, 1300 * k)
        lh = 46 * k
        SUBS[l["id"]] = text_layer(rows, f_sub, BONE, cx=W / 2, y=H - BAR - 34 * k - lh * len(rows), lh=lh)

CARDS = {}
for seg in TL:
    b = seg["b"]
    if not b.get("card"):
        continue
    name, band, pvp = b["card"]
    im = Image.new("RGBA", (int(1000 * k), int(130 * k)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((0, 0), " ".join(name).replace("   ", "     "), font=f_title, fill=BONE + (255,))
    ry = int(66 * k)
    for i in range(int(520 * k)):
        d.point((i, ry), fill=BONE + (int(220 * (1 - i / (520 * k))),))
    fb, fp = f_ui(18 * k, False), f_ui(15 * k)
    pc = PVP_COLORS.get(pvp, (255, 179, 71))
    wb, wp = d.textlength(band, font=fb), d.textlength(pvp, font=fp) + 24 * k
    yy = ry + 14 * k
    d.text((0, yy), band, font=fb, fill=DIM + (255,))
    px = wb + 14 * k
    d.rounded_rectangle((px, yy - 2 * k, px + wp, yy + 24 * k), radius=int(13 * k), fill=(0, 0, 0, 150), outline=pc + (255,),
                        width=max(1, int(k + 0.5)))
    d.text((px + 12 * k, yy + 2 * k), pvp, font=fp, fill=pc + (255,))
    CARDS[b["key"]] = to_layer(im, 110 * k, BAR + 44 * k)

STAR = Image.open(ROOT + "UI/LoadingScreen/Loading_Star.png").convert("RGBA")


def grade_layer(i, key, label, col):
    gap = 310 * k
    cx = W / 2 - gap * 1.5 + gap * i
    cy = H * 0.44 - 40 * k
    size = int(260 * k)
    im = Image.new("RGBA", (size, int(size * 1.2)), (0, 0, 0, 0))
    c = size / 2
    d = ImageDraw.Draw(im)
    if key == "Void":
        r = 32 * k
        d.ellipse((c - r, c - r, c + r, c + r), fill=(0, 0, 0, 255), outline=(255, 255, 255, 255), width=max(1, int(2 * k + 0.5)))
        lc = BONE
    else:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dg = ImageDraw.Draw(g)
        R = 95 * k
        for r in range(int(R), 0, -2):
            dg.ellipse((c - r, c - r, c + r, c + r), fill=col + (int(255 * 0.5 * (1 - r / R) ** 1.6),))
        im.alpha_composite(g)
        st = STAR.resize((int(120 * k), int(120 * k)), Image.LANCZOS)
        r_, g_, b_, a_ = st.split()
        lum = Image.merge("RGB", (r_, g_, b_)).convert("L")
        st = Image.merge("RGBA", tuple(lum.point(lambda v, cc=cc: int(v / 255 * cc)) for cc in col) + (a_,))
        im.alpha_composite(st, (int(c - st.width / 2), int(c - st.height / 2)))
        lc = col
    d = ImageDraw.Draw(im)
    f = f_ui(18 * k)
    t = " ".join(label)
    d.text((c - d.textlength(t, font=f) / 2, c + 104 * k), t, font=f, fill=lc + (255,))
    return to_layer(im, cx - c, cy - c)


GRADE_L = {key: grade_layer(i, key, label, col) for i, (key, label, col) in enumerate(GRADES)}
fh = f_ui(15 * k, False)
SKIP = text_layer(["HOLD  SPACE  TO SKIP"], fh, (150, 146, 138), x=W - 48 * k - ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(
    "HOLD  SPACE  TO SKIP", font=fh) - 14, y=H - 60 * k, shadow=False, center=False)
logo = Image.open(ROOT + "UI/LoadingScreen/Loading_Logo.png").convert("RGBA")
lw = int(700 * k)
logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
TITLE = [to_layer(logo, (W - lw) / 2, H * 0.30),
         text_layer(["ENTRANCE SCENE  ·  PREVIEW"], f_ui(20 * k), BONE, cx=W / 2, y=H * 0.30 + logo.height + 30 * k, shadow=False),
         text_layer(["Generated placeholder voices (an old wizard narrator, and Wren). Placeholder wind, heartbeat, horn and chimes." if VOICED
                     else "Subtitles only: the voice isn't recorded yet. Placeholder wind, heartbeat, horn and chimes."],
                    f_ui(15 * k, False), DIM, cx=W / 2, y=H * 0.30 + logo.height + 72 * k, shadow=False)]
ENDC = text_layer(["The world fades in. The Stray wakes in the cab, and the tutorial voice carries on:",
                   "“I know. The last thing you remember is the light. Everyone remembers the light.”"],
                  font("CormorantGaramond-Italic[wght].ttf", 30 * k, 500), DIM, cx=W / 2, y=H * 0.44, lh=42 * k)


def ramp(t, a, dur):
    return min(1.0, max(0.0, (t - a) / dur)) if dur > 0 else float(t >= a)


def sine_out(u):
    return math.sin(min(1, max(0, u)) * math.pi / 2)


# ------------------------------------------------------------------------------------------------ frames
def render_frame(T):
    base = np.zeros((H, W, 3), np.float32)
    if T < TITLE_END:
        op = min(ramp(T, 0.2, 0.5), 1 - ramp(T, TITLE_END - 0.6, 0.6))
        for L in TITLE:
            comp(base, L, op)
        return base
    if T >= END_CARD[0]:
        op = min(ramp(T, END_CARD[0], 0.8), 1 - ramp(T, END_CARD[1] - 0.8, 0.8))
        comp(base, ENDC, op)
        return base
    t = T - S0
    if t < 0:
        return base
    # plates: the current beat fades in over CROSS while the previous one fades out
    cur_i = None
    for i, seg in enumerate(TL):
        if seg["t0"] <= t:
            cur_i = i
    if cur_i is not None:
        layers = []
        for j in (cur_i - 1, cur_i):
            if j < 0:
                continue
            seg = TL[j]
            b = seg["b"]
            if j == cur_i:
                op = ramp(t, seg["t0"], CROSS)
            else:
                op = 1 - ramp(t, TL[cur_i]["t0"], CROSS)
            if op <= 0 or not b.get("image"):
                continue
            (s0, x0, y0), (s1, x1, y1) = b["pan"]
            u = sine_out((t - seg["t0"]) / (seg["pan_dur"] + CROSS))
            img = plate_at(PLATES[b["key"]], s0 + (s1 - s0) * u, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
            layers.append((img, op))
        for img, op in layers:
            base *= (1 - op)
            base += img * op
        base *= KEEP
        seg = TL[cur_i]
        b = seg["b"]
        # grade lights
        if b.get("special") == "grades":
            out = 1 - ramp(t, seg["t1"], 0.6)
            for a, z, l in seg["rows"]:
                if l.get("grade"):
                    comp(base, GRADE_L[l["grade"]], min(ramp(t, a, 1.0), out))
        # region card
        if b.get("card") and b["key"] in CARDS:
            comp(base, CARDS[b["key"]], min(ramp(t, seg["t0"] + 0.5, 0.9), 1 - ramp(t, seg["t1"], 0.6)))
        # subtitles
        for a, z, l in seg["rows"]:
            if a <= t <= z + SUB_OUT:
                comp(base, SUBS[l["id"]], min(ramp(t, a, SUB_FADE_IN), 1 - ramp(t, z, SUB_OUT)))
    # skip hint
    comp(base, SKIP, 0.65 * ramp(t, 3.0, 0.8) * (1 - ramp(t, FADE_OUT_AT, 0.25)))
    # scene fader: in from black, out to black at the end
    base *= ramp(t, 0, FADE_IN) * (1 - ramp(t, FADE_OUT_AT, 0.25))
    return base


if "--frames" in sys.argv:
    # quick look: --frames t1,t2,... (seconds on the video timeline) -> PNGs in the scratchpad
    for T in map(float, sys.argv[sys.argv.index("--frames") + 1].split(",")):
        fr = render_frame(T)
        Image.fromarray((np.clip(fr, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.dirname(TMP) + "/pv_%06.1f.png" % T)
    print("total %.1f s, scene starts %.1f, beats:" % (TOTAL, S0), [(s_["b"]["key"], round(S0 + s_["t0"], 1)) for s_ in TL])
    sys.exit(0)

# ------------------------------------------------------------------------------------------------ placeholder audio
SR = 44100
N = int(TOTAL * SR) + SR
rng = np.random.default_rng(7)
tt = np.arange(N) / SR
mixL = np.zeros(N, np.float32)
mixR = np.zeros(N, np.float32)


def onepole(x, a):
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x)


try:
    import scipy  # noqa
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "scipy"], check=False)


def add(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    j = min(N, i + len(sig))
    if i >= N:
        return
    s = sig[: j - i] * gain
    mixL[i:j] += s * (1 - max(0, pan))
    mixR[i:j] += s * (1 + min(0, pan))


def wind():
    for mix in (mixL, mixR):
        w = np.cumsum(rng.standard_normal(N)).astype(np.float64)
        w -= onepole(w, 0.9995)            # remove drift
        w = onepole(w, 0.97)
        w /= np.abs(w).max() + 1e-9
        lfo = 0.55 + 0.3 * np.sin(2 * np.pi * 0.06 * tt + rng.uniform(0, 6)) + 0.15 * np.sin(2 * np.pi * 0.17 * tt)
        env = np.clip((tt - TITLE_END) / 4, 0, 1) * np.clip((TOTAL - tt) / 3, 0, 1)
        mix += (w * lfo * env * 0.22).astype(np.float32)


def heartbeat(t0):
    d = int(0.5 * SR)
    x = np.arange(d) / SR
    lub = np.sin(2 * np.pi * 52 * x) * np.exp(-x / 0.08) * np.clip(x / 0.006, 0, 1)
    dub = np.sin(2 * np.pi * 64 * x) * np.exp(-x / 0.06) * np.clip(x / 0.006, 0, 1) * 0.7
    add(lub.astype(np.float32), t0, 0.9)
    add(dub.astype(np.float32), t0 + 0.24, 0.9)


def horn(t0):
    dur = 4.6
    x = np.arange(int(dur * SR)) / SR
    env = np.clip(x / 0.35, 0, 1) * np.clip((dur - x) / 1.8, 0, 1) ** 1.5
    droop = 1 - 0.035 * np.clip((x - 1.6) / 3.0, 0, 1)
    sig = np.zeros_like(x)
    for f0, g in ((92.5, 1.0), (116.5, 0.8)):
        ph = 2 * np.pi * np.cumsum(f0 * droop * (1 + 0.003 * np.sin(2 * np.pi * 4.5 * x))) / SR
        for n in range(1, 14):
            sig += g * np.sin(n * ph) / n
    sig = onepole(sig, 0.86)
    sig = sig / (np.abs(sig).max() + 1e-9) * env
    # cheap reverb: a few feedback echoes
    out = np.concatenate([sig, np.zeros(int(3.0 * SR))])
    for dly, fb in ((0.113, 0.45), (0.171, 0.4), (0.237, 0.35), (0.389, 0.3)):
        dd = int(dly * SR)
        e = np.zeros_like(out)
        e[dd:] = out[:-dd] * fb
        out = out + onepole(e, 0.6)
    out /= np.abs(out).max() + 1e-9
    add(out.astype(np.float32), t0, 0.42)


def chime(t0, f, gain=0.09, decay=2.8):
    dur = decay * 1.6
    x = np.arange(int(dur * SR)) / SR
    sig = np.zeros_like(x)
    for m, g, dk in ((1.0, 1.0, 1.0), (2.76, 0.45, 0.55), (5.4, 0.2, 0.3), (8.93, 0.08, 0.2)):
        sig += g * np.sin(2 * np.pi * f * m * x) * np.exp(-x / (decay * dk))
    sig *= np.clip(x / 0.004, 0, 1)
    add(sig.astype(np.float32), t0, gain, pan=rng.uniform(-0.3, 0.3))


def pad():
    # a very quiet drone under the speech: A2 + E3 + B3, slow swells
    env = np.clip((tt - S0) / 6, 0, 1) * np.clip((S0 + SCENE_END - tt) / 3, 0, 1)
    sig = np.zeros(N)
    for f, g in ((110, 1.0), (164.8, 0.6), (246.9, 0.3)):
        sig += g * np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 0.11 * tt))
    sw = 0.6 + 0.4 * np.sin(2 * np.pi * 0.035 * tt)
    s = (sig * env * sw * 0.018).astype(np.float32)
    mixL[:] += s
    mixR[:] += s


wind()
pad()
for h in HEARTS:
    heartbeat(h)
horn(HORN)
GRADE_F = {"Historical": 523.3, "Fable": 659.3, "GodTier": 784.0}
for seg in TL:
    for a, z, l in seg["rows"]:
        g = l.get("grade")
        if g in GRADE_F:
            chime(S0 + a + 0.15, GRADE_F[g])
        elif g == "Void":
            chime(S0 + a + 0.15, 130.8, gain=0.12, decay=4.0)
        if "A soft chime" in l["text"]:
            chime(S0 + a + (z - a) * 0.36, 1046.5, gain=0.07)
peak = max(np.abs(mixL).max(), np.abs(mixR).max())
amb = np.stack([mixL, mixR], 1) / (peak + 1e-9) * 0.55
# the narration track, starting with the scene; the bed ducks under the voice (heartbeat/horn are before it)
nar_path = ET.VO_DIR + "Narration_%s.ogg" % CUT
if os.path.exists(nar_path):
    from scipy.signal import lfilter
    nar, nsr = sf.read(nar_path, dtype="float32")
    if nar.ndim > 1:
        nar = nar.mean(1)
    if nsr != SR:
        from scipy.signal import resample_poly
        nar = resample_poly(nar, SR, nsr).astype(np.float32)
    voice = np.zeros(N, np.float32)
    i = int(S0 * SR)
    voice[i:i + len(nar)] = nar[: N - i]
    env = lfilter([0.0015], [1, -0.9985], np.abs(voice))
    duck = 1 - 0.45 * np.clip(env / 0.03, 0, 1)
    st = amb * duck[:, None] + voice[:, None] * 0.95
else:
    st = amb
st = np.tanh(st * 1.1) / np.tanh(1.1)
with wave.open(TMP, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((st * 32767).astype(np.int16).tobytes())

# ------------------------------------------------------------------------------------------------ encode
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
       "-i", TMP, "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-tune", "film",
       "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", OUT]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for n in range(NF):
    fr = render_frame(n / FPS)
    p.stdin.write((np.clip(fr, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
    if n % (FPS * 30) == 0:
        print("frame %d / %d" % (n, NF), flush=True)
p.stdin.close()
p.wait()
print("wrote", OUT, "%.1f s" % TOTAL)
