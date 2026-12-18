# H/D isotope pilot and Hessian reuse

**The requested reference pair has been recovered.** The [raw ORCA Hessians, geometry files and outputs](record/kie_hessians/ascorbate__sqa/) are for ascorbate monoanion + *o*-benzosemiquinone radical anion, not for leukoaminochrome. The transferring atom is **index 18, zero-based** in both files.

The [archived model result](record/kie_hessians/ascorbate__sqa/KIE_RESULT.md) reports a harmonic semiclassical KIE of **4.08 at 310.15 K**, **5.16** with Wigner, and **6.68** in a mixed-level Eckart estimate. The last number combines ωB97M-V single-point barrier heights with r²SCAN-3c geometries, zero-point energies, and curvature. The low r²SCAN-3c-only ZPE-corrected forward barrier makes its Eckart fit unreliable; Wigner is also not a controlled low-order approximation here (hν/kBT ≈ 4.84). None of these is a measured KIE, a fully hybrid calculation, or a result for `ascorbate__laca`.

## What ran on the Dot VM

| Check | Result | Interpretation |
|---|---:|---|
| B3LYP/def2-SVP gas-phase H + H₂ control, same H₃ Hessian | Imaginary mode magnitude 533.72 → 436.15 cm⁻¹ | Isotope reweighting on an actual computed saddle |
| H₃ control, transferring atom H → D, relative to H₂/HD | +0.335994 kcal/mol in D-minus-H vibrational activation free energy at 310.15 K, factor 1.725 | Vibrational contribution only; not a measured rate or an antioxidant result |
| B3LYP/def2-SVP water → HDO | O–D stretch near 2789.18 cm⁻¹ | Generic O–H mass control |
| Phenol, initial gas-phase optimization | Stopped at 150 s before frequency calculation | No phenol Hessian or KIE |
| Independent replay of a [public ORCA Hessian fixture](https://github.com/avanteijlingen/orca_parser/blob/1cbffddaf3461d67c57a4c536d92ff8334d360e1/Test-cases/COO/COO.hess) | All 15 non-rigid baseline frequencies within 0.054 cm⁻¹ of the saved frequencies | Import/projection regression, not a reaction result |

The public fixture has a relative matrix asymmetry of 0.00413, so the test explicitly allowed 0.005 and symmetrized before diagonalization. The tool defaults to a stricter 0.001 gate; do not relax it silently on target data. Independently reprojecting and rediagonalizing the PySCF toy control reproduced its vibrational barrier difference to better than 0.0001 kcal/mol. The trials did not spend Rowan credits or start a new target saddle search.

## Next missing evidence

A validated ascorbate/leukoaminochrome saddle and matched endpoint Hessians remain missing. The deposited `ascorbate__laca` re-score is a constrained scan, not a transition-state result. For any new pair, retain both geometries, charge/multiplicity, solvent model, signed frequencies, independently mapped hydrogen indices, and endpoint-path evidence. A newly optimized hybrid pair would be a different calculation, not recovery of the original reference.

## How to run the check

The NumPy-only [utility](scripts/reweight_orca_hessian.py) reads an ORCA matrix, projects out rigid translations and rotations, and recomputes the harmonic frequencies at the specified isotopic mass. Use explicit zero-based atom indices. Verify the hydrogen mapping and intended imaginary-mode displacement independently; the program checks the number of imaginary modes and atom composition, not chemical connectivity.

```sh
python scripts/reweight_orca_hessian.py record/kie_hessians/ascorbate__sqa/r2_re_freq.hess \
  --reactant-index 18 --saddle record/kie_hessians/ascorbate__sqa/r2_ts_freq.hess \
  --saddle-index 18 --temperature 310.15
```

With matched reactant and saddle files it reports the harmonic **vibrational part** of the isotope-dependent barrier and the corresponding Boltzmann factor. It does not calculate solvent isotope effects, a full solution-phase rate, anharmonicity or tunneling. Flag soft modes and compare thermochemistry treatments before interpreting a small effect; reconstructing an experimental KIE also requires a consistent kinetic reference and accounting for isotope exchange.
