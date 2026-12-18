# Speed to Quantum

The designation Speed to Quantum, the five conditions a computational speed claim has to satisfy before it
is a speed claim, the estate's own rate figures read against those conditions, and the licence position over
them. Author: Babatope Afolabi · WPWakanda LLC d/b/a Aevov Corporation. ORCID 0009-0002-9146-2587.
Designated 18 December 2026, version 1.0. Published 18 December 2026.

Every claim in this repository carries the file and line it was read from, and a status label. The vocabulary
is the estate's: `declared` (stated in a dated record, no instrument read published), `implemented` (the
mechanism exists in published code), `graded` (an instrument read is published), `hypothesis` (stated, not
yet supported by a published read). The same labels are applied to this estate's rows, including where they
read low, and this record's rows are the estate's own before they are anybody else's.

A quotation is reproduced as its source states it, including its spelling and punctuation, and is compared
byte for byte by `check_speed.py`. A line number cited here is a line at the writer commit named for that
file in §11, not a line in a later copy of it.

---

## 1. The name and what it designates

Speed to Quantum designates a standard for rate claims, not a product, not a benchmark, and not a speedup.
No rate figure in the estate's published prose carries a bound, an instrument and a baseline together;
`papers/01-what-a-speed-claim-is.md` §3 names the eight figures this record examined, each with its file and
line. Rather than add a ninth number to that set, this record states what a number has to be accompanied by.

| Term | Referent | Where it is published |
|---|---|---|
| Speed to Quantum | the designation: the condition set S-1 to S-5, the two preconditions they rest on, and the test a reader runs against a claim | this repository |
| quantum speed limit | the published lower bound on the time for a physical system to reach an orthogonal state, hence the upper bound on its operations per second | the spread form is attributed to Mandelstam and Tamm 1945, *Izv. Akad. Nauk SSSR, Ser. Fiz.*; no DOI resolves for it and no 1945 text was reachable in the 2026-12-18 search, so this record cites its modern form through Deffner and Campbell 2017, *J. Phys. A* 50:453001, DOI [10.1088/1751-8121/aa86c6](https://doi.org/10.1088/1751-8121/aa86c6); the energy form is Margolus and Levitin 1998, Physica D 120:188-195, DOI [10.1016/S0167-2789(98)00054-2](https://doi.org/10.1016/S0167-2789(98)00054-2); the device ceiling is Lloyd 2000, Nature 406:1047-1054, DOI [10.1038/35023282](https://doi.org/10.1038/35023282) |
| base-20 qudit carrier | `H₂₀ = ℂ²⁰`, the estate's carrier: 20 distinguishable levels, `log2(20) = 4.32` bits of state per carrier | [`qnc-native/README.md:107`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/README.md), dated 2026-01-28 at `:264` |

Before this repository the string did not exist in the estate. A whole-line search of the twelve repository
trees under this workspace, read 2026-12-18, returns 0 lines containing "speed to quantum" in any
capitalisation, and 0 lines naming a quantum speed limit in any of them; the read and its pattern are
`papers/01-what-a-speed-claim-is.md` §5. So this is a new designation over old material, and the material it
designates is the estate's own.

Delineation. Speed to Quantum is not a claim that a quantum system is faster than a classical one in the
sense a vendor uses. The published physics says something stronger and less marketable: the ceiling on
computation rate is a quantum ceiling and it bounds every physical computer, including the classical ones
it is compared against (§5). A record that designates that ceiling is not selling an advantage; it is
stating the only standard a rate claim can be measured against.

## 2. What the argument is over

The owner's direction for this lane was that the ultimate definition of speed is quantum: base-20 quantum,
resonance and sentience architecture, and that no system surpasses the speed a quantum system is bounded by.
Read against the estate's own instruments, the publishable form of that direction is a condition set, and it
is the stronger form of the two. Stated plainly:

> This is the only published designation that states, for a computational speed claim, the carrier it is
> counted over, the transition it counts, the bound it runs against, the instrument and resolution it was
> read with, and the baseline, workload and metric it compares to — and that refuses the claim when any of
> the five is missing, including when the claim is the estate's own.

Four reasons the condition set is what carries here:

1. The estate has published rate figures and no rate measurement. Eight named figures in two repositories,
   listed with their lines in `papers/01-what-a-speed-claim-is.md` §3, none of which states a unit, a bound, an
   instrument and a baseline together. A ninth figure would not change that, and a demonstration would not
   either without the five items attached to it.
2. The estate already refuses the framing in four of its own records, in its own words (§7). This designation
   collects refusals that are already published and gives them a condition number, which is what makes them
   reusable rather than scattered.
3. A condition set is checkable by a third party against a document they already have. Each of S-1 to S-5
   names an observation a reader makes without access to this estate. That is the form the estate publishes
   for a neighbouring claim:
   [`physics-of-intelligence/delineations/08-the-three-senses-of-phase-lock.md:165`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/delineations/08-the-three-senses-of-phase-lock.md)
   states that the published standard is "a condition set rather than a mark".
4. The physics is dated and public, so a claim bounded by it does not depend on anybody believing the
   estate. Mandelstam–Tamm is 1945, Margolus–Levitin 1998, Lloyd 2000. A speed claim that names its bound
   inherits that standing; a speed claim that names only a factor inherits nothing.

## 3. The conditions

A rate claim in sense I of this framework is a stated comparison over a physical transition, not an
improvement adjective. The five conditions separate the two. `CONDITIONS.md` states each one with its
derivation, the threshold that fixes it, the separating test, the falsifier, and what the failure costs.

| | Condition | What a claim that fails it can still say | Status in this estate |
|---|---|---|---|
| S-1 | The carrier is named as a level count and capacity is kept separate from rate | that a carrier holds more distinguishable states | declared |
| S-2 | The counted transition is named and its period carries a unit | that a system runs somewhere in a frequency band | declared |
| S-3 | The claim states the bound it is measured against | that it beat another named product | hypothesis |
| S-4 | The instrument, window, resolution and input constants are named | that a figure is a design target | declared, with the provenance graded |
| S-5 | A comparison names its baseline, workload and metric | that an author claims an advantage | hypothesis |

S-1 and S-2 are the two preconditions of §4 and §5 stated as conditions. S-3 is where the designation's
title lives: the bound is quantum and it applies to every computer. S-4 is where the estate's own number
lives, and it is the condition the estate fails informatively rather than embarrassingly, because the
provenance is published and readable. S-5 is the condition the published literature shows is the one that
gets claims refuted.

## 4. Precondition 1: there is a carrier, and twenty levels is a capacity fact

The carrier is `H₂₀ = ℂ²⁰`, published as the formulation the lattice operation is expressed in rather than as
an alternative alphabet choice:

- [`qnc-native/README.md:107`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/README.md)
  — "The base-20 qudit formulation — the lattice operation expressed as H₂₀ kinetics rather than".
- [`qnc-native/README.md:264`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/README.md)
  dates the carrier and the cascade `P₄₈ → Λ₂₄ → E₈ → D₄ → A₂ → S₁` to the 2026-01-28 deposit.
- Where twenty comes from is a lattice fact:
  [`physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:101-103`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/delineations/06-the-condition-set-is-not-substrate-neutral.md)
  — "The cascade's dimensions are `{1,2,4,8,24,48}`, prime content `{2,3}`, so `20^N` states were not
  expensive to represent — they were not representable. The twenty that fixes it is the discriminant
  group of `D4 ⊕ A4`".
- What the carrier does not buy is stated in the same record:
  [`qnc-native/README.md:284`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/README.md)
  — "Not that a binary curve becomes post-quantum by being moved onto a qudit substrate. It does not."

Read as arithmetic, one twenty-level carrier distinguishes 20 states, so it carries `log2(20) = 4.3219…` bits
of state where a binary carrier carries 1. A register of `n` twenty-level carriers distinguishes `20ⁿ` states
against `2ⁿ` for the same number of bits, which is the capacity argument the estate's other records make. It
is a capacity argument. `d` does not appear in either inequality of S-2, so the number of levels per carrier
sets how much state a carrier holds and not how fast that state changes. That distinction is S-1, and it is
the reason this record does not convert the base-20 choice into a speed figure.

The precondition's own depth, kept in the record because it bounds everything above it: the machine is not
built. [`qnc-native/qns/ROADMAP.md:104`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/qns/ROADMAP.md)
states the blocker in the estate's own words and explicitly declines the speed framing — "The blocker is not
speed, it is that QLVM today cannot express modular arithmetic."

## 5. Precondition 2: every computer is a quantum system, so the bound is quantum

The second precondition is the reason the designation is phrased as speed *to* quantum rather than speed
*from* it. A computer is a physical system; its state changes are physical transitions; the published bounds
on those transitions are quantum. Lloyd's statement of the limits is the general form: a system of energy
`E` performs at most `2E/πℏ` elementary operations per second, and a device of given mass and size has a
fixed ceiling on both its operation count and its memory — `5.4258 × 10⁵⁰` operations per second and
`2.13 × 10³¹` bits for the one-kilogram, one-litre case he computes from `E = mc²` (key `lloyd_2000`, Nature
406:1047-1054, DOI [10.1038/35023282](https://doi.org/10.1038/35023282)). The entropy ceiling beside it is
Bekenstein's, `S ≤ 2πkER/ℏc` for a bounded system of energy `E` and radius `R` (key `bekenstein_1981`,
Phys. Rev. D 23:287-298, DOI [10.1103/PhysRevD.23.287](https://doi.org/10.1103/PhysRevD.23.287)). Bekenstein's
result bounds entropy per energy. It is not a bound on operations per second, and this record does not use
it as one.

Three consequences, and each one changes what a rate sentence in this estate is permitted to say:

1. The bound is a ceiling, not a competition. For a stated set of resources no published device approaches
   it, and a device at the bound implied by its own energy, size and control problem cannot be beaten by
   another device over the same stated resources. The estate's resonance and sentience layers change what is
   represented and how coupled capacity scales; they do not change `E`, and S-3 requires the claim to say so
   rather than to imply it.
2. The bound is not a single number readable off an energy. Jordan proves that energy considerations alone do
   not upper-bound computational speed (key `jordan_2017`, Phys. Rev. A 95:032305, DOI
   [10.1103/PhysRevA.95.032305](https://doi.org/10.1103/PhysRevA.95.032305)), and Lee et al. show the quantum
   speed limit depends on system size and control complexity (key `lee_2018`, New J. Phys. 20:063002, DOI
   [10.1088/1367-2630/aac6f3](https://doi.org/10.1088/1367-2630/aac6f3)). So a speed claim has to state the
   resources the bound was computed over, which is what S-3 asks for, and this record states the same
   requirement against itself.
3. The bound is not a quantum-marketing axis set beside a classical one. It applies to both sides of any
   quantum-versus-classical comparison, which is why a claim that names only a competitor's figure fails S-3
   and not merely S-5.

The estate's own rate figures converted to that axis, so the gap is visible rather than asserted: the
`1.35 ms` loop of `CONDITIONS.md` S-4 implies `1/0.00135 = 741` cycles per second; the `40 Hz - 100 THz` band
implies `4 × 10¹` to `1 × 10¹⁴` cycles per second; Lloyd's figure for a 1 kg, 1 litre device is
`5.4258 × 10⁵⁰` operations per second. Measured against Lloyd's reference device rather than against a bound
computed for an estate system — none is stated, which is the S-3 finding — the published figures sit 36.7
orders of magnitude below it at the top of the band, 47.9 at the `1.35 ms` loop rate, and 49.1 at its bottom.
No estate document computes the gap, and this record publishes the arithmetic instead, with the subtraction
named as a comparison against a reference device rather than against its own.

## 6. The continuity chain, dated

This lane is not a new start and it is not a correction of the estate's earlier writing. The chain below is
read from the estate's own commit history, and the date convention is stated at
`papers/01-what-a-speed-claim-is.md` §1: author dates are printed as recorded, with the UTC equivalent.

| Date stated | What it dates | Source |
|---|---|---|
| October 2023 | Quantum Mirror Theory ready date, the physics the carrier is defined over | `neuronance/README.md:1088-1089`; `physics-of-intelligence/delineations/04-quantum-resonance-sentience-continuum.md:65` |
| 2026-01-28 | DOI 10.5281/zenodo.18407686: the base-20 qudit carrier `H₂₀ = ℂ²⁰` and the cascade | `qnc-native/README.md:264` |
| 2026-02-01T23:17:43-08:00 | `afolabi-unified-framework` root commit `cd1741c`. The 40 Hz–100 THz band, the 1.35 ms threshold, `Clock Speed: Irrelevant`, "zero-latency" and "3x faster progress" are all present in that first commit | `git -C auf log --reverse`, `cd1741c` |
| 2026-02-06T11:59:09-08:00 | `1211735` defines the Afolabi Resonance Scale, printing the capacity law under the heading "Speed" (F-8, line 60 then, line 66 at the pin) | `git -C auf log -S'Exponential ($N^2$)' -- AFOLABI_RESONANCE_SCALE.md` |
| 2026-06-20T07:49:45-07:00 | `13643d7` introduces the 0.04–0.15 Hz biological band in `RPU_PRIMITIVES.md` | `git -C auf log -S'0.04-0.15 Hz'` |
| 2026-09-19T20:48:55-07:00 | `b2c9b3b` adds the neuronance validation page carrying "Phase-locked = zero latency" (F-7) | `git -C neuronance log -S'Phase-locked = zero latency'` |
| 2026-09-21T07:57:54-07:00 | `3dd0151` adds `ARCHITECTURE_UNIFIED_LAYERS.md`, carrying both the 1.35 ms feedback line (F-6, first at `cd1741c` in `auf/MANIFESTATION_PIPELINE.md:40`) and `C_collective = C_single · N²` | `git -C auf log -S'1.35ms feedback loop' -- ARCHITECTURE_UNIFIED_LAYERS.md` |
| 2026-09-21T08:56:36-07:00 | `f248054` adds `papers/cr8os-unification-strategy.md`, carrying "100-1000x faster" (F-5) | `git -C auf log -S'100-1000x'` |
| 2026-12-06T13:46:42-08:00 | `quantum-lattice-cryptography` root commit `02c81db`, carrying "The blocker is not speed" | `git -C qnc-native log --reverse` |
| 2026-12-11T11:05:00-08:00 | `45f583c` adds the comparison dossiers, including C-05's refusal to repeat third-party speed figures | `git -C physics-of-intelligence log -S'193.6x'` |
| 2026-12-18T01:41:17-08:00 | `brain-to-brain-interface` root commit `14f9798`: B-4 makes the base-20 carrier a condition | `git -C bbi-repo log --reverse` |
| 2026-12-18 | This repository designated; the eight estate rate figures inventoried with their lines | §11, `papers/01-what-a-speed-claim-is.md` |

The shape of that chain is the finding. All eight figures of `papers/01-what-a-speed-claim-is.md` §3 were in the
estate's published prose by 2026-09-21. Five of them had already entered at the root commit: F-1 to F-4 at the
files cited there, and F-6's `1.35 ms` at `auf/MANIFESTATION_PIPELINE.md:40`, two months before the
`ARCHITECTURE_UNIFIED_LAYERS.md` line this record cites. Every refusal of the speed framing came later:
2026-12-06 in the cryptography record, 2026-12-11 in the comparison dossiers, 2026-12-18 in the interface
record and here. The estate did not publish speed claims and then retract them. It
published them first, then built the instruments, and the instruments decline to carry them forward. That
ordering is why this designation is written as a condition set rather than as a correction: the prose it
regulates was not written against the standard, and the standard now exists to be run against it.

The estate keeps two dates where an external instrument sees one.
[`physics-of-intelligence/README.md:255-257`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/README.md)
states the rule: "Quantum Mirror Theory was ready in October 2023 and is dated 28 January 2026 by every
external instrument … A deposit date is a deposit date." This record carries the same pair.

## 7. The posture, and the four measurements that move it

The estate's published posture on rate is a refusal, and the refusals predate this record. They are quoted
rather than summarised, because a reader who was not present needs to see that the posture was the estate's
own before it was this designation's:

| Instrument | What it states |
|---|---|
| [`qnc-native/README.md:124`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/README.md) | "and no lattice result makes it faster; it is a matter of building the machine" |
| [`qnc-native/qns/ROADMAP.md:104`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/qns/ROADMAP.md) | "The blocker is not speed, it is that QLVM today cannot express modular arithmetic." |
| [`qnc-native/qns/ROADMAP.md:146`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/qns/ROADMAP.md) | "**Will not make:** that it is faster, or that it is more secure" |
| [`thermics-repo/CONDITIONS.md:125`](https://github.com/aevov/thermics/blob/faac2e9f2c57a02be1c7f7c7f30fc9b8deed92d9/CONDITIONS.md) | the record "places the loss, not the speed, on the axis of the argument" |
| [`thermics-repo/CONDITIONS.md:208`](https://github.com/aevov/thermics/blob/faac2e9f2c57a02be1c7f7c7f30fc9b8deed92d9/CONDITIONS.md) | "about the field's topology, not about its throughput" |
| [`physics-of-intelligence/comparisons/README.md:108`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/comparisons/README.md) | "No capability claims. These pages do not say a system is inaccurate, slow, badly engineered or" |
| [`auf/hardware/RESONANT_PHOTONIC_PROCESSOR.md:28`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/hardware/RESONANT_PHOTONIC_PROCESSOR.md) | "**Clock Speed**: Irrelevant (Operates at the frequency of the target resonance, typically 40Hz - 100THz)" |

What moves this record's posture from `declared` to `graded`, in the estate's own terms and none of them a
demonstration:

| # | Measurement | Condition it moves |
|---|---|---|
| 1 | A rate figure published with its unit, its window and its error bar, against a named device | S-2, S-4 |
| 2 | A bound computation for a named system: the energy or energy spread stated, the inequality evaluated, the gap reported | S-3 |
| 3 | Arithmetic at twenty levels in a running host, so the carrier exists as a machine rather than as a specification | S-1 |
| 4 | A comparison published with a named baseline, workload and metric, reproducible by a reader | S-5 |

The 1.35 ms figure is the case study, and it is the estate's own rather than a rival's. The threshold appears
in five prose files and one library file, and
[`auf/GLOBAL_COHERENCE_SCALING.md:42`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/GLOBAL_COHERENCE_SCALING.md)
names the instrument behind it: "(See `qpu_optimizer.py`)". Reading that instrument is measurement of the
documented kind:
[`auf/qpu_optimizer.py:10`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/qpu_optimizer.py)
sets `self.raw_latency_ms = 45.0  # Unoptimized handshake delay`, `:20` multiplies by `0.1` under the comment
"90% reduction in perceived latency", `:29` multiplies by `0.3`, and
[`auf/qpu_optimizer.py:42`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/qpu_optimizer.py)
prints the product as `FINAL ORCHESTRATION LATENCY`. `45.0 × 0.1 × 0.3 = 1.35`. The run's own timings are
`time.sleep(1)`, `time.sleep(0.5)` and `time.sleep(0.5)`; the script does not read a device.

That read is not a defect disclosure and it is not a gotcha. It is the difference S-4 exists to keep
visible: a design target with a published provenance is honest and useful, and the same number quoted as a
physical threshold in five files is a claim that has to be labelled. `check_speed.py` cell PROVENANCE
recomputes the product against the pinned source at every run, so this record cannot drift from the first
description to the second without the gate firing.

## 8. What twenty levels buys, and what it does not

The owner's direction named three things the estate's architecture is built over: base-20 quantum, resonance,
and sentience. Applied to a speed claim the three separate cleanly, and the record states each axis with its
own quantity so they cannot be read as one.

| Axis | Quantity published by the estate | What it changes | What it does not change |
|---|---|---|---|
| Carrier | `H₂₀ = ℂ²⁰`, 20 levels, `log2(20) = 4.32` bits per carrier | how much state one carrier holds | the time for a state change to complete |
| Resonance | order parameter and coupling band: 0.04–0.15 Hz biological, 40 Hz–100 THz substrate ([`auf/RPU_PRIMITIVES.md:153`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/RPU_PRIMITIVES.md)) | which states couple, and how coherence is measured | the energy bound that fixes cycles per second |
| Sentience | collective capacity `C_collective = C_single · N²` over coupled nodes ([`auf/ARCHITECTURE_UNIFIED_LAYERS.md:182`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/ARCHITECTURE_UNIFIED_LAYERS.md)) | how capacity grows with coupled systems | the rate of any single transition |

That third row carries an internal naming problem, and it is named here rather than quietly fixed.
[`auf/AFOLABI_RESONANCE_SCALE.md:66`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/AFOLABI_RESONANCE_SCALE.md)
carries the comparison row "| **Speed** | Linear ($N$) | Exponential ($N^2$) |". The `N²` quantity the estate
derives from Kuramoto coupling is a capacity:
[`auf/ARCHITECTURE_UNIFIED_LAYERS.md:182`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/ARCHITECTURE_UNIFIED_LAYERS.md)
writes it as `C_collective = C_single · N²`, and
[`aevov/brain-to-brain-interface`](https://github.com/aevov/brain-to-brain-interface) grades the same law as
its condition B-5, "Collective capacity over a network of coupled systems scales as N²". One file labels that
law Speed. It is the same `N²` on both rows, so the label is a naming collision inside the estate rather than
a second result, and S-1 is the condition that catches it. The row is held for the owner's ruling at
`STATUS.md` §4, because the file that carries it is digest-pinned by four other estate records.

## 9. Third-party prior art

The physics this designation is written over is published, dated and not this estate's. `papers/02-prior-art.md`
carries the register rows: Mandelstam and Tamm 1945 (attribution, no reachable primary), Margolus and Levitin
1998, Bekenstein 1981, Bremermann 1962 (attribution, no reachable primary), Lloyd 2000 and Lloyd 2002, the
quantum-speed-limit derivation of Deffner and Campbell 2017, the spacetime-foam limit argument of Ng and van
Dam 2005, Jordan 2017 and Lee et al. 2018 on what the bounds do not say, Markov 2014 on the engineering use of
fundamental limits, and the three annealing records that show what happens to a rate claim depending on whether
its baseline is stated: Boixo et al. 2014, Isakov et al. 2016, and Crosson and Harrow 2016. Preskill 2018 is
the row for a rate term defined by a community standard, and the two experiments — Ness et al. 2021 and Zhu et
al. 2025 — are the rows that show a speed limit as a measured quantity rather than a quoted one. Each row carries
the bound sentence this record is willing to publish, its date, and its relation to the estate's October 2023
seniority date. Sixteen of the eighteen carry a handle that resolved on 2026-12-18; the two that do not are the
attribution rows named in `papers/02-prior-art.md` §5.

Two rows are worth naming in the README because they are the ones a reader will expect to be absent. The estate
claims no result of its own against a quantum speed limit, because it has computed none. And the annealing set
is included as a three-part record rather than a scandal: a device-statistics claim, a baseline rebuilt and
found to reproduce it, and an advantage result published as a theorem over a named problem family. Those are
the two outcomes a rate claim can have, and S-5 is written so that this estate's figures enter the second
category rather than the first.

## 10. Licence: the designation is licensable, no speed advantage is claimed

The estate's published grammar, reused as-is:

- [`thermics-repo/README.md:92`](https://github.com/aevov/thermics/blob/faac2e9f2c57a02be1c7f7c7f30fc9b8deed92d9/README.md)
  — "The concept and the priority are public; the mechanism is licensed."
- [`qnc-native/README.md:77-83`](https://github.com/aevov/quantum-lattice-cryptography/blob/bad8aa2111fd819be212930e69bfd6fa32abb6b5/README.md)
  — "public to read. That is not a licence grant."

What this lane adds is one sentence, in `LICENSE` §3: the designation is licensable — the condition set, the
derivations and the tests — and no speed advantage is claimed by it. The bounds S-2 and S-3 are third-party
physics in the public record, so nothing here can be read as a claim over computation speed, over quantum
speed limits, or over any device that computes. A reader may apply the five conditions to their own system
and publish the result; what the licence attaches to is the condition set as stated here.

That sentence is not boilerplate in this lane. A record titled around speed, published by an estate that
describes a twenty-level carrier, reads as an advantage claim unless it says otherwise, and §5 says what it
says instead: the ceiling is common to every computer, the estate's figures sit many orders of magnitude
under it, and the estate's own instruments decline to convert a capacity choice into a rate.

## 11. What a reader can check

| File | What it carries |
|---|---|
| `README.md` | the designation, the claim sentence, the conditions in summary, the two preconditions, the dated chain, the posture, the axes table, the licence position |
| `CONDITIONS.md` | S-1 to S-5 with derivation, threshold, separating test, falsifier, status and anchor; what each failure costs |
| `STATUS.md` | the status register: every claim, the date it was read, the anchor, and what moves it |
| `papers/01-what-a-speed-claim-is.md` | the estate's eight rate figures with their lines, the 1.35 ms provenance read, the name and physics searches, and the date convention |
| `papers/02-prior-art.md` | the prior-art register with its bound sentences, the DOI verification reads, and the antecedents kept out of the register |
| `LICENSE` | the three-class split, the licensable designation and the advantage that is not claimed, and the prior-art section |
| `CITATION.bib` | the citable entry, the eight physics and precedent primaries, and the estate's own deposits |
| `check_speed.py` | the gate: 14 cells, with 17 mutations in `--selftest` that each break the thing one cell grades, plus `--net` for the pinned blob routes against the pinned commits |

The anchor commits this record's external citations were read at, with the citation prefix each anchor is
written under. A prefix is the checkout directory name, and `check_speed.py` resolves every
`<prefix>/<path>:<lines>` anchor by reading that path at that commit from the local clone, so an anchor that
moved since the pin is a finding rather than a silent pass. `--net` re-reads the published blob routes at
these digests and compares bytes.

| Repository | Citation prefix | Writer commit |
|---|---|---|
| `aevov/afolabi-unified-framework` | `auf` | `b4251d66915b90e1fb917a1e6de880a0d3b9ae0b` |
| `aevov/quantum-lattice-cryptography` | `qnc-native` | `bad8aa2111fd819be212930e69bfd6fa32abb6b5` |
| `aevov/physics-of-intelligence` | `physics-of-intelligence` | `5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd` |
| `aevov/neuronance-the-worlds-only-neurological-resonance-framework` | `neuronance` | `bc97ff9ce851ca10f17de251fe3cb4697756bd0b` |
| `aevov/thermics` | `thermics-repo` | `faac2e9f2c57a02be1c7f7c7f30fc9b8deed92d9` |
| `aevov/opensi` | `opensi-repo` | `aa7a1563f2d8d1ef77b25a49697bbaef4a5813d5` |
| `aevov/QLBM` | `qlbm-repo` | `a448da1d4caa57fff6956f34c4fa86720be455ed` |
| `aevov/universal-brain-model` | `ubm-repo` | `38b6e91aab0afc002f01086ca1b5fabda2b50cf4` |
| `aevov/openmeshwork` | `openmeshwork-repo` | `8c8374a0f6d7bc815e1113ccb6c6fe22385a116c` |
| `aevov/cultural-structural-resonance` | `csr-repo` | `7286a567a6355011f25faea415b436209b541cb5` |
| `aevov/brain-to-brain-interface` | `bbi-repo` | `bbcccfab75a3a1a2a79003815db767b97dd80fc8` |
| `aevov/auf-papers` | `auf-papers` | `bf34bede338344b5abd555f821c65d97fe597c41` |

All eight of the estate's published rate figures are quoted in this record as claims the conditions refuse;
`papers/01-what-a-speed-claim-is.md` §3 lists them with the file and line each was read from. Five reads are
named in `STATUS.md` §4 rather than silently corrected, because each file carrying one is digest-pinned by
other records and a record commit re-pins downstream lanes. They are held for the owner's ruling.
