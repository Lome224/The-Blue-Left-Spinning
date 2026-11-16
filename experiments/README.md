# Experiments

Two studies, both built from the exhibited patch `max/SynthOG.maxpat` and driven by the
same synthetic sensor sessions. Recordings are kept outside git (see `recordings/`, Drive).

```
experiments/
  sessions/                  synthetic sensor sessions (CSV)
  scripts/
    make_session.py          builds the sessions
    replay_osc.py            plays a session into Max (port 8000)
    analysis/                measurement scripts
  table_and_gate_ablation/
    patches/                 earlier study: what the table and the gate do
  pause_variants/
    patches/                 this study: ways of producing the rest
  results/                   results summary and full results
```

## Study 1: table and gate ablation

| Patch | Change from SynthOG |
|---|---|
| `FullRangeTable.maxpat` | coll replaced by the full-range table (values 2-32, no repeats in a row) |
| `NoTable.maxpat` | coll removed; the four multisliders receive the same value |
| `NoGate.maxpat` | gates' control removed, and with it /chan6 and the whole reset chain, so it never rests |

The exhibited table is `max/tables/moreObvious.txt` (embedded in SynthOG).
NoTable was recorded before the slider fix.

## Study 2: pause variants

| Patch | Change from SynthOG | Rest |
|---|---|---|
| SynthOG | none | reset fires ~10 times a second through the rest, holding the clock at zero |
| `Pause_Mute` | `change` after `r t6`; 300 ms output fade | music runs under the fade |
| `Pause_RingOut` | `change` after `r t6`; clock to 0 Hz at rest | last notes ring out |
| `Pause_OneReset` | `change` after `r t6` | music plays through the rest |
| `Pause_Inverted` | gates open while running, closed at rest | held reset; readings change in phrases |
| `Pause_ResetOnly` | gates always open | held reset; readings change in phrases |

Open patches from a folder where SynthOG's abstractions (`what~`) are found.

## Sessions

Reproduce the firmware's timing (phrase lengths, random 3-6 s pause, 0.4 s ramps, direction
changes). The distance profile is modelled, not logged from the installed shards.

| Files | Phrases | Rests | Used by |
|---|---|---|---|
| `session_long_s1`-`s4` | 8 x 30-45 s | 5-8 s | both studies |
| `session_restshort_s1`-`s4` | same | 2.5-4 s | SynthOG, short rests |
| `session_restlong_s1`-`s4` | same | 10-16 s | SynthOG, long rests |

Record: `python scripts/replay_osc.py sessions/session_long_s1.csv`, then loudness-match.

## Analysis

Python with numpy, librosa, soundfile, pyloudnorm; ffmpeg.
Convert recordings to mono 22.05 kHz FLAC in `scripts/analysis/recordings/`
(`ffmpeg -i in.aif -ac 1 -ar 22050 -sample_fmt s16 out.flac`), then from `scripts/analysis/`
run the scripts in this order:

| Script | What it computes | Paper |
|---|---|---|
| `prep2.py` | scales each recording to -27 LUFS; frame level (RMS, 1024 samples, every 10 ms); session timing | Eq. 1 |
| `rest.py` | aligns each recording to its session by its first sound | 5.3 |
| `fall.py` | share of pause and phrase in audio rest; fall and return times | Table 2, Eqs. 2-4 |
| `dyn.py` | short-term loudness, LRA inside phrases, loudness spread across phrases | Table 3, Eqs. 5-7 |
| `onset.py` | opening level; cut in a loud passage; rise at the start of the pause | Table 3, 5.4, Eqs. 8-10 |

All measures share one frame level and one alignment, stored by `prep2.py` and `rest.py` in `prep2.npy`.
Audio rest = more than 35 dB below -27 LUFS (-62 dBFS). For the opening level, frames below
-62 dBFS count as -62 dBFS, so digital silence between sparse notes counts as rest.

`superseded/open.py` is an earlier opening-level script (mean of the first 4 s against the
rest of the phrase). It does not match the paper and is kept only for the record.

Spectrograms (paper Figure 3): `spectrogram.py` (Hann window 2048, hop 256, 80 Hz-6 kHz, Eq. 11).
