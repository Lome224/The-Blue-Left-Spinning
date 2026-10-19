# Paper focus

Working title: **Composing rest: Gating and phrasing in an autonomous kinetic sound installation**

Research question: **How can motor-state-controlled gating and recurring audio rest articulate an unfolding sequence of musical phrases in an autonomous kinetic installation?**

Contribution: **A first-person design account, grounded in three built versions, of developing motor-state-controlled gating and audio rest as a compositional strategy for articulating an unfolding sequence of sound, silence, and renewed activity.**

The revised, cited abstract is in [abstract.md](abstract.md), and the cited technical account is in [system-design.md](system-design.md). [professor-response.md](professor-response.md) is a concise email draft to the professor. The local source inventory is in [evidence/README.md](evidence/README.md). Bibliographic details are in [references.md](references.md).

The scope is this installation and the author's design process. Treat clock division and parameter gating as techniques used in the work. A claim that the work introduces either technique, or is the first autonomous installation to use structural silence, is outside the evidence currently established.

Use “coherence” to name the author's situated judgment of temporal differentiation and phrase boundaries. Do not define all coherent music as having a bimodal onset distribution or recurring silence.

# Corrected version history

All three historical versions were built and heard, and the author confirms that all three historical performances can be rendered. This rendering capability is distinct from completion of the controlled comparisons, which have not been run in this review. The author's account establishes the following history:

| Version | Configuration |
| --- | --- |
| V1 | **No gates at all.** Routing and scale ranges differed from the final version; there was no motor-state channel or rhythmic lookup table. |
| V2 | Same architecture as the exhibited version, including gating and the cycle-clock chain. **Only the coll table differed**, using the broader divisor vocabulary. |
| Exhibited version | Restricted divisor table (2–8 and 26–32), with gating and the cycle-clock chain. |

The retrieved repository associated with V1 may contain later changes. Its current gates must not be attributed to historical V1. The snapshot is preserved as source evidence, with its historical identity unresolved. A table-only comparison can reconstruct V2's configuration once the exact table is restored; bypassing the exhibited gates creates a controlled comparison arm, not a reconstruction of V1.

# Distinguishing the evidence

| Evidence | What it supports here | Manuscript wording |
| --- | --- | --- |
| Implementation analysis | The table restricts clock-division factors to 2–8 and 26–32; the motor state controls parameter routing. | “The lookup table restricts the available division factors to two separated ranges.” |
| Author's listening observations | The broader rhythmic vocabulary was experienced as insufficiently differentiated; recurring silent intervals were heard as phrase boundaries. | “I heard…” or “I interpreted…” with the version and listening context identified. |
| Audio measurements | Claims about detected onset distributions, acoustic gap durations, or alignment with cycle events. These results have not been supplied or verified. | Report these as results only after completing and documenting the analysis. |
| Controlled comparisons | Evidence about what changes when the table or gate routing is altered while other conditions are controlled. These comparisons are currently proposed. | “A controlled comparison would test…” until the comparison has been completed. |
| Other listeners' perceptions | Whether other listeners hear the same differentiation or phrase boundaries. No participant evidence has been supplied. | Use design-intention wording in the abstract; attribute the author's listening observations explicitly in the body. |

# Manuscript-ready contribution paragraph

This paper examines motor-state-controlled gating as a compositional strategy in an autonomous kinetic sound installation. Through three built versions, I developed recurring audio rests that I heard as separating the generated sound into phrases. The contribution lies in using the relationship between mechanical motion, synthesis control, and silence to articulate an unfolding musical form without a performer. The restricted rhythmic table supports differentiation within the sounding passages; gating and audio rest are the central focus.

Here, “unfolding musical form” means the succession of sounding passages, rests, and renewed activity over time. It expresses my interpretation of phrase structure without implying a fixed score, a predetermined ending, or a listener result. This is the intended meaning behind the earlier phrase “reflecting a real linear composition.”

# Manuscript-ready evidence paragraph

I distinguish implementation findings from listening observations. Inspection of the patch establishes which division factors are available and how the motor-state signal controls parameter routing. My listening account describes the earlier rhythmic vocabulary as insufficiently differentiated and the recurring silent intervals as phrase boundaries. These observations motivate the interpretation of the design, but do not establish a bimodal distribution of audible onset intervals or identify the precise mechanism producing silence. Those questions require audio analysis and controlled comparisons. In this paper, coherence refers to my situated judgment of temporal differentiation and phrase boundaries.

# Planned controlled comparisons

Construct comparison versions from a common patch, changing only the rhythmic table or bypassing only the relevant parameter gates. Preserve the separate state-driven clock/reset behavior, match initial conditions, and control random choices. Use the same six-channel input stream with subsecond event timestamps. The current Python CSV logger omits the motor-state channel and uses whole-second timestamps. The supplied console excerpt does contain board-state readouts, but its damaged column layout, rounded values, and whole-second timestamps also prevent exact replay. See `evidence/README.md` for the table and log inventory. Label input generated from scans as synthetic input.

Analyse nominal division factors, surviving trigger events, and detected audio onsets as separate quantities. Specify whether audio analysis concerns each voice or the combined output. Define the onset detector, silence threshold, minimum gap duration, and cycle-alignment tolerance before evaluating the comparison. Treat differences in onset distributions and cycle-aligned gaps as questions to test rather than outcomes guaranteed by the table or gates.

The abstract in `abstract.md` is written for the evidence currently described. It does not report uncompleted measurements. The distinctive installation title is omitted, consistent with the existing manuscript's anonymous-review draft.

# Working definition and primary measurements

Coherence names my situated judgment that sounding passages and recurring rests form an articulated succession of phrases. The primary comparison is A versus C: the exhibited patch versus the same patch with only the five sensor-admission gates bypassed. Measure gap count, duration, proportion of time in silence, and alignment with accepted mechanical cycle events on matched lossless stereo renders. Keep the separate reset circuit unchanged. The A-versus-B table comparison is secondary and examines rhythmic differentiation within sounding passages.

As an initial specification, use 48 kHz renders at a fixed gain; identify a gap when both channels remain below −60 dBFS RMS for at least 0.5 s, with 20 ms windows and a 10 ms hop. Check sensitivity at −50 and −70 dBFS. These are proposed settings, not findings. Record cycle events and full motor states alongside the replayed six-channel input, and match initialization and random choices. Acoustic gaps can support the account of recurring rest; interpreting those gaps as phrases remains an explicitly attributed listening judgment.
