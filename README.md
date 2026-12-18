# Leukoaminochrome HAT panel

**A DFT panel on hydrogen-atom transfer to leukoaminochrome — the product of NQO1's
"detox" step on a dopamine metabolite — which found that the cheap method everyone
screens with gets these barriers wrong by 9.4 kcal/mol, and that no antioxidant in
the panel can repair the radical anyway.**

ORCA 6.1.1 on one 24-core / 64 GB workstation. A snapshot of the record, published so
it can be read and criticised. Work in progress.

> **[→ FINDINGS.md](FINDINGS.md)** is the full account: the hypothesis, the chemistry,
> the methods result, the costs, and an explicit list of what was *not* established.
> This page is the headline numbers.

---

## At a glance

| | finding | strength |
|---|---|---|
| **1** | Self-consistent r²SCAN-3c underestimates this HAT barrier by **9.41 kcal/mol**; ωB97M-V is right to **0.38**. The cause is the *density*, not the functional — three independent observables agree. | strong — correlated benchmark, mechanism identified |
| **2** | That error **closed a real reaction**. A variant written off as "barrierless" has an interior maximum once re-scored on the same geometries. | strong — sign flip on identical geometries |
| **3** | **No antioxidant here repairs the leukoaminochrome radical by HAT** — polyphenols are 10–22 kcal/mol uphill, ascorbate +4.3 once anchored. | strong — three independent routes agree |
| **4** | Leukoaminochrome is **not** autoxidised by O₂ (uphill 9–11) but **is** by superoxide (downhill 7.7–9.5). | moderate — thermodynamics only, no barriers |

---

## The chemistry: what happens to the detox story

Dopamine oxidises to a quinone, which cyclises to **aminochrome**. NQO1 reduces aminochrome
by two electrons to **leukoaminochrome**, and the point of a two-electron step is to *skip the
radical*. The hypothesis this panel tested is that it does not: leukoaminochrome is an
*o*-hydroquinone, hydroquinones autoxidise, and the semiquinone comes back.

```mermaid
flowchart TD
    DA["dopamine"] --> Q["o-quinone"] --> AM["aminochrome"]
    AM -->|"NQO1<br/>2 e−"| LAC["leukoaminochrome"]
    LAC -->|"O2<br/>+10.7"| SQ["semiquinone"]
    LAC -->|"superoxide<br/>−9.5"| SQ
    SQ -->|"cycle closes"| AM
    SQ -.->|"repair<br/>+7 to +22"| LAC

    style AM fill:#6e40c9,color:#fff,stroke:#6e40c9
    style LAC fill:#1f6feb,color:#fff,stroke:#1f6feb
    style SQ fill:#b62324,color:#fff,stroke:#b62324
    linkStyle 5 stroke:#8b949e,stroke-dasharray:5
```

*Solid arrows run; the dashed one does not — antioxidant repair of the semiquinone is
uphill at every level tested. kcal/mol at ωB97M-V/def2-TZVPPD, CPCM(water), 310 K.*

**Partly confirmed, substantially redirected, one branch closed:**

- **Confirmed** — leukoaminochrome's O–H bond is the weakest in the panel, **73.6 kcal/mol**
  neutral and **71.9** as the pH 7.4 anion, against catechol's 86.4. It is primed to be oxidised.
- **Redirected** — the autoxidation is **superoxide-driven, not O₂-driven**. The futile cycle
  has an ignition barrier; it needs superoxide to already exist, and is then self-sustaining.
- **Closed** — the antioxidant-rescue branch. Because leukoaminochrome's bond is *weaker* than
  every polyphenol's, repair runs **backwards**: thermodynamically a polyphenol takes an H atom
  *from* leukoaminochrome, pushing it toward aminochrome.

| donor | O–H BDE | ΔH to repair the radical |
|---|---:|---:|
| phenol | 95.6 | +21.7 |
| hydroquinone | 88.5 | +14.6 |
| catechol | 86.4 | +12.8 |
| methyl caffeate | 86.1 | +12.2 |
| pyrogallol | 83.9 | +10.0 |
| ascorbate | 72.6 | −1.0 → **+4.3 anchored** |
| **leukoaminochrome** | **73.6** | — |

Three independent derivations agree on this: raw bond strengths
([`record/bde_ladder.txt`](record/bde_ladder.txt)), reaction free energies at 310 K
([`record/oxidation_report.md`](record/oxidation_report.md)), and electrochemically anchored
thermochemistry ([`record/donor_ranking.md`](record/donor_ranking.md)). Four shared couples
agree between the first two to within **0.3 kcal/mol**.

**If polyphenols help in this system, it is not by this mechanism.** That is a negative result,
and it is the most secure chemistry claim here.

---

## Result 1 — the barrier error

DLPNO-CCSD(T)/def2-TZVP reference (562 basis functions, 632.8 min, T1 = 0.0189) on the catechol
HAT saddle, against the DFT methods used to screen it — same geometries, same CPCM(Water):

| method | barrier (kcal/mol) | error vs CCSD(T) |
|---|---:|---:|
| **DLPNO-CCSD(T)/def2-TZVP** (reference) | **14.88** | — |
| ωB97M-V/def2-TZVP (matched basis) | 14.33 | −0.55 |
| ωB97M-V/def2-SVP | 14.49 | −0.39 |
| r²SCAN-3c **@ROHF density** | 14.15 | −0.73 |
| r²SCAN/def2-SVP **@ROHF density** | 13.57 | −1.31 |
| r²SCAN-3c, self-consistent | 5.47 | **−9.41** |
| r²SCAN/def2-SVP, self-consistent | 4.02 | **−10.86** |

**Self-consistent r²SCAN-3c underestimates this open-shell HAT barrier by 9.4 kcal/mol, and
recovers to within 0.7 kcal/mol on a ROHF density.** A density-driven error, not a functional
error. r²SCAN-3c is a common default for automated reaction screening; on this reaction class
the self-consistent barrier is unusable.

Three independent observables say the same thing: fragment spin populations (localised
0.9962 : 0.0072 at the hybrid TS, smeared 0.5054 : 0.5059 at the r²SCAN-3c TS), the density
correction above, and the correlated benchmark fixing which end of the bracket is right.

Both obvious objections were tested and both fail. **Basis set:** the matched def2-TZVP control
moved the error by 0.16 kcal/mol — *against* the objection — on geometries RMSD 0.000000 from
the DLPNO ones, seeded to the same broken-symmetry state. **Dispersion/gCP:** the qualitative
failure below holds on the bare SCF surface too.

Verify it yourself: [`record/raw_benchmark/`](record/raw_benchmark/) holds the unedited outputs.

> **Scope, stated plainly.** This rests on **one reaction, one geometry pair, one correlated
> reference**. It is a controlled single-point result, not a benchmark study. Whether the
> ~9 kcal/mol correction transfers across donors and reaction classes is exactly the open question.

## Result 2 — the error closed a real reaction

Three variants were closed as "barrierless" because their relaxed r²SCAN-3c scans were still
rising at the last sampled point. Re-scoring three points of one of them at ωB97M-V/def2-TZVPPD,
on the *identical* geometries:

| point | O–H | r²SCAN-3c | ωB97M-V/def2-TZVPPD |
|---|---|---:|---:|
| 1 | 1.750 Å | +0.00 | +0.00 |
| 8 | 1.143 Å | +5.11 | **+11.15** |
| 10 | 0.970 Å | **+6.96** | +9.40 |

The closing segment disagrees **in sign**: +1.85 against −1.75 kcal/mol. The cheap method says
"still climbing, no saddle"; the better one says the profile peaked two points ago.

Mulliken spin locates the cause. The radical sits on leukoaminochrome at points 1 and 8
(+0.9853, +0.9135) and has moved to ascorbate by point 10 (+0.9336), while the transferring
hydrogen carries ~0.000 throughout. **The electron transfer completes in exactly the segment
where the methods disagree**, and the maximum sits just before it — the rate-determining event
is the electron arriving, not the proton moving.

**A screening criterion built on self-consistent r²SCAN-3c did not just mis-rank these
reactions, it closed them.**

> **Limits**, in full in [`record/barrierless_scans/ascorbate__laca.txt`](record/barrierless_scans/ascorbate__laca.txt):
> 3 of 10 points, so the maximum is **bracketed, not located**, and +11.15 is not a barrier
> height; single points on unrelaxed geometries; referenced to scan point 1 rather than separated
> reactants; a charge −2 channel ~6.7 kcal/mol above the physiological one. The two catechol
> variants were closed by the same criterion and have **not** been re-scored.

## Result 3 — an implicit-solvation sign flip

Bare CPCM under-solvates a localised oxyanion relative to a neutral catechol. The panel's own
data measures the error, because one cross-reaction in it has a known experimental value:

| | kcal/mol |
|---|---:|
| computed AscH⁻ + CatH• → Asc•⁻ + CatH₂ (58.2 − 71.6, this work) | −13.40 |
| same reaction from experimental potentials (literature) | −8.44 |
| **raw-CPCM residual** | **−4.96** |

Applied to the reaction of interest, HAT from ascorbate to the leukoaminochrome semiquinone goes
from **−0.7 kcal/mol (raw, apparently thermoneutral)** to **+4.3 kcal/mol (anchored, uphill)**.
The conclusion changes sign. Independent of the disputed C_G(H₂O) constant — both the 57.6 and
52.8 conventions give +4.2 identically, and the residual route never uses it. See the final
section of [`record/donor_ranking.md`](record/donor_ranking.md).

---

## Provenance — read before quoting anything

**Traceable to ORCA outputs in this repository:** every number in the benchmark table; T1,
⟨S²⟩ and the triples contribution; the O–H BDE and BDFE ladders; ΔG = +12.7 for catechol +
lac_sq; the separated-reactant barriers; the per-variant spin and charge decompositions; the
relaxed-scan profiles.

**NOT from these calculations, and not to be attributed to this work:** the experimental
reduction potentials and pKa values, the aqueous BDFE anchors (82.1 / 73.6 kcal/mol), the
C_G(H₂O) constant in either form, the experimental D(H–OO) of 49.2 kcal/mol, and all of the
biological framing. The −4.96 residual is half ours and half literature: the arithmetic is
reproducible from the files here, its interpretation depends on literature potentials.

Parts of this record were reviewed by several AI agents. Findings that survived verification
against the raw outputs are marked as corrections in [`record/run_panel.log`](record/run_panel.log);
claims that could not be traced to a file are flagged there as unverified. Numbers attributed in
that log to `species.csv`, `reactions.csv` or `validated.csv` do not exist — those files were
never part of this project.

## Status

Of nine pre-registered validation requirements: **7 met, 1 partial, 1 not met.**

- **Partial (4)** — `phenol` converges to two ωB97M-V SCF solutions 3.734 kcal/mol apart. The
  lower one agrees with the stacked conformer, so no reported barrier rests on the higher.
- **Not met (7)** — leave-one-donor-out cross-validation needs five donors; the panel has three.
  No correction model was fitted. Marked unmet rather than quietly dropped.

### Known gaps

- **Aminochrome itself.** The panel models only the leukoaminochrome ↔ semiquinone half-couple,
  though the proposed toxic lesion runs through the quinone. *Under construction as of
  2026-12-18 — geometry optimisation running.*
- **No correlated reference for leukoaminochrome.** Every statement about its bond strength
  rests on hybrid DFT. The only CCSD anchor is on catechol, and it lacks triples (the (T) stage
  ran out of memory).
- **The phenol correlated benchmark never completed** — its TS leg crashed twice in ORCA's
  open-shell PNO code before producing any CCSD energy, so no second donor confirms Result 1.
- **The ascorbate control has no converged transition state** — it hit the 100-cycle cap and
  fell back to a relaxed scan. Not a validated saddle.
- ~~The ωB97M-V comparison row is def2-SVP while the reference is def2-TZVP.~~ **Closed
  2026-12-17.** Matched def2-TZVP gives 14.33, error −0.55. The mixed-basis agreement did flatter
  the hybrid — by 0.16 kcal/mol, against a 9.41 effect.
- ~~Three variants were closed as "barrierless".~~ **Settled 2026-12-18, against the panel.** See
  Result 2. Two of the three remain untested.
- The density-corrected jobs run r²SCAN on a ROHF density with `MaxIter 1` and crash in LEANSCF
  after printing the energy. All 104 were checked to have emitted their energy first. The crash
  is cosmetic; the protocol is unusual.

## Layout

```
FINDINGS.md        the full write-up: hypothesis, results, limits, next steps
REVIEW_BRIEF.md    what to attack, written for a critical reader
record/
  FINDINGS.md              (same file, kept with the record)
  requirements_status.md   requirement-by-requirement status (primary document)
  bde_ladder.txt           O-H bond strengths: donors vs leukoaminochrome, both pH forms
  donor_ranking.md         O-H BDFEs and the anchored thermochemistry
  oxidation_report.md      superoxide / peroxide reaction thermodynamics
  panel_summary.md         per-fragment spin and charge; barrier decomposition
  analyze_out.txt          the same, as generated
  run_panel.log            full run log, including corrections and their evidence
  run_panel2.py            the driver
  validation/              saddle validation, 8 variants
  raw_benchmark/           unedited DLPNO outputs behind the headline table
  barrierless_scans/       the three contested scan profiles
```

Geometries, Hessians and `.gbw` files are not included — they run to many GB.

## License

Record published for review. No warranty; numbers are a work in progress.
