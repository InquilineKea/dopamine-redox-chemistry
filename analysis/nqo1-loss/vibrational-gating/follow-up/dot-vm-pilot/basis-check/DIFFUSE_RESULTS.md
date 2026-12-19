# Diffuse-basis check of the matched ascorbate/quinone-radical cut

**Bottom line:** All four diffuse-basis points converged. The neutral acceptor no longer gives a downhill midpoint: both cuts rise by about 4.1 kcal/mol, and the 3.59 kcal/mol compact-model separation contracts to 0.12 kcal/mol in magnitude. The neutral acceptor still shows more ascorbate spin at equal nuclear geometry. That electronic-population result is not a kinetic ranking.

This follow-up reuses the four [compact-basis geometries and analysis](../matched-cuts/RESULTS.md). O⋯O is 2.395 Å, projected H position is either 0.41 or 0.50, and all other atoms are frozen. The O-protonated neutral **acceptor** gives a net −1 doublet complex with AscH⁻; the radical-anion acceptor gives a net −2 doublet. Energies are differenced *within* each complex only.

- **Method:** PySCF 2.15.1 DF-UKS/PBE0/6-31+G, explicit def2-universal-jkfit, grid level 0, C-PCM water (78.3553, 50 angular cavity points per atom), cached fixed-geometry solvent potential. Initial density was projected from the converged compact (3-21G) point of the same charge and geometry. Convergence controls: target ΔE ≤ 1e−7 Eh and orbital gradient ≤ 8e−5; retain numerically converged results with |⟨S²⟩−0.75| ≤ 0.10 and integrated spin 1. No independent localized guesses or internal SCF stability checks were performed. Compact and diffuse runs use different fitting choices; this is a model sensitivity check, not an isolated orbital-basis error decomposition.
- **Resources:** existing Dot VM; bounded, CPU-only runs, no paid compute. Initial direct-integral donor-side attempts were stopped before the first iteration finished; RI fitting was selected to make the same four geometries tractable.
- A midpoint electronic-energy difference is **not** a saddle barrier, free energy, rate, or isotope effect. A Mulliken fragment population is basis dependent and not an experimental spin density.

## Accepted points

| Basis | Acceptor | H fraction | Relative energy (kcal/mol) | Ascorbate spin | Acceptor spin | S² |
|---|---|---:|---:|---:|---:|---:|
| 3-21g | anion | 0.41 | +0.000 | 0.061 | 0.942 | 0.7619 |
| 3-21g | anion | 0.50 | +3.091 | 0.179 | 0.832 | 0.7610 |
| 3-21g | neutral | 0.41 | +0.000 | 0.294 | 0.715 | 0.7624 |
| 3-21g | neutral | 0.50 | -0.495 | 0.625 | 0.392 | 0.7613 |
| 6-31+g | anion | 0.41 | +0.000 | 0.041 | 0.959 | 0.7608 |
| 6-31+g | anion | 0.50 | +4.028 | 0.099 | 0.905 | 0.7610 |
| 6-31+g | neutral | 0.41 | +0.000 | 0.116 | 0.888 | 0.7642 |
| 6-31+g | neutral | 0.50 | +4.147 | 0.349 | 0.663 | 0.7611 |

Completed diffuse-basis points: **4/4**.

- Neutral: ΔE donor→midpoint **+4.147 kcal/mol**; ascorbate spin 0.116→0.349.

- Anion: ΔE donor→midpoint **+4.028 kcal/mol**; ascorbate spin 0.041→0.099.

## Attempt ledger

| Run | Completed iterations | Last logged gradient | Solver converged |
|---|---:|---:|---|
| diffuse_direct_stopped/anion.41.log | 0 | — | False |
| diffuse_direct_stopped/neutral.41.log | 0 | — | False |
| diffuse_verify/anion.41.log | 11 | 6.65e-05 | False |
| diffuse_verify/anion.41retry.log | 3 | 3.24e-05 | True |
| diffuse_verify/anion.50.log | 9 | 0.000292 | False |
| diffuse_verify/anion.50retry.log | 4 | 5.79e-05 | True |
| diffuse_verify/neutral.41.log | 12 | 5.5e-05 | True |
| diffuse_verify/neutral.50.log | 8 | 0.00122 | False |
| diffuse_verify/neutral.50retry.log | 6 | 5.96e-05 | True |

The diffuse-basis numerical check, even if completed, does not validate an independently seeded electronic branch or a relaxed transition state. The full distance grid remains gated on those tests.

To reproduce: unzip the original input kit and regenerate the four compact-basis final densities with the [compact runner](../matched-cuts/matched.py). Put those files in `compact/` (0.41) and `compact_retry/` (0.50), as in `run_verify_ri.sh`. From that working directory use `OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=1 python diffuse_verify.py neutral --basis 6-31+g --jk df --label diffuse_verify --cache --threads 3 --fractions .41 --seed-basis 3-21g --seed compact/neutral_2.395_0.41_forward_final.npz`. Repeat for each charge and H geometry. Large binary density checkpoints are not stored in this repository. Rotor and atom mapping are unchanged from the compact pilot.
