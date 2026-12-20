# DATS activation, glutathione trapping, ergothioneine and DMSO comparators

The models distinguish delivery of a parent sulfur compound from chemistry of its products. No cellular uptake, rate, toxicity, or efficacy claim follows from electronic energy differences.

## Atom- and charge-balanced electronic endpoints

| Channel | GFN2-xTB ΔE (kcal/mol) | PBE ΔE (kcal/mol) |
|---|---:|---:|
| DATS/GSH sulfur exchange; neutral leaving group | -5.42 | — |
| DATS/thiolate sulfur exchange; ionized leaving group | -9.12 | — |
| DATS/GSH carbon substitution control | +4.72 | — |
| DATS/thiolate carbon substitution control | -6.47 | — |
| Allyl perthiol to H2S via GSH | -13.40 | — |
| Allyl perthiol transfers sulfur to GSH | -3.60 | — |
| Allyl perthiol net H transfer to DA_SQ | -24.06 | -12.85 |
| GSH net H transfer to DA_SQ | -16.79 | — |
| Allyl perthiol net H transfer to LAC_SQ | -17.44 | -3.68 |
| GSH net H transfer to LAC_SQ | -10.17 | — |
| GSH covalent trapping, dopamine-o-quinone 5-S endpoint | -57.06 | — |
| Ergothioneine separated vertical one-electron donation to oxygen | +11.85 | — |
| Dopamine separated vertical one-electron donation to oxygen | +17.63 | — |
| Ergothioneine separated vertical one-electron donation to dopaminequinone | +32.27 | — |
| Dimethyl sulfide peroxide oxygen transfer | -46.56 | -2.39 |
| DMSO peroxide oxygen transfer | -57.57 | +4.16 |
| DMS methyl C-H donation to DA_SQ | +8.65 | +21.93 |
| DMS methyl C-H donation to LAC_SQ | +15.27 | +31.11 |
| DMSO methyl C-H donation to DA_SQ | +15.14 | +29.17 |
| DMSO methyl C-H donation to LAC_SQ | +21.76 | +38.34 |
| MSM methyl C-H donation to DA_SQ | +22.67 | +31.43 |
| MSM methyl C-H donation to LAC_SQ | +29.29 | +40.60 |
| DMS oxidation coupled to net two-H reduction of AC | -24.70 | +60.65 |
| DMSO oxidation coupled to net two-H reduction of AC | -35.70 | +67.20 |
| DMS oxidation coupled to net two-H reduction of DOQ | -44.02 | +36.61 |
| DMSO oxidation coupled to net two-H reduction of DOQ | -55.03 | +43.16 |
| Modafinil peroxide oxygen transfer to sulfone | -58.90 | — |
| Modafinil oxidation coupled to net two-H reduction of aminochrome | -37.04 | — |
| Modafinil oxidation coupled to net two-H reduction of dopaminequinone | -56.36 | — |
| Mod benz C-H donation to DA_SQ | -3.45 | — |
| Mod benz C-H donation to LAC_SQ | +3.17 | — |
| Mod alpha C-H donation to DA_SQ | +7.78 | — |
| Mod alpha C-H donation to LAC_SQ | +14.41 | — |
| ModSul benz C-H donation to DA_SQ | -1.98 | — |
| ModSul benz C-H donation to LAC_SQ | +4.64 | — |
| ModSul alpha C-H donation to DA_SQ | +14.52 | — |
| ModSul alpha C-H donation to LAC_SQ | +21.15 | — |
| allyl radical captures oxygen (doublet covalent endpoint) | -56.21 | +25.76 |
| allyl radical transfers an electron to O2 at fixed separated geometries | +25.29 | — |
| mod radical captures oxygen (doublet covalent endpoint) | -71.92 | — |
| mod radical transfers an electron to O2 at fixed separated geometries | +5.57 | — |
| Two allyl perthiyl radicals recombine to diallyl tetrasulfide | -36.55 | — |

A dash is missing or not accepted. See the CSV for missing terms. Never mix electronic energies from different models within a contrast.

**DATS:** Intact diallyl trisulfide was paired with explicit, stereochemically defined glutathione (GSH, modeled charge −1 with neutral S–H) and glutathione thiolate (charge −2) separately. The terminal-sulfur channel forms the allyl–glutathione mixed disulfide (GSSA) and allyl perthiol/its anion. Carbon substitution is a distinct matched control. Subsequent GSH chemistry compares H2S release with transfer of the terminal sulfur to form glutathione persulfide. Test pairs against semiquinones use *allyl perthiol*, not parent DATS. The experimental [DATS/DADS and GSH paper](https://pubmed.ncbi.nlm.nih.gov/26301500/) motivates H2S release via allyl perthiol. Thermodynamics does not establish the rate, flux, or the branch in cells. The thiolate and thiol rows represent different fixed charge/protonation states, not populations.

**GSH vs ester:** The glutathione monoethyl ester is not included as the presumed active redox species. Its relevant comparator is GSH after [intracellular release](https://pubmed.ncbi.nlm.nih.gov/4004275/). The dopaminequinone 5-S adduct tests a closed-shell covalent endpoint. The two semiquinone contrasts separately model net H transfer to yield glutathionyl radical, not closed-shell trapping. No enzymes were included.

**Ergothioneine:** This is a new upstream diagnostic, not a repeat of the direct H-donation screen. The new fixed-geometry one-electron exchange contrasts with oxygen and dopaminequinone do not include proton coupling, solvent reorganization, metals, membranes, or binding. A compound donating more readily to oxygen than dopamine would not in itself forestall dopamine oxidation; its consequences could differ and require product-resolved kinetics. A triplet was specified for O2 and doublet for O2 radical anion. Experimental transport is a separate question. Ergothioneine uses the archived thione geometry.

**DMSO family:** Dimethyl sulfide (DMS) and dimethyl sulfone (MSM) are distinguished from DMSO itself; see [human metabolism study](https://pubmed.ncbi.nlm.nih.gov/6025521/). We checked hypothetical peroxide oxygen transfer (DMS → DMSO → MSM) separately from methyl C–H donation to the two semiquinones. Favorable peroxide electronic endpoints are not evidence of fast peroxide scavenging or a physiological pathway, and this screen does not calculate hydroxyl-radical capture. None of DMS, DMSO, or MSM has an S–H bond.

## Methods and reproducibility

- **GFN2-xTB, tblite 0.8.0, ALPB water**, ordinary xTB quadrature, spin-polarization correction enabled for open shells. One requested CPU thread per process; RDKit ETKDGv3 starts (maximum 4 for larger molecules, 7 for smaller before pruning), ASE BFGS force threshold 0.055 eV/Å and a 145-step cap. Retained only force-converged heavy-connectivity-preserving structure(s), then selected their lowest sampled energy. Several monomers use existing fixed archive geometries; O2 retains the same 1.208 Å bond geometry in both states for the vertical check. No exhaustive sampling or microstate populations.
- **PySCF 2.14.0 PBE/6-31+G**, DF-J/def2-universal-jfit, ddCOSMO water (ε 78.3553, Lebedev order 7, lmax 3), XC grid level 0, one CPU thread and 420 MB configured per point, at the identical frozen optimized/baseline geometries. The energy/gradient convergence thresholds were 3e−8 Eh and 1e−4. Per-point numerical grid counts, actual RAM and wall time, charge and spin diagnostic are in the PBE ledger. A nonstationary electronic endpoint does not give a thermal free energy or activation barrier.
- Multiple samples were optimized but only the selected pair enters each reaction. Compare small differences cautiously, especially for flexible glutathione and small-basis ions.
- [Contrasts](contrasts.csv) · [Accepted and attempted PBE points](species.csv) · Scripts, structures and raw records: [part 1](evidence-1.json), [part 2](evidence-2.json), [part 3](evidence-3.json), [part 4](evidence-4.json), [part 5](evidence-5.json), [part 6](evidence-6.json), [part 7](evidence-7.json).

[Route map: all proposed and measured branches](ROUTE_MAP.md).
[Allyl-perthiol Hessians and radical-fate screen](RADICAL_FATE.md) · [Measured runtimes and timeouts](PERFORMANCE.md).

## PBE0/def2-SVPD cross-check

PySCF PBE0/def2-SVPD, DF-J/ddCOSMO water, XC grid level 1, one CPU thread, 420 MB configured. At identical starting geometries, electronic differences were:

- DMS → DMSO via peroxide: -43.49 kcal/mol.

- DMSO → MSM via peroxide: -66.12 kcal/mol.

No complete aminochrome-coupled contrast at this profile yet.

These are fixed-geometry electronic differences, not a peroxide-scavenging rate or biological effect.

## PBE/def2-SVPD cross-check

PySCF PBE/def2-SVPD, DF-J/ddCOSMO water, XC grid level 1, one CPU thread, 420 MB configured. At identical starting geometries, electronic differences were:

- DMS → DMSO via peroxide: -43.40 kcal/mol.

- DMSO → MSM via peroxide: -61.75 kcal/mol.

- DMS → DMSO coupled to net aminochrome reduction: +17.90 kcal/mol.

- DMSO → MSM coupled to net aminochrome reduction: -0.45 kcal/mol.

These are fixed-geometry electronic differences, not a peroxide-scavenging rate or biological effect.

Aminochrome and dopaminequinone were also tested as closed-shell quinones in atom-balanced net two-H reductions coupled to sulfur oxidation. E.g., DMSO + H2O + aminochrome → MSM + leukoaminochrome. This is a formal net balance; it does not specify an oxygen-transfer mechanism, activation barrier, or source of transferable protons in a cell.

**Modafinil pair:** neutral modafinil sulfoxide and its analytically distinct [sulfone](https://pubchem.ncbi.nlm.nih.gov/compound/6460146) were added as chemical comparators, not drug recommendations. We screen formal peroxide oxidation and quinone-reduction coupling of parent to sulfone, plus loss of a benzhydryl or amide-adjacent carbon H from each. Sulfone is the end state for the tested oxidation, not assumed incapable of other chemistry. Achiral continuum endpoints do not address enantiomer-specific uptake, enzyme metabolism, binding or pharmacology.
