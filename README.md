# Antioxidant hydrogen-atom-transfer DFT panel on leukoaminochrome

A DFT study of hydrogen-atom transfer (HAT) from antioxidant donors to **leukoaminochrome**, the
reduced form of aminochrome — a dopamine oxidation metabolite implicated in Parkinson's disease.
Run on a single 24-core / 64 GB workstation with ORCA 6.1.1. Work in progress; this is a
snapshot of the record, published so it can be read and criticized.

## Start here

**[FINDINGS.md](FINDINGS.md) — the full account**: the quinone-detox hypothesis this
started from, what the chemistry did to it, the methods result, the costs, and an explicit
list of what was *not* established. Read that if you want the argument. Read on here if you
want the headline numbers first.

## The result worth your time

A DLPNO-CCSD(T)/def2-TZVP reference (562 basis functions, 632.8 min, T1 = 0.0189) on the catechol
HAT saddle, against the DFT methods used to screen it — same geometries, same CPCM(Water):

| method | barrier (kcal/mol) | error vs CCSD(T) |
|---|---|---|
| **DLPNO-CCSD(T)/def2-TZVP** (reference) | **14.88** | — |
| **ωB97M-V/def2-TZVP** (matched basis) | **14.33** | **−0.55** |
| ωB97M-V/def2-SVP | 14.49 | −0.39 |
| r²SCAN-3c **@ROHF density** | 14.15 | −0.73 |
| r²SCAN/def2-SVP **@ROHF density** | 13.57 | −1.31 |
| r²SCAN-3c, self-consistent | 5.47 | **−9.41** |
| r²SCAN/def2-SVP, self-consistent | 4.02 | **−10.86** |

**Self-consistent r²SCAN-3c underestimates this open-shell HAT barrier by 9.4 kcal/mol, and
recovers to within 0.7 kcal/mol when evaluated on a ROHF density.** This is a density-driven
error, not a functional error. r²SCAN-3c is a common default for automated reaction screening;
on this reaction class the self-consistent barrier is unusable, and the density correction fixes
it almost completely.

Verify it yourself: `record/raw_benchmark/` holds the unedited `ts_dlpno.out` and `re_dlpno.out`.

### Scope, stated plainly

This rests on **one reaction, one geometry pair, one correlated reference**. It is a controlled
single-point result, not a benchmark study. Whether the ~9 kcal/mol correction is transferable
across donors and reaction classes is exactly the open question.

## Third result: the screening method changed a qualitative verdict

The same density-driven failure does not merely shift numbers. Three reactions in this panel
were closed as "barrierless" because their relaxed r2SCAN-3c scans rose to the last sampled
point. Re-scoring three points of one of them at ωB97M-V/def2-TZVPPD, on the *identical*
geometries, moves the maximum off the endpoint and into the window:

| point | O–H | r2SCAN-3c | ωB97M-V/def2-TZVPPD |
|---|---|---|---|
| 1 | 1.750 Å | +0.00 | +0.00 |
| 8 | 1.143 Å | +5.11 | **+11.15** |
| 10 | 0.970 Å | **+6.96** | +9.40 |

The closing segment disagrees in sign: +1.85 against −1.75 kcal/mol. The cheap method says
"still climbing, no saddle"; the better one says the profile peaked two points ago. Mulliken
spin locates the cause — the radical transfers from leukoaminochrome to ascorbate across
precisely that segment, and the maximum sits just before the transfer completes.

**So a screening criterion built on self-consistent r2SCAN-3c did not just mis-rank these
reactions, it closed them.** That is the practical cost of the 9.4 kcal/mol error above.

Limits are stated in full in `record/barrierless_scans/ascorbate__laca.txt`: 3 of 10 points,
so the maximum is bracketed rather than located and +11.15 is not a barrier height; single
points on unrelaxed geometries; referenced to scan point 1 rather than separated reactants;
and a charge −2 channel roughly 6.7 kcal/mol above the physiological one.

## Second result: an implicit-solvation sign flip

Bare CPCM under-solvates a localized oxyanion relative to a neutral catechol. The panel's own
data measures the error, because one cross-reaction in it has a known experimental value:

| | kcal/mol |
|---|---|
| computed AscH⁻ + CatH• → Asc•⁻ + CatH₂ (58.2 − 71.6, this work) | −13.40 |
| same reaction from experimental potentials (literature) | −8.44 |
| **raw-CPCM residual** | **−4.96** |

Applied to the reaction of interest, HAT from ascorbate to the leukoaminochrome semiquinone goes
from **−0.7 kcal/mol (raw, apparently thermoneutral)** to **+4.3 kcal/mol (anchored, uphill)**.
The conclusion changes sign. See the final section of `record/donor_ranking.md`.

## Provenance — please read before quoting anything

**Traceable to ORCA outputs in this repository:** every number in the benchmark table; T1,
⟨S²⟩ and the triples contribution; the O–H BDFE ladder (catechol 71.6, ascorbate 58.2, phenol
80.0, pyrogallol 69.9, hydroquinone 73.7, methyl caffeate 71.2, PMC 67.6, wB97M-V/def2-TZVPPD or
SVP as labelled); ΔG = +12.7 for catechol + lac_sq; the separated-reactant barriers; the
per-variant spin and charge decompositions; the relaxed-scan profiles.

**NOT from these calculations, and not to be attributed to this work:** the experimental
reduction potentials and pKa values, the aqueous BDFE anchors (82.1 / 73.6 kcal/mol), and the
C_G(H₂O) constant in either its 57.6 or 52.8 kcal/mol form. These are literature inputs used for
calibration. The −4.96 residual is half ours and half literature: the arithmetic is reproducible
from the files here, but its interpretation depends on potentials taken from the literature.

Parts of this record were reviewed by several AI agents. Findings that survived verification
against the raw outputs are marked as corrections in `record/run_panel.log`; claims that could
not be traced to a file are flagged there as unverified. Numbers attributed in that log to
`species.csv`, `reactions.csv` or `validated.csv` do not exist — those files were never part of
this project.

## Status

Seven of nine pre-registered validation requirements are met. Requirement 4 is **partial**:
`phenol` converges to two distinct ωB97M-V SCF solutions 3.734 kcal/mol apart (the lower one
agrees with the stacked conformer, so no reported barrier rests on the bad solution).
Requirement 7, leave-one-donor-out cross-validation, is **not met** and cannot be met with three
donors.

### Known gaps

- **Aminochrome itself was never built.** The panel models only the leukoaminochrome ↔
  semiquinone half-couple; the quinone is absent, though the proposed toxic lesion runs through it.
- ~~The ωB97M-V comparison row is def2-SVP while the reference is def2-TZVP.~~ **Closed
  2026-12-17 18:56.** The matched def2-TZVP control gives 14.33 kcal/mol, error −0.55, on
  geometries RMSD 0.000000 from the DLPNO ones and seeded to the same broken-symmetry state
  (fragment spin 0.9938 : 0.0062 vs 0.9962 : 0.0072 at SVP). The matched error is slightly
  larger than the mixed one, so the −0.39 agreement did flatter the hybrid — by 0.16 kcal/mol.
  The 9.4 kcal/mol semilocal gap is unaffected and was never a basis effect.
- ~~Three variants were closed as "barrierless" on relaxed scans that end while the energy is
  still rising.~~ **Settled 2026-12-18, against the panel.** Re-scoring three points of the
  `ascorbate__laca` scan at ωB97M-V/def2-TZVPPD on the identical geometries inverts the
  profile's shape: r2SCAN-3c puts its maximum at the last point (+6.96, "still rising"),
  the hybrid puts it at point 8 (+11.15) and then *descends* to point 10 (+9.40). The 8→10
  segment flips sign, +1.85 against −1.75. There is an interior maximum inside the window,
  so "barrierless" was method error rather than chemistry. The spin shows why — the radical
  moves from leukoaminochrome to ascorbate in exactly that segment, and the maximum sits
  just before the transfer completes. The two catechol variants were closed by the same
  criterion and have **not** been re-scored. Details and limits in
  `record/barrierless_scans/ascorbate__laca.txt`.
- The density-corrected jobs run r²SCAN on a ROHF density with `MaxIter 1` and crash in LEANSCF
  after printing the energy. All 104 were checked to have emitted their energy first. The crash
  is cosmetic; the protocol is unusual.

## Layout

```
FINDINGS.md        the full write-up: hypothesis, results, limits, next steps
REVIEW_BRIEF.md    what to attack, written for a critical reader
record/
  FINDINGS.md              (same file, kept with the record)
  bde_ladder.txt           O-H bond strengths: donors vs leukoaminochrome, both pH forms
  requirements_status.md   requirement-by-requirement status (primary document)
  run_panel.log            full run log, including corrections and their evidence
  donor_ranking.md         O-H BDFEs and the anchored thermochemistry
  oxidation_report.md      superoxide / peroxide reaction thermodynamics
  panel_summary.md         per-fragment spin and charge; barrier decomposition
  analyze_out.txt          the same, as generated
  validation/              saddle validation, 8 variants
  raw_benchmark/           unedited DLPNO-CCSD(T) outputs behind the headline table
  barrierless_scans/       the three contested scan profiles
  run_panel2.py            the driver
```

Geometries, Hessians and `.gbw` files are not included — they run to many GB.

## License

Record published for review. No warranty; numbers are a work in progress.
