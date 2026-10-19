# 1. Abstract

How can an autonomous sound installation articulate musical phrases without a performer? This paper presents a first-person design study of a kinetic installation in which sensor readings of porcelain fragments drive five synthesis voices. Through three built versions, I developed motor-state-controlled parameter gating with the intention of relating the generated sound to the mechanism's recurring rest. The study situates this decision within constraint-based musical design ([Magnusson, 2010](https://doi.org/10.1162/COMJ_a_00026)).

A time-of-flight sensor detects the moving ultrasonic sensor's passage through the bottom of its path and triggers a controlled motor pause. The motor-state signal governs sensor-data admission to the synthesis mappings and a separate reset circuit. In the exhibited installation, I heard recurring silent intervals during the mechanical rest sequence and interpreted them as boundaries between phrases. Research on pauses and musical segmentation motivates this compositional use of silence ([Nan et al., 2006](https://doi.org/10.1016/j.brainres.2006.03.115)). A restricted table of rhythmic divisors provides supporting differentiation within the sounding passages.

The contribution is a situated account of developing gating and audio rest as a compositional strategy for articulating an unfolding sequence of sound, silence, and renewed activity. Historical versions ground the design narrative. The paper distinguishes my interpretation of phrasing from claims about other listeners and from the causal role of gating, which the proposed controlled comparison will examine.


## System design

The installation derives musical control from a motorized mechanism that moves an ultrasonic sensor past porcelain fragments. An Arduino Nano manages the mechanical cycle, a Python bridge processes distance readings and communicates motor state, and a Max/MSP patch generates five synthesis voices. After its operating parameters were set, the exhibited installation ran without performer intervention. Its central compositional concern is the relationship between mechanical motion, gating, and audio rest: I use recurring silence to articulate an unfolding sequence of sounding passages, release, and renewed activity.

This approach treats the mechanism's behavior as compositional material, drawing on mechatronic expression ([Kemper and Barton, 2018](https://doi.org/10.5281/zenodo.1302689)). Pitch-register and rhythmic restrictions define the available musical vocabulary within this temporal organization, following the use of designed constraints to shape musical possibilities ([Magnusson, 2010](https://doi.org/10.1162/COMJ_a_00026)).

### 1. Mechanism and cycle detection

A stepper motor drives the gear assembly, carrying the ultrasonic sensor through a recurring path. The ultrasonic sensor measures its distance to the porcelain fragments and supplies the readings used for sound generation. A separate VL53L0X time-of-flight sensor monitors cycle position. It detects the ultrasonic sensor's passage through the bottom of its path and triggers a controlled motor pause. A potentiometer sets operating speed; during exhibition, it served to configure the mechanism rather than as a performance interface.

The Nano filters the time-of-flight readings using a three-sample median followed by an average of three median values. The bottom passage is detected as a reversal from decreasing to increasing distance, when the filtered reading rises more than 5 mm above its tracked minimum. A 200 ms minimum interval between trend reversals limits repeated detections. An accepted event starts a 400 ms deceleration, followed by a pseudorandom pause of approximately 3–6 s and a 400 ms acceleration. Further automatic pauses are inhibited until the motor has spent 1500 ms in the running state. The complete ramp–pause–ramp interval therefore lasts approximately 3.8–6.8 s under the configured timing.

### 2. Sensor processing and communication

The Python bridge polls the ultrasonic sensor over RS485/Modbus and receives the Nano's status through a separate serial connection. Raw and filtered distances are available in the monitoring readout. The selected filter determines the distance stream used for musical control: the default is a five-sample moving average, while `--filter none` uses raw readings. The bridge derives speed, acceleration, jerk, and absolute distance change from this selected stream, using the elapsed time between successful readings for the derivatives. Speed, acceleration, and jerk can contain positive and negative values.

Five measurement channels and a binary motor-state channel are sent to Max using Open Sound Control (OSC), as listed in Table 1, and mirrored to a separate projection system. The raw and filtered monitoring readouts do not constitute two separate distance channels in this six-channel interface.

**Table 1. OSC channels transmitted by the bridge.**

| Address | Quantity | Unit or coding |
|---|---|---|
| `/chan1` | Distance (filtered or raw) | mm |
| `/chan2` | Speed | cm/s |
| `/chan3` | Acceleration | cm/s² |
| `/chan4` | Absolute distance difference between consecutive readings | mm |
| `/chan5` | Jerk (rate of change of acceleration) | cm/s³ |
| `/chan6` | Motor state | 0 = pause; 1 = run |

The patch uses 0 for pause and 1 for run. In the bridge, 1 corresponds to a recognized running report; 0 also covers deceleration, acceleration, and missing or unrecognized status. Consequently, the pause control condition spans the transition into and out of physical rest. During operation, I observed repeated ultrasonic readings and estimated an effective update rate of approximately 10 Hz, below the nominal 50 Hz polling target. Smoothing moderates sample-to-sample variation, while elapsed-time derivative calculations accommodate irregular reading intervals.

### 3. Gating and audio rest

The motor-state channel links the mechanical cycle to synthesis control through five sensor-admission gates and a separate reset circuit. Each gate controls one measurement channel before it reaches its voice's mappings. The gates open when `/chan6` is 0 and close when it is 1. Measurements can therefore revise the mappings during the ramp–pause–ramp condition, while new measurements are blocked during running. Downstream interpolation may continue after a gate closes. The gates organize when sensor values enter the mappings; they do not directly switch the audio output on and off.

Each admitted measurement affects both rhythmic table selection and the corresponding voice's decay time. The speed and acceleration mappings clamp negative inputs to zero before scaling. This coupling gives changes admitted around mechanical rest a role in both the timing and articulation of subsequent sound. The separate reset circuit restores the base harmony, default decay times, and detuning settings, and resets the master phase and divider counters. Its 30 s metronome is enabled by the pause condition and produces an initial event when started. Parameter admission and reset thus provide two distinct routes through which motor state affects the synthesis.

In the exhibited installation, I heard silence during the interval spanning deceleration, pause, and acceleration; video documentation records this recurring relationship between mechanical rest and audio rest. I interpreted the return from silence as the beginning of another phrase. The configured 3.8–6.8 s mechanical interval describes the control sequence, rather than a measured acoustic gap duration. The implementation establishes the state-dependent gating and reset behavior. It does not implement a dedicated output-gain mute, and the saved mappings do not justify describing the rest as every decay envelope collapsing to zero.

The compositional intention is to make silence part of the work's temporal organization. I use “breathing” to describe the succession of activity, release, and renewed activity that I hear across cycles. Research on pauses in musical phrases motivates attending to silence as a boundary cue ([Nan et al., 2006](https://doi.org/10.1016/j.brainres.2006.03.115)). Here, phrasing remains my interpretation of the installation's sound; the relationship between gating, reset, and the resulting rests is the focus of the controlled comparison described separately.

### 4. Pitch, rhythm, and synthesis

Pitch register and rhythmic vocabulary are constrained separately. Eight stored five-note voicings of four seventh chords supply the five voices' fundamental pitches. Across these presets, the five pitch controls, ordered from the lowest to the highest part, occupy MIDI ranges 36–44, 43–63, 48–68, 51–72, and 58–79. Each control selects only its stored preset values within that range. These bounds constrain the fundamental pitches; the harmonic partials extend above them. A clock derived from the master phasor randomly selects among the presets, retaining a shared seven-note pitch collection while varying register and voicing.

Rhythm is organized through a shared 10,000-row lookup table. Each admitted sensor value is scaled to select a row and set its voice's decay time. Every row contains four divisors: two in the range 2–8 and two in the range 26–32. Applied to a shared 6 Hz phasor, these produce nominal pulse periods of 0.33–1.33 s and 4.33–5.33 s. A subsequent stage suppresses pulses when more than one of a voice's four divider channels is active. Changing table selections, interleaving, and pulse suppression determine the realized onset sequence, so the two divisor ranges do not imply two corresponding bands of audible inter-onset intervals.

Restricting pitch and duration domains is established in constraint-based composition ([Anders and Miranda, 2011](https://doi.org/10.1145/1978802.1978809)); Strasheela's florid-counterpoint example explicitly constrains both pitch range and available note durations ([Anders, 2011](https://strasheela.sourceforge.net/strasheela/doc/Example-FloridCounterpoint.html)). In this installation, pitch-register restriction provides bounded voicings, while the separated divisor ranges were chosen to differentiate rates of activity. Both support the central organization through gating and audio rest.

Each synthesis voice combines two four-partial sine banks into a stereo signal. Harmonic partials receive progressively lower amplitudes, with small random frequency deviations updated at oscillator phase wraps. The five default decay times are 500, 700, 900, 1000, and 1200 ms. Per-voice low-pass filtering, a randomized short delay after summation, and soft saturation shape the combined output. I developed these timbres through listening as an interpretation of porcelain's crystalline character, rather than as acoustic models of the fragments.

