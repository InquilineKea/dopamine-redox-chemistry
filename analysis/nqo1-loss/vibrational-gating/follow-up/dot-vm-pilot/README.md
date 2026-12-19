# Dot VM open-shell DFT feasibility pilot

This is a bounded **single-point pilot**, not an ORCA replication, a transition-state search, a pKa calculation, or an isotope-rate prediction. Inputs: the two rotated-0°, carbonyl6 seeds from the parent [input kit](../Gating_Followup_Input_Kit.zip), SHA-256 `e75705315930dd4b303fce4e119c4ace73cdfce3936b3fd785ae25b9bc61e9b7`. The neutral seed adds a proton on the other oxygen pointing inward; it does not change the electron count. Both are doublets. All other heavy atoms have the same starting coordinates. The test does not compare alternative protonation sites, rotamers, or independently converged localized branches.

## What was actually run

- Dot cloud CPU VM: 9 visible CPUs, 9.7 GiB total RAM, 8.9 GiB available persistent disk initially, no swap. No ORCA executable. PySCF 2.15.1 was installed in an isolated virtual environment. No paid resources.
- `fragment.py`: two frozen, isolated acceptors extracted from the complex seeds. DF-UKS PBE0/6-31+G*, grid level 0, C-PCM water dielectric 78.3553 and coarse surface quadrature (50 directions per atom). `fragment.jsonl` reports atom-resolved Mulliken spin in seed order (acceptor O atoms are zero-based indices 6 and 8). Spin values are population-analysis estimates, not observables. Absolute energies for the protonated and deprotonated geometries cannot be subtracted to give a reaction barrier or solvation pKa.
- `complex_*.py`: fixed ascorbate/acceptor assembly checks. Freeze the pieces at O···O 2.395 Å and place the shared H at 41% of the projected O···O axis from ascorbate, retaining its transverse coordinate. No minima or saddles are implied. Failed or interrupted calculations are tracked in the ledger; their electronic energies are excluded from quantitative comparisons.

## Reproduce the isolated-acceptor pilot

Requires Python 3.12, PySCF 2.15.1, NumPy 2.3.5, and SciPy 1.17.0. Unzip the parent input kit into a working directory, copy `fragment.py` there, and run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2 python -u fragment.py`. A positive check is SCF convergence, two distinct declared total charges at the same electron count, and ⟨S²⟩ near 0.75. No SCF stability survey was performed.

The next useful quantitative comparison is not the total energy difference between charge states. It is a reactant-to-saddle or reactant-to-constrained-cut energy difference **within each microstate**, using matched conditions and independent electronic-state checks. The anion remains a valid transient mechanistic control even if the neutral O-protonated radical dominates an equilibrated oxygen-site model.

### How rare can a reactive microstate be?

Under rapid acid–base equilibration in a two-state model, and for rate constants defined from otherwise comparable reactants, the anion-to-neutral flux ratio is `10^(pH−pKa) × k_anion/k_neutral`. With equal prefactors, the prior archive's pKa sensitivity range 10.29–11.77 requires a 4.1–6.2 kcal/mol **lower activation free energy** for the anion to carry half the flux at pH 7.4 and 310.15 K. This is arithmetic on a provisional pKa model, not a measured rate or justification for applying the offset to frozen electronic energies. Direct generation of the anion, protonation kinetics, association, and tunneling could alter the comparison.

## Numerical results

| Acceptor | Charge | Converged | ⟨S²⟩ | Mulliken spin, O6 | Mulliken spin, O8 | Peak RSS (MiB) |
|---|---:|---|---:|---:|---:|---:|
| Radical anion | -1 | True | 0.76164 | 0.15076 | 0.24238 | 544.5 |
| O-protonated radical | 0 | True | 0.76926 | 0.19045 | 0.10113 | 568.2 |

No assembled ascorbate–acceptor point converged to the requested SCF thresholds in the allowed time. No barrier, free energy, kinetic isotope effect, or solvent-dependent rate follows. The original ORCA `OptTS` inputs were not executed on this machine. The first 150-second sequential fragment attempt finished the anion but timed out on the neutral. The neutral was then retried as a standalone job with the same settings.

Adding H⁺ at O8 changes O8 spin by -0.141 and O6 by +0.040 at fixed heavy-atom geometry. This establishes a local electronic difference in these two modeled structures, not the actual spin distribution in solution.
