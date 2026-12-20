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

Model: **PySCF 2.14.0 PBE/6-31+G**, DF-J/def2-universal-jfit, ddCOSMO water (Lebedev 7, lmax 3), XC grid 0 (15,672–17,992 actual points), one CPU thread and 560 MB configured per point, peak measured 403–444 MiB, wall 53–74 s per point. [Exact point records](dopal-pbe-endpoints.json). The dopamine charge controls were only assessed at xTB; the covalent DOPAL hydrate was subsequently checked at the same PBE/6-31+G settings and converged at **−0.83 kcal/mol** (see [below](#pbe-check-of-covalent-aldehyde-hydration)).

[Inputs, selected coordinates, full conformer ledger and scripts](dopal-branch-evidence.json) · [Interception diagram](INTERCEPTION_MAP.md).


## Matched one-water sensitivity pilot

One explicit water was placed as an H-bond donor toward each side-chain oxygen of the archived catechol and quinone geometries. Water and substrate were held fixed. The same local distance/orientation grid, and the same short-contact exclusions, were used for each matched pair. The comparison conserves atoms and charge; an “exchange versus DOPAL” compares two catechol/quinone differences, not oxidation of the DOPAL aldehyde itself.

**Model and load:** tblite 0.8.0 GFN2-xTB / ALPB water, default numerical quadrature, SCF accuracy 0.18; 1 CPU thread, no configured RAM cap, 108 MiB peak process RSS, 5.54 s wall for the complete screen. Entries are electronic kcal/mol. The “one water” column picks the lowest sampled interaction separately for each state; it is not Boltzmann averaged. The last column shows the min/median/max of that system’s ring-exchange shift over its matched local water seeds, not a confidence interval.

| Side-chain state | Dry exchange vs DOPAL | One water vs one-water DOPAL | Paired seeds | Within-system shift from water, min / median / max |
|---|---:|---:|---:|---:|
| DOPAL, aldehyde | 0.00 | 0.00 | 24 | −0.03 / +0.58 / +1.95 |
| DOPAL, covalent hydrate | −1.09 | −0.61 | 48 | −8.22 / +0.32 / +8.02 |
| DOPAC, carboxylate | −8.72 | −7.48 | 48 | −0.19 / +1.22 / +2.69 |
| DOPAC, neutral acid | +0.35 | +0.38 | 46 | −1.77 / +0.25 / +2.12 |

The DOPAC carboxylate contrast survives this **particular** one-water grid. Neutral DOPAC stays close to zero at the sampled minima. The DOPAL hydrate is much more sensitive to water orientation; the median alone hides that. This is a useful geometry test, not evidence of a faster reaction, a preferred solution microstate, or converged explicit solvation. A covalent aldehyde hydrate and a nearby explicit water are different models. This pilot does not assign a DOPAL–carnosine product.

[Raw trial values, exact archived inputs and script](dopal-one-water-pilot.json).


### PBE check of covalent aldehyde hydration

Both missing covalent-hydrate endpoints converged at the same settings as the unhydrated controls. The hydrate's formal two-H ring oxidation is **−0.83 kcal/mol** relative to neutral DOPAL (GFN2-xTB comparison **−1.09**). For comparison, neutral DOPAC is **+0.02**, and DOPAC carboxylate **−5.19** at PBE. **PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water (Lebedev 7, lmax 3), XC grid 0**, one CPU thread and 560 MB configured per state. Hydrate catechol/quinone: **19,232/17,992 grid points, 455/442 MiB peak RSS, 83.5/92.8 s**. Geometries are archived GFN2-xTB/ALPB-water minima, not PBE optimizations. The electronic contrast is not the free energy of adding water to DOPAL or proof that the hydrate dominates. [Matched inputs and numerical results](dopal-covalent-hydrate-pbe.json).
