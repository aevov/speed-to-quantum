# What a speed claim is

Part of [Speed to Quantum](../README.md). This file is the evidence behind the conditions: the census of the
estate's rate vocabulary, the eight figures it publishes, the provenance of the estate's central latency
number read line by line, the searches whose counts the record quotes, and the refusals the estate had
already published before this designation existed. Author: Babatope Afolabi. Every read is dated 2026-12-18
and is taken at the pinned commit named in `README.md` §11.

The purpose is narrow. A designation that a rate claim has to satisfy five conditions is worth nothing unless
the claim that the estate's own rates do not satisfy them is checkable by somebody who is not this author.
Everything below is a read with a command behind it.

---

## 1. How dates are read in this file

Three conventions, each one already published elsewhere in the estate.

1. **Two dates where an instrument sees one.** The estate's rule is stated at
   `physics-of-intelligence/README.md:255-257`: "Quantum Mirror Theory was ready in October 2023 and is dated
   28 January 2026 by every external instrument … A deposit date is a deposit date." Both halves are carried;
   neither replaces the other.
2. **Commit dates are read from the object, not from a file header.** `git log` on this host prints author
   dates in the machine's local zone (UTC−8), so every commit date quoted in this record was read with
   `git log -1 --format='%ad %ae'` and converted to UTC in the same command. `README.md` §6 prints both.
3. **A file's own date claim is not a date.** Where a published file dates itself, the date is quoted as the
   file's statement and not used as the record's date. `neuronance/README.md` dates itself three different ways
   and is therefore not a date source for this lane (`aevov/brain-to-brain-interface` `STATUS.md` §4 records
   that defect as D-3).

## 2. The estate's rate vocabulary, counted

The census counts lines, not claims, because a line count is what a third party can reproduce. It was run at
each lane's pinned commit with:

```
git -C <lane> grep -IicE '\b(faster|speed|latency|throughput|slow)\b' <pin> --
```

The `-i` makes it case-insensitive, `-I` skips binary objects, `-c` counts matching lines per file, and the
sum is taken over files. Pattern B is
`[0-9]+(\.[0-9]+)?\s*(x|×|X)\s*(faster|cheaper|quicker)` and pattern C is the literal phrase
`quantum speed limit`. The table below is the read; the CENSUS cell of `check_speed.py` reproduces it on every
run, so a change in any lane's count moves the gate rather than this sentence.

| Lane | A: rate-word lines | B: factor claims | C: "quantum speed limit" |
|---|---|---|---|
| `auf` | 97 | 2 | 0 |
| `auf-papers` | 13 | 0 | 0 |
| `physics-of-intelligence` | 5 | 2 | 0 |
| `qnc-native` | 3 | 0 | 0 |
| `neuronance` | 2 | 0 | 0 |
| `thermics-repo` | 2 | 0 | 0 |
| `ubm-repo` | 2 | 0 | 0 |
| `opensi-repo` | 1 | 0 | 0 |
| `qlbm-repo` | 0 | 0 | 0 |
| `openmeshwork-repo` | 0 | 0 | 0 |
| `csr-repo` | 0 | 0 | 0 |
| `bbi-repo` | 0 | 0 | 0 |
| **Total** | **125** | **4** | **0** |

What the counts support, and what they do not:

- The estate publishes rate vocabulary in 125 lines and publishes the bound that would give the vocabulary a
  meaning in 0 lines. That is the gap the designation is drawn against.
- The 4 lines under pattern B are not 4 estate claims. Two are §3's F-4 and F-5. The other two are
  `physics-of-intelligence/comparisons/C-05-parties-not-in-this-class.md:84`, which quotes a third party's
  homepage line, and `:170`, which refuses to accept it: "It does not compare these systems to anything. The
  '60×', '193.6x Faster, 444.6x Cheaper' and 'two orders of magnitude' figures are capability and cost claims
  belonging to their authors, and no row here accepts, rejects or repeats them as measurements." The estate's
  published treatment of somebody else's factor is the treatment S-5 asks it to apply to its own.
- A line count is not a claim count. Ninety-seven lines in `auf` include headings, tables and the repeated
  `1.35 ms` sites counted in §4. The census measures how often the estate talks about rate; §3 measures how
  often it states one. Those are different quantities and the record keeps them apart.

## 3. The eight figures

Each row is one figure the estate publishes about rate, read at its line, with the four items S-1 to S-5
require marked present (✓) or absent (—). "Unit" means a time unit attached to the figure; "bound" means a
physical or stated comparator with a value; "instrument" means a named measurement path; "baseline" means a
named system, workload and metric on the other side of the comparison.

| ID | Figure | Read | Unit | Bound | Instrument | Baseline | Fails |
|---|---|---|---|---|---|---|---|
| F-1 | `FINAL ORCHESTRATION LATENCY` 1.35 ms | `auf/qpu_optimizer.py:42` | ✓ | — | — | — | S-3, S-4, S-5 |
| F-2 | "Predictive rendering for zero-latency." | `auf/README.md:292` | — | — | — | — | S-2, S-3, S-4, S-5 |
| F-3 | "Clock Speed: Irrelevant (… typically 40Hz - 100THz)" | `auf/hardware/RESONANT_PHOTONIC_PROCESSOR.md:28` | band | — | — | — | S-2, S-3 |
| F-4 | "3x faster progress" | `auf/ONBOARDING_FLOW.md:482` | — | — | — | — | S-2, S-3, S-4, S-5 |
| F-5 | "100-1000x faster than high-level implementations" | `auf/papers/cr8os-unification-strategy.md:131` | — | — | — | — | S-2, S-4, S-5 |
| F-6 | "Phase-locked equilibrium maintained by 1.35ms feedback loop" | `auf/ARCHITECTURE_UNIFIED_LAYERS.md:80` | ✓ | — | — | — | S-3, S-4, S-5 |
| F-7 | "Phase-locked = zero latency (device state IS user state)" | `neuronance/wave2-validation-of-wave4-neuroresonance.md:459` | — | — | — | — | S-2, S-3, S-4, S-5 |
| F-8 | "\| **Speed** \| Linear ($N$) \| Exponential ($N^2$) \|" | `auf/AFOLABI_RESONANCE_SCALE.md:66` | — | — | — | — | S-1, S-2, S-3 |

Three notes on the rows, because two of them are closer to defensible than they look.

F-3 is the estate's own refusal of a clock speed, and the sentence reads correctly as a design statement: a
resonant processor tracks the frequency of what it couples to rather than running on an oscillator of its own.
It is in this table because a frequency band is not a rate, and because the same file carries no line that
converts the band into operations per second. `CONDITIONS.md` S-2 does the conversion the file does not:
`1/40 Hz = 2.5 × 10⁻² s` to `1/10¹⁴ Hz = 1 × 10⁻¹⁴ s`, a period range of 2.5 × 10¹².

F-5 names its comparator by category ("high-level implementations") rather than by system, workload and
metric. That is half of what S-5 asks for, which is why it fails S-5 and not S-3.

F-8 is not a rate claim at all. It is a scaling claim about capacity that has been printed in a table whose
column heading is "Speed". That is the naming collision recorded as D-3 in `STATUS.md` §4, and it is the single
most consequential row here, because it is how a capacity result becomes a speed claim without anybody
deciding to make one. `README.md` §8 separates the axes: `C_collective = C_single · N²`
(`auf/ARCHITECTURE_UNIFIED_LAYERS.md:182`) is a capacity law, and a capacity law states nothing about
transitions per second.

Eight more sites in six files carry F-1's number in prose and code. They are counted in §4 rather than listed
as separate figures: `auf/AEVOV_LANG_SPEC.md:51`, `auf/GLOBAL_COHERENCE_SCALING.md:42`,
`auf/MANIFESTATION_PIPELINE.md:40`, `auf/VISUAL_ATLAS.md:38`, `auf/lib/aevov/biology.auf:15`, and
`auf/enzyme_synthesis_sim.py:9`, `:15`, `:52`. Those eight plus F-6's cited site
`auf/ARCHITECTURE_UNIFIED_LAYERS.md:80` are the nine rows §4 tabulates; adding the line that prints the
product, `auf/qpu_optimizer.py:42`, the figure carries ten published anchors in
`afolabi-unified-framework` at the pin above.

## 4. The 1.35 ms provenance read

This is the estate's central latency figure and the reason S-4 exists. The read was performed at
`auf` `b4251d66915b90e1fb917a1e6de880a0d3b9ae0b`, line by line, and every line below is quoted as published.

```
:10  self.raw_latency_ms = 45.0        # Unoptimized handshake delay
:11  self.optimized_latency_ms = 45.0
:19  # 90% reduction in perceived latency
:20  self.optimized_latency_ms *= 0.1
:29  self.optimized_latency_ms *= 0.3
:34  time.sleep(1)
:37  time.sleep(0.5)
:39  time.sleep(0.5)
:42  print(f"FINAL ORCHESTRATION LATENCY: {self.optimized_latency_ms:.4f} ms")
:43  print("[NOTE] Sub-millisecond latency enables 'Instant Rendering' paradigm.")
```

The arithmetic: `45.0 × 0.1 × 0.3 = 1.35`, printed at `:42` with the unit `ms`. The inputs are one typed
literal (`45.0`) and two multipliers whose only justification is the comment at `:19` for the first and the
absence of one for the second. The run's timings are three `time.sleep` calls. The script transforms a literal;
it does not read a device, and no line in it opens a port, a file descriptor or a timer against anything
external.

Propagation. The output figure appears at nine sites in the pinned tree:

| Site | Line |
|---|---|
| `auf/AEVOV_LANG_SPEC.md:51` | "**`PhaseDesyncDissonance`**: Occurs when the orchestration latency exceeds 1.35ms." |
| `auf/ARCHITECTURE_UNIFIED_LAYERS.md:80` | "Phase-locked equilibrium maintained by 1.35ms feedback loop" |
| `auf/GLOBAL_COHERENCE_SCALING.md:42` | "**Latencies**: Must remain beneath the **1.35ms threshold** (See `qpu_optimizer.py`)." |
| `auf/MANIFESTATION_PIPELINE.md:40` | "**Maintenance:** Continuous 1.35ms feedback loop." |
| `auf/VISUAL_ATLAS.md:38` | "Matter is not static; it is a high-speed feedback loop ($1.35ms$ latency)." |
| `auf/lib/aevov/biology.auf:15` | "window: 1.35ms;" |
| `auf/enzyme_synthesis_sim.py:9` | "Uses the optimized QPU-RSU feedback loop (1.35ms latency)." |
| `auf/enzyme_synthesis_sim.py:15` | "self.ORCHESTRATION_LATENCY = 0.00135 # 1.35ms (Optimized)" |
| `auf/enzyme_synthesis_sim.py:52` | "# Simulate the 1.35ms loop in chunked pulses" |

One of the nine, `auf/GLOBAL_COHERENCE_SCALING.md:42`, names the origin. The other eight carry the number
without saying where it comes from, and three of the eight state it as a physical threshold or a property of
matter (`auf/AEVOV_LANG_SPEC.md:51`, `auf/ARCHITECTURE_UNIFIED_LAYERS.md:80`, `auf/VISUAL_ATLAS.md:38`).
`auf/enzyme_synthesis_sim.py:15` re-types it as `0.00135`, so the figure now exists in the estate as a printed
product and as an independent literal; `:54` then sleeps on it multiplied by 100, commented "Compressed for
simulation visualization".

What this read establishes: the estate's latency threshold has a complete, reproducible provenance, and that
provenance is an assumed baseline times two stated factors. A design target of that kind is ordinary and
useful, and it is what S-4's threshold clause is for — "where any of the four is absent, the figure is
published as a design target and labelled as one".

What it does not establish: that `1.35 ms` is wrong, or that the estate misstated it deliberately. It
establishes that the number is not a measurement, and that eight of its nine published sites read as though it
were. `check_speed.py` cell PROVENANCE recomputes `45.0 × 0.1 × 0.3` against the pinned source at every run and
re-reads the nine sites, so the record's own description of the figure cannot drift without the gate failing.

## 5. The searches

Four searches are quoted by this record. Each is given with its pattern, its tree list and its exclusions so a
reader can run it against their own clone of the same commits.

**§5.1 The name.** Pattern: the phrase `speed to quantum`, case-insensitive, whole line.
Trees: the twelve lanes of §2, each searched at its pinned commit with `git -C <lane> grep -Iic
--fixed-strings 'speed to quantum' <pin> --`.
Read: 0 lines in all twelve. The string enters the estate with this repository.

**§5.2 The bound.** Patterns, case-insensitive: `Mandelstam`, `Margolus`, `Bremermann`,
`quantum speed limit`. Read: 0 lines for each of the four across all twelve lanes.
`Bekenstein` is not 0: it appears in 4 lines, and this record names them rather than reporting the count the
pattern was hoped to give —

- `auf/HERITAGE.md:35` — "### 2.1 The Holographic Principle (Bekenstein-Hawking, 1970s)"
- `auf/LITERATURE_REVIEW.md:268` — a bibliography entry: "**Bekenstein, J. D. (2003).** Information in the
  holographic universe. *Scientific American*, 289(2), 58-65."
- `auf/papers/04_information_first_physics/paper.md:214` — an acknowledgment: "The authors acknowledge
  foundational contributions of Wheeler, Bekenstein, and others to information-based physics."
- `auf-papers/04_the_mirror_constant.html:106` — "… $S_{max}$ is the **Bekenstein-Hawking limit** for the
  local volume."

None of the four computes `S ≤ 2πkER/ℏc`, and none is the 1981 paper. `Lloyd` appears once, at
`auf/LITERATURE_REVIEW.md:256`: "**Lloyd, S. (2006).** *Programming the Universe* … Knopf." — the popular
account, not Nature 406:1047-1054.

**§5.3 The phrase "speed limit".** Case-insensitive: 3 lines, none of them naming a quantum speed limit.
`auf/KARDASHEV_ACCELERATION.md:55` and `auf/RESONANT_ROBOTICS.md:26` refer to the speed of light;
`auf/aevov_docs_suite.html:1215` uses "verification speed limits coherence bandwidth" in a different sense
again. The record therefore publishes 0 for "quantum speed limit" and 3 for "speed limit", and keeps the two
counts apart.

**§5.4 Dimension-as-rate.** The question S-1 has to answer honestly is whether any published result bounds a
computation rate by Hilbert-space dimension alone. The search ran against Crossref by topic and against the
reference lists of the bounds in §5.2. Read: no such result was found. The dimension-dependent bounds that do
exist are information-per-carrier (`schumacher_westmoreland_1997`, DOI 10.1103/PhysRevA.56.131) and entropy
(`bekenstein_1981`); the rate bounds run on energy, energy spread, and the stated control problem
(`margolus_levitin_1998`, `deffner_campbell_2017`, `lloyd_2000`, and the limits named in `jordan_2017` and
`lee_2018`). This is the reason `README.md` §8 publishes 4.32 bits per carrier and no speed advantage from
twenty levels. It is recorded here as a negative read with a date, not as an absence of literature.

Exclusions, stated because they change the numbers. Binary objects are skipped by `-I`. The estate's
non-record checkouts under this workspace — `auf-bundle`, `auf-repo`, `csr`, `archive`, the `hf-*` Space lanes,
`designation-clones`, `estate-links` — are not in the tree list, because the search grades what the estate
published, and those directories are build or mirror material rather than published records. `aevov/brax3` and
the substrate READMEs are outside the twelve and are not covered by any count in this file.

## 6. The refusals the estate already publishes

The condition set is not this record's invention; it is a numbering of positions the estate has already taken
in its own published records, including against itself. Quoted verbatim at the pins.

| Anchor | As published |
|---|---|
| `qnc-native/README.md:124` | "and no lattice result makes it faster; it is a matter of building the machine. Its effect is on" |
| `qnc-native/qns/ROADMAP.md:104` | "The blocker is not speed, it is that QLVM today cannot express modular arithmetic. Three specific" |
| `qnc-native/qns/ROADMAP.md:146` | "**Will not make:** that it is faster, or that it is more secure, or that a lattice operation on" |
| `qnc-native/README.md:284` | "* Not that a binary curve becomes post-quantum by being moved onto a qudit substrate. It does not." |
| `thermics-repo/CONDITIONS.md:125` | "loss as ΔI_loss > 0 and places the loss, not the speed, on the axis of the argument: projecting a" |
| `thermics-repo/CONDITIONS.md:208` | "about the field's topology, not about its throughput. SEC-3 is the only one of the eight that requires a" |
| `physics-of-intelligence/comparisons/README.md:108` | "4. No capability claims. These pages do not say a system is inaccurate, slow, badly engineered or" |
| `auf/hardware/RESONANT_PHOTONIC_PROCESSOR.md:28` | "**Clock Speed**: Irrelevant (Operates at the frequency of the target resonance, typically 40Hz - 100THz)." |
| `physics-of-intelligence/comparisons/C-05-parties-not-in-this-class.md:170` | "It does not compare these systems to anything. The "60×", "193.6x Faster, 444.6x Cheaper" and … no row here accepts, rejects or repeats them as measurements." |

The eighth row is the one that matters for the direction this lane was opened under. The estate already
declines to sell a clock speed for a resonant processor, and already declines a speed claim for its lattice
result. What it has not done is state, in one place, the conditions that make those refusals systematic rather
than situational. That is the content of S-1 to S-5.

## 7. What this file does not establish

- It does not establish that the estate's systems are slow, or that any figure in §3 is false. The figures
  are quoted as claims lacking the items their own conditions require. Whether `1.35 ms` describes a future
  device is not a question this file can answer, and answering it is what S-4's falsifier asks for.
- It does not establish that no speed measurement exists anywhere in the estate's code. It establishes that
  none is published in the twelve lanes at the pinned commits, and that the searches of §5 were run over those
  trees only.
- It does not establish the physics. Every bound it uses is a third party's published result, cited in
  `CITATION.bib` and bounded in `papers/02-prior-art.md`, and two of the results the lane would have liked to
  cite — Mandelstam-Tamm 1945 and Bremermann 1962 — are carried there as attribution without a reachable
  primary rather than as references.
- It does not compare the estate to a competitor. `README.md` §9 states why: every rate bound in the file
  predates the estate's seniority date and bounds classical machines on the same footing.
