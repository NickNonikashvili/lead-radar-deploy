"""Voice the entrance scene with a local neural TTS (Kokoro-82M, ONNX) and post-processing.
    pip install kokoro-onnx soundfile scipy        (ffmpeg must be installed)
    python3 _Source/scenes/entrance/make_narration.py
Then re-run make_entrance.py (timings and cues) and make_preview_video.py.

Writes Story/EntranceScene/VO/:
  Narrator/VO_ENTxx.ogg   every line in the old wizard's voice
  Voice/VO_ENTxx.ogg      Wren's six lines in Wren's voice
  Narration_Full.ogg, Narration_Short.ogg   the whole scene as one track per cut (Split mode), for a single upload
  vo_manifest.json        line lengths, and cue times for the tracks
These are placeholder-quality synthetic voices, good enough to ship a test build; replace with a recorded actor later.
"""
import os, sys, json, subprocess, tempfile
import numpy as np
import soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
from entrance_script import BEATS
import entrance_timeline as T

TTS = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/tts/"
HF = "https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/"
SR = 44100
os.makedirs(TTS + "voices", exist_ok=True)
for sub in ("Narrator", "Voice"):
    os.makedirs(T.VO_DIR + sub, exist_ok=True)

# ---- model files (downloaded once)
NEED = ["bm_george", "bm_lewis", "af_heart", "af_nicole"]
if not os.path.exists(TTS + "model.onnx"):
    subprocess.run(["curl", "-sL", "-o", TTS + "model.onnx", HF + "onnx/model.onnx"], check=True)
for v in NEED:
    if not os.path.exists(TTS + "voices/%s.bin" % v):
        subprocess.run(["curl", "-sL", "-o", TTS + "voices/%s.bin" % v, HF + "voices/%s.bin" % v], check=True)
if not os.path.exists(TTS + "voices.npz"):
    np.savez(TTS + "voices.npz", **{v: np.fromfile(TTS + "voices/%s.bin" % v, dtype=np.float32).reshape(-1, 1, 256) for v in NEED})

from kokoro_onnx import Kokoro
K = Kokoro(TTS + "model.onnx", TTS + "voices.npz")


def mix(**w):
    return sum(K.voices[n] * a for n, a in w.items()) / sum(w.values())


# The old wizard: two deep British voices blended, pitched down (~113 Hz), slowed, warm low end and presence,
# a slight age tremble, gentle compression and a stone-hall echo.
NARRATOR = dict(style=mix(bm_george=0.65, bm_lewis=0.35), speed=1.0, lang="en-gb",
                fx="asetrate=24000*0.89,aresample=44100,highpass=f=55,equalizer=f=140:t=q:w=1.2:g=3,"
                   "equalizer=f=2800:t=q:w=1.4:g=2.5,vibrato=f=4.6:d=0.035,"
                   "acompressor=threshold=-22dB:ratio=3:attack=8:release=220:makeup=2,apad=pad_dur=0.7,"
                   "aecho=0.85:0.75:70|130|210:0.16|0.10|0.06,alimiter=limit=0.9")
# Wren: soft and close, a little breath, almost dry (the GDD: "soft, tired, kind").
VOICE = dict(style=mix(af_heart=0.7, af_nicole=0.3), speed=0.88, lang="en-us",
             fx="aresample=44100,highpass=f=90,lowpass=f=9000,equalizer=f=250:t=q:w=1:g=1.5,"
                "acompressor=threshold=-24dB:ratio=2.5:makeup=2,apad=pad_dur=0.4,aecho=0.6:0.5:40|90:0.08|0.05,alimiter=limit=0.9")


def trim(a, sr, thresh_db=-48, keep=0.06):
    env = np.abs(a)
    th = 10 ** (thresh_db / 20) * max(1e-6, env.max())
    idx = np.where(env > th)[0]
    if len(idx) == 0:
        return a
    i0 = max(0, idx[0] - int(keep * sr))
    i1 = min(len(a), idx[-1] + int(keep * sr))
    return a[i0:i1]


def tts_text(text):
    # the pauses written as "..." live in the timing; a leading "..." makes the model invent a syllable
    t = text.strip()
    while t.startswith("..."):
        t = t[3:].lstrip()
    return t.replace(". ...", "... ")


def synth(text, v):
    a, sr = K.create(tts_text(text), voice=v["style"], speed=v["speed"], lang=v["lang"])
    a = trim(np.asarray(a, dtype=np.float32), sr)
    with tempfile.TemporaryDirectory() as td:
        sf.write(td + "/in.wav", a, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", td + "/in.wav", "-af", v["fx"], "-ar", str(SR), "-ac", "1",
                        td + "/out.wav"], check=True)
        out, _ = sf.read(td + "/out.wav", dtype="float32")
    return trim(out, SR, -52, 0.12)


def save_ogg(a, path):
    with tempfile.TemporaryDirectory() as td:
        sf.write(td + "/x.wav", a, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", td + "/x.wav", "-c:a", "libvorbis", "-q:a", "6", path], check=True)


AUDIO = {}
man = {"lines": {}, "voices": {"narrator": "Kokoro-82M bm_george 0.65 + bm_lewis 0.35, pitched down, hall",
                               "voice": "Kokoro-82M af_heart 0.7 + af_nicole 0.3, soft and close"}}
for b in BEATS:
    for l in b["lines"]:
        sp = T.speaker(b, l)
        n = synth(l["text"], NARRATOR)
        save_ogg(n, T.VO_DIR + "Narrator/VO_%s.ogg" % l["id"])
        entry = {"narrator": round(len(n) / SR, 3)}
        AUDIO[(l["id"], "narrator")] = n
        if sp == "voice":
            w = synth(l["text"], VOICE)
            save_ogg(w, T.VO_DIR + "Voice/VO_%s.ogg" % l["id"])
            entry["voice"] = round(len(w) / SR, 3)
            AUDIO[(l["id"], "voice")] = w
        man["lines"][l["id"]] = entry
        print(l["id"], sp, entry, flush=True)
json.dump(man, open(T.MANIFEST, "w"), indent=1)

# ---- one track per cut (Split mode), with cue times for subtitles and beats
T.apply_durations("Split")
man["cues"], man["beats"] = {}, {}
for cut in ("Full", "Short"):
    tl, total = T.timeline(cut)
    track = np.zeros(int((total + 1.5) * SR), np.float32)
    cues, beats = {}, {}
    for seg in tl:
        beats[seg["b"]["key"]] = round(seg["t0"], 3)
        for a, z, l in seg["rows"]:
            key = (l["id"], "voice") if l["speaker"] == "voice" else (l["id"], "narrator")
            clip = AUDIO[key]
            i = int(a * SR)
            track[i:i + len(clip)] += clip[: len(track) - i]
            cues[l["id"]] = [round(a, 3), round(z, 3)]
    peak = np.abs(track).max()
    if peak > 0.98:
        track *= 0.98 / peak
    save_ogg(track, T.VO_DIR + "Narration_%s.ogg" % cut)
    man["cues"][cut], man["beats"][cut] = cues, beats
    print("track", cut, "%.1f s" % (len(track) / SR))
json.dump(man, open(T.MANIFEST, "w"), indent=1)
print("narration done")
