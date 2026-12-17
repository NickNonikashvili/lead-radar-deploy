"""
Grow a Mutant: sound for the Mutant Reveal previews.

Reads the sound cues that reveal.js writes into timelines.json (render_previews.js writes that file), synthesizes every
sound from scratch (no samples), and puts the audio track into the preview videos:

    python make_sound.py              writes sound/<level>.wav and muxes it into ../1_Preview_Videos/<n>_<Level>.mp4,
                                      then rebuilds 0_All_Levels.mp4 with sound

Everything is soft on purpose (the game's owner wants no loud sounds): the mix peaks at -4 dB through a gentle limiter.
Each cue name below is a sound the game would play from its own SoundService at the same beat.
"""
import json
import math
import os
import shutil
import subprocess
import tempfile
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VIDEOS = os.path.join(HERE, "..", "1_Preview_Videos")
NAMES = {"pop": "1_Pop_Uncommon", "shine": "2_Shine_Epic", "climb": "3_Climb_Mythic", "run": "4_Run_Chromatic",
         "legend": "5_Legend_Eternal", "glitch": "6_Glitch_Tier12"}
SR = 44100
# each tier is a note higher on a major pentatonic scale, starting from C5
PENTA = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26]
C5 = 523.25


def note(tier, base=C5):
    return base * 2 ** (PENTA[max(1, min(12, tier)) - 1] / 12)


def t_(dur):
    return np.arange(int(dur * SR)) / SR


def env(t, attack, decay):
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-np.maximum(t - attack, 0) / decay)


def noise(n, seed):
    return np.random.default_rng(seed).standard_normal(n)


def lowpass(x, cutoff):
    """One-pole low-pass; cutoff may be an array (Hz) for sweeps."""
    c = np.broadcast_to(np.asarray(cutoff, dtype=float), x.shape)
    a = 1 - np.exp(-2 * math.pi * c / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += a[i] * (x[i] - acc)
        y[i] = acc
    return y


def band(x, lo, hi):
    return lowpass(x, hi) - lowpass(x, lo)


def sweep(f0, f1, dur, shape=1.0):
    t = t_(dur)
    f = f0 + (f1 - f0) * (t / dur) ** shape
    return np.sin(2 * math.pi * np.cumsum(f) / SR), t


def bell(f, dur=1.0, decay=0.45, amp=1.0):
    t = t_(dur)
    y = sum(a * np.sin(2 * math.pi * f * m * t) * np.exp(-t / (decay * d))
            for m, a, d in ((1, 1, 1), (2.0, 0.35, 0.6), (3.0, 0.18, 0.4), (4.2, 0.08, 0.25)))
    return amp * y * np.clip(t / 0.004, 0, 1)


def thump(strength=1.0, f0=95, f1=42):
    s, t = sweep(f0, f1, 0.4, 0.5)
    click = lowpass(noise(len(t), 3), 900) * np.exp(-t / 0.02)
    return strength * (0.9 * s * env(t, 0.003, 0.12) + 0.5 * click)


def whoosh(dur, amp, seed=1, up=True):
    t = t_(max(dur, 0.12))
    k = t / t[-1]
    cut = 400 + 3200 * (k if up else 1 - k)
    shape = np.sin(math.pi * k) ** 1.5
    return amp * lowpass(noise(len(t), seed), cut) * shape * 2.2


# ------------------------------------------------------------------ the cues
def cue(name, a, b, seed):
    r = np.random.default_rng(seed)
    if name == "tick":       # the counter: a tiny pluck, a note higher per tier
        f = note(int(a), 1046.5) * (1 + r.uniform(-0.01, 0.01))
        t = t_(0.06)
        return 0.085 * np.sin(2 * math.pi * f * t) * env(t, 0.001, 0.015)
    if name == "flip":       # the egg flips to the next tier: an upward whoop, then a bell in the tier's note
        s, t = sweep(380, 1250, 0.16, 0.7)
        y = np.zeros(int(0.9 * SR))
        y[:len(s)] += 0.12 * s * env(t, 0.01, 0.08)
        bl = bell(note(int(a)), 0.8, 0.35, 0.28)
        o = int(0.1 * SR)
        y[o:o + len(bl)] += bl[:len(y) - o]
        return y
    if name == "whoosh":
        return whoosh(a, 0.16 * (b or 0.6), seed)
    if name == "thump":
        return 0.55 * thump(a or 0.7)
    if name == "crack":      # a crack in the shell: a crisp snap
        t = t_(0.09)
        n = band(noise(len(t), seed), 1800, 7000)
        clicks = sum(np.exp(-np.maximum(t - d, 0) / 0.006) * (t >= d) for d in (0, 0.018, 0.041))
        return 0.32 * n * clicks
    if name == "pop":        # a bonus bursts out: a bubbly bloop
        s, t = sweep(260, 980, 0.1, 0.6)
        return 0.3 * s * env(t, 0.004, 0.05)
    if name == "swish":
        return whoosh(0.28, 0.12 if a == 0 else 0.09, seed)
    if name == "ding":       # a bonus lands in the counter
        return bell(note(int(a), 1046.5), 1.0, 0.4, 0.24)
    if name == "tierup":     # TIER UP: a quick rising arpeggio
        y = np.zeros(int(1.4 * SR))
        for i, st in enumerate((0, 4, 7, 12)):
            bl = bell(note(int(a)) * 2 ** (st / 12), 1.0, 0.35, 0.2)
            o = int(i * 0.07 * SR)
            y[o:o + len(bl)] += bl[:len(y) - o]
        return y
    if name == "riser":      # the charge: noise and a tone climbing, trembling faster and faster
        t = t_(a)
        k = t / a
        s = np.sin(2 * math.pi * np.cumsum(180 + 1100 * k ** 1.6) / SR)
        trem = 0.6 + 0.4 * np.sin(2 * math.pi * np.cumsum(6 + 26 * k) / SR)
        n = lowpass(noise(len(t), seed), 500 + 5000 * k)
        return (b or 0.7) * (0.12 * s + 0.16 * n) * trem * k ** 1.4
    if name == "boom":       # the burst: a soft low boom with a shimmer on top
        t = t_(2.2)
        low, _ = sweep(80, 38, 2.2, 0.4)
        n = lowpass(noise(len(t), seed), 700) * np.exp(-t / 0.25)
        y = (0.9 * low * env(t, 0.005, 0.5) + 0.6 * n) * 0.45 * (a or 0.8)
        for i, st in enumerate((0, 7, 12, 16, 19)):
            bl = bell(1046.5 * 2 ** (st / 12), 1.6, 0.5, 0.06 * (a or 0.8))
            o = int((0.05 + i * 0.03) * SR)
            y[o:o + len(bl)] += bl[:len(y) - o]
        return y
    if name == "letter":     # a title letter slams in
        t = t_(0.08)
        return 0.11 * (np.sin(2 * math.pi * (520 + 35 * a) * t) * env(t, 0.001, 0.02) + 0.4 * lowpass(noise(len(t), seed), 2500) * np.exp(-t / 0.008))
    if name == "fanfare":    # the rarity: a chord arpeggio, longer for rarer tiers; tier 12 goes out of tune
        tier = int(a)
        steps = [0, 4, 7, 12, 16, 19, 24][:3 + min(4, tier // 3)]
        y = np.zeros(int(2.6 * SR))
        for i, st in enumerate(steps):
            f = 523.25 * 2 ** (st / 12) * (2 ** (r.uniform(-1.5, 1.5) / 12) if tier == 12 else 1)
            bl = bell(f, 1.8, 0.7, 0.16)
            o = int(i * 0.085 * SR)
            y[o:o + len(bl)] += bl[:len(y) - o]
        return y
    if name == "sparkle":    # the shine sweeping across the title
        y = np.zeros(int(0.8 * SR))
        for i in range(5):
            bl = bell(r.uniform(2400, 4200), 0.4, 0.12, 0.05)
            o = int(i * 0.06 * SR)
            y[o:o + len(bl)] += bl[:len(y) - o]
        return y
    if name == "confetti":   # little pops from the cannons
        y = np.zeros(int(0.7 * SR))
        for i in range(9):
            t = t_(0.03)
            p = 0.09 * band(noise(len(t), seed + i), 600, 5000) * np.exp(-t / 0.006)
            o = int(r.uniform(0, 0.4) * SR)
            y[o:o + len(p)] += p
        return y
    if name == "hum":        # the tunnel: a low engine and wind, rising as it speeds up
        t = t_(a)
        k = t / a
        f = 55 + 55 * k
        ph = 2 * math.pi * np.cumsum(f) / SR
        tone = np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
        wind = lowpass(noise(len(t), seed), 300 + 1500 * k)
        fade = np.clip(t / 0.4, 0, 1) * np.clip((a - t) / 0.5, 0, 1)
        return 0.06 * (tone + 1.6 * wind) * fade * (0.6 + 0.4 * k)
    if name == "gate":       # through a gate: a whoosh, a soft kick and the tier's note
        y = np.zeros(int(1.0 * SR))
        w = whoosh(0.3, 0.13, seed)
        y[:len(w)] += w
        k = 0.4 * thump(0.6, 120, 50)
        y[:len(k)] += k
        bl = bell(note(int(a)), 0.8, 0.3, 0.16)
        o = int(0.02 * SR)
        y[o:o + len(bl)] += bl[:len(y) - o]
        return y
    if name == "zap":        # lightning strikes the egg
        t = t_(0.35)
        n = noise(len(t), seed)
        crackle = n * (r.random(len(t)) < 0.08)
        return 0.22 * (band(n, 900, 6000) * np.exp(-t / 0.07) + 0.6 * crackle * np.exp(-t / 0.12))
    if name == "swell":      # into the dark (b = -1) or toward the opening (b = 1)
        s, t = sweep(600, 150, a) if b < 0 else sweep(180, 900, a, 1.5)
        k = t / a
        shape = (1 - k) if b < 0 else k ** 1.5
        return 0.12 * s * shape * np.clip(t / 0.05, 0, 1)
    if name == "heartbeat":  # lub-dub
        y = np.zeros(int(0.7 * SR))
        for o, s in ((0, 1.0), (0.16, 0.7)):
            k = thump(s, 70, 40)
            i = int(o * SR)
            y[i:i + len(k)] += 0.55 * k[:len(y) - i]
        return y
    if name == "tear":       # tier 12: the ring tears in two
        s, t = sweep(1400, 90, 0.4, 0.6)
        return 0.18 * (np.sign(s) * 0.5 + 0.5 * band(noise(len(t), seed), 300, 4000)) * env(t, 0.005, 0.15)
    if name in ("glitch", "blip"):  # tier 12: square-ish blips, the error sound at half speed in spirit
        dur = a if name == "glitch" else 0.09
        t = t_(dur)
        y = np.zeros(len(t))
        step = int(0.06 * SR)
        for i in range(0, len(t), step):
            if name == "glitch" and r.random() < 0.45:
                continue
            f = r.choice([220, 277, 330, 415, 554])
            seg_t = t[:min(step, len(t) - i)]
            y[i:i + len(seg_t)] = np.sign(np.sin(2 * math.pi * f * seg_t)) * np.exp(-seg_t / 0.03)
        return (0.05 if name == "glitch" else 0.07) * lowpass(y, 2500)
    if name == "chime":      # the server announcement
        y = np.zeros(int(1.3 * SR))
        for i, f in enumerate((784, 1046.5)):
            bl = bell(f, 1.0, 0.4, 0.14)
            o = int(i * 0.14 * SR)
            y[o:o + len(bl)] += bl[:len(y) - o]
        return y
    raise ValueError("unknown cue " + name)


def comb_room(x, delays=(0.029, 0.037, 0.043), g=0.55, mix_=0.14):
    """A small room: three feedback combs (processed one delay-length block at a time)."""
    out = np.zeros_like(x)
    for d in delays:
        n = int(d * SR)
        y = x.copy()
        for i in range(n, len(y), n):
            y[i:i + n] += g * y[i - n:i - n + len(y[i:i + n])]
        out += y
    return x + mix_ * lowpass(out / len(delays), 4000)


def render_level(lv, data):
    T = data["T"]
    dur = T["end"] + 0.05
    mix = np.zeros(int(dur * SR) + SR * 3)
    for i, (t, name, a, b) in enumerate(data["sound"]):
        y = cue(name, a, b, seed=1000 + i)
        o = int(t * SR)
        mix[o:o + len(y)] += y[:len(mix) - o]
    mix = mix[:int(dur * SR)]
    mix = comb_room(mix)
    fade = np.clip((T["end"] - np.arange(len(mix)) / SR) / 0.3, 0, 1)   # the video fades out over its last 0.3 s
    mix *= fade
    mix /= max(1e-9, np.abs(mix).max())
    mix = np.tanh(1.4 * mix) / np.tanh(1.4) * 10 ** (-4 / 20)
    st = np.stack([mix, mix], axis=1)
    os.makedirs(os.path.join(HERE, "sound"), exist_ok=True)
    path = os.path.join(HERE, "sound", lv + ".wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    return path


def mux(video, audio):
    tmp = video + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", audio, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, video)


def main():
    tl = json.load(open(os.path.join(HERE, "timelines.json")))
    for lv, name in NAMES.items():
        wav = render_level(lv, tl[lv])
        mux(os.path.join(VIDEOS, name + ".mp4"), wav)
        print("sound", lv, len(tl[lv]["sound"]), "cues ->", name + ".mp4")
    # the reel, all six back to back
    with tempfile.TemporaryDirectory() as d:
        lst = os.path.join(d, "list.txt")
        with open(lst, "w") as f:
            for name in NAMES.values():
                f.write("file '%s'\n" % os.path.abspath(os.path.join(VIDEOS, name + ".mp4")))
        out = os.path.join(VIDEOS, "0_All_Levels.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out], check=True)
        print("wrote", out)


if __name__ == "__main__":
    main()
