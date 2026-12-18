# Status register

Part of [Speed to Quantum](README.md). Every claim this repository makes about its own implementation depth,
with the date it was read, the anchor it was read from, and the observation that would move it.
Author: Babatope Afolabi. Reads dated 2026-12-18.

The labels are the estate's four: `declared` (stated in a dated record, no instrument read published),
`implemented` (the mechanism exists in published code), `graded` (an instrument read is published),
`hypothesis` (stated, not yet supported by a published read). A row that reads low is not a defect in this
record; a row that reads high without an anchor is, and `check_speed.py` cell UNEARNED is the check that
refuses one.

This lane's rows differ from the estate's other condition sets in one respect that has to be stated before the
tables. S-1 to S-5 grade sentences, and a sentence is either published or it is not, so several rows here read
`graded` where a device-facing register would read `declared`. The census in `papers/01-what-a-speed-claim-is.md`
§2 and §5 is the instrument those rows point at, and it is re-run by `check_speed.py` cell CENSUS.

---

## 1. The conditions

| Row | Claim | Status | Date read | Anchor | What moves it |
|---|---|---|---|---|---|
| S-1 | A speed claim names its carrier's level count and keeps capacity separate from rate | declared | 2026-12-18 | `qnc-native/README.md:107`, `:264`; `auf/AFOLABI_RESONANCE_SCALE.md:66`; `papers/02-prior-art.md` P-7 | Twenty-level arithmetic running in a host, so the carrier exists as a machine and not as a specification |
| S-2 | A speed claim names the transition it counts and states its period with a unit | declared | 2026-12-18 | `auf/AEVOV_LANG_SPEC.md:18`; `auf/hardware/RESONANT_PHOTONIC_PROCESSOR.md:28`; `papers/02-prior-art.md` P-4, P-5, P-8 | One published figure carrying a named state change, a period and its reciprocal rate |
| S-3 | A speed claim states the bound it runs against, or says why it does not apply | hypothesis | 2026-12-18 | 0 lines naming "quantum speed limit" across twelve lanes (`papers/01-what-a-speed-claim-is.md` §5.2); `papers/02-prior-art.md` §2 | A bound computed for a named system with its energy or spread stated and the gap reported |
| S-4 | A speed figure names its instrument, window, resolution and the source of each constant | declared, with the provenance read graded | 2026-12-18 | `auf/qpu_optimizer.py:10`, `:11`, `:19`, `:20`, `:29`, `:34`, `:37`, `:39`, `:42`, `:43`; the nine sites at `papers/01-what-a-speed-claim-is.md` §4 | A measurement run on a named device that reproduces or replaces `1.35 ms` |
| S-5 | A comparison names its baseline, workload and metric | hypothesis | 2026-12-18 | 2 estate factor claims (`auf/ONBOARDING_FLOW.md:482`, `auf/papers/cr8os-unification-strategy.md:131`); the estate's refusal at `physics-of-intelligence/comparisons/C-05-parties-not-in-this-class.md:170` | A published comparison with all three items that survives an independent re-run |

S-3 and S-5 read `hypothesis` because the standard is stated here and no estate figure satisfies it as
published. That is a low reading of the estate's own prose, and it is the point of the lane rather than an
accident of it: `README.md` §2 states that the designation applies to the estate's claims first.

## 2. The chain, the counts and the names

| Row | Claim | Status | Date read | Anchor | What moves it |
|---|---|---|---|---|---|
| Name | The string "speed to quantum" did not exist in the estate's published records before this repository | graded | 2026-12-18 | 0 lines in twelve lanes at their pinned commits (`papers/01-what-a-speed-claim-is.md` §5.1) | A tracked earlier use found at a pinned commit of an estate lane |
| Bound | No estate line names the bound the rate vocabulary presupposes | graded | 2026-12-18 | `papers/01-what-a-speed-claim-is.md` §5.2: 0 lines for `Mandelstam`, `Margolus`, `Bremermann` and the phrase `quantum speed limit` across the twelve lanes; `Bekenstein` 4 lines named there, none computing the bound; `Lloyd` 1 line, the 2006 popular account | A pinned line naming any of them with a bound computed |
| Vocabulary | The estate talks about rate in 125 lines across twelve lanes and states a bound in 0 | graded | 2026-12-18 | `papers/01-what-a-speed-claim-is.md` §2's per-lane table | A CENSUS run whose counts differ from that table, which the gate reports as drift |
| Figures | Eight rate figures are inventoried with file and line, none satisfying all five conditions | graded | 2026-12-18 | `papers/01-what-a-speed-claim-is.md` §3, F-1 to F-8 | A ninth figure published with its unit, bound, instrument and baseline, which moves S-2, S-3, S-4 and S-5 together |
| Provenance | `1.35 ms` is the product `45.0 × 0.1 × 0.3`, printed by a script whose timings are three `time.sleep` calls | graded | 2026-12-18 | `auf/qpu_optimizer.py:10`-`:43`; recomputed by `check_speed.py` cell PROVENANCE | A device run reproducing the figure, which moves S-4 and leaves this read as history |
| Seniority | The physics S-2 and S-3 are written over is published and earlier than October 2023 | graded | 2026-12-18 | `papers/02-prior-art.md` §2 and §3, eighteen rows, sixteen handles resolved 2026-12-18 and two recorded as attribution-only in §5 | Nothing: the rows are third-party publications with their own dates |
| Lineage | The base-20 carrier S-1 counts over was designated on 2026-01-28 and made a condition on 2026-12-18 | declared, dated in the estate's own records | 2026-12-18 | DOI 10.5281/zenodo.18407686 via `qnc-native/README.md:264`; `aevov/brain-to-brain-interface` `STATUS.md` B-4 | A BBI realisation reading, which this lane does not claim |
| Continuity | Five of the eight rate figures are in the `auf` root commit; the other three entered by 2026-09-21; every refusal of the speed framing entered later | graded | 2026-12-18 | `cd1741c` (2026-02-01T23:17:43-08:00) carries F-1 to F-4 and the 1.35 ms figure F-6 at `auf/MANIFESTATION_PIPELINE.md:40`; `1211735` (2026-02-06) F-8; `b2c9b3b` (2026-09-19) F-7; `3dd0151`, `f248054` (2026-09-21) F-6's cited site and F-5; `02c81db` (2026-12-06) carries "The blocker is not speed"; `45f583c` (2026-12-11) carries the C-05 refusal | An earlier refusal line found at a pinned commit |
| Register | This lane's prior-art rows are not yet in the estate's shared SEO register | declared, owed | 2026-12-18 | `estate-web/seo.py` has no `speed-` rows as read on 2026-12-18 | The cross-link unit enters them with a `bound_src` pointing at `papers/02-prior-art.md` |

## 3. The licence position

| Row | Claim | Status | Date read | Anchor | What moves it |
|---|---|---|---|---|---|
| Split | Documents, checker and mechanisms are three classes and the mechanisms are not licensed | graded | 2026-12-18 | `LICENSE` §1-§3; the same form graded at `openmeshwork-repo/STATUS.md:133` (F-3) | A licence edit that grants the mechanisms or drops a section |
| Grammar | Concept and priority public, mechanism licensed | published estate position, reused | 2026-12-18 | `thermics-repo/README.md:92`; `thermics-repo/CONDITIONS.md:260` | — |
| Scope | The designation is licensable and no speed advantage is claimed by it | stated in this repository for the first time | 2026-12-18 | `LICENSE` §3, §4; `README.md` §10 | A licensed realisation, which adds a row and does not change the sentence |
| Physics | The bounds S-2 and S-3 use are third-party results under their own terms | graded | 2026-12-18 | `LICENSE` §1's closing sentence; `papers/02-prior-art.md` §2 handles | Nothing: the handles are the anchor |
| Attribution | The estate's own rate prose is quoted rather than corrected in place | stated, bounded by §4 | 2026-12-18 | `README.md` §11's closing paragraph | The owner's ruling on each §4 row |

## 4. Defects read in the estate's own published records

These five are in published records this repository cites. They are named rather than silently corrected,
because each edit lands on a digest-pinned record and a record commit re-pins downstream lanes. They are held
for the owner's ruling.

| # | Defect | Read 2026-12-18 | Effect on this record |
|---|---|---|---|
| D-1 | The `1.35 ms` threshold is published as a physical limit at eight of its nine sites while its only documented origin is a typed literal multiplied by two comment-stated factors | `auf/qpu_optimizer.py:10`, `:19`, `:20`, `:29`, `:42`; the nine sites listed in `papers/01-what-a-speed-claim-is.md` §4; only `auf/GLOBAL_COHERENCE_SCALING.md:42` names the origin | S-4 is written from this read and grades it: the row is `declared`, the provenance read is `graded`, and no page in this record calls the figure measured |
| D-2 | "Predictive rendering for zero-latency." is published as a capability line, and the same phrase appears as a comparison cell in a validation record | `auf/README.md:292` (line 77 at the root commit `cd1741c`, line 292 at the pinned commit); `neuronance/wave2-validation-of-wave4-neuroresonance.md:459` | F-2 and F-7 are listed as failing S-2 for having no period; the wording is quoted verbatim and not edited in either lane |
| D-3 | A capacity law is printed under a column heading that says "Speed" | `auf/AFOLABI_RESONANCE_SCALE.md:66` — "\| **Speed** \| Linear ($N$) \| Exponential ($N^2$) \|" against the capacity law at `auf/ARCHITECTURE_UNIFIED_LAYERS.md:182` — "C_collective = C_single · N² (N² Scaling Law, Kuramoto basis)" | F-8 is in the inventory as the naming collision it is; S-1's separating test is written to catch exactly this shape |
| D-4 | The figure is re-typed as an independent literal in a second script, which then sleeps on it scaled by 100 | `auf/enzyme_synthesis_sim.py:15` (`0.00135`), `:54` (`time.sleep(self.ORCHESTRATION_LATENCY * 100)` "Compressed for simulation visualization") | S-4's clause "a constant typed into a simulation is an input" is derived from this line, and the record states the compression rather than reading the sleep as evidence |
| D-5 | Two factor claims circulate with no baseline: "3x faster progress" and "100-1000x faster than high-level implementations" | `auf/ONBOARDING_FLOW.md:482`; `auf/papers/cr8os-unification-strategy.md:131` | F-4 and F-5 fail S-5; the estate's own C-05 refusal of a third party's factor is quoted beside them at `papers/01-what-a-speed-claim-is.md` §6 |

D-1 through D-5 are readings of published files, not allegations about a device. Each names the line, not an
intent, and none of them is corrected in this round because correcting a published record moves a digest that
other lanes cite.

## 5. What this repository does not claim

- Not that any estate system is fast. No rate figure in this record is offered as a measurement, including the
  `1.35 ms` case study, which is published as a provenance read with its arithmetic shown.
- Not that twenty levels is quicker than two. S-1 states `log2(20) = 4.32` bits per carrier as capacity, and
  `papers/02-prior-art.md` §5.3 records that no published result was found bounding rate by dimension alone.
- Not that the estate has computed a bound for anything. S-3 reads `hypothesis` for that reason and
  `README.md` §5 states the estate's figures against Lloyd's reference device rather than against its own.
- Not that any third party's rate claim is wrong. `papers/02-prior-art.md` §3 and §7 state the published
  record of the annealing dispute and make no claim about undisclosed internals.
- Not that a name is owned. `LICENSE` §4 publishes the designation as prior art; `README.md` §1 gives the
  delineation; the estate's standard for its other designations applies here too, at
  `physics-of-intelligence/delineations/08-the-three-senses-of-phase-lock.md:165` — a condition set rather
  than a mark.
- Not that the physics is this estate's. Every bound in S-2 and S-3 belongs to a named third-party publication
  earlier than October 2023, and two of the attributions in `papers/02-prior-art.md` are carried without a
  reachable primary rather than cited to a secondary.
