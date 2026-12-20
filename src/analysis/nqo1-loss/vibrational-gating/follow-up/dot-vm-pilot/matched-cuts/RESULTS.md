# Ascorbate → leukoaminochrome semiquinone: matched frozen transfer cut

> **Follow-up:** The [diffuse-basis check](../basis-check/DIFFUSE_RESULTS.md) changes the energetic result: both midpoint cuts are about +4.1 kcal/mol. Treat the compact-basis downhill result as model-sensitive, not evidence of an energetic advantage.

This pilot tests whether proton position switches the **fragment spin** differently for the two chemical microstates. It is not optimized reaction-path theory. Neither the absolute energies across charge states nor the two-point energy changes are barriers.

- Dot VM: 9 visible vCPUs, 9.7 GiB RAM, no swap; existing open-source software only, no paid compute. PySCF 2.15.1, DF-UKS/PBE0, quadrature level 0, C-PCM water (78.3553, surface Lebedev order 11). Numerical gates: SCF solver convergence, |⟨S²⟩−0.75| ≤0.10, and integrated spin 1. No SCF stability optimization was done.
- Start from parent [input kit](../../Gating_Followup_Input_Kit.zip), SHA256 `e75705315930dd4b303fce4e119c4ace73cdfce3936b3fd785ae25b9bc61e9b7`. Both ascorbate–radical seeds share the same frozen heavy-atom geometry; neutral denotes protonation of the acceptor on its *other* O, not a neutral complex. The donor is ascorbate anion in both. The starting complex scaffold comes from geometry assembly, not a verified target reaction path. Net −1 and −2 total, both doublets.
- At O···O = 2.395 Å the H positions are 41% and 50% projected donor→acceptor along the O···O line, retaining transverse offset 0.10762 Å. Actual r(DH)/r(AH) = 0.9878/1.4171 and 1.2023/1.2023 Å. The point at 50% is called a *midpoint*, not a transition state.
- Initial 6-31+G jobs (327/329 AOs) stopped after a bounded slow-path trial. The compact 3-21G fallback omits diffuse support, a serious limitation for the dianion. Where the next point was reached, it used the previous converged density projected into the shifted basis. This is one forward initialization, not a complete branch search. The cached C-PCM integral/LU implementation matches the native solver on two small water density matrices to <5×10⁻¹⁶ Eh and <4×10⁻¹⁶ maximum matrix element difference; the test certifies that calculation only, not basis or cavity accuracy for this chemistry.

## Results

![Electronic energy and ascorbate spin at the donor-side and midpoint geometries](matched-cut.svg)

| Basis | Acceptor | H position | SCF converged | ΔE from 41% (kcal/mol) | S² | Donor spin | Transfer-H spin | Acceptor spin |
|---|---|---:|---|---:|---:|---:|---:|---:|
| 3-21g | anion | 0.41 | True | 0.000 | 0.762 | 0.061 | -0.003 | 0.942 |
| 3-21g | neutral | 0.41 | True | 0.000 | 0.762 | 0.294 | -0.009 | 0.715 |
| 3-21g | anion | 0.5 | True | 3.091 | 0.761 | 0.179 | -0.011 | 0.832 |
| 3-21g | neutral | 0.5 | True | -0.495 | 0.761 | 0.625 | -0.017 | 0.392 |

**Neutral:** donor→midpoint energy change -0.495 kcal/mol; ascorbate spin 0.294→0.625.

**Anion:** donor→midpoint energy change +3.091 kcal/mol; ascorbate spin 0.061→0.179.

## Attempt ledger

| Method | State | Started H positions | Last logged gradient for unresolved point | Accepted result count |
|---|---|---|---:|---:|
| diffuse | neutral | 0.41 | 1.17 | 0 |
| diffuse | anion | 0.41 | 1.25 | 0 |
| compact | neutral | 0.41, 0.50 | 0.0173 | 1 |
| compact | anion | 0.41, 0.50 | 0.00233 | 1 |
| compact_retry | neutral | 0.50 | — | 1 |
| compact_retry | anion | 0.50 | — | 1 |


## Decision

Initial compact midpoint attempts timed out; the neutral retry reused its converged donor-side density, and the anion retry reused its own cycle-4 midpoint checkpoint. Both retained the same geometries, basis, and SCF convergence thresholds. Neither is an independently prepared opposite spin branch.

A production O···O grid requires diffuse-basis convergence, reproducible branch assignment from independent endpoint seeds, and a method comparison. The compact cut cannot clear these checks even if all four points converge. No larger grid, relaxed saddle, tunneling correction, or biological inference is supported by this pilot. A follow-up should compare independently converged branch solutions at the same geometry starting from donor- and acceptor-localized guesses, and use a relaxed same-charge reactant and a validated path before using the word barrier.

Reproduction: unzip the parent input kit into the current directory, place `matched.py` and `pcm_cache.py` beside the `orca_decks/` folder and run both `python matched.py neutral --basis 3-21g --label compact --cache --threads 2 --fractions .41 .50` and the same command with `anion`. Set OMP_NUM_THREADS=2 and OPENBLAS_NUM_THREADS=1. Atom mapping (0-based) is 9/18/25 for D/H/A. `summarize.py` collects accepted same-state differences. A different PySCF version or exact cavity/basis options can change numbers. The report's last logged unconverged gradients are diagnostic only.
