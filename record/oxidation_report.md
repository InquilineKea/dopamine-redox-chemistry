# Leukoaminochrome oxidation and semiquinone stability

Free energies at 310.15 K, CPCM(water), on r2SCAN-3c geometries; kcal/mol.

## Species

| species | charge/mult check | imag modes | G-E (Eh) | r2SCAN-3c | wB97M-V/SVP | wB97M-V/TZVPPD |
|---|---|---|---|---|---|---|
| H atom | ok | 0 | -0.011180 | yes | yes | yes |
| O2 (triplet) | ok | 0 | -0.017244 | yes | yes | yes |
| O2.- superoxide | ok | 0 | -0.018059 | yes | yes | yes |
| HO2. hydroperoxyl | ok | 0 | -0.009135 | yes | yes | yes |
| HO2- hydroperoxide anion | ok | 0 | -0.009543 | yes | yes | yes |
| leukoaminochrome (neutral) | ok | 0 | 0.124331 | yes | yes | yes |
| leukoaminochrome o-semiquinone (neutral) | ok | 0 | 0.112157 | yes | yes | yes |
| leukoaminochrome anion (pH 7.4) | ok | 0 | 0.111880 | yes | yes | yes |
| leukoaminochrome o-semiquinone radical anion | ok | 0 | 0.099600 | yes | yes | yes |
| dopamine catecholate zwitterion (pH 7.4) | ok | 0 | 0.146615 | yes | yes | yes |
| dopamine o-semiquinone zwitterion | ok | 0 | 0.134635 | yes | yes | yes |
| catechol (reference) | ok | 0 | 0.076099 | yes | yes | yes |
| o-benzosemiquinone (reference) | ok | 0 | 0.063713 | yes | yes | yes |
| catecholate (reference) | ok | 0 | 0.063500 | yes | yes | yes |
| o-semiquinone radical anion (reference) | ok | 0 | 0.050733 | yes | yes | yes |

## Reaction free energies (negative = spontaneous)

| reaction | r2SCAN-3c | wB97M-V/def2-SVP | wB97M-V/def2-TZVPPD |
|---|---|---|---|
| 0. HO2. + O2.- -> O2 + HO2-   (does O2 or superoxide hold the H more tightly?) | -11.3 | -7.3 | -12.5 |
| 1a. leukoaminochrome + O2 -> semiquinone + HO2. | +8.9 | +13.8 | +10.7 |
| 1b. leukoaminochrome anion + O2 -> semiquinone anion + HO2.   (pH 7.4) | +7.8 | +13.8 | +9.0 |
| 2a. leukoaminochrome + O2.- -> semiquinone + HO2- | -2.4 | +6.5 | -1.8 |
| 2b. leukoaminochrome anion + O2.- -> semiquinone anion + HO2-   (pH 7.4) | -3.4 | +6.5 | -3.5 |
| 3a. dopamine catecholate + leukoaminochrome semiquinone anion -> dopamine semiquinone + leukoaminochrome anion | +8.8 | +6.6 | +7.0 |
| 3b. catecholate + leukoaminochrome semiquinone anion -> o-semiquinone anion + leukoaminochrome anion | +8.6 | +6.2 | +7.0 |
| 3c. catecholate + dopamine semiquinone -> o-semiquinone anion + dopamine catecholate | -0.2 | -0.4 | -0.1 |

## O-H bond free energies, common offset G(H.) not subtracted

Only differences between rows mean anything; a larger value = a stronger O-H bond =
a semiquinone that is harder to make, hence more stable relative to its reduced form.

| couple | r2SCAN-3c | wB97M-V/def2-SVP | wB97M-V/def2-TZVPPD | vs catechol |
|---|---|---|---|---|
| leukoaminochrome -> lac_sq_puck | 372.6 | 374.8 | 376.1 | -12.7 (wB97M-V/def2-TZVPPD) |
| leukoaminochrome_anion -> lac_sqa | 371.5 | 374.9 | 374.3 | -14.5 (wB97M-V/def2-TZVPPD) |
| dopamine_catecholate_zw -> da_sqz | 380.3 | 381.5 | 381.4 | -7.4 (wB97M-V/def2-TZVPPD) |
| catechol -> sq | 386.9 | 387.2 | 388.8 | +0.0 (wB97M-V/def2-TZVPPD) |
| catecholate -> sqa | 380.2 | 381.0 | 381.3 | -7.5 (wB97M-V/def2-TZVPPD) |

## Physiological form of the product: HO2- is protonated at pH 7.4

H2O2 has pKa 11.6, so at pH 7.4 the hydroperoxide anion is >99.9% present as H2O2.
Writing reactions 2a/2b to give H2O2 adds 2.303*R*T*(pH - pKa) = -6.0 kcal/mol
of driving force.  This term comes from the measured pKa, not from the DFT, and is
listed separately for that reason.

| reaction (product written as H2O2) | r2SCAN-3c | wB97M-V/def2-SVP | wB97M-V/def2-TZVPPD |
|---|---|---|---|
| 2a. leukoaminochrome + O2.- -> semiquinone + H2O2 | -8.3 | +0.5 | -7.7 |
| 2b. leukoaminochrome anion + O2.- -> semiquinone anion + H2O2   (pH 7.4) | -9.4 | +0.5 | -9.5 |

## Check: gas-phase O-H bond strength of HO2.

Experiment puts D(H-OO) at 49.2 kcal/mol (from the heats of formation of H, O2 and HO2.,
at 298 K; the 310 K value differs by about 0.1).  The same recipe used for every bond
energy below has to reproduce it.

| method | computed DH (gas, 310 K) | experiment | error |
|---|---|---|---|
| r2SCAN-3c | 46.1 | 49.2 | -3.1 |
| wB97M-V/def2-SVP | 47.0 | 49.2 | -2.2 |
| wB97M-V/def2-TZVPPD | 49.7 | 49.2 | +0.5 |

## Caveats

- HO2- is a small hard anion; its CPCM solvation free energy is the least reliable number here.
  Reactions 2a and 2b inherit that error, so compare them to each other rather than trusting
  either absolute value.
- O2 is treated as a single-determinant triplet. The product of reaction 1 is two doublets,
  whose singlet coupling is not represented by any of these calculations; only the triplet-coupled
  product is. That is a real limitation of this treatment, not a convergence problem.
- def2-SVP has no diffuse functions. For the anions, trust the def2-TZVPPD column.
- Barriers are not computed here, only driving forces. A favourable reaction can still be slow.

- Stability analysis diverged for these, so the energy comes from the same single point
  without that check (an unverified SCF solution, not a verified one):

  - O2.- superoxide: wb, wb_tzd, wb_tzd_gas
