# Prior art

Part of [Speed to Quantum](../README.md). Every result this designation is written over was published before
it, and the rows below state which result establishes what, how far this record is willing to use it, and how
its handle was verified. Author: Babatope Afolabi. The verification read is dated 2026-12-18 and its raw output
is described in §6.

A row is published here only if its handle was resolved. Where a result is universally attributed and the
primary could not be reached, that is stated as an attribution row rather than padded with a citation to a
secondary source that would read like a primary. Two rows in this file are of that kind and both are named in
§5.

---

## 1. How each row is bounded

Three columns carry the bound, and they are the reason the table exists rather than a bibliography:

- **Establishes** — the narrowest statement the publication supports.
- **This record may say** — the sentence this repository is willing to publish on the strength of it.
- **This record may not say** — the sentence a reader might expect, which the row refuses.

Every row's relation to the estate is the same and is therefore stated once rather than repeated eighteen
times: the estate's seniority date for the physics its claims sit on is October 2023, its first tracked commit
is 2026-02-01, and each publication below predates both. Nothing in this file is claimed as this estate's
result, and no row states a priority over any of them. `README.md` §9 carries the estate's own published
sentence refusing access-based claims of any kind.

## 2. The rate bounds

| ID | Work | Handle | Establishes | This record may say | This record may not say |
|---|---|---|---|---|---|
| P-1 | Mandelstam and Tamm, 1945, *Izv. Akad. Nauk SSSR, Ser. Fiz.* | not resolved | Attributed origin of the energy-spread form of the time bound | The spread form of the quantum speed limit is attributed to them and published in modern form by P-13 | That this record cites a 1945 primary, or quotes its text |
| P-2 | Bremermann, 1962 | not resolved | Attributed origin of a mass-and-size bound on processing rate | A bound of that family is attributed to him | Any figure, unit or derivation for it, and any handle |
| P-3 | Bekenstein, 1981, Phys. Rev. D 23:287-298 | [10.1103/PhysRevD.23.287](https://doi.org/10.1103/PhysRevD.23.287) | `S ≤ 2πkER/ℏc` for a bounded system | Entropy per energy is bounded by energy and size | That it bounds operations per second |
| P-4 | Margolus and Levitin, 1998, Physica D 120:188-195 | [10.1016/S0167-2789(98)00054-2](https://doi.org/10.1016/S0167-2789(98)00054-2) | `τ⊥ ≥ h/4E`, E measured above the ground state; equivalently `ν ≤ 2E/h` | Mean energy above the ground state bounds transitions per second | That the paper bounds the rate from the energy spread alone |
| P-5 | Lloyd, 2000, Nature 406:1047-1054 | [10.1038/35023282](https://doi.org/10.1038/35023282) | `2E/πℏ` operations per second; `5.4258 × 10⁵⁰` ops/s and `2.13 × 10³¹` bits for a 1 kg, 1 L device | Every physical computer has a rate ceiling computable from its energy and memory | That the ceiling is reachable, or that any device approaches it |
| P-6 | Lloyd, 2002, Phys. Rev. Lett. 88:237901 | [10.1103/PhysRevLett.88.237901](https://doi.org/10.1103/PhysRevLett.88.237901) | The computational capacity of the whole region, of order `10¹²⁰` elementary operations | The `10¹²⁰` figure belongs to this paper, not to P-5 | That a device bound and a universe bound are the same quantity |
| P-7 | Schumacher and Westmoreland, 1997, Phys. Rev. A 56:131-138 | [10.1103/PhysRevA.56.131](https://doi.org/10.1103/PhysRevA.56.131) | Classical information transmissible per use of a noisy `d`-level quantum carrier | A larger level count carries more information per carrier | That a larger level count completes transitions faster |
| P-8 | Deffner and Campbell, 2017, J. Phys. A 50:453001 | [10.1088/1751-8121/aa86c6](https://doi.org/10.1088/1751-8121/aa86c6) | The two-bound envelope `τ_QSL = max{πℏ/2ΔH, πℏ/2⟨H−H₀⟩}` and its derivation from Heisenberg | This record's quotation of the spread form comes from here, where it is reachable | That the venue is *Advances in Physics*; it is *Journal of Physics A* |
| P-9 | Jordan, 2017, Phys. Rev. A 95:032305 | [10.1103/PhysRevA.95.032305](https://doi.org/10.1103/PhysRevA.95.032305) | Fast quantum computation at arbitrarily low energy | Energy alone does not upper-bound speed | That S-3 is therefore empty: the bound is stated over other quantities |
| P-10 | Lee, Arenz, Rabitz and Russell, 2018, New J. Phys. 20:063002 | [10.1088/1367-2630/aac6f3](https://doi.org/10.1088/1367-2630/aac6f3) | The speed limit depends on system size and control complexity | A bound is a property of a stated control problem | That a device's energy budget fixes its achievable rate |
| P-11 | Ng and van Dam, 2005, Int. J. Mod. Phys. A 20:1328-1335 | [10.1142/S0217751X05024237](https://doi.org/10.1142/S0217751X05024237) | Spacetime-foam noise imposes an additional limit on quantum computation | Beyond the rate bounds there are proposed gravitational limits | That any of them is measured |
| P-12 | Ness, Lam, Alt and Meschede, 2021, Sci. Adv. 7:eabj9119 | [10.1126/sciadv.abj9119](https://doi.org/10.1126/sciadv.abj9119) | Observed crossover between the Mandelstam-Tamm and Margolus-Levitin regimes | The two forms are experimentally distinguishable in one system | That either was reached by a device the estate published |
| P-13 | Zhu, Gao, Bao and Xiang, 2025, Nat. Commun. 16:1255 | [10.1038/s41467-025-56451-3](https://doi.org/10.1038/s41467-025-56451-3) | Observed minimal and maximal speed limits for few- and many-body states | Speed limits are measured quantities in published experiments | Anything about the estate's figures |

## 3. The claim-handling precedent

Four rows, and they are the prior art for the designation rather than for the physics. They establish that a
rate claim in this field has a documented life cycle: stated, contested by rebuilding the comparator, and
sometimes replaced by a theorem.

| ID | Work | Handle | Establishes | This record may say |
|---|---|---|---|---|
| P-14 | Boixo, Rønnow, Isakov, Wang et al., 2014, Nature Physics 10:218-224 | [10.1038/nphys2900](https://doi.org/10.1038/nphys2900) | Evidence for quantum annealing above one hundred qubits, read against a classical baseline computed by the authors | A device-statistics rate claim can be published with its baseline named and still be contested |
| P-15 | Crosson and Harrow, 2016, FOCS 2016, 714-723 | [10.1109/focs.2016.81](https://doi.org/10.1109/focs.2016.81) | Simulated quantum annealing can be exponentially faster than classical simulated annealing, proved over a named problem family | The publishable form of an advantage statement names comparator, workload and metric |
| P-16 | Isakov, Mazzola, Smelyanskiy, Jiang and Boixo, 2016, Phys. Rev. Lett. 117:180402 | [10.1103/PhysRevLett.117.180402](https://doi.org/10.1103/PhysRevLett.117.180402) | Quantum Monte Carlo reproduces the tunnelling behaviour device statistics had been read as evidence for | A baseline that only the claimant can rebuild does not settle the claim |
| P-17 | Markov, 2014, Nature 512:147-154 | [10.1038/nature13570](https://doi.org/10.1038/nature13570) | That fundamental limits are routinely misapplied to comparative engineering claims | Quoting a bound is not the same as computing it for a device |
| P-18 | Preskill, 2018, Quantum 2:79 | [10.22331/q-2018-08-06-79](https://doi.org/10.22331/q-2018-08-06-79) | The term "quantum supremacy" and its conditions of use, in the NISQ framing | A rate term can be defined by a community standard rather than by a product claim |

## 4. The estate's own position against these rows

`README.md` §7 and `papers/01-what-a-speed-claim-is.md` §6 carry the estate's published refusals of speed
framing. Placed against the rows above they line up as follows. The estate's `qnc-native` README declines a
speed claim for its lattice result in the same terms P-17 declines a bound-based marketing claim; its
`RESONANT_PHOTONIC_PROCESSOR.md` declines a clock speed, which is the P-4 and P-5 quantity stated as not
applicable rather than computed; and its C-05 dossier refuses a third party's factor for exactly the reason P-16
shows a baseline can be the whole dispute. The estate already argues this way. What it lacked was a numbered
condition set that made the argument reusable against its own prose, which is what S-1 to S-5 add.

## 5. Not established

Three items are recorded as not established rather than left out, because each is the row a reader would
expect to find.

1. **Mandelstam-Tamm 1945, primary text.** Searched 2026-12-18 through doi.org and Crossref by author and
   title. No DOI resolves for the 1945 *Izvestiya Akademii Nauk* article, and no text of it was reachable. The
   bound's modern form is cited at P-8. Effect on this record: the spread form is published with its
   attribution and with a reachable derivation, and no page in this repository links to a 1945 paper.
2. **Bremermann 1962, primary text and figure.** Same search, same result. The "Bremermann limit" circulates as
   a per-gram-per-second figure in secondary literature; this record does not restate a number it could not
   read at a primary. Effect: Bremermann appears in `LICENSE` §4 as an attribution and nowhere as a bound.
3. **A rate bound from Hilbert-space dimension alone.** Searched by topic against Crossref and against the
   reference lists of P-4, P-5, P-8, P-9 and P-10. No publication was found that upper-bounds a system's
   evolution rate by `d` without an energy, entropy or control-cost term. Effect: this record states
   `log2(20) = 4.32` bits per carrier as capacity, and claims no speed consequence for twenty levels
   (`README.md` §8, `CONDITIONS.md` S-1). If such a result exists and is missed here, S-1's falsifier names the
   observation that would require it to be restated.

## 6. Handle verification, and the corrections this file carries

Every handle in §2 and §3 was resolved through `doi.org` on 2026-12-18 and its metadata read from Crossref
(title, first authors, container, volume, pages, issued date). A DOI is published here only when the resolver
redirects and the metadata names the work it is claimed for. Five candidate handles failed that test and are
recorded rather than discarded, because the failures are how a drafted citation gets caught:

| Drafted handle | Result | Corrected to |
|---|---|---|
| `10.1016/S0167-2789(98)00054-9` | 404 | `10.1016/S0167-2789(98)00054-2` (P-4) |
| `10.1038/35023516` | 404 | `10.1038/35023282` (P-5) |
| `10.1103/PhysRevD.23.2876` | 404 | `10.1103/PhysRevD.23.287` (P-3) |
| `10.1038/ncomms5219` | resolves, to a different paper (Shvyd'ko et al., inelastic X-ray scattering) | replaced by `10.1038/nphys2900` (P-14) |
| `10.3389/fict.2017.00026` | resolves, to a different paper (Duarte et al., text messaging for visually impaired users) | dropped; the precedent it was drafted for is carried at P-15 and P-16 |

Two further corrections were made against the same metadata read. Deffner and Campbell 2017 was first recorded
with the venue *Advances in Physics*; Crossref returns *Journal of Physics A: Mathematical and Theoretical*
50:453001, published 2017-10-10. Margolus and Levitin was first recorded as Nature 406:1044; the Margolus-Levitin
paper is Physica D 120:188-195 and the Nature volume 406 article beginning at 1047 is Lloyd's. Jordan 2017 was
first recorded as Jordan, Selvin and Pironio; the Crossref author list for `10.1103/PhysRevA.95.032305` carries
one name, Stephen P. Jordan, and the record is published as such.

Two further reads came from the same fields and are carried in `CITATION.bib` rather than in the table above,
because they locate a paper rather than identify it: Margolus and Levitin is issue 1--2 of Physica D 120, and
the article numbers are `eabj9119` for P-12 and 1255 for P-13. Two handles in §3 carry no DOI-derived entry:
P-1 and P-2 are the attribution rows named in §5, and `CITATION.bib` marks them NOTE-ONLY with no route, so a
reader who searches for a 1945 or 1962 link finds the absence stated rather than discovered.

The estate's register treatment applies here as it does elsewhere: a row entered in the shared SEO register
carries a `bound_src` pointing at the section of this file it was bounded from, and editing one without the
other is the drift the register's own check refuses.

## 7. What these rows do not do

They do not give this estate a priority. Every row predates October 2023, and `README.md` §6 carries the
estate's dates alongside them rather than ahead of them.

They do not support an advantage claim for any estate device. The bounds are the estate's own ceiling and its
competitors' ceiling at the same time, which is the point of P-4, P-5, P-9 and P-10 read together.

They do not allege anything about a third party's unpublished work. P-14 through P-18 are read as published,
and where this file says a claim was contested, it means contested in a publication named in the same row.
