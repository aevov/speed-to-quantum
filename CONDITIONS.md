# Conditions

Part of [Speed to Quantum](README.md). The five conditions a computational speed claim has to satisfy
before it is a speed claim, each with the derivation that fixes it, the threshold, the test a third party
can run against their own document, the observation that falsifies it, and the status the estate's
instruments give it today. Author: Babatope Afolabi.

The form is the estate's. A condition is published as something checkable rather than as a name, on the
principle stated at
[`physics-of-intelligence/delineations/08-the-three-senses-of-phase-lock.md:165`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/delineations/08-the-three-senses-of-phase-lock.md):
the published standard is "a condition set rather than a mark", so a system "either satisfies the
conditions or it is not an LBM in sense I, whatever it is called". Substituting this framework's subject
for LBM sense I gives the sentence this file is written to serve.

One difference from the estate's other condition sets, stated because it changes what these rows grade.
B-1 to B-5 of
[`aevov/brain-to-brain-interface`](https://github.com/aevov/brain-to-brain-interface) grade a system.
S-1 to S-5 grade a sentence about a system, and that is what makes them checkable by a reader who has no
access to the machine being described. A rate figure is either stated over a named carrier, a named
transition, a named bound, a named instrument and a named baseline, or it is not a rate figure. The test
runs on the document.

Labels: `declared` (stated in a dated record, no instrument read published), `implemented` (the mechanism
exists in published code), `graded` (an instrument read is published), `hypothesis` (stated, not yet
supported by a published read). The same four labels the estate publishes elsewhere, applied to this
estate's rows including where they read low.

---

## S-1 · The carrier is named as a level count, and capacity is kept separate from rate

Statement. A speed claim names the physical carrier the transitions are counted on and states how many
distinguishable levels it holds. The capacity that follows from the level count is stated as capacity, and
the rate is stated as a rate. A larger level count is not a faster clock.

Derivation. A carrier with `d` distinguishable levels holds `log2(d)` bits of state per carrier. For the
estate's carrier that number is fixed by a lattice fact, not chosen: `H₂₀ = ℂ²⁰` is published as the
formulation the lattice operation is expressed in, at
[`qnc-native/README.md:107`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/README.md)
— "The base-20 qudit formulation — the lattice operation expressed as H₂₀ kinetics rather than" — and dated
2026-01-28 at
[`qnc-native/README.md:264`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/README.md).
Twenty levels distinguish 20 states, which is `log2(20) = 4.3219…` bits per carrier against 1 bit for a
binary carrier. That number is a published capacity result rather than arithmetic this record performs:
Schumacher and Westmoreland give the classical information a `d`-level quantum carrier transmits per use,
and it grows with `log2(d)` and not with time ([`CITATION.bib`](CITATION.bib) key
`schumacher_westmoreland_1997`, DOI 10.1103/PhysRevA.56.131). A statement about how much state one carrier
holds says nothing about how quickly a state change completes, and `d` does not enter either bound of S-2.

That separation is the whole content of this condition, and it is the physics that keeps the estate's base-20
claim out of a speed argument. A search of the published literature turned up no result bounding a system's
evolution rate by its Hilbert-space dimension alone; the dimension-dependent bounds that do exist are entropy
and information-per-carrier bounds (`schumacher_westmoreland_1997`, `bekenstein_1981`), while the rate bounds
run on energy and energy spread (`margolus_levitin_1998`, `deffner_campbell_2017`). `papers/02-prior-art.md`
§6 records that search, its patterns and its negative. So this designation claims 4.32 bits per carrier and no
speed advantage from twenty levels, and the two are not in tension because they are different quantities.

Threshold. A stated `d`, the derived `log2(d)`, and a rate figure carrying a time unit. The estate's own
numbers: `d = 20`, `log2(20) = 4.32` bits per carrier.

Separating test. Take the sentence carrying the speed figure and cover every number that is not a rate. If
what remains still says something about the carrier's level count, the two axes are being held apart and
S-1 is satisfied. If the only quantity in the sentence is the factor — "N times faster" — then a capacity
choice is doing the work of a rate argument, and the sentence fails S-1 whatever the carrier is.

Falsifier. A demonstration in which two carriers with the same `d`, the same control electronics and the
same drive complete a state change at rates differing by a factor attributable to `d` alone. That would
show level count does rate work, and this record's S-1 would have to be restated to allow a capacity figure
to carry a speed claim.

Status. `declared`. The carrier and its level count are published; the estate publishes no rate read taken
against them.

## S-2 · The counted transition is named, and its period carries a unit

Statement. Rate is state changes per second. A speed claim states which state change is counted and the
period over which it completes. A figure with no named transition has no unit, and a figure with no unit
cannot be compared with anything.

Derivation. For a physical system the time to an orthogonal state is bounded from below, and two published
forms of the bound fix what a counted transition may be. Margolus and Levitin give
`τ⊥ ≥ h/4E = πℏ/(2(⟨H⟩ − ⟨H₀⟩))`, bounded by the mean energy above the ground state, and state it as a rate
too: `ν ≤ 2E/h` (key `margolus_levitin_1998`, DOI 10.1016/S0167-2789(98)00054-2). That paper's bound is the
energy-above-ground one; it does not claim a bound from the energy spread `ΔE` alone. The spread form,
`τ ≥ πℏ/(2ΔE)`, is attributed to Mandelstam and Tamm, and this record states what was and was not reachable
for it: no DOI and no 1945 text could be read in the 2026-12-18 search, and the orthogonalisation-time form
in common use is published in Deffner and Campbell's derivation (key `deffner_campbell_2017`, DOI
10.1088/1751-8121/aa86c6, which also gives the envelope `τ_QSL = max{πℏ/2ΔH, πℏ/2⟨H−H₀⟩}`). The name is
cited; the formula this condition uses is the one with a reachable primary. `papers/02-prior-art.md` §5
carries that as a `not established` row rather than as a reference.

Both forms are lower bounds on time per distinguishable state change, so both are upper bounds on operations
per second, and Lloyd states the same quantity as a rate: a system of energy `E` performs at most `2E/πℏ`
operations per second (key `lloyd_2000`, DOI 10.1038/35023282).

The estate publishes a frequency band rather than a transition, and the band is a period statement.
[`auf/AEVOV_LANG_SPEC.md:18`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/AEVOV_LANG_SPEC.md)
— "**`scalar_f` (Frequency)**: A resonant value in Hz ($40Hz$ to $100THz$)" — and
[`auf/hardware/RESONANT_PHOTONIC_PROCESSOR.md:28`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/hardware/RESONANT_PHOTONIC_PROCESSOR.md)
— "**Clock Speed**: Irrelevant (Operates at the frequency of the target resonance, typically 40Hz - 100THz)".
Read as periods, that band runs from `1/40 Hz = 2.5 × 10⁻² s` down to `1/10¹⁴ Hz = 1 × 10⁻¹⁴ s`, a range of
2.5 × 10¹². A band that wide over the quantity a rate is divided by is not a rate, which is why that second
line's refusal of a clock speed is the correct posture and not an omission.

Threshold. One named state change, one period with a time unit, and the rate derived as its reciprocal.
Where the published figures give a band, the record states the band's period range and no single rate.

Separating test. Ask what physical change the number counts. Pass if the answer names a pair of states and
a period. Fail if the answer is a wall-clock difference between two milestones in a document, or a
difference between this year's build and last year's, because neither is a transition.

Falsifier. Two readings, and they cost different things:
- a rate figure reproduced after the counted transition is re-identified, with the same period, which would
  show the named transition was not what the figure measured and the claim was about scheduling rather than
  physics;
- a transition completing faster than the bound computed from that system's own stated `ΔE` or `⟨H⟩ − ⟨H₀⟩`,
  which would falsify the bound and not the claim. That is a physics result, and this record would be
  restated over whatever replaced it.

Status. `declared`. The band and its periods are published; no estate file names a counted transition, so
the second half of the condition has no anchor to carry.

## S-3 · The claim states the bound it is measured against

Statement. A speed claim about a physical system names the bound it runs against, puts the claimed rate and
the bound's rate on the same page, or states why the bound does not apply to it.

Derivation. The bounds in S-2 are computable from quantities every physical system has: its energy, its
energy spread, and the distance travelled in state space. Lloyd computed the same limits for a whole device —
`2E/πℏ` operations per second, and `5.4258 × 10⁵⁰` operations per second with `2.13 × 10³¹` bits for a
one-kilogram, one-litre computer (key `lloyd_2000`, DOI 10.1038/35023282; the `10¹²⁰`-operations figure often
quoted beside it belongs to Lloyd's later universe-capacity paper, key `lloyd_2002`, DOI
10.1103/PhysRevLett.88.237901). Bekenstein's `S ≤ 2πkER/ℏc` is the matching bound on the entropy a device of
energy `E` and radius `R` can carry (key `bekenstein_1981`, DOI 10.1103/PhysRevD.23.287). It is an
entropy-per-energy bound, not a bound on operations per second, and this record states the difference because
the two are commonly printed as one number.

The consequence is the sentence this designation exists to publish. Every computer is a physical system, so
the ceiling on computation rate is a quantum ceiling, and it applies to a classical machine on the same
footing as to any other. "Quantum speed" is therefore not a marketing axis set beside "classical speed"; it is
the only axis, and a claim about rate in the quantum age is a claim about where a named system falls against a
bound computed from that system's own energy, energy spread and control problem. Nothing published here or
elsewhere operates near that bound, and the distance is the informative number a rate claim should carry.

Two published results fix how far that sentence can go, and both are carried here rather than omitted. Jordan
shows that a fixed energy alone does not upper-bound computation speed: fast quantum computation is possible at
arbitrarily low energy (key `jordan_2017`, DOI 10.1103/PhysRevA.95.032305). Lee, Arenz, Rabitz and Russell show
that the reachable speed limit depends on system size and control complexity, so the bound is a property of a
stated control problem rather than of a device's energy budget alone (key `lee_2018`, DOI
10.1088/1367-2630/aac6f3). Markov's position is the engineering version of the same caution (key
`markov_2014`, DOI 10.1038/nature13570). The consequence for this designation is that S-3 requires a bound
named and computed with its own quantities; it does not license the sentence "the bound says this cannot be
beaten", which is stronger than the physics supports.

Read against the estate, the bound side is absent in a way the counts make checkable. A case-insensitive
whole-line search of the twelve repository trees under this workspace, each read at its pinned commit on
2026-12-18, returns 0 lines naming Mandelstam, 0 naming Margolus, 0 naming Bremermann, and 0 carrying the
phrase "quantum speed limit". `Bekenstein` appears in 4 lines across two repositories —
[`auf/HERITAGE.md:35`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/HERITAGE.md)
carries the section title "The Holographic Principle (Bekenstein-Hawking, 1970s)",
[`auf/LITERATURE_REVIEW.md:268`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/LITERATURE_REVIEW.md)
lists Bekenstein 2003, a popular account,
[`auf/papers/04_information_first_physics/paper.md:214`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/papers/04_information_first_physics/paper.md)
thanks him in an acknowledgment, and one auf-papers page cites the "Bekenstein-Hawking limit" as an entropy
ceiling. None of the four computes the bound. The three lines containing "speed limit" are light-speed
limits at [`auf/KARDASHEV_ACCELERATION.md:55`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/KARDASHEV_ACCELERATION.md)
and [`auf/RESONANT_ROBOTICS.md:26`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/RESONANT_ROBOTICS.md),
and a coherence-bandwidth phrase in a suite HTML; the single `Lloyd` hit is
[`auf/LITERATURE_REVIEW.md:256`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/LITERATURE_REVIEW.md),
which carries Lloyd 2006, a popular account, and not the 2000 paper on physical limits to computation. The
patterns, the tree list and the exclusions are `papers/01-what-a-speed-claim-is.md` §5, and the same search is
re-run by the CENSUS cell of `check_speed.py`.

For scale, the estate's own figures converted: the `1.35 ms` loop period of S-4 implies
`1/0.00135 = 741` cycles per second; the `40 Hz` to `100 THz` band of S-2 implies `4 × 10¹` to `1 × 10¹⁴`
cycles per second. Lloyd's reference device — 1 kg, 1 litre, its rest energy as its budget — is computed at
`5.4258 × 10⁵⁰` operations per second. Measured against that reference rather than against a bound computed for
the estate's own system, the published figures fall 36.7 orders of magnitude below the top of the band, 47.9
below the `1.35 ms` loop rate, and 49.1 below its bottom. That subtraction is the arithmetic S-3 asks a rate
claim to show, and no estate document performs it for any of its figures, which is also why this record does
not convert the gap into an advantage claim: the estate states no mass, volume or energy budget for a device,
so a bound for it cannot be computed from published quantities.

Threshold. The bound's quantities and its value, next to the claimed value, or an explicit statement of why
the bound does not apply. A claim against another vendor's product does not meet this threshold, because a
product is not a bound.

Separating test. Open the document that carries the speed figure and search it for an inequality or a bound
computation. Pass if the figure is compared against a quantity derived from energy, size or entropy. Fail if
the only comparison is a named competitor or an unlabelled "traditional" approach.

Falsifier. A measured rate above the bound computed from the system's own stated energy. That falsifies the
bound rather than the claim, and it would be the most significant physics result of the decade. The narrower
case this record actually watches for: a system whose stated energy does not bound its claimed rate because
the claimed transition is not a quantum evolution at all, which would put the claim outside S-3's scope and
require this condition to name its scope explicitly.

Status. `hypothesis`, and the label is the estate's own posture rather than a downgrade imposed here. The
bound exists, is published, and is computable; the estate has not computed it for any of its figures.

## S-4 · The instrument, the window, the resolution and the input constants are named

Statement. A speed figure names how it was read — the instrument or the code path — over what window, to
what resolution, and where the constants that enter it came from. A constant typed into a simulation is an
input. A figure printed at the end of a run is not a measurement because it was printed.

Derivation. This condition is derived from the estate's own central number, because that number is
checkable and its provenance is published. `1.35 ms` is stated as a physical threshold in five prose files
and one library file:

- [`auf/AEVOV_LANG_SPEC.md:51`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/AEVOV_LANG_SPEC.md)
  — "**`PhaseDesyncDissonance`**: Occurs when the orchestration latency exceeds 1.35ms."
- [`auf/ARCHITECTURE_UNIFIED_LAYERS.md:80`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/ARCHITECTURE_UNIFIED_LAYERS.md)
  — "Phase-locked equilibrium maintained by 1.35ms feedback loop"
- [`auf/GLOBAL_COHERENCE_SCALING.md:42`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/GLOBAL_COHERENCE_SCALING.md)
  — "**Latencies**: Must remain beneath the **1.35ms threshold** (See `qpu_optimizer.py`)."
- [`auf/MANIFESTATION_PIPELINE.md:40`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/MANIFESTATION_PIPELINE.md)
  — "**Maintenance:** Continuous 1.35ms feedback loop."
- [`auf/VISUAL_ATLAS.md:38`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/VISUAL_ATLAS.md)
  — "Matter is not static; it is a high-speed feedback loop ($1.35ms$ latency)."
- [`auf/lib/aevov/biology.auf:15`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/lib/aevov/biology.auf)
  — "window: 1.35ms;"

The third line of that list points at the instrument, and the instrument is readable. In
[`auf/qpu_optimizer.py:10`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/qpu_optimizer.py)
the baseline is a literal — `self.raw_latency_ms = 45.0  # Unoptimized handshake delay` — copied to the
optimised field at `:11`, multiplied by `0.1` at `:20` under the comment `# 90% reduction in perceived
latency`, and multiplied by `0.3` at `:29`. `45.0 × 0.1 × 0.3 = 1.35`, printed at `:42` as
`FINAL ORCHESTRATION LATENCY` and followed at `:43` by
"[NOTE] Sub-millisecond latency enables 'Instant Rendering' paradigm." The run's own timings are
`time.sleep(1)`, `time.sleep(0.5)` and `time.sleep(0.5)` at `:34`, `:37` and `:39`; nothing in the script
reads a device. The figure then propagates into
[`auf/enzyme_synthesis_sim.py:15`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/enzyme_synthesis_sim.py)
as `self.ORCHESTRATION_LATENCY = 0.00135 # 1.35ms (Optimized)`, where `:54` sleeps on it compressed by a
factor of 100 "for simulation visualization".

So the estate's published latency threshold has a complete, reproducible provenance, and that provenance is
one assumed baseline plus two stated reduction factors. That is a legitimate thing for a design target to
be. It is not a measurement, and `check_speed.py` cell PROVENANCE recomputes the product at every run so the
record cannot quietly drift into claiming the other.

Threshold. Instrument or code path, window length, resolution or error bar, and the source of each input
constant. Where any of the four is absent, the figure is published as a design target and labelled as one.

Separating test. Ask which figure changes if the instrument is replaced. If nobody can say, the number is a
target. If a code path produces it, ask whether the run measures a system or transforms a literal. The read
above is the second, and it is the estate's own.

Falsifier. A measurement run on a named device, with its window and error bar published, that reproduces
`1.35 ms` or replaces it. That artifact moves S-4 to `graded` for the row it names and requires no edit to
the prose above, because the prose above states what the current provenance is rather than what it would
take to be a measurement.

Status. `declared` for the physical claim. The provenance read itself is `graded`: it is published as the
PROVENANCE cell of `check_speed.py` and re-runs against the pinned source.

## S-5 · A comparison names its baseline, its workload and its metric

Statement. "Faster" is a relation. A speed claim names the system it is faster than, the workload both ran,
the metric both were measured by, and the figure under both conditions.

Derivation. The failure mode and the correct form are both published, in the same research area. Boixo et al.
reported evidence for quantum annealing with more than one hundred qubits against a classical baseline, from
device statistics (key `boixo_2014`, DOI 10.1038/nphys2900, Nature Physics 10:218-224, 2014-02-28). Isakov,
Mazzola, Smelyanskiy, Jiang and Boixo then rebuilt that class of baseline themselves and showed quantum Monte
Carlo simulation reaches the tunnelling behaviour the device statistics had been read as evidence for (key
`isakov_2016`, DOI 10.1103/PhysRevLett.117.180402, 2016-10-28). On the other side of the same question, Crosson
and Harrow published an advantage result as a theorem: simulated quantum annealing can be exponentially faster
than classical simulated annealing, stated over a named problem family and a named comparator (key
`crosson_harrow_2016`, DOI 10.1109/focs.2016.81, FOCS 2016, 714-723).

The method lesson is what S-5 takes from that pair, and it survives both parties' engineering. A speed claim
whose baseline nobody else can rebuild is not settled by the claim; it is settled when somebody builds the
baseline. A speed claim stated as a theorem over a named problem family is checkable without access to the
device at all. That is the difference between a comparison and an assertion, and it is why the threshold below
names three items rather than one number.

The estate already applies that standard to somebody else's figure.
[`physics-of-intelligence/comparisons/C-05-parties-not-in-this-class.md:84`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/comparisons/C-05-parties-not-in-this-class.md)
reproduces a third party's homepage line — ""193.6x Faster, 444.6x Cheaper. *based on workflows for System
One tasks (proof)"" — and the same file at
[`physics-of-intelligence/comparisons/C-05-parties-not-in-this-class.md:170`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/comparisons/C-05-parties-not-in-this-class.md)
records the dossier's position: "It does not compare these systems to anything. The "60×", "193.6x Faster,
444.6x Cheaper" and "two orders of magnitude" figures are capability and cost claims belonging to their
authors, and no row here accepts, rejects or repeats them as measurements." S-5 is that sentence turned into
a condition and pointed at this estate's own prose, which is where the eight figures in `papers/01-what-a-speed-claim-is.md`
§3 sit: `3x faster progress` at [`auf/ONBOARDING_FLOW.md:482`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/ONBOARDING_FLOW.md),
`100-1000x faster than high-level implementations` at
[`auf/papers/cr8os-unification-strategy.md:131`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/papers/cr8os-unification-strategy.md),
and six more named there, none of which states a baseline, a workload and a metric together.

Threshold. Three named items — baseline, workload, metric — and one figure under each side.

Separating test. Cover the factor. If the sentence still claims something about a device, it is a capability
claim and belongs in a different register. If it means nothing, the baseline was the claim all along and it
has to be stated.

Falsifier. A published comparison that names its baseline, workload and metric and survives an independent
re-run against a different baseline of the same class. That is the standard this record is written to, so a
real one does not break it; it adds a row. The case that would break S-5 is a comparison whose figure
survives every re-run while naming none of the three items, which would show that a speed claim can be
reproducible without being stated, and the condition would have to be rewritten around reproducibility.

Status. `hypothesis`. The standard is stated here; the estate's prose carries eight rate figures and none of
them satisfies it as published on 2026-12-18. That count is a read, not an assertion: it is the CENSUS cell
of `check_speed.py`, and the row is graded in `STATUS.md` §2.

---

## 6. What the conditions grade

A system is not graded by these rows. A device either does or does not sit where S-3 puts its rate, and no
sentence here changes that. What is graded is whether a claim about the device is a claim at all: whether it
carries a unit, a bound, an instrument and a baseline. That is why all five are checkable from a document,
and why the estate's own figures are the test set rather than an illustration.

The ordering is not decoration. S-1 fixes what the number is counted over. S-2 fixes what one count is.
S-3 fixes the ceiling the count runs against. S-4 fixes how the count was read. S-5 fixes what it is being
compared with. A figure that skips any one of the five is missing a term of the comparison it appears to be
making, which is the sense in which a speed claim without them is a target and not a result.

## 7. What each failure costs

| Condition | A claim that fails it still says | It cannot say |
|---|---|---|
| S-1 | that a carrier has more distinguishable states | that more states make it quicker |
| S-2 | that a system runs at a frequency band | that a particular number of operations completed in a second |
| S-3 | that it beat another product | that it is near or far from a physical limit |
| S-4 | that a figure is a design target | that a figure was measured |
| S-5 | that an author claims an advantage | that the advantage is reproducible by a reader |

The right-hand column is the content of this designation. Each of those five refusals is one the estate has
already published against itself, in its own words, at
[`qnc-native/README.md:124`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/README.md),
[`qnc-native/qns/ROADMAP.md:104`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/qns/ROADMAP.md),
[`thermics-repo/CONDITIONS.md:125`](https://github.com/aevov/thermics/blob/faac2e9f2c57a02be1c7f7c7f30fc9b8deed92d9/CONDITIONS.md)
and
[`opensi-repo/DESIGNATION.md:88`](https://github.com/aevov/opensi/blob/ae35f0997b60a81672ab951a0fd2ad0dbbafb71d/DESIGNATION.md).
They are quoted in `README.md` §7.
