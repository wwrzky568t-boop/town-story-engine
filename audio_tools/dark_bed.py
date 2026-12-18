"""A dark, building instrumental bed for spooky stories (numpy only), saved as <clip>/audio/music.wav.

    python audio_tools/dark_bed.py <clip_dir> --dur 36 --build 13.2 --heart 20 --drop 28.5 31.9

- 0 .. build: a low minor drone + sparse music-box notes (eerie, quiet)
- build .. heart: a slow low pulse joins and the drone swells
- heart .. drop: heartbeats (lub-dub) that speed up, the drone keeps rising
- drop: silence (so the twist hits hard), then a soft music-box return to the end
"""
import argparse
import os

import numpy as np
import soundfile as sf

SR = 48000


def t_(d):
    return np.arange(int(d * SR)) / SR


def put(out, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(out):
        return
    x = x[: len(out) - i]
    out[i:i + len(x)] += g * x


def pluck(f, d=1.6):
    t = t_(d)
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t) + 0.08 * np.sin(2 * np.pi * 3 * f * t)) \
        * np.minimum(1, t / 0.003) * np.exp(-t * 3.2)


def boom(f0=55, d=0.6):
    t = t_(d)
    return np.sin(2 * np.pi * np.cumsum(f0 + 60 * np.exp(-t * 18)) / SR) * np.minimum(1, t / 0.004) * np.exp(-t * 6)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip")
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--build", type=float, default=None)
    ap.add_argument("--heart", type=float, default=None)
    ap.add_argument("--drop", type=float, nargs=2, default=None)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    rs = np.random.RandomState(a.seed)
    n = int(a.dur * SR) + SR
    t = np.arange(n) / SR
    build = a.build if a.build is not None else a.dur * 0.35
    heart = a.heart if a.heart is not None else a.dur * 0.55
    d0, d1 = a.drop if a.drop else (a.dur + 1, a.dur + 1)
    # rising intensity 0.35 -> 1 from build to the drop
    lvl = 0.35 + 0.65 * np.clip((t - build) / max(0.1, d0 - build), 0, 1) ** 1.5
    # drone: D minor (D2, A2, F3) with slow beating, plus soft filtered wind
    drone = (np.sin(2 * np.pi * 73.42 * t) + 0.7 * np.sin(2 * np.pi * 110.0 * t + 0.3 * np.sin(2 * np.pi * 0.13 * t))
             + 0.35 * np.sin(2 * np.pi * 174.6 * t) + 0.25 * np.sin(2 * np.pi * 73.9 * t))
    drone *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.21 * t)
    wind = np.convolve(rs.randn(n), np.ones(400) / 400, "same") * 6
    out = (drone * 0.22 + wind * 0.05 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t))) * lvl
    # music box: sparse minor notes before the drop, and a soft return after it
    notes = [587.3, 698.5, 880.0, 1108.7, 1174.7, 880.0, 698.5, 659.3]
    tt, k = 0.2, 0
    while tt < a.dur:
        if not (d0 - 0.05 <= tt < d1 + 0.3) and (tt < build + 2 or tt > d1):
            put(out, pluck(notes[k % len(notes)]), tt, 0.09)
            k += 1
        tt += 0.62 if tt < build else 0.9
    # low pulse from the build
    tt = build
    while tt < heart:
        put(out, boom(48, 0.7), tt, 0.35)
        tt += 60 / 72
    # heartbeat, speeding up toward the drop
    tt, bpm = heart, 80.0
    while tt < d0 - 0.25:
        put(out, boom(60, 0.25), tt, 0.55)
        put(out, boom(52, 0.3), tt + 0.16, 0.42)
        bpm = min(150.0, bpm + 7)
        tt += 60 / bpm
    # the drop: silence (short fades)
    fade = int(0.08 * SR)
    i0, i1 = int(d0 * SR), int(d1 * SR)
    if i0 < n:
        out[i0:min(n, i0 + fade)] *= np.linspace(1, 0, min(n, i0 + fade) - i0)
        out[i0 + fade:min(n, i1)] = 0
    out = out[: int(a.dur * SR)]
    out /= max(1e-9, np.abs(out).max()) / 0.8
    os.makedirs(os.path.join(a.clip, "audio"), exist_ok=True)
    p = os.path.join(a.clip, "audio", "music.wav")
    sf.write(p, out.astype(np.float32), SR)
    print("music ->", p)


if __name__ == "__main__":
    main()
