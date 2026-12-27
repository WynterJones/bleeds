#!/usr/bin/env python3
"""Synthesize a bespoke 45-second PS2-inspired ambient obsidian glass-pad & tactile chime soundtrack."""

from __future__ import annotations

import math
import struct
import subprocess
import wave
from pathlib import Path

SR = 48000
DUR = 45.0
N = int(SR * DUR)
OUT_DIR = Path(__file__).resolve().parent.parent / "video"
OUT_WAV = OUT_DIR / "soundtrack_raw.wav"
OUT_MP3 = OUT_DIR / "soundtrack.mp3"

# 7 chapters synced to the 45s kinetic typography video:
# 0.0s  - Ch1: Boot / Why AI agents lose track (ethereal PS2 glass pad swell)
# 6.5s  - Ch2: The 144 MB daemon tax (tense low obsidian drone + pulse)
# 13.0s - Ch3: Enter BLEEDS (crimson crystalline chord bloom + shimmer)
# 20.5s - Ch4: 6.5 ms queries & 122x faster lane planning (crisp rhythmic glass arp)
# 27.5s - Ch5: 16 agents race, 1 wins, 0 corruption (tight percussive glass ticks -> lock chime)
# 34.5s - Ch6: Drop-in bd compatibility (warm lush major-9th PS2 BIOS pad)
# 40.0s - Ch7: One-line install CTA (clean resonant resolve + gentle fade out)

CHORDS = [
    # (start_s, end_s, freqs_hz, tension)
    (0.0, 6.5, [110.0, 164.81, 220.0, 246.94, 329.63], 0.15),      # Aadd9 (BIOS float)
    (6.5, 13.0, [87.31, 130.81, 174.61, 207.65, 261.63], 0.45),    # Fm7 (monolith weight)
    (13.0, 20.5, [98.0, 146.83, 196.0, 246.94, 293.66], 0.25),     # Gmaj7 (crimson dawn)
    (20.5, 27.5, [130.81, 196.0, 246.94, 293.66, 392.0], 0.20),    # Cmaj9 (velocity)
    (27.5, 34.5, [110.0, 164.81, 220.0, 261.63, 329.63], 0.30),    # Am7 (16-agent race)
    (34.5, 40.0, [146.83, 220.0, 261.63, 329.63, 440.0], 0.15),    # Dm9 (drop-in harmony)
    (40.0, 45.0, [110.0, 164.81, 220.0, 329.63, 440.0], 0.10),     # A5/9 resolve
]

CHAPTER_CHIMES = [
    (0.25, [440.0, 659.25, 880.0], 0.32),      # PS2 boot glass bell
    (6.50, [261.63, 311.13], 0.24),            # low tension toll
    (13.00, [392.0, 587.33, 783.99, 1174.66], 0.36),  # crystal bloom
    (20.50, [523.25, 659.25, 783.99], 0.28),   # crisp speed triad
    (27.50, [440.0, 523.25, 659.25], 0.26),    # race start
    (32.10, [880.0, 1318.51], 0.34),           # atomic lock click-chime!
    (34.50, [587.33, 880.0, 1174.66], 0.26),   # drop-in confirm
    (40.00, [440.0, 659.25, 880.0, 1318.51], 0.32),  # final signature chord
]


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = max(0.0, min(1.0, (x - edge0) / (edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    left = [0.0] * N
    right = [0.0] * N

    # 1. Lush PS2-style glass pad + warm sub-bass with gentle stereo detune
    for start_s, end_s, freqs, tension in CHORDS:
        i0 = max(0, int((start_s - 0.6) * SR))
        i1 = min(N, int((end_s + 0.8) * SR))
        sub_f = freqs[0] * 0.5
        for i in range(i0, i1):
            t = i / SR
            env_in = smoothstep(start_s - 0.6, start_s + 0.9, t)
            env_out = 1.0 - smoothstep(end_s - 0.6, end_s + 0.8, t)
            env = env_in * env_out
            if env <= 1e-5:
                continue

            # Deep sub-bass breathing pulse
            pulse = 0.82 + 0.18 * math.sin(2.0 * math.pi * (1.0 if tension > 0.3 else 0.5) * t)
            sub = 0.22 * math.sin(2.0 * math.pi * sub_f * t) * pulse

            pl = 0.0
            pr = 0.0
            for idx, f in enumerate(freqs):
                det = 0.0028 * (idx + 1)
                w1 = math.sin(2.0 * math.pi * (f * (1.0 - det)) * t)
                w2 = math.sin(2.0 * math.pi * (f * (1.0 + det)) * t)
                # Gentle 2nd/3rd glassy harmonic
                shimmer = 0.22 * math.sin(2.0 * math.pi * (f * 2.0) * t + 0.4 * idx)
                amp = 0.075 / (1.0 + 0.18 * idx)
                pl += amp * (w1 + shimmer)
                pr += amp * (w2 - 0.6 * shimmer)

            left[i] += (sub + pl) * env
            right[i] += (sub + pr) * env

    # 2. Rhythmic glass arpeggio ticks during Ch4 (speed) and Ch5 (16-agent race)
    arp_notes = [523.25, 659.25, 783.99, 987.77, 783.99, 659.25]
    step_s = 0.25
    t_cur = 20.5
    step_idx = 0
    while t_cur < 33.8:
        note_f = arp_notes[step_idx % len(arp_notes)]
        if t_cur >= 27.5:
            # Tighter, higher crystalline race ticks
            note_f = [440.0, 523.25, 659.25, 880.0][step_idx % 4]
        pan = -0.35 if (step_idx % 2 == 0) else 0.35
        i0 = int(t_cur * SR)
        dur_n = int(0.32 * SR)
        for k in range(dur_n):
            idx = i0 + k
            if idx >= N:
                break
            lt = k / SR
            env = math.exp(-lt * 13.0) * min(1.0, lt / 0.006)
            sig = 0.11 * env * (
                math.sin(2.0 * math.pi * note_f * lt)
                + 0.35 * math.sin(2.0 * math.pi * note_f * 2.0 * lt)
            )
            left[idx] += sig * (0.5 - pan * 0.5)
            right[idx] += sig * (0.5 + pan * 0.5)
        t_cur += (0.18 if t_cur >= 27.5 else step_s)
        step_idx += 1

    # 3. Crystalline PS2 glass chimes at every chapter beat
    for start_s, freqs, gain in CHAPTER_CHIMES:
        i0 = int(start_s * SR)
        dur_n = int(2.6 * SR)
        for k in range(dur_n):
            idx = i0 + k
            if idx >= N:
                break
            lt = k / SR
            env = math.exp(-lt * 2.4) * min(1.0, lt / 0.008)
            sl = 0.0
            sr = 0.0
            for j, f in enumerate(freqs):
                # Bell-like inharmonic glass shimmer
                w = math.sin(2.0 * math.pi * f * lt) + 0.25 * math.sin(2.0 * math.pi * f * 2.76 * lt) * math.exp(-lt * 4.5)
                pan = -0.3 + 0.6 * (j / max(1, len(freqs) - 1))
                sl += w * (0.5 - pan * 0.4)
                sr += w * (0.5 + pan * 0.4)
            scale = gain * env / max(1, len(freqs))
            left[idx] += sl * scale
            right[idx] += sr * scale

    # 4. Subtle global fade-in (0.3s) & fade-out (2.0s) + soft limiter
    buf = bytearray(N * 4)
    for i in range(N):
        t = i / SR
        fade = min(1.0, t / 0.3) * min(1.0, max(0.0, (DUR - t) / 1.8))
        l = math.tanh(left[i] * fade * 1.15) * 0.88
        r = math.tanh(right[i] * fade * 1.15) * 0.88
        struct.pack_into("<hh", buf, i * 4, int(l * 32767), int(r * 32767))

    with wave.open(str(OUT_WAV), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(bytes(buf))

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(OUT_WAV),
            "-af",
            "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-c:a",
            "libmp3lame",
            "-b:a",
            "192k",
            str(OUT_MP3),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    OUT_WAV.unlink(missing_ok=True)
    print(f"OK: {OUT_MP3} ({OUT_MP3.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
