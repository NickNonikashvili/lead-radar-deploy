"""Voice the entrance scene: one old-wizard narrator (local neural TTS, Kokoro-82M ONNX, plus post-processing).
    pip install kokoro-onnx soundfile scipy        (ffmpeg with rubberband must be installed)
    python3 _Source/scenes/entrance/make_narration.py [test]
Then re-run make_entrance.py (timings and cues) and make_trailer.py.

The voice: an older British male timbre (bm_george + bm_lewis + am_santa blended), slow and grave. Each line is
spoken phrase by phrase with written pauses between sentences, pitched down with formants preserved (no "slowed
tape" sound), with chest resonance, a little grit and breath, compression, and a smooth convolution hall reverb.

Writes Story/EntranceScene/VO/:
  Narrator/VO_ENTxx.ogg                   every line
  Narration_Full.ogg, Narration_Short.ogg  the whole narration as one track per cut (cue times in the manifest)
  vo_manifest.json
"""
import os, sys, re, json, subprocess, tempfile, shutil
import numpy as np
import soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
sys.path.insert(0, os.path.dirname(__file__))
from entrance_script import BEATS
import entrance_timeline as T

TTS = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/tts/"
HF = "https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/"
SR = 44100
TEST = "test" in sys.argv
NEED = ["bm_george", "bm_lewis", "am_santa"]
os.makedirs(TTS + "voices", exist_ok=True)
if not os.path.exists(TTS + "model.onnx"):
    subprocess.run(["curl", "-sL", "-o", TTS + "model.onnx", HF + "onnx/model.onnx"], check=True)
for v in NEED:
    if not os.path.exists(TTS + "voices/%s.bin" % v):
        subprocess.run(["curl", "-sL", "-o", TTS + "voices/%s.bin" % v, HF + "voices/%s.bin" % v], check=True)
np.savez(TTS + "voices_wizard.npz", **{v: np.fromfile(TTS + "voices/%s.bin" % v, dtype=np.float32).reshape(-1, 1, 256) for v in NEED})

from kokoro_onnx import Kokoro
K = Kokoro(TTS + "model.onnx", TTS + "voices_wizard.npz")
STYLE = (K.voices["bm_george"] * 0.4 + K.voices["bm_lewis"] * 0.4 + K.voices["am_santa"] * 0.2)
SPEED, SPEED_SHORT = 0.92, 0.92          # slow and grave (slower short phrases made the model mumble)
PAUSE = {".": 0.3, "...": 0.6, "?": 0.35, "!": 0.3}
FX = ("rubberband=pitch=0.85:formant=preserved:pitchq=quality,aresample=44100,highpass=f=60,"
      "equalizer=f=170:t=q:w=1.0:g=4,equalizer=f=480:t=q:w=1.4:g=-2.5,equalizer=f=3000:t=q:w=1.2:g=2.5,"
      "acompressor=threshold=-21dB:ratio=3.2:attack=5:release=160:makeup=2.5,volume=1.5,asoftclip=type=tanh:threshold=0.85")
rng = np.random.default_rng(11)


def phrases(text):
    """Split a line into sentences, keeping the punctuation that decides the pause after each."""
    t = text.strip()
    parts = re.findall(r".+?(?:\.\.\.|[.?!](?=\s|$)|$)", t)
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        end = "..." if p.endswith("...") else (p[-1] if p[-1] in ".?!" else "")
        spoken = p[:-3].strip() + "." if end == "..." else p
        spoken = spoken.lstrip(". ")
        spoken = spoken[:1].upper() + spoken[1:]
        if spoken and re.search(r"[A-Za-z]", spoken):
            out.append((spoken, end))
    return out


def trim(a, sr, thresh_db=-46, keep=0.04):
    env = np.abs(a)
    th = 10 ** (thresh_db / 20) * max(1e-6, env.max())
    idx = np.where(env > th)[0]
    if len(idx) == 0:
        return a
    return a[max(0, idx[0] - int(keep * sr)): min(len(a), idx[-1] + int(keep * sr))]


def hall_ir(seconds=1.7, rt60=1.5, seed=5):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    r = np.random.default_rng(seed)
    tail = r.standard_normal(n) * np.exp(-6.91 * t / rt60)
    tail = sosfilt(butter(2, 4800, "low", fs=SR, output="sos"), tail)
    tail = sosfilt(butter(1, 180, "high", fs=SR, output="sos"), tail)
    ir = np.zeros(n)
    pre = int(0.022 * SR)
    ir[pre:] = tail[: n - pre] * 0.5
    for ms, g in ((13, 0.5), (23, 0.38), (37, 0.3), (53, 0.24), (71, 0.18)):
        ir[int(ms / 1000 * SR) + pre] += g
    return ir / np.sqrt((ir ** 2).sum())


IR = hall_ir()


def speak(text, speed):
    a, sr = K.create(text, voice=STYLE, speed=speed, lang="en-gb")
    a = trim(np.asarray(a, dtype=np.float32), sr)
    with tempfile.TemporaryDirectory() as td:
        sf.write(td + "/in.wav", a, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", td + "/in.wav", "-af", FX, "-ar", str(SR), "-ac", "1", td + "/out.wav"], check=True)
        out, _ = sf.read(td + "/out.wav", dtype="float32")
    # breath and grit: a whisper of band-passed noise riding the voice's envelope
    env = sosfilt(butter(2, 30, "low", fs=SR, output="sos"), np.abs(out))
    breath = sosfilt(butter(2, [1800, 6000], "band", fs=SR, output="sos"), rng.standard_normal(len(out)))
    out = out + breath * env * 0.16
    return out.astype(np.float32)


def synth_line(text, speed=SPEED):
    segs = []
    ph = phrases(text)
    for i, (p, end) in enumerate(ph):
        segs.append(speak(p, speed))
        if i < len(ph) - 1:
            segs.append(np.zeros(int(PAUSE.get(end, 0.2) * SR), np.float32))
    dry = np.concatenate(segs)
    global LAST_SPEECH
    LAST_SPEECH = len(dry) / SR          # where the words end; the reverb tail may overlap the next line
    dry = np.concatenate([dry, np.zeros(int(0.9 * SR), np.float32)])
    wet = fftconvolve(dry, IR)[: len(dry)].astype(np.float32)
    out = dry * 0.92 + wet * 0.30
    out = trim(out, SR, -50, 0.08)
    fade = int(0.006 * SR)
    out[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
    out[-fade * 10:] *= np.linspace(1, 0, fade * 10, dtype=np.float32)
    peak = np.abs(out).max()
    return (out / peak * 0.89).astype(np.float32) if peak > 0 else out


def save_ogg(a, path):
    with tempfile.TemporaryDirectory() as td:
        sf.write(td + "/x.wav", a, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", td + "/x.wav", "-c:a", "libvorbis", "-q:a", "6", path], check=True)


if TEST:
    for lid in ("ENT01", "ENT02", "ENT05", "ENT11"):
        l = next(l for b in BEATS for l in b["lines"] if l["id"] == lid)
        sf.write(TTS + "wiz2_%s.wav" % lid, synth_line(l["text"]), SR)
        print(lid, phrases(l["text"]))
    sys.exit(0)

# fresh output folders (the old Wren voice is gone)
for sub in ("Narrator", "Voice"):
    shutil.rmtree(T.VO_DIR + sub, ignore_errors=True)
os.makedirs(T.VO_DIR + "Narrator", exist_ok=True)
AUDIO = {}
man = {"lines": {}, "voices": {"narrator": "Kokoro-82M bm_george 0.4 + bm_lewis 0.4 + am_santa 0.2, phrase-paced, "
                                            "formant-preserving pitch -2.8 st, chest EQ, grit, convolution hall"}}
# retakes: every line is read back by a speech recognizer; a take it can't read cleanly is redone at another pace
try:
    from faster_whisper import WhisperModel
    import difflib, librosa
    ASR = WhisperModel("base.en", device="cpu", compute_type="int8")
except Exception:
    ASR = None


def wer(text, audio):
    if ASR is None:
        return 0.0
    norm = lambda t: re.sub(r"[^a-z' ]", " ", t.lower().replace("-", " ")).split()
    hyp = " ".join(s_.text for s_ in ASR.transcribe(librosa.resample(audio, orig_sr=SR, target_sr=16000), language="en")[0])
    r, h = norm(text), norm(hyp)
    ops = difflib.SequenceMatcher(None, r, h).get_opcodes()
    return sum(max(i2 - i1, j2 - j1) for op, i1, i2, j1, j2 in ops if op != "equal") / max(1, len(r))


for b in BEATS:
    for l in b["lines"]:
        best = None
        for sp in (SPEED, 0.96, 0.88, 1.0):
            take = synth_line(l["text"], sp)
            e = wer(l["text"], take)
            if best is None or e < best[0]:
                best = (e, take, sp, LAST_SPEECH)
            if e <= 0.08:
                break
        n = best[1]
        print("  take", l["id"], "speed", best[2], "wer %.2f" % best[0], flush=True)
        save_ogg(n, T.VO_DIR + "Narrator/VO_%s.ogg" % l["id"])
        AUDIO[l["id"]] = n
        man["lines"][l["id"]] = {"narrator": round(len(n) / SR, 3), "speech": round(best[3] + 0.08, 3)}
        print(l["id"], man["lines"][l["id"]], flush=True)
json.dump(man, open(T.MANIFEST, "w"), indent=1)

T.apply_durations()
man["cues"], man["beats"] = {}, {}
for cut in ("Full", "Short"):
    tl, total = T.timeline(cut)
    track = np.zeros(int((total + 1.5) * SR), np.float32)
    cues, beats = {}, {}
    for seg in tl:
        beats[seg["b"]["key"]] = round(seg["t0"], 3)
        for a, z, l in seg["rows"]:
            clip = AUDIO[l["id"]]
            i = int(a * SR)
            track[i:i + len(clip)] += clip[: len(track) - i]
            cues[l["id"]] = [round(a, 3), round(z, 3)]
    track *= 0.98 / max(0.98, np.abs(track).max())
    save_ogg(track, T.VO_DIR + "Narration_%s.ogg" % cut)
    man["cues"][cut], man["beats"][cut] = cues, beats
    print("track", cut, "%.1f s" % (len(track) / SR))
json.dump(man, open(T.MANIFEST, "w"), indent=1)
print("narration done")
