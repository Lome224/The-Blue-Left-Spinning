# Pause variants: results (36 recordings)

Input: session_long_s1-s4 (8 phrases of 30-45 s, rests 5-8 s) for every version except
Final short (session_restshort_s1-s4, same phrases, rests 2.5-4 s).
All recordings converted to mono 22.05 kHz and loudness-matched to -27 LUFS.
Alignment: session time 0 = first sound in the file. This does not use the rest pattern,
so the rest figures below are not circular. (Checked: for the gated versions it agrees with
the loudness-vs-rest alignment to within 0.5-0.7 s.)
Audio rest = more than 35 dB below -27 LUFS (-62 dBFS).

## 1. What happens at the machine's rest

| Version | Rest time in audio rest | Time to fall silent | Time to return |
|---|---|---|---|
| SynthOG (Final) | 90-94% | 0.3-0.5 s | 0.4-0.7 s |
| Mute | 85-91% | 0.6-0.9 s | 0.5-0.7 s |
| Ring Out | 86-91% | 0.4-0.8 s | 0.4-0.7 s |
| Inverted | 90-94% | 0.2-0.7 s | 0.3-0.5 s |
| Reset Only | 90-94% | 0.3-0.6 s | 0.3-0.4 s |
| SynthOG, short rests | 82-89% | 0.4-0.5 s | 0.4-0.7 s |
| No gate (earlier build) | 0% | never | |

Ranges are across the four sessions (median per session).

## 2. Dynamics inside the phrases (rests and 1 s either side excluded)

| Version | Loudness range inside phrases (LRA, LU) | Spread of phrase loudness (SD, LU) |
|---|---|---|
| SynthOG (Final) | 10.6-20.0 | 2.7-6.9 |
| SynthOG, short rests | 11.4-18.8 | 2.7-5.1 |
| Full-range coll | 9.2-10.2 | 1.0-1.6 |
| Mute | 5.3-7.3 | 1.1-2.1 |
| Ring Out | 5.5-7.0 | 1.3-2.1 |
| Inverted | 5.1-6.3 | 0.4-0.5 |
| Reset Only | 5.5-6.9 | 0.4-0.6 |
| No gate | 5.0-5.7 | 0.3-0.5 |

LRA follows EBU Tech 3342 (3 s short-term loudness, absolute gate -70 LUFS,
relative gate -20 LU, 95th minus 10th percentile), computed only over phrase time.
Phrase loudness = mean short-term loudness of each phrase; SD across the phrases of one recording.

## 3. Reading

1. Every version that receives the rest signal goes silent at rest, including Inverted,
   which blocks the at-rest readings. So the silence is not made by the at-rest readings.
   The earlier no-gate build never goes silent. The two "no gate" versions were built
   differently (to be confirmed from the patch).
2. Mute and Ring Out fall silent a little more slowly than SynthOG, as designed, but the
   difference is a few tenths of a second.
3. SynthOG has two to three times the loudness range inside its phrases, and five to ten
   times the loudness difference between phrases, compared with any variant. This confirms
   the composer's listening note.
4. Mute and Ring Out differ from SynthOG during the phrases only by the 500 ms decay floor
   added in the build. Their flattening is therefore caused by the floor, not by the way
   they rest. These two recordings do not isolate the rest and should not be reported as
   rest comparisons. The very short decays of voices 3-5 are part of what gives SynthOG
   its quiet passages.
5. Inverted and Reset Only let readings through while the machine runs. Their phrases all
   come out at the same loudness (SD 0.4-0.6 LU), like the no-gate build. Holding the
   readings through each phrase is what lets phrases differ.
6. Short rests leave the phrases unchanged; only the silence is shorter.

---

# Update, 19 October: rebuilt variants (no decay floor) and long rests

New recordings: OneReset, Mute (rebuilt), Ring Out (rebuilt), Reset Only (re-recorded),
SynthOG with long rests. Same method as above. The earlier Mute and Ring Out rows above are
withdrawn (decay floor). SynthOG_RestLong s1 and s2 stop about 50 s before the session ends,
so they hold 6 rests instead of 7.

## How SynthOG makes its silence (from the patch)
The rest signal arrives ten times a second. Each message restarts metro 30000, so the reset
fires about ten times a second for the whole rest and holds the 6 Hz clock and the dividers
at zero. With all four dividers at zero together, the density limiter passes nothing.
The no-gate build removed the rest signal and the reset chain, and is the only version that
never rests. Reset Only (gates open, reset kept) rests like SynthOG in both recordings.

## 4. Rest

| Version | Rest time in audio rest | Time to fall silent |
|---|---|---|
| SynthOG | 90-94% | 0.3-0.5 s |
| SynthOG, long rests | 96-98% | 0.1-0.3 s |
| SynthOG, short rests | 82-89% | 0.4-0.5 s |
| Ring Out (one reset, clock stopped) | 70-97% | 0.0-1.9 s, varies by rest |
| Mute (one reset, 300 ms fade) | 90-92% | 0.5-0.6 s |
| One Reset | 1-4% | never |
| Reset Only, re-recorded | 93-94% | 0.3-0.5 s |

## 5. Phrases

| Version | LRA inside phrases (LU) | SD of phrase loudness (LU) | Opening minus body (dB) |
|---|---|---|---|
| SynthOG | 10.6-20.0 | 2.7-6.9 | -3.8 |
| Ring Out | 10.8-19.6 | 2.8-6.9 | -3.8 |
| SynthOG, long rests | 9.3-19.0 | 1.7-5.5 | -6.5 |
| Mute | 8.1-12.6 | 1.4-3.5 | -0.1 |
| One Reset | 7.9-18.4 | 1.6-6.2 | +0.7 |
| Reset Only | 5.2-6.5 | 0.3-0.7 | -2.6 |

Opening minus body: median level 1-5 s after motion resumes, minus the median level of the
rest of the phrase, averaged over phrases and sessions. Varies between sessions (SynthOG
-8.5 to +1.5), so treat as a tendency.

## Reading
1. Ring Out's phrases match SynthOG's session by session (LRA 17.1/17.3, 16.4/16.0, 10.8/10.6,
   19.6/20.0; phrase SD and opening level likewise). The change touched only the rests, as
   intended. The only difference is the rest: a 1-2 s tail on some rests, so less of the rest
   is silent and the silence starts later.
2. Mute and One Reset reset once and let the music keep running through the rest. When motion
   resumes the phrase is already under way: no quieter opening (about 0 dB vs -3.8 dB), and less
   contrast between phrases. This matches the listening note that they "start from somewhere
   that has already happened".
3. SynthOG's held reset therefore does two jobs: it silences the rest, and it keeps the music
   at its starting state until the machine moves, so each phrase begins from the start.
   Ring Out keeps the second job and weakens the first. Mute keeps the first and loses the second.
   One Reset loses both.
4. Rest length: longer rests are almost entirely silent (96-98%) and leave the phrases in the
   same range. Short rests lose a larger share to the fall and return (82-89% silent).

## 6. Leakage: audio rest inside the running sections
(phrase time, 1 s after motion resumes to 0.5 s before the next rest)

| Version | Running time in audio rest |
|---|---|
| SynthOG | 2.6-9.5% |
| SynthOG, short rests | 3.2-10.8% |
| SynthOG, long rests | 4.4-12.8% |
| Ring Out | 2.7-9.4% |
| One Reset | 0.1-4.5% |
| Mute | 0.4-0.5% |
| Inverted, Reset Only, no gate | 0.0-0.3% |

SynthOG and Ring Out contain short gaps inside their phrases; the others play almost without
gaps. These gaps are part of SynthOG's quiet passages (section 5), not silence leaking from
the rests.
