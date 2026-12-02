"""Put a new narrator voice on the finished trailer without re-rendering the picture.
    python3 _Source/scenes/entrance/revoice_trailer.py <old_trailer.mp4> <old_vo_manifest.json>
Each new line (VO/Narrator/VO_ENTxx.ogg) starts where the old line started, so the cuts and subtitles burned into the
video still match. One uniform tempo (pitch kept) is used for every line, the smallest that keeps drift under 0.6 s. The score,
impacts and riser are re-mixed under the new voice, and the old video stream is copied untouched.
Writes Story/EntranceScene/AFTERSKY_Entrance_Trailer.mp4"""
import os, sys, json, math, subprocess, tempfile
import numpy as np
import soundfile as sf
from scipy.signal import lfilter, butter, sosfilt, resample_poly
sys.path.insert(0, os.path.dirname(__file__))
from entrance_script import BEATS
import entrance_timeline as ET

VIDEO, OLD_MAN = sys.argv[1], sys.argv[2]
D = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Story/EntranceScene/"
OUT = D + "AFTERSKY_Entrance_Trailer.mp4"
CUE = json.load(open(OLD_MAN))["cues"]["Full"]
S0 = 1.0
TITLE_AT = S0 + CUE["ENT31"][1] + 0.15
TOTAL = TITLE_AT + 6.2
SR = 48000
N = int((TOTAL + 1) * SR)
ORDER = [l["id"] for b in BEATS for l in b["lines"]]


def at(lid, frac=0.0, off=0.0):
    a, z = CUE[lid]
    return S0 + a + frac * (z - a) + off


def load(path, tempo=1.0):
    with tempfile.TemporaryDirectory() as td:
        af = ["aresample=%d" % SR] + (["atempo=%.4f" % tempo] if abs(tempo - 1) > 0.002 else [])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-af", ",".join(af), "-ac", "1", td + "/x.wav"], check=True)
        x, _ = sf.read(td + "/x.wav", dtype="float32")
    return x


# ---- the new voice, line by line on the old cue times
CLIPS = {lid: load(ET.VO_DIR + "Narrator/VO_%s.ogg" % lid) for lid in ORDER}


def schedule(g):
    """One uniform tempo g for every line (no per-line speed changes = no jumps); a line that runs over pushes the
    next one slightly later. Returns the start times and the worst drift from the burned-in cues."""
    starts, prev_end, worst = [], 0.0, 0.0
    for lid in ORDER:
        st = max(at(lid), prev_end + 0.08)
        starts.append(st)
        prev_end = st + len(CLIPS[lid]) / SR / g
        worst = max(worst, st - at(lid))
    return starts, worst


G = 1.0
for g in np.arange(1.0, 1.101, 0.01):
    G = round(float(g), 2)
    if schedule(G)[1] <= 0.6:
        break
starts, worst = schedule(G)
voice = np.zeros(N, np.float32)
report = []
for lid, st in zip(ORDER, starts):
    clip = load(ET.VO_DIR + "Narrator/VO_%s.ogg" % lid, G) if G > 1.0 else CLIPS[lid]
    j = int(st * SR)
    voice[j:j + len(clip)] += clip[: N - j]
    report.append((lid, round(st - at(lid), 2)))

# ---- score + impacts (same mix as make_trailer.py)
sc, ssr = sf.read(D + "Music/AFTERSKY_Entrance_Score.wav", dtype="float32")
if sc.ndim > 1:
    sc = sc.mean(1)
g = math.gcd(ssr, SR)
sc = resample_poly(sc, SR // g, ssr // g).astype(np.float32)[:N]
music = np.zeros(N, np.float32)
music[: len(sc)] = sc
env = np.ones(N, np.float32)
fo0 = int((TOTAL - 2.5) * SR)
env[fo0:] = np.linspace(1, 0, N - fo0)
music *= env
music /= max(1e-6, np.abs(music).max())
venv = lfilter([0.002], [1, -0.998], np.abs(voice))
duck = 1 - 0.38 * np.clip(venv / 0.04, 0, 1)
ml = music * duck * 0.62
dl = int(0.011 * SR)
mr = np.concatenate([np.zeros(dl, np.float32), ml[:-dl]])
sfx = np.zeros(N, np.float32)


def boom(t0, gain=0.8, low=45):
    n = int(2.6 * SR)
    x = np.arange(n) / SR
    body = np.sin(2 * np.pi * (low + 40 * np.exp(-x * 9)) * x) * np.exp(-x * 2.2)
    nz = sosfilt(butter(2, 900, "low", fs=SR, output="sos"), np.random.default_rng(int(t0 * 10)).standard_normal(n)) * np.exp(-x * 6) * 0.6
    s = (body + nz) * np.clip(x / 0.004, 0, 1)
    i = int(t0 * SR)
    sfx[i:i + n] += (s[: N - i] * gain).astype(np.float32)


def riser(t_end, length=2.2, gain=0.35):
    n = int(length * SR)
    x = np.arange(n) / SR
    nz = sosfilt(butter(2, [400, 6000], "band", fs=SR, output="sos"), np.random.default_rng(5).standard_normal(n))
    i = int((t_end - length) * SR)
    sfx[i:i + n] += (nz * (x / length) ** 2.5 * gain)[: N - i].astype(np.float32)


boom(at("ENT03", 1.0, 0.42), 0.75)
boom(at("ENT14"), 0.55, 55)
boom(at("ENT23", 0, -0.05), 0.5, 40)
riser(TITLE_AT, 2.4, 0.3)
boom(TITLE_AT, 1.0, 38)

mix = np.stack([voice * 0.95 + ml + sfx, voice * 0.95 + mr + sfx], 1)
mix = np.tanh(mix * 1.15) / np.tanh(1.15) * 0.95
with tempfile.TemporaryDirectory() as td:
    sf.write(td + "/mix.wav", mix, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VIDEO, "-i", td + "/mix.wav", "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True)
print("re-voiced", OUT, "| uniform tempo %.2f, worst drift %.2f s" % (G, worst))
print("  started late (line, seconds):", [r for r in report if r[1] > 0.05])
