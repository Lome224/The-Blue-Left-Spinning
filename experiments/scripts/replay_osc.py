"""Replay a logged sensor session into Max, with the original timing.

Reads a CSV written by Master.py (with the two logging fixes applied:
precise time in column "t" and board status in column "board") and sends
/chan1 to /chan6 to 127.0.0.1:8000, exactly as the live bridge does.

Usage:
    python replay_osc.py session.csv
    python replay_osc.py session.csv --port 8000 --loops 1
"""
import argparse
import csv
import time

from pythonosc import udp_client


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append((
                float(r["t"]),
                float(r["Filtered Distance (mm)"]),
                float(r["Speed (cm/s)"]),
                float(r["Acceleration (cm/s²)"] or 0),
                float(r["Distance Diff (mm)"]),
                float(r["Jerk (cm/s³)"] or 0),
                int(r["board"]),
            ))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--ip", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--loops", type=int, default=1)
    a = ap.parse_args()

    rows = load(a.csv)
    client = udp_client.SimpleUDPClient(a.ip, a.port)
    t0_log = rows[0][0]
    print(f"{len(rows)} frames, {rows[-1][0] - t0_log:.1f} s per pass")

    for _ in range(a.loops):
        t0 = time.perf_counter()
        for t, dist, speed, acc, diff, jerk, board in rows:
            wait = (t - t0_log) - (time.perf_counter() - t0)
            if wait > 0:
                time.sleep(wait)
            client.send_message("/chan1", dist)
            client.send_message("/chan2", speed)
            client.send_message("/chan3", acc)
            client.send_message("/chan4", diff)
            client.send_message("/chan5", jerk)
            client.send_message("/chan6", board)


if __name__ == "__main__":
    main()
