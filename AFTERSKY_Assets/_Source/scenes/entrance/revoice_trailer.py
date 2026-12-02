"""Put a new narrator voice on the finished trailer without re-rendering the picture.
    python3 _Source/scenes/entrance/revoice_trailer.py <old_trailer.mp4> <old_vo_manifest.json>
Each new line (VO/Narrator/VO_ENTxx.ogg) starts exactly where the old line started, so the cuts and subtitles burned
into the video still match; a line that would run into the next one is tightened slightly (pitch kept). The score,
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
voice = np.zeros(N, np.float32)
report = []
prev_end = 0.0
for i, lid in enumerate(ORDER):
    # start on the old cue (or just after the previous line if it ran over), tighten by at most 12% to fit
    start = max(at(lid), prev_end + 0.1)
    nxt = at(ORDER[i + 1]) if i + 1 < len(ORDER) else TITLE_AT + 0.3
    room = max(0.5, nxt - start - 0.08)
    path = ET.VO_DIR + "Narrator/VO_%s.ogg" % lid
    clip = load(path)
    tempo = 1.0
    if len(clip) / SR > room:
        tempo = min(1.12, (len(clip) / SR) / room)
        clip = load(path, tempo)
    j = int(start * SR)
    voice[j:j + len(clip)] += clip[: N - j]
    prev_end = start + len(clip) / SR
    report.append((lid, round(start - at(lid), 2), round(tempo, 3)))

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
print("re-voiced", OUT)
print("  tightened (line, tempo):", [(r[0], r[2]) for r in report if r[2] > 1.0])
print("  started late (line, seconds):", [(r[0], r[1]) for r in report if r[1] > 0.01])
