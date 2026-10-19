# Source evidence for the version review

The author confirms that all three historical performances can be rendered. This inventory records only materials inspected or archived in this workspace; it does not imply that the author lacks the other materials needed to render them. No renders have been performed in this review.

## Historical V1 and the retrieved repository snapshot

**Historical V1 had no gates at all**, according to the author's explicit correction about the version they built. Its routing and scale ranges differed from the exhibited version, and it lacked the motor-state channel and rhythmic lookup table.

The author supplied [Lome224/Lorem-Ipsum](https://github.com/Lome224/Lorem-Ipsum) as the associated repository, then clarified that it may have been updated since V1. The source retrieved at commit `02e6ee562b621085ae0b7d09b36a19a848083371` is preserved without modification in `repository-snapshot-02e6ee5/`. It includes the repository README and complete `src/` directory. It has not been executed or audio-rendered in this review. Only the retrieved snapshot was inspected; the full remote history was not audited.

The [pinned snapshot patch](https://github.com/Lome224/Lorem-Ipsum/blob/02e6ee562b621085ae0b7d09b36a19a848083371/src/SynthOG.maxpat) contains five locally timed gates. This is a finding about that snapshot, not historical V1. The earlier review incorrectly equated the two. The snapshot's historical identity remains unresolved; a later revision is the author's suggested explanation. It routes `/chan1`–`/chan5`, contains no `coll`, and includes reset metronomes. Python sensing/OSC sources survive in this snapshot, but no Arduino firmware sources or audio recordings are present. These files are not an authenticated reconstruction of historical V1.

## V2

The author clarifies that V2 differed from the exhibited version **only in its coll contents**. It retained the gating and cycle-clock chain. This supersedes the earlier account that V2 lacked the cycle-clock chain.

`v2-coll-excerpt-rows-1-88.txt` preserves the first 88 rows supplied in the conversation. All integer values 2–32 occur in this excerpt, including the intermediate values 9–25 excluded from the exhibited table. This establishes the broader divisor vocabulary without establishing the statistical distribution of the complete table.

The subsequent conversation reply supplies rows 100–10,000. Together, the two supplied ranges cover 9,989 row indices; rows 89–99 are absent from the visible pastes. The later 9,901 rows remain in the conversation and have not been transcribed into a local coll file. The author calls the later paste complete; the index gap is recorded here solely to distinguish supplied material from an assembled, validated 10,000-row file. No missing values have been synthesized or inferred. The paper's version history and design rationale do not depend on resolving this small archival gap.

A table-only replacement can reconstruct V2's patch configuration when the exact table is assembled. Exact replay of a historical performance additionally requires its inputs, settings, timing, and random choices. No comparison patch or audio render has been produced in this review.

## Sample console log

`sample-console-log.txt` is a byte-for-byte copy of the supplied attachment. It contains terminal-style fields rather than a packet capture with OSC addresses. There are 78 timestamp occurrences spanning 18:57:55–18:58:02, 78 each of `raw=`, `filtered=`, `disp=`, `spd=`, and `jerk=`, and 77 each of `acc=` and `board=`. Some labels or values have become detached; characters in timestamps, units, and board labels are damaged. Counts describe this pasted text, not a verified number of complete samples.

The sample provides evidence of separate raw and filtered readouts, repeated readings, positive and negative derivative values, and board-state readouts. Recognizable board tokens include `r`, `p`, and `u`; other tokens are ambiguous. The pasted layout does not reliably bind every field to an event, and timestamps have only whole-second resolution. No explicit distance-difference column or complete six-address OSC sequence is present. Rounded console values also lose precision compared with the bridge's OSC floats.

Consequently, this excerpt is useful operational documentation but does not support exact timed replay. No cleaned replay stream has been inferred from it. An original structured log or a new timed capture is still needed for controlled replay; an explicitly approximate or synthetic stream is a separate option.

`manifest.json` records source provenance and SHA-256 hashes of the preserved evidence files. This folder includes an identifying repository link and is working research material, not an anonymous submission package.
