"""Original score for the entrance trailer, generated with MusicGen (facebook/musicgen-medium) on CPU.
    pip install torch transformers soundfile
    HF_HUB_DISABLE_XET=1 python3 _Source/scenes/entrance/make_music.py
Five sections, each continuing from the end of the previous one so key and tempo carry through.
Writes Story/EntranceScene/Music/AFTERSKY_Entrance_Score.wav (+ .ogg for Roblox). About 40 min on 4 CPU cores."""
import os, time, torch, numpy as np, soundfile as sf, subprocess
from transformers import AutoProcessor, MusicgenForConditionalGeneration

MODEL = os.environ.get("MUSICGEN", "facebook/musicgen-medium")
OUT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Story/EntranceScene/Music/"
os.makedirs(OUT, exist_ok=True)
torch.set_num_threads(4)
STYLE = "film score, cinematic, high quality orchestral recording, dark fantasy"
SECTIONS = [  # (seconds, description): lengths match the narration (intro | stars & Kindle | Forgotten | regions | title)
    (26, "dark ambient cinematic intro, deep low string drone, distant ethereal female choir, sparse sad piano notes, "
         "vast and lonely, slow, mysterious, no drums, " + STYLE),
    (31, "cinematic orchestral build, pulsing low string ostinato, soft taiko drums enter, rising tension, "
         "mysterious and hopeful, " + STYLE),
    (16, "dark epic orchestral, heavy taiko percussion, aggressive low brass stabs, driving staccato strings, "
         "danger and battle tension, " + STYLE),
    (40, "epic heroic orchestral trailer montage, full orchestra, soaring strings, big taiko drums, powerful choir, "
         "brass fanfare, adventurous and fast, " + STYLE),
    (23, "epic emotional climax, huge choir and brass swell, then the orchestra falls away to a single sustained "
         "low string note and a soft piano, melancholic ending, " + STYLE),
]
PROMPT_S = 6.0   # seconds of the previous section fed back as the start of the next

t_all = time.time()
proc = AutoProcessor.from_pretrained(MODEL)
model = MusicgenForConditionalGeneration.from_pretrained(MODEL)
SR = model.config.audio_encoder.sampling_rate
FR = model.config.audio_encoder.frame_rate          # tokens per second (50)
print("loaded", MODEL, round(time.time() - t_all, 1), "s", flush=True)

score = np.zeros(0, np.float32)
for i, (secs, desc) in enumerate(SECTIONS):
    torch.manual_seed(100 + i)
    t0 = time.time()
    if len(score) == 0:
        inp = proc(text=[desc], padding=True, return_tensors="pt")
        new_tokens = int(secs * FR)
        prompt_len = 0
    else:
        tail = score[-int(PROMPT_S * SR):]
        inp = proc(audio=tail, sampling_rate=SR, text=[desc], padding=True, return_tensors="pt")
        new_tokens = int(secs * FR)
        prompt_len = len(tail)
    with torch.no_grad():
        out = model.generate(**inp, do_sample=True, guidance_scale=3.5, max_new_tokens=new_tokens)
    x = out[0, 0].cpu().numpy().astype(np.float32)
    if prompt_len:
        x = x[prompt_len:] if len(x) > prompt_len + SR else x
    # tiny crossfade at the join
    if len(score):
        n = int(0.05 * SR)
        fade = np.linspace(0, 1, n, dtype=np.float32)
        x[:n] = x[:n] * fade + score[-n:] * (1 - fade) * 0  # continuation already starts where the tail ended
    score = np.concatenate([score, x])
    sf.write(OUT + "score_progress.wav", score, SR)
    print("section", i + 1, "done:", round(len(x) / SR, 1), "s of audio in", round(time.time() - t0, 1), "s", flush=True)

score /= max(1e-6, np.abs(score).max()) / 0.9
sf.write(OUT + "AFTERSKY_Entrance_Score.wav", score, SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + "AFTERSKY_Entrance_Score.wav", "-c:a", "libvorbis", "-q:a", "6",
                OUT + "AFTERSKY_Entrance_Score.ogg"], check=True)
os.remove(OUT + "score_progress.wav")
print("score done:", round(len(score) / SR, 1), "s, total", round((time.time() - t_all) / 60, 1), "min", flush=True)
