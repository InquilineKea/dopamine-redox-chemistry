# H/D isotope pilot and Hessian reuse

>  **The KIE has also been computed** and is in
> [`record/kie_hessians/ascorbate__sqa/KIE_RESULT.md`](record/kie_hessians/ascorbate__sqa/KIE_RESULT.md):
> **4.08 semiclassical at 310.15 K, 5.16 with Wigner.** Eckart was implemented
> and is reported as unusable here, because the ZPE-corrected forward barrier
> for H (0.488 kcal/mol) falls below kT (0.616) - the same low-barrier collapse
> this repository documents for r2SCAN-3c. No need to redo it; the scripts and
> the validation are in that directory.

> **The files requested here have been exported.** The raw `ascorbate__sqa`
> reactant-complex and saddle Hessians, both geometries, and the ORCA jobs that
> produced them are in
> [`record/kie_hessians/ascorbate__sqa/`](record/kie_hessians/ascorbate__sqa/).
> **The transferring hydrogen is atom index 18, 0-based** (the 19th atom counting
> from one), identical in both files. Read that directory's README before using
> them: these Hessians come from r2SCAN-3c, the method this repository's main
> result impeaches, so the barrier is unreliable and the KIE should be reported
> as an r2SCAN-3c KIE. Nothing was recomputed and Rowan was not contacted.

**Status: workflow validated; no ascorbate KIE.** The [Hessian ledger](HESSIAN_LEDGER.md) records the published `ascorbate__sqa` reference saddle and its endpoints. The corresponding original Cartesian reactant and saddle Hessians were not found in the accessible project copies, public repo, or targeted storage searches. Reported mode summaries are not enough to reweight an isotope substitution. The ascorbate/leukoaminochrome re-score remains a constrained scan, not a validated saddle.

## What ran on the Dot VM

| Check | Result | Interpretation |
|---|---:|---|
| B3LYP/def2-SVP gas-phase H + H₂ control, same H₃ Hessian | Imaginary mode magnitude 533.72 → 436.15 cm⁻¹ | Isotope reweighting on an actual computed saddle |
| H₃ control, transferring atom H → D, relative to H₂/HD | +0.335994 kcal/mol in D-minus-H vibrational activation free energy at 310.15 K, factor 1.725 | Vibrational contribution only; not a measured rate or an antioxidant result |
| B3LYP/def2-SVP water → HDO | O–D stretch near 2789.18 cm⁻¹ | Generic O–H mass control |
| Phenol, initial gas-phase optimization | Stopped at 150 s before frequency calculation | No phenol Hessian or KIE |
| Independent replay of a [public ORCA Hessian fixture](https://github.com/avanteijlingen/orca_parser/blob/1cbffddaf3461d67c57a4c536d92ff8334d360e1/Test-cases/COO/COO.hess) | All 15 non-rigid baseline frequencies within 0.054 cm⁻¹ of the saved frequencies | Import/projection regression, not a reaction result |

The public fixture has a relative matrix asymmetry of 0.00413, so the test explicitly allowed 0.005 and symmetrized before diagonalization. The tool defaults to a stricter 0.001 gate; do not relax it silently on target data. Independently reprojecting and rediagonalizing the PySCF toy control reproduced its vibrational barrier difference to better than 0.0001 kcal/mol. The trials did not spend Rowan credits or start a new target saddle search.

## Exact export request

Start with the **archived ascorbate + o-benzosemiquinone anion reference (`ascorbate__sqa`)**, not the `ascorbate__laca` constrained scan. Obtain the original **reactant-complex and validated saddle Cartesian Hessians** (ORCA `.hess` files, or equivalent full raw matrices with units), corresponding geometry and atom ordering, charge/multiplicity, theory/solvation details, complete signed frequencies, and the **indexed transferring hydrogen in each geometry**. Also keep original outputs and endpoint/displacement evidence. If Rowan regenerates the files, treat it as a new method-specific result, not a recovered ORCA result. Ask whether the original Cartesian Hessian is available and whether their frequency backend honors custom masses.

## How to run the check

The NumPy-only [utility](scripts/reweight_orca_hessian.py) reads an ORCA matrix, projects out rigid translations and rotations, and recomputes the harmonic frequencies at the specified isotopic mass. Use explicit zero-based atom indices. Verify the hydrogen mapping and intended imaginary-mode displacement independently; the program checks the number of imaginary modes and atom composition, not chemical connectivity.

```sh
python scripts/reweight_orca_hessian.py reactant.hess --reactant-index RE_H_INDEX \
  --saddle saddle.hess --saddle-index TS_H_INDEX --temperature 310.15
```

With matched reactant and saddle files it reports the harmonic **vibrational part** of the isotope-dependent barrier and the corresponding Boltzmann factor. It does not calculate solvent isotope effects, a full solution-phase rate, anharmonicity or tunneling. Flag soft modes and compare thermochemistry treatments before interpreting a small effect; reconstructing an experimental KIE also requires a consistent kinetic reference and accounting for isotope exchange.
