"""Voice the entrance scene: one old-wizard narrator (local neural TTS, Kokoro-82M ONNX, plus post-processing).
    pip install kokoro-onnx soundfile scipy        (ffmpeg with rubberband must be installed)
    python3 _Source/scenes/entrance/make_narration.py [test]
Then re-run make_entrance.py (timings and cues) and make_trailer.py.

The voice (v3): a dry, close-mic trailer narrator. The two best British male voices in the model (bm_george +
bm_fable), deepened slightly by resampling (about -1 semitone: no phasing or metallic artifacts) and spoken phrase
by phrase with written pauses. Broadcast chain only: high-pass, warmth, a mud cut, presence, de-essing, gentle
compression, even loudness. No reverb, no room, no added noise or distortion.

Writes Story/EntranceScene/VO/:
  Narrator/VO_ENTxx.ogg                   every line
  Narration_Full.ogg, Narration_Short.ogg  the whole narration as one track per cut (cue times in the manifest)
  vo_manifest.json
"""
import os, sys, re, json, subprocess, tempfile, shutil
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.dirname(__file__))
from entrance_script import BEATS
import entrance_timeline as T

TTS = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/tts/"
HF = "https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/"
SR = 44100
TEST = "test" in sys.argv
NEED = ["bm_george", "bm_fable"]
os.makedirs(TTS + "voices", exist_ok=True)
if not os.path.exists(TTS + "model.onnx"):
    subprocess.run(["curl", "-sL", "-o", TTS + "model.onnx", HF + "onnx/model.onnx"], check=True)
for v in NEED:
    if not os.path.exists(TTS + "voices/%s.bin" % v):
        subprocess.run(["curl", "-sL", "-o", TTS + "voices/%s.bin" % v, HF + "voices/%s.bin" % v], check=True)
np.savez(TTS + "voices_wizard.npz", **{v: np.fromfile(TTS + "voices/%s.bin" % v, dtype=np.float32).reshape(-1, 1, 256) for v in NEED})

from kokoro_onnx import Kokoro
K = Kokoro(TTS + "model.onnx", TTS + "voices_wizard.npz")
STYLE = (K.voices["bm_george"] * 0.6 + K.voices["bm_fable"] * 0.4)
SPEED, SPEED_SHORT = 1.04, 1.04          # the resampling below slows it ~6% more: measured, not sluggish
PAUSE = {".": 0.32, "...": 0.62, "?": 0.35, "!": 0.3}
FX = ("asetrate=24000*0.94,aresample=44100:resampler=soxr,highpass=f=70,"
      "equalizer=f=120:t=h:w=0.7:g=3,equalizer=f=350:t=q:w=1.2:g=-2.5,equalizer=f=3500:t=q:w=1.0:g=2.5,"
      "equalizer=f=9000:t=h:w=0.7:g=1.5,deesser=i=0.4:m=0.5:f=0.5,"
      "acompressor=threshold=-22dB:ratio=3:attack=6:release=120:knee=4:makeup=2")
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


def speak(text, speed):
    a, sr = K.create(text, voice=STYLE, speed=speed, lang="en-gb")
    a = trim(np.asarray(a, dtype=np.float32), sr)
    with tempfile.TemporaryDirectory() as td:
        sf.write(td + "/in.wav", a, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", td + "/in.wav", "-af", FX, "-ar", str(SR), "-ac", "1", td + "/out.wav"], check=True)
        out, _ = sf.read(td + "/out.wav", dtype="float32")
    return trim(out, SR, -50, 0.03).astype(np.float32)


def synth_line(text, speed=SPEED):
    segs = []
    ph = phrases(text)
    for i, (p, end) in enumerate(ph):
        segs.append(speak(p, speed))
        if i < len(ph) - 1:
            segs.append(np.zeros(int(PAUSE.get(end, 0.2) * SR), np.float32))
    out = np.concatenate(segs)
    global LAST_SPEECH
    LAST_SPEECH = len(out) / SR          # dry: the line ends where the words end
    fade = int(0.005 * SR)
    out[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
    out[-fade * 4:] *= np.linspace(1, 0, fade * 4, dtype=np.float32)
    # even loudness line to line: speech RMS to -19 dBFS, then a soft ceiling at -1 dBFS
    loud = out[np.abs(out) > 0.01]
    rms = np.sqrt((loud ** 2).mean()) if len(loud) else 1.0
    out = out * (10 ** (-19 / 20) / max(rms, 1e-6))
    ceil = 10 ** (-1 / 20)
    over = np.abs(out) > ceil * 0.8
    out[over] = np.sign(out[over]) * (ceil * 0.8 + (ceil * 0.2) * np.tanh((np.abs(out[over]) - ceil * 0.8) / (ceil * 0.2)))
    return out.astype(np.float32)


# ---- OpenAI voice (default): gpt-4o-mini-tts with acting direction. Natural, human delivery; dry; no processing
# beyond a high-pass, gentle compression and even loudness. Cached by text + direction so re-runs cost nothing.
BACKEND = os.environ.get("TTS_BACKEND", "openai")
OAI_MODEL, OAI_VOICE = "gpt-4o-mini-tts-2025-12-15", os.environ.get("TTS_VOICE", "fable")
OAI_DIRECTION = """Voice: a very old wizard, a man in his eighties. Deep, low, resonant and gravelly, with the rasp and weight of great age, but still strong.
Accent: refined British.
Tone: grave, wise and warm, with quiet authority, like the narrator of an epic fantasy film trailer.
Pacing: steady and purposeful, like a film trailer narrator: unhurried, but never slow. Only brief pauses between sentences.
Delivery: natural and human, never robotic or monotone.
Recording: dry, close to the microphone, no room echo."""
OAI_CACHE = TTS + "oai_cache/"


def squeeze_pauses(x, max_pause=0.28, floor_db=-42):
    """Voice-over edit: shorten any silence inside a line to at most max_pause seconds (keeps breaths short)."""
    hop = int(0.01 * SR)
    n = len(x) // hop
    if n < 3:
        return x
    rms = np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(1))
    quiet = rms < (10 ** (floor_db / 20)) * max(1e-6, np.abs(x).max())
    keep, i = [], 0
    while i < n:
        j = i
        while j < n and quiet[j] == quiet[i]:
            j += 1
        seg = x[i * hop: j * hop]
        if quiet[i] and 0 < i and j < n and (j - i) * hop > max_pause * SR:
            half = int(max_pause * SR / 2)
            f = np.linspace(1, 0, half, dtype=np.float32)
            seg = np.concatenate([seg[:half] * f, seg[-half:] * f[::-1]])
        keep.append(seg)
        i = j
    keep.append(x[n * hop:])
    return np.concatenate(keep).astype(np.float32)


def speak_openai(text, note=""):
    import hashlib
    os.makedirs(OAI_CACHE, exist_ok=True)
    instr = OAI_DIRECTION + ("\nThis line: " + note if note else "")
    key = hashlib.sha1((OAI_MODEL + OAI_VOICE + instr + text).encode()).hexdigest()[:16]
    wav = OAI_CACHE + key + ".wav"
    if not os.path.exists(wav):
        body = json.dumps({"model": OAI_MODEL, "voice": OAI_VOICE, "input": text, "instructions": instr, "response_format": "wav"})
        with tempfile.TemporaryDirectory() as td:
            open(td + "/b.json", "w").write(body)
            r = subprocess.run(["curl", "-s", "-o", wav, "-w", "%{http_code}", "https://api.openai.com/v1/audio/speech",
                                "-H", "Authorization: Bearer sk-placeholder", "-H", "Content-Type: application/json",
                                "-d", "@" + td + "/b.json"], capture_output=True, text=True)
        if r.stdout != "200":
            msg = open(wav, "rb").read(300)
            os.remove(wav)
            raise RuntimeError("OpenAI TTS failed: %s %s" % (r.stdout, msg))
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af",
                        "aresample=44100:resampler=soxr,highpass=f=55,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=150:knee=4:makeup=1.5",
                        "-ac", "1", td + "/o.wav"], check=True)
        out, _ = sf.read(td + "/o.wav", dtype="float32")
    out = trim(out, SR, -50, 0.03)
    out = squeeze_pauses(out)
    global LAST_SPEECH
    LAST_SPEECH = len(out) / SR
    fade = int(0.005 * SR)
    out[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
    out[-fade * 4:] *= np.linspace(1, 0, fade * 4, dtype=np.float32)
    loud = out[np.abs(out) > 0.01]
    rms = np.sqrt((loud ** 2).mean()) if len(loud) else 1.0
    out = out * (10 ** (-19 / 20) / max(rms, 1e-6))
    ceil = 10 ** (-1 / 20)
    over = np.abs(out) > ceil * 0.8
    out[over] = np.sign(out[over]) * (ceil * 0.8 + (ceil * 0.2) * np.tanh((np.abs(out[over]) - ceil * 0.8) / (ceil * 0.2)))
    return out.astype(np.float32)


def save_ogg(a, path):
    with tempfile.TemporaryDirectory() as td:
        sf.write(td + "/x.wav", a, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", td + "/x.wav", "-c:a", "libvorbis", "-q:a", "6", path], check=True)


if TEST:
    for lid in ("ENT01", "ENT02", "ENT05", "ENT11"):
        l = next(l for b in BEATS for l in b["lines"] if l["id"] == lid)
        sf.write(TTS + "wiz3_%s.wav" % lid, synth_line(l["text"]), SR)
        print(lid, phrases(l["text"]))
    sys.exit(0)

# fresh output folders (the old Wren voice is gone)
for sub in ("Narrator", "Voice"):
    shutil.rmtree(T.VO_DIR + sub, ignore_errors=True)
os.makedirs(T.VO_DIR + "Narrator", exist_ok=True)
AUDIO = {}
man = {"lines": {}, "voices": {"narrator": ("OpenAI %s, voice %s, old-wizard direction, dry" % (OAI_MODEL, OAI_VOICE)) if BACKEND == "openai" else "Kokoro-82M bm_george 0.6 + bm_fable 0.4, phrase-paced, dry close-mic, "
                                            "resampled -1 st, broadcast EQ, de-esser, compression, no reverb"}}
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
        tries = (SPEED, 1.0, 1.08, 0.96) if BACKEND == "kokoro" else (1, 2, 3)
        for sp in tries:
            take = synth_line(l["text"], sp) if BACKEND == "kokoro" else speak_openai(l["text"], l.get("dir", "") + ("" if sp == 1 else " (take %d)" % sp))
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
