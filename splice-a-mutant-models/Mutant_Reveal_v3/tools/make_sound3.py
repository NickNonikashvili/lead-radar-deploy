"""
Grow a Mutant: sound for the Mutant Reveal v3 previews (dark and loud).

Reads each level's timeline.json (written by reveal3d.py) and synthesizes the whole track from scratch, no samples:

    python make_sound3.py TIMELINE.json OUT.wav

The sounds, in order: a low drone that steps up a note at every gate, a launch boom, a slam per gate (sub kick, crash,
glass, a dark gong in the new tier's note), counter ticks, a heartbeat that speeds up through the long gaps, a war horn
when the number locks, cracks and a riser while the core cracks, a huge boom at the burst, a heavy landing, a punch per
title letter and a horn chord on the card. Tier 12 adds torn square-wave blips and the horn goes out of tune.
Each cue name is a sound the game plays from SoundService at the same beat (see the spec's sound table).
"""
import json
import math
import sys
import wave

import numpy as np

SR = 44100
# a dark minor pentatonic: each tier one step higher, from A
MINOR = [0, 3, 5, 7, 10, 12, 15, 17, 19, 22, 24, 27]
A1 = 55.0


def tier_f(tier, base=A1):
    return base * 2 ** (MINOR[max(1, min(12, tier)) - 1] / 12)


def t_(dur):
    return np.arange(int(max(dur, 0.001) * SR)) / SR


def env(t, attack, decay):
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-np.maximum(t - attack, 0) / decay)


def noise(n, seed):
    return np.random.default_rng(seed).standard_normal(n)


def lowpass(x, cutoff):
    """One-pole low-pass; cutoff may be an array (Hz) for sweeps."""
    c = np.broadcast_to(np.asarray(cutoff, dtype=float), np.shape(x))
    a = (1 - np.exp(-2 * math.pi * c / SR)).tolist()
    xs = np.asarray(x, dtype=float).tolist()
    out = [0.0] * len(xs)
    acc = 0.0
    for i, v in enumerate(xs):
        acc += a[i] * (v - acc)
        out[i] = acc
    return np.array(out)


def band(x, lo, hi):
    return lowpass(x, hi) - lowpass(x, lo)


def sweep(f0, f1, dur, shape=1.0):
    t = t_(dur)
    f = f0 + (f1 - f0) * (t / dur) ** shape
    return np.sin(2 * math.pi * np.cumsum(f) / SR), t


def add(mix, y, at, gain=1.0):
    o = int(at * SR)
    if o >= len(mix) or o + len(y) <= 0:
        return
    if o < 0:
        y, o = y[-o:], 0
    n = min(len(y), len(mix) - o)
    mix[o:o + n] += gain * y[:n]


def saw(f, t, seed=0):
    ph = np.cumsum(np.broadcast_to(f, t.shape)) / SR + np.random.default_rng(seed).random()
    return 2 * (ph % 1.0) - 1


# ------------------------------------------------------------------ the sounds
def kick(strength=1.0, f0=95, f1=30, dur=0.6):
    s, t = sweep(f0, f1, dur, 0.45)
    click = lowpass(noise(len(t), 3), 1500) * np.exp(-t / 0.012)
    return strength * (1.0 * s * env(t, 0.002, 0.2) + 0.35 * click)


def gong(f, dur=2.0, amp=1.0, seed=0):
    """A dark metal clang: inharmonic partials, the low ones ring longest."""
    t = t_(dur)
    r = np.random.default_rng(seed)
    y = np.zeros(len(t))
    for m, a, d in ((1.0, 1.0, 1.0), (2.76, 0.55, 0.5), (5.40, 0.3, 0.25), (8.93, 0.16, 0.12), (1.5, 0.3, 0.7)):
        y += a * np.sin(2 * math.pi * f * m * (1 + r.uniform(-0.004, 0.004)) * t) * np.exp(-t / (0.9 * d))
    return amp * y * np.clip(t / 0.003, 0, 1)


def crash(dur=1.2, amp=1.0, seed=0, lo=500, hi=7000, decay=0.25):
    t = t_(dur)
    return amp * band(noise(len(t), seed), lo, hi) * env(t, 0.002, decay)


def glass(dur=0.7, amp=1.0, seed=0):
    t = t_(dur)
    r = np.random.default_rng(seed)
    n = band(noise(len(t), seed), 2500, 11000)
    grit = (r.random(len(t)) < 0.03) * r.uniform(-1, 1, len(t))
    return amp * (0.6 * n + 1.4 * grit) * env(t, 0.001, 0.18)


def whoosh(dur, amp, seed=1, up=True):
    t = t_(max(dur, 0.12))
    k = t / t[-1]
    cut = 300 + 3500 * (k if up else 1 - k) ** 1.5
    shape = (k ** 2.2) if up else np.sin(math.pi * k) ** 1.5
    return amp * lowpass(noise(len(t), seed), cut) * shape * 2.4


def heartbeat(amp=1.0):
    y = np.zeros(int(0.6 * SR))
    for o, s in ((0, 1.0), (0.17, 0.72)):
        k = kick(s, 62, 34, 0.35)
        add(y, k, o)
    return amp * y


def tick(tier, amp, seed):
    t = t_(0.03)
    f = tier_f(tier, 880) * (1 + 0.01 * ((seed * 7) % 5 - 2))
    return amp * (np.sin(2 * math.pi * f * t) * 0.6 + band(noise(len(t), seed), 1200, 4000)) * env(t, 0.0008, 0.007)


def horn(f, dur, amp=1.0, detune=0.0, seed=0):
    """A war horn: a brassy saw stack whose filter opens on the attack, with a slow vibrato."""
    t = t_(dur + 0.8)
    vib = 1 + 0.006 * np.sin(2 * math.pi * 5.2 * t) * np.clip((t - 0.25) / 0.3, 0, 1)
    wob = 1 + detune * np.sin(2 * math.pi * 1.7 * t + 1.3) if detune else 1
    y = np.zeros(len(t))
    for m, a, d in ((1.0, 1.0, 0.0), (1.0, 0.8, 0.006), (1.5, 0.5, 0.003), (0.5, 0.9, 0.0), (2.0, 0.35, -0.004)):
        y += a * saw(f * m * (1 + d) * vib * wob, t, seed + int(m * 10))
    att = np.clip(t / 0.07, 0, 1)
    rel = np.clip((dur + 0.8 - t) / 0.8, 0, 1) ** 1.5 * np.where(t < dur, 1.0, np.clip(1 - (t - dur) / 0.8, 0, 1))
    cut = 280 + 2600 * env(t, 0.09, 0.5) + 500 * np.clip(t / dur, 0, 1)
    return amp * 0.22 * lowpass(y, cut) * att * rel


def riser(dur, amp, seed):
    t = t_(dur)
    k = t / dur
    s = np.sin(2 * math.pi * np.cumsum(70 + 500 * k ** 1.8) / SR)
    trem = 0.6 + 0.4 * np.sin(2 * math.pi * np.cumsum(5 + 30 * k) / SR)
    n = lowpass(noise(len(t), seed), 300 + 6000 * k ** 1.5)
    return amp * (0.5 * s + 0.7 * n) * trem * k ** 1.6


def snap(seed, amp=1.0):
    t = t_(0.12)
    n = band(noise(len(t), seed), 1500, 8000)
    clicks = sum(np.exp(-np.maximum(t - d, 0) / 0.006) * (t >= d) for d in (0, 0.016, 0.037))
    return amp * (n * clicks + 0.5 * kick(0.4, 140, 60, 0.12)[:len(t)])


def boom(amp, seed):
    t = t_(3.2)
    low, _ = sweep(75, 24, 3.2, 0.35)
    n = lowpass(noise(len(t), seed), 900) * env(t, 0.004, 0.45)
    hi = band(noise(len(t), seed + 1), 800, 6000) * env(t, 0.002, 0.2)
    return amp * (1.1 * low * env(t, 0.004, 0.9) + 0.8 * n + 0.35 * hi)


def blip_burst(dur, seed, amp=1.0):
    """Tier 12: torn square-wave blips, bit-crushed."""
    r = np.random.default_rng(seed)
    t = t_(dur)
    y = np.zeros(len(t))
    step = int(0.045 * SR)
    for i in range(0, len(t), step):
        if r.random() < 0.35:
            continue
        f = r.choice([110, 147, 220, 311, 440, 622, 880])
        st = t[:min(step, len(t) - i)]
        y[i:i + len(st)] = np.sign(np.sin(2 * math.pi * f * st)) * np.exp(-st / 0.04)
    y = np.round(y * 4) / 4
    return amp * lowpass(y, 3500)


def chime(amp=1.0):
    y = np.zeros(int(1.4 * SR))
    for i, f in enumerate((587.3, 880.0)):
        t = t_(1.2)
        b = sum(a * np.sin(2 * math.pi * f * m * t) * np.exp(-t / (0.4 * d)) for m, a, d in ((1, 1, 1), (2, 0.3, 0.5), (3, 0.12, 0.3)))
        add(y, b * np.clip(t / 0.004, 0, 1), i * 0.14)
    return amp * y


def hall(x, delays=(0.031, 0.043, 0.057, 0.073, 0.089), g=0.62, wet=0.24):
    out = np.zeros_like(x)
    for d in delays:
        n = int(d * SR)
        y = x.copy()
        for i in range(n, len(y), n):
            y[i:i + n] += g * y[i - n:i - n + len(y[i:i + n])]
        out += y
    return x + wet * lowpass(out / len(delays), 2600)


# ------------------------------------------------------------------ one level
def render(T):
    R = T["R"]
    G = R == 12
    hits, strain = T["hits"], T["strain"]
    end = T["end"]
    n = int((end + 0.05) * SR)
    mix = np.zeros(n + SR * 4)
    seed = [100]

    def nx():
        seed[0] += 1
        return seed[0]

    # 1) the drone bed: detuned saws that step up a note at every gate, the filter opening as the climb goes on
    t = np.arange(len(mix)) / SR
    tier_at = np.ones(len(mix))
    for i, h in enumerate(hits):
        tier_at[t >= h] = i + 2
    semis = np.array([MINOR[int(k) - 1] for k in tier_at]) * 0.5
    semis = lowpass(semis, 6.0)                        # glide 0.1 s between notes
    f = A1 * 2 ** (semis / 12)
    climb_k = np.clip((t - T["launch"]) / max(0.1, T["lock"] - T["launch"]), 0, 1)
    cut = 160 + 900 * climb_k ** 1.3 + 600 * np.clip((t - T["lock"]) / max(0.1, T["burst"] - T["lock"]), 0, 1) * (t < T["burst"])
    d = saw(f, t, 1) + saw(f * 1.006, t, 2) + 0.7 * saw(f * 1.498, t, 3) + 0.8 * np.sin(2 * math.pi * np.cumsum(f * 0.5) / SR)
    d = lowpass(d, cut)
    lvl = (0.35 + 0.65 * climb_k) * np.clip(t / 0.4, 0, 1)
    lvl *= np.where(t < T["burst"], 1.0, 0.45)   # the bed drops back after the burst
    lvl *= np.clip((end - t) / 0.4, 0, 1)
    mix += 0.16 * d * lvl
    # sub rumble that grows to the burst
    rum = lowpass(noise(len(mix), 7), 70) * 6
    mix += 0.25 * rum * climb_k ** 2 * (t < T["burst"] + 0.4) * np.clip((T["burst"] + 0.4 - t) / 0.4, 0, 1)

    # 2) launch
    add(mix, kick(1.1, 80, 28, 0.8), T["launch"])
    add(mix, whoosh(0.55, 0.35, nx(), up=True), T["launch"] - 0.5)
    add(mix, crash(1.0, 0.25, nx(), 200, 2500, 0.3), T["launch"])

    # 3) every gate: a pre-whoosh, then the slam
    prev = T["launch"]
    for i, h in enumerate(hits):
        k = i + 2
        s = 0.85 + 0.03 * i
        pre = min(0.4, (h - prev) * 0.55)
        add(mix, whoosh(pre, 0.3, nx(), up=True), h - pre)
        add(mix, kick(1.15 * s, 100, 30), h)
        add(mix, crash(1.3, 0.4 * s, nx()), h)
        add(mix, glass(0.8, 0.25 * s, nx()), h + 0.01)
        add(mix, gong(tier_f(k, 110), 2.2, 0.35 * s, nx()), h + 0.005)
        if G and i == len(hits) - 1:
            add(mix, blip_burst(0.9, nx(), 0.35), h - 0.8)
            add(mix, blip_burst(0.6, nx(), 0.4), h)
        prev = h

    # 4) counter ticks: steady while it climbs, slowing to a stop as it rolls onto X
    tk = T["launch"] + 0.1
    a1, lock = T["arc"][1], T["lock"]
    while tk < lock:
        if tk < a1:
            rate = 13.0
        else:
            u = (tk - a1) / max(0.05, lock - a1)
            rate = 3.5 + 11 * (1 - u) ** 2
        tier = 1 + sum(1 for h in hits if h <= tk)
        if all(abs(tk - h) > 0.05 for h in hits):
            add(mix, tick(tier, 0.12, nx()), tk)
        tk += 1.0 / rate

    # 5) heartbeat: through the long gaps (speeding up), and fast while the core cracks
    beats = []
    long_from = next((hits[i - 1] if i else T["launch"] for i, h in enumerate(hits)
                      if h - (hits[i - 1] if i else T["launch"]) > 1.05), None)
    if long_from is not None:
        tb = long_from + 0.2
        while tb < lock:
            k = (tb - long_from) / max(0.1, lock - long_from)
            beats.append(tb)
            tb += 0.78 - 0.33 * k
    tb = lock + 0.05
    while tb < T["burst"] - 0.15:
        beats.append(tb)
        tb += 0.34
    for b in beats:
        if all(abs(b - h) > 0.22 for h in hits):
            add(mix, heartbeat(0.55), b)

    # 6) the arc to the summit: a long whoosh; the riser starts as the number rolls
    add(mix, whoosh(T["arc"][1] - T["arc"][0] + 0.2, 0.28, nx(), up=False), T["arc"][0])
    add(mix, riser(T["burst"] - a1, 0.32, nx()), a1)

    # 7) the number locks on X: a slam and the war horn (two blasts from Mythic up; out of tune for tier 12)
    add(mix, kick(1.2, 90, 28, 0.7), lock)
    add(mix, crash(1.6, 0.4, nx(), 300, 5000, 0.35), lock)
    hf = tier_f(min(R, 11), 55) * (2 if R < 6 else 1)
    if R >= 6:
        add(mix, horn(hf, 0.32, 0.9, 0.02 if G else 0, nx()), lock + 0.02)
        add(mix, horn(hf, max(0.9, T["burst"] - lock - 0.1), 1.0, 0.03 if G else 0, nx()), lock + 0.48)
    else:
        add(mix, horn(hf, max(0.5, T["burst"] - lock - 0.05), 0.85, 0, nx()), lock + 0.02)

    # 8) cracks, closer and closer together
    cr = T["burst"] - lock
    m = 3 + min(R, 10)
    for j in range(m):
        u = (j / m) ** 0.6
        add(mix, snap(nx(), 0.4 + 0.3 * u), lock + 0.1 + u * (cr - 0.18))

    # 9) the burst
    add(mix, whoosh(0.45, 0.4, nx(), up=True), T["burst"] - 0.45)
    add(mix, boom(1.25, nx()), T["burst"])
    add(mix, gong(tier_f(min(R, 11), 55), 3.0, 0.45, nx()), T["burst"])
    if G:
        add(mix, blip_burst(0.5, nx(), 0.35), T["burst"])

    # 10) the landing
    add(mix, kick(1.25, 85, 26, 0.7), T["land"])
    add(mix, crash(0.9, 0.45, nx(), 150, 2500, 0.22), T["land"])
    if G:
        add(mix, blip_burst(0.6, nx(), 0.35), T["land"])

    # 11) the card: one punch per title letter, then a horn chord; confetti; the world-news chime
    word = T.get("title", "")
    for j, ch in enumerate(word):
        if ch != " ":
            add(mix, kick(0.45, 160 + 8 * j, 60, 0.18), T["card"] + 0.05 + 0.055 * j)
    tc = T["card"] + 0.08 + 0.055 * len(word)
    root = tier_f(min(R, 11), 110)
    for mlt, a in ((1.0, 0.7), (1.5, 0.5), (2.0, 0.4), (0.5, 0.6)):
        add(mix, horn(root * mlt, 1.3, a, 0.02 if G else 0, nx()), tc)
    add(mix, gong(root, 2.5, 0.35, nx()), tc)
    if R >= 4:
        for j in range(10):
            add(mix, crash(0.05, 0.12, nx(), 600, 5000, 0.008), T["card"] + 0.1 + 0.05 * j)
    if T.get("news"):
        add(mix, chime(0.25), T["card"] + 0.55)

    # master: a dark hall, then a hard limiter: loud, peaks at -1 dB
    mix = mix[:n]
    mix = hall(mix)
    mix *= np.clip((end - np.arange(len(mix)) / SR) / 0.35, 0, 1)
    mix /= max(1e-9, np.abs(mix).max())
    mix = np.tanh(2.4 * mix) / np.tanh(2.4) * 10 ** (-1 / 20)
    return mix


def write_wav(path, mix):
    st = np.stack([mix, mix], axis=1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(st, -1, 1) * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    T = json.load(open(sys.argv[1]))
    write_wav(sys.argv[2], render(T))
    print("sound ->", sys.argv[2])
