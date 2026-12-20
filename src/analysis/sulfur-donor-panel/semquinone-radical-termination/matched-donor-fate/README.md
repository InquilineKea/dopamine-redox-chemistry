# A missed conformer changes the S4 branch preference

The [published revDSD comparison](../../allyl-polysulfides/revdsd-double-hybrid/) compares fixed archived geometries. This matched follow-up isolates the effect of changing the allyl methyl sulfide shape. The dopamine semiquinone tests below are a separate panel.

## Matched S4 contrast

Sign convention: ΔE = E(AA_Me1) + E(AA_tail4) − E(AA_Me2) − E(AA_tail3). Positive favors the Me2/tail3 branch; negative favors Me1/tail4. All entries are electronic kcal/mol; no cross-model correction is applied.

| Method | Archived reference | Best new Me1 from the scout |
|---|---:|---:|
| tblite 0.8.0 GFN2-xTB / ALPB water | −2.02 | −3.65 |
| PySCF 2.14.0 PBE0 / 6-31+G DF-J / ddCOSMO water, grid 0 | +2.17 | −1.53 |

The archived structures each passed the xTB BFGS force threshold of 0.04 eV/Å with zero steps. Twelve additional torsional starts for each of Me1 and Me2 all optimized without a connectivity change; Me2 and the two tails stayed at the archived geometry for the reported contrasts. The lower Me1 seed dropped 1.63 kcal/mol at xTB and 3.70 at PBE0. This is a sign reversal at these PBE0 settings, **not** a revised revDSD result or proof of a global minimum. The earlier −8.8 to +4.8 kcal/mol range was for the **cysteine**-thiolate contrast, not methylthiolate, and was a sample envelope rather than a confidence interval.

xTB used default quadrature and one CPU thread (measured peak RSS 88 MiB for the process). PBE0 used def2-universal-jfit, ddCOSMO water ε 78.3553 (Lebedev order 7; lmax 3), grid level 0, one CPU thread per run, 420 MB configured, 10,928–12,856 actual XC points, and 354–438 MiB measured peak RSS per point. No frequencies or thermal corrections were used.

## Different question: what happens to the semiquinone?

This is a work-in-progress electronic endpoint calculation on the two archived neutral semiquinones. Neutral dopamine is a reference microstate, not a claim about solution population. The priority comparison is cysteine persulfide vs ascorbate monoanion: net H transfer and vertical separated electron transfer. Ascorbate's starting geometry was extracted from the archived ascorbate/o-benzosemiquinone complex and the H-loss product used fixed inherited heavy-atom coordinates. Partially optimized and inherited geometries make these preliminary, not solution free energies.

The allyl methyl sulfide and allyl tetrasulfanide branches test vertical separated electron transfer and selected C–H transfer endpoints; **neither starting species has an S–H bond**. The cysteine perthiyl panel separately tests the closed-shell tetrasulfide endpoint from two radicals. Net ΔE does not tell us about radical-pair spin kinetics, oxygen competition, ET reorganization, or transfer barriers. The positive-HOMO screen flags potential electron-binding concerns, not a definitive test. No rate or biological protection claim.

[Species and computational load](species.csv) · [Balanced reaction ledger](matched_endpoints.csv) · [Conformer summary](conformer_summary.csv) · [Reproduction archive](reproduction.zip). Missing energies are not zero.

[Measured results and saddle-search status](OUTCOMES.md).
