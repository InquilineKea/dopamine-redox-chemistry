# Allyl versus n-propyl sulfur chains: model agreement

## Product pair comparison

Electronic ΔE = **carbon-channel product sum minus terminal-sulfur-channel product sum** in kcal/mol. A negative number means that the carbon-channel products are lower in the chosen model. The shared reactants cancel. These signs do **not** predict the rate, dominant mechanism, yield, cellular effect or preferred dietary compound.

| Scaffold | S atoms | Thiolate | xTB | PBE | Skala | COACH | ωB97M-V | PBE0 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Diallyl | 2 | Me | -11.58 | -1.33 | -3.37 | -3.81 | -3.51 | -3.27 |
| Diallyl | 2 | Cys | -12.55 | -2.03 | — | -3.80 | -3.88 | -2.15 |
| Diallyl | 3 | Me | -5.13 | -1.11 | -1.36 | -0.96 | -1.08 | -1.64 |
| Diallyl | 3 | Cys | -6.10 | -1.81 | — | -0.95 | -1.45 | -0.52 |
| Diallyl | 4 | Me | -2.02 | +1.07 | +1.54 | +1.97 | +2.31 | +1.42 |
| Diallyl | 4 | Cys | -2.99 | +0.38 | — | +1.98 | +1.95 | +2.54 |
| Di-n-propyl | 2 | Me | -12.27 | -5.27 | -6.03 | -6.60 | -6.05 | — |
| Di-n-propyl | 2 | Cys | -5.93 | -4.72 | — | — | — | — |
| Di-n-propyl | 3 | Me | -6.20 | -5.71 | -3.91 | -4.24 | -3.57 | -4.76 |
| Di-n-propyl | 3 | Cys | +0.14 | -5.16 | — | — | — | — |
| Di-n-propyl | 4 | Me | -1.87 | -3.07 | -0.47 | +0.38 | +0.53 | — |
| Di-n-propyl | 4 | Cys | +4.47 | -2.52 | — | — | — | — |

![Comparison by sulfur count, scaffold, and thiolate](branch_comparison.png)

## Where the models disagree

- **Diallyl S4, Me:** GFN2-xTB -2.02, PBE +1.07, Skala +1.54, COACH +1.97, ωB97M-V +2.31, PBE0 +1.42 kcal/mol.
- **Diallyl S4, Cys:** GFN2-xTB -2.99, PBE +0.38, COACH +1.98, ωB97M-V +1.95, PBE0 +2.54 kcal/mol.
- **Di-n-propyl S3, Cys:** GFN2-xTB +0.14, PBE -5.16 kcal/mol.
- **Di-n-propyl S4, Me:** GFN2-xTB -1.87, PBE -3.07, Skala -0.47, COACH +0.38, ωB97M-V +0.53 kcal/mol.
- **Di-n-propyl S4, Cys:** GFN2-xTB +4.47, PBE -2.52 kcal/mol.

## Cysteine follow-up: isolate the part that changes

Define the alkene effect as the diallyl carbon-minus-terminal-S product contrast minus the corresponding propyl contrast. At fixed sulfur count, exchanging methylthiolate for cysteine thiolate leaves the two leaving-group ions identical in the archive. Subtracting the methylthiolate alkene effect from the cysteine alkene effect therefore cancels those ions exactly. This isolates a difference between the chosen neutral substitution products, not an interaction energy or an activation barrier.

| Functional or method | Cysteine minus methylthiolate alkene effect (kcal/mol) |
|---|---:|
| GFN2-xTB | -7.32 |
| PBE | -1.25 |

**The three chain lengths are not three independent confirmations of the cysteine-specific effect.** They share the exact same neutral product geometries for each scaffold and thiolate. The cysteine-specific correction changes from **−7.32 kcal/mol (GFN2-xTB)** to **−1.25 (PBE)**, a **+6.07 kcal/mol** model change common to the three lengths. A separate model-dependent shift in the methylthiolate baseline then brings the PBE cysteine alkene effect positive at all three lengths. This tells us what to check next: alternative conformers and solvation of the neutral cysteine product pairs, not just more sulfur-chain lengths.


Both range-separated hybrids now validate the diallyl cysteine product pairs: at S₄, the terminal-sulfur products are lower by **1.98 kcal/mol (COACH)** and **1.95 kcal/mol (ωB97M-V)**. Both still favor carbon-channel products at S₂ and S₃. The saturated propyl comparisons require both matched cysteine products, and a PBE0 branch requires the PBE0 leaving-group energies as well. A converged isolated product is not a branch comparison. See the species ledger for which points have been accepted.


The earlier conformer audit found that all six xTB allyl-minus-propyl ranges included zero. Single-minimum model agreement does not remove that structural uncertainty. A difference around 1 kcal/mol is not a robust mechanism assignment.

## Coverage, provenance, and controls

A blank is unavailable or rejected, never a zero. The [full reaction coverage matrix](reaction_energies_comparison.csv) includes balanced substitution and C4 aminochrome-capture rows; the [branch matrix](branch_contrast_comparison.csv) also includes inward-sulfur comparisons and separate S₈ controls when validated. The [species ledger](accepted_electronic_energies.csv) records accepted electronic energies and geometry hashes. Absolute total energies are not compared across methods.

| Model | Accepted species | Full endpoint reactions | Other product or S₈ contrasts |
|---|---:|---:|---:|
| GFN2-xTB | 44 | 46/46 | 20/24 |
| PBE | 34 | 18/46 | 24/24 |
| Skala | 17 | 0/46 | 12/24 |
| COACH | 15 | 0/46 | 9/24 |
| ωB97M-V | 15 | 0/46 | 9/24 |
| PBE0 | 13 | 0/46 | 7/24 |

- **GFN2-xTB / ALPB water:** archived graph-preserving optimized minima. The original archive gives the alternate-conformer sensitivity.
- **PBE / 6-31+G:** fixed archived xTB geometries, DF-J, ddCOSMO water (ε 78.3553, angular order 7/lmax 3), PySCF level-0 XC, same preset as archived polysulfide PBE. Numerical settings differ from the more expensive models.
- **Skala 1.1 rev1 + D3 / 6-31+G:** fixed archived xTB geometries, density fitted, ddCOSMO water (ε 78.3553, order 17/lmax 6), unpruned compact (30 radial × 110 angular) XC.
- **[PBE0](https://doi.org/10.1063/1.478522) / 6-31+G:** global hybrid (uniform 25% exact exchange), density fitted, same fixed structures and ddCOSMO water settings as the range-separated hybrids, compact unpruned XC (30 × 110); no VV10 or empirical dispersion correction. The hybrid comparisons change more than just the form of exact exchange.
- **[COACH](https://arxiv.org/abs/2603.23466) + VV10 + D4-ATM and [ωB97M-V](https://pubmed.ncbi.nlm.nih.gov/27276948/) / 6-31+G (range-separated hybrids):** fixed archived xTB geometries, density fitted, same water continuum and reduced unpruned XC (30 × 110) and VV10 (20 × 50) grids. Grid-convergence is not established. Numerical model details are in the [runner](hybrid_poly.py).
- S₈ energy differences, where shown, use the exact archived charge geometries. A formal vertical electron attachment has no electrode or hydrated-electron reference. Do not mix attachment numbers from differently relaxed rings or solvents.
- The [onion thiosulfinate benchmark](../../allium-rss/glutathione/hybrid-benchmark/) is a separate four-model proton-exchange test, not a missing data source for polysulfide substitution. Its four DFT models agree on an electronic cost of about +27 to +31 kcal/mol for the chosen fragments.

Source: [original allyl polysulfide archive](../) and [initial Skala checkpoint](../../../skala-pathway-expansion/). The full model matrix is not yet complete. The [reproduction bundle](polysulfide_reproduction.zip) contains the input geometries, raw result records, checks and plotting scripts.
