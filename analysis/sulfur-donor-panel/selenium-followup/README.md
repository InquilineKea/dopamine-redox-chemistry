# Sulfur-to-selenium controls and a superoxide stretch benchmark

[Full matrix](followup.csv) · [Methods and reproduction](METHODS.md) · [Raw data, geometries, scripts, logs and hashes](reproduction.zip) · [Original sulfur panel](../README.md)

This follow-up contains **7 accepted electronic-energy comparisons** (0 at PBE/6-31+G, 5 at PBE/def2-SVPD and 2 at PBE0/def2-SVPD, plus 0 gas-phase selenium ECP checks). They are calculated endpoints, not predicted kinetics, mechanism verification or biological rescue. The complete matrix retains incomplete and rejected rows.

## 1. A weaker Se–H bond does not establish a better selenoneine pathway

Absolute numbers below are energy differences in kcal/mol, negative for a favorable transfer in the specified matched exchange.

| Matched exchange | GFN2-xTB | PBE | PBE0 |
|---|---:|---:|---:|
| Methyl Se–H → sulfur radical | -10.75 | -8.09 | -8.21 |
| Methylselenolate electron donation vs. methylthiolate | +28.79 | -3.95 | -3.47 |

The H-transfer difference survives the change from semilocal PBE to hybrid PBE0 for this small model. The xTB electron-exchange result even has the **opposite sign**. That is why we do not use xTB to rank these charge-transfer channels. Neither comparison says that the corresponding transfer into aminochrome is favorable.

For the **open-chain dopamine semiquinone**, the PBE H-transfer endpoints were **+6.26 (MeSH)** and **-1.83 (MeSeH)** kcal/mol. These small head-group models are not physiological donors, and the electron or H atom movement is formal endpoint bookkeeping.

| Full structure or additional control | Comparison | xTB | PBE |
|---|---|---:|---:|
| L-cysteine / L-selenocysteine | Se–H exchange | -14.05 | not accepted |
| Selenoneine | Selenol vs. selone | +29.55 | not accepted |
| Selenoneine | Alternate selenol vs. selone | +25.28 | not accepted |
| Ergothioneine | Thiol vs. thione | +13.10 | not accepted |
| Ergothioneine / selenoneine | X–H forms only | -15.79 | not accepted |
| Ergothioneine / selenoneine | Reference the H-exchange to thione / selone | +0.66 | not accepted |
| Ergothioneine / selenoneine | Matched N–H site 1 exchange | +2.92 | not accepted |
| Ergothioneine / selenoneine | Matched N–H site 2 exchange | +3.06 | not accepted |
| Methylimidazole Se model | Selenol vs. selone | +30.72 | not accepted |
| Methylimidazole S model | Thiol vs. thione | +13.94 | +18.97 |
| Methylimidazole Se/S models | Matched N–H site 1 exchange | +6.87 | not accepted |

An exposed Se–H comparison is deliberately conditional. The full selenoneine selone has C=Se and no Se–H. The state-referenced exchange is the stronger test. Do not infer populations from continuum electronic energies or interpret an unconverged product as unreactive. [Selenoneine structure](https://pubmed.ncbi.nlm.nih.gov/20388714/) · [independent functional characterization](https://pubmed.ncbi.nlm.nih.gov/31436376/).

## 2. Full glutathione vs. glutathione persulfide

These rows are the matched C4 addition test. The anionic products use the same mapped O-deprotonation site. The xTB-only anion-addition results from the original panel are shown explicitly; they are not the DFT answer.

| Endpoint | GSH PBE | GSSH PBE |
|---|---:|---:|
| Anion addition to phenolate | not accepted | not accepted |
| S–H addition to catechol | not accepted | not accepted |
| Adduct two-H oxidation exchange | not accepted | not accepted |

Previously, xTB gave −39.1 (GS⁻) and −19.6 (GSS⁻) kcal/mol for the two selected anion-adduct endpoints. Do not conclude that GSH must trap faster, or that a reduced adduct cannot redox-cycle. The separate, previously completed dihydrolipoate → cyclic-lipoate comparison gave −29.53 for dopaminequinone versus −5.24 for aminochrome; that chemical contrast favors testing the upstream quinone first, not claiming a measured rate.

## 3. Superoxide: the energy ladder is not the spectrum

| Direct transition from v=0 | ¹⁶O₂•⁻ pilot | ¹⁸O₂•⁻ pilot |
|---|---:|---:|
| 0 → 1 | 1222 | 1152 |
| 0 → 2 | 2428 | 2291 |
| 0 → 3 | 3619 | 3416 |

Values in cm⁻¹. The calculated first overtone differs from twice the calculated fundamental by **-16 cm⁻¹**, as expected for an anharmonic potential. But the calculated fundamental is **132 cm⁻¹ above** the approximately 1,090 cm⁻¹ [gas-phase photodetachment benchmark](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.6.631) ([NIST compilation](https://webbook.nist.gov/cgi/cbook.cgi?ID=C11062774&Mask=1000)). This is a failed quantitative calibration, not a new assignment of actual overtone positions. Grid/domain repeatability is not validation against spectroscopy. No intensities were calculated. In an isolated homonuclear ion, the O–O stretch is electric-dipole IR forbidden by symmetry; Raman and photodetachment are different probes.

![Calculated O–O stretch potential and ladder, with benchmark discrepancy noted in text](superoxide-ladder.png)

## Post-checkpoint status

A later, balanced PBE/def2-SVPD endpoint check on the **ring-closed neutral leukoaminochrome semiquinone** returned **+15.71 kcal/mol (methylthiol)** versus **+7.62 kcal/mol (methylselenol)** before the cloud computer reset. Both are uphill in that model, unlike the marginally downhill methylselenol result for the open-chain radical. The closed-pair raw output could not be recovered after the reset, so these are recorded summary values only and are not added to the seven archived, reproducible comparisons.

The full selenoneine tautomer comparison and full GSH/GSSH adduct DFT did not produce a recoverable result. Their incomplete rows are not negative findings. This panel therefore does not establish an advantage for full selenoneine or glutathione persulfide, and it does not validate a catalytic pathway.

## What earns a reaction-path calculation

1. For GSSH vs. GSH, first establish a robust difference in matched microstates and check both oxidation of the adduct and competing pathways. For selenoneine, require the result to survive the selone/selenol comparison, not just the methyl Se–H proxy.
2. Then locate a candidate transition structure with a product-balanced microstate, check the imaginary mode, and follow both directions to the intended reactant and product. Add explicit hydration and hybrid/solvation sensitivity before calling a small difference meaningful.
3. On the superoxide side, benchmark the **fundamental before assigning overtones**. Probe approach and solvent coordinates separately if the question is reaction gating rather than spectroscopy.
