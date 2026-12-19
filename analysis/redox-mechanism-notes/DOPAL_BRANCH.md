# DOPAL branch: aldehyde metabolism and ring oxidation are separate

DOPAL (3,4-dihydroxyphenylacetaldehyde) is a product of dopamine deamination; ALDH converts its side-chain aldehyde to DOPAC without removing the catechol. That metabolic pathway is experimentally grounded ([ALDH perturbation study](https://pubmed.ncbi.nlm.nih.gov/25045800/)); these simulations do not model enzyme turnover. DOPAL also has a hydrated aldehyde form, documented by [solution NMR and oxidation experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3143656/). The table includes a gem-diol control without assigning solution populations.

## Actual matched calculations

For each comparator X and ring oxidation state, calculate `X_reduced + DOPAL_oxidized → X_oxidized + DOPAL_reduced`. Here DOPAL on the reference side means the modeled **neutral aldehyde**, not a mixture. For the one-H equivalent use the neutral or correspondingly charged semiquinone with H removed from the indicated phenol; for two-H equivalents use the matching ortho-quinone. Charges and elemental counts are balanced across each exchange. Negative ΔE means the oxidized ring is electronically favored **relative to DOPAL for that same exchange**, not favorable against a specified oxidant.

| Comparator | Para O–H equivalent | Meta O–H equivalent | Two-H equivalent to quinone |
|---|---:|---:|---:|
| DOPAL aldehyde (reference) | 0.00 | 0.00 | 0.00 |
| Dopamine free base | +0.11 | −0.45 | −2.69 |
| Dopamine ammonium | −0.71 | −0.44 | −0.14 |
| DOPAL hydrate (gem-diol) | +3.26 | −0.55 | −1.09 |
| DOPAC neutral acid | +0.46 | −0.06 | +0.35 |
| DOPAC carboxylate | −6.73 | −4.21 | **−8.72** |

Electronic kcal/mol. **GFN2-xTB/tblite 0.8.0, ALPB water, default numerical quadrature, spin-polarized doublets**, one CPU thread per optimization, no configured memory cap, observed process peak ≤124 MiB. Up to six deterministic RDKit ETKDGv3 starts per state (seed 20261219); 104 geometry relaxations passed convergence and distance-based connectivity checks across 24 states. The table uses the lowest accepted sampled structure per state, not a Boltzmann ensemble. The scaffold geometry is allowed to respond independently within each fixed charge/microstate. No pH, explicit counterions, electron acceptor, kinetics, standard-state chemistry or population weighting is modeled.

**The notable signal is the carboxylate model, not the neutral acid.** Across all sampled conformer combinations, the DOPAC carboxylate two-H contrast stays negative (range −12.90 to −3.52 kcal/mol); that is a sample envelope, not a confidence interval. Both one-H envelopes cross zero. The neutral acid and both dopamine charge forms also give two-H envelopes that cross zero. The hydrate changes the two one-H channels differently but its sampled contrasts are unresolved. Thus do not infer that the ALDH product is inherently more oxidizable in cells, nor that the aldehyde route is safer. The comparison says that **aldehyde removal need not remove ring redox chemistry**, and the charge state and solvent model matter.

## Completed PBE method check

All six same-geometry single points passed the convergence, identity, charge and elemental-balance checks. Two-H ring exchange relative to the DOPAL aldehyde is **−5.185 kcal/mol** for DOPAC carboxylate and **+0.019** for neutral DOPAC acid. Thus the charged-vs-neutral distinction survives the change from xTB to PBE; the anion effect is smaller, and the neutral effect is effectively zero. This is still a continuum-solvent electronic endpoint, not a physiological oxidation risk or a rate.

Model: **PySCF 2.14.0 PBE/6-31+G**, DF-J/def2-universal-jfit, ddCOSMO water (Lebedev 7, lmax 3), XC grid 0 (15,672–17,992 actual points), one CPU thread and 560 MB configured per point, peak measured 403–444 MiB, wall 53–74 s per point. [Exact point records](dopal-pbe-endpoints.json). DOPAL hydrate and dopamine charge controls were only assessed at xTB.

[Inputs, selected coordinates, full conformer ledger and scripts](dopal-branch-evidence.json) · [Interception diagram](INTERCEPTION_MAP.md).
