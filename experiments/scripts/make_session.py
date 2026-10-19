"""Generate a synthetic sensor session for the ablation, without the machine.

What is modeled faithfully (from the nano firmware and Master.py):
  - the state cycle: Running, RampDown 400 ms, Pause 3 to 6 s (random),
    RampUp 400 ms, with smoothstep ramps
  - chan6 exactly as the bridge sends it: 1 only while Running, 0 during
    ramps and pause
  - speed, acceleration, jerk and |distance difference| computed with the
    same formulas and the same moving-average filter (window 5) as Master.py

What is assumed, and must be disclosed in the paper:
  - the distance profile. The sensor travels past a vase-shaped column of
    shards; distance is modeled as a smooth double-bulge profile with gaps
    where no shard faces the sensor. Real shard geometry is not reproduced.

  - the pause lengths used for the study sessions (see below). The firmware
    draws 3 to 6 s; the sessions use 4.2 to 7.2 s so that the full rest
    (ramps + pause) matches the 5 to 8 s observed in the gallery.

Output: a CSV that replay_osc.py reads directly.

Exact commands for the study sessions (seed = session number 1-4):
    # normal rests (5-8 s): session_long_s1..s4
    python make_session.py --cycles 8 --stroke-min 30 --stroke-max 45 \
        --pause-min 4.2 --pause-max 7.2 --seed 1 --out session_long_s1.csv
    # short rests (2.5-4 s): session_restshort_s1..s4
    python make_session.py --cycles 8 --stroke-min 30 --stroke-max 45 \
        --pause-min 1.7 --pause-max 3.2 --seed 1 --out session_restshort_s1.csv
    # long rests (10-16 s): session_restlong_s1..s4
    python make_session.py --cycles 8 --stroke-min 30 --stroke-max 45 \
        --pause-min 9.2 --pause-max 15.2 --seed 1 --out session_restlong_s1.csv
The same seed gives the same phrases in all three; only the rests differ.
"""
import argparse
import collections
import csv
import math
import random


def smoothstep(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def distance_at(pos, rng_gaps, near=120.0, far=620.0):
    """pos 0 = top, 1 = bottom. Returns distance in mm."""
    # vase radius: two bulges, narrow neck and foot (in the spirit of the diagram)
    radius = 0.55 + 0.25 * math.sin(math.pi * pos * 2.0) ** 2 - 0.15 * math.cos(math.pi * pos) ** 8
    d = far - (far - near) * radius
    # gaps between shards: the beam misses and reads the far wall
    for a, b in rng_gaps:
        if a <= pos <= b:
            return far + 150.0
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cycles", type=int, default=12)
    ap.add_argument("--stroke", type=float, default=8.0,
                    help="seconds of Running per cycle at full speed (measure from the gallery recording)")
    ap.add_argument("--stroke-min", type=float, default=None, help="if set with --stroke-max, each cycle's running time is drawn from this range")
    ap.add_argument("--stroke-max", type=float, default=None)
    ap.add_argument("--rate", type=float, default=10.0, help="readings per second (effective rate was about 10)")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--noise", type=float, default=2.0, help="sensor noise, mm")
    ap.add_argument("--pause-min", type=float, default=3.0, help="shortest pause, seconds (firmware: 3)")
    ap.add_argument("--pause-max", type=float, default=6.0, help="longest pause, seconds (firmware: 6)")
    ap.add_argument("--out", default="session_synthetic.csv")
    a = ap.parse_args()

    rng = random.Random(a.seed)
    gaps = [(0.18, 0.21), (0.47, 0.52), (0.78, 0.80)]
    dt = 1.0 / a.rate
    ramp, pmin, pmax = 0.4, a.pause_min, a.pause_max

    # build the state timeline; motion alternates direction at each pause
    segments = []
    for _ in range(a.cycles):
        st = rng.uniform(a.stroke_min, a.stroke_max) if a.stroke_min is not None else a.stroke
        rate = 1.0 / (st + ramp)  # fraction of travel per second, so each cycle covers the full travel
        segments += [("running", st, rate), ("ramp_down", ramp, rate),
                     ("pause", rng.uniform(pmin, pmax), rate), ("ramp_up", ramp, rate)]

    filt = collections.deque(maxlen=5)
    rows = []
    t, pos, direction = 0.0, 0.0, 1
    last = {"dist": None, "speed": None, "acc": None}
    for name, dur, full_rate in segments:
        steps = max(1, int(round(dur / dt)))
        for i in range(steps):
            frac = (i + 1) / steps
            if name == "running":
                v = 1.0
            elif name == "ramp_down":
                v = 1.0 - smoothstep(frac)
            elif name == "ramp_up":
                v = smoothstep(frac)
            else:
                v = 0.0
            pos = min(max(pos + direction * v * full_rate * dt, 0.0), 1.0)

            raw = distance_at(pos, gaps) + rng.gauss(0, a.noise)
            filt.append(raw)
            dist = sum(filt) / len(filt)

            speed = (dist - last["dist"]) / (dt * 10) if last["dist"] is not None else 0.0
            acc = (speed - last["speed"]) / dt if last["speed"] is not None else 0.0
            jerk = (acc - last["acc"]) / dt if last["acc"] is not None else 0.0
            diff = abs(dist - last["dist"]) if last["dist"] is not None else 0.0
            board = 1 if name == "running" else 0

            rows.append([round(t, 4), raw, dist, speed, acc, diff, jerk, board])
            last = {"dist": dist, "speed": speed, "acc": acc}
            t += dt
        if name == "pause":
            direction = -direction  # reversal is applied at the pause, as in the firmware

    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["t", "Raw Distance (mm)", "Filtered Distance (mm)", "Speed (cm/s)",
                    "Acceleration (cm/s²)", "Distance Diff (mm)", "Jerk (cm/s³)", "board"])
        w.writerows(rows)
    print(f"wrote {len(rows)} readings, {t:.1f} s, {a.cycles} cycles -> {a.out}")


if __name__ == "__main__":
    main()
