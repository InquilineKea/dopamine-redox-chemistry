# Hessian and transition-state evidence ledger

This table indexes **historical validation summaries**, not a raw matrix for every row. The reported modes and endpoint assignments are transcribed from the saved summaries. The archive now includes [raw r²SCAN-3c reactant-complex and saddle Hessians for ascorbate + *o*-benzosemiquinone](record/kie_hessians/ascorbate__sqa/), not the leukoaminochrome target. A separate [monomer pilot](analysis/dopamine-curvature/README.md) includes six GFN2-xTB Hessians; those are not ORCA calculations or HAT saddles.

| Variant and evidence | Recorded stage | Imaginary modes | Frequency (cm⁻¹) | H fraction (reported) | Absolute cosine with O···O axis | Reactant displacement | Product displacement |
|---|---|---:|---:|---:|---:|---|---|
| [`ascorbate__daz`](record/validation/ascorbate__daz.txt) | `r2_ts` | 1 | -880.5 | 97.2% | 0.9984 | dn_minus | dn_plus |
| [`ascorbate__sqa`](record/validation/ascorbate__sqa.txt) | `r2_ts` | 1 | -1042.5 | 98.0% | 0.9993 | dn_plus | dn_minus |
| [`catechol`](record/validation/catechol.txt) | `r2_ts_r2` | 1 | -1345.8 | 97.8% | 0.9981 | dn_plus | dn_minus |
| [`catechol_coplanar`](record/validation/catechol_coplanar.txt) | `r2_ts` | 1 | -1341.7 | 97.8% | 0.9974 | dn_minus | dn_plus |
| [`catechol_stacked`](record/validation/catechol_stacked.txt) | `r2_ts` | 1 | -1168.2 | 97.9% | 0.9997 | dn_plus | dn_minus |
| [`phenol`](record/validation/phenol.txt) | `r2_ts_r2` | 1 | -1046.1 | 96.4% | 0.9966 | dn_plus | dn_minus |
| [`phenol_coplanar`](record/validation/phenol_coplanar.txt) | `r2_ts` | 1 | -1042.9 | 96.4% | 0.9975 | dn_plus | dn_minus |
| [`phenol_stacked`](record/validation/phenol_stacked.txt) | `r2_ts` | 1 | -854.0 | 96.1% | 0.9952 | dn_minus | dn_plus |

These are r²SCAN-3c validation stages, **not** ωB97M-V or DLPNO-CCSD(T) Hessians. The mode sign is arbitrary; the table uses the absolute alignment cosine. The reported H fraction is a mode-participation diagnostic, not a kinetic observable. Downhill displacements and reoptimization were used for endpoint assignment, not a full intrinsic reaction coordinate. The [validation ledger](record/requirements_status.md) also reports endpoint minimum/frequency checks; the compact per-variant files do not include all raw endpoint spectra.

## Cases without a validated saddle in this repository

- [Ascorbate + leukoaminochrome semiquinone anion](record/barrierless_scans/ascorbate__laca.txt): three hybrid single points on the low-level scan; no validated target-pair hybrid saddle or Hessian.
- [Catechol + neutral leukoaminochrome semiquinone](record/barrierless_scans/catechol__lac.txt) and [catechol + reference semiquinone anion](record/barrierless_scans/catechol__sqa.txt): stopped low-level scans; no validated saddle or Hessian.
- [Correlated catechol benchmark](record/raw_benchmark/): fixed-geometry single-point outputs, not a correlated Hessian.

For any new or recovered job, archive the exact input and geometry, atom indexing, charge/multiplicity, method and solvation, Hessian and full mode output (or their checksums and durable locations), the mode assignment, and both endpoint geometry/frequency checks. Record failures and missing artifacts explicitly.

## Reuse the recovered reference pair

See [the H/D reuse note](KIE_REUSE.md) for the recovered files, exact atom index, and the distinction between same-level frequencies and hybrid single-point barriers. No validated Hessian or KIE exists here for the `ascorbate__laca` target saddle.
