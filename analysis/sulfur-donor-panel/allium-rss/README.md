# Allium reactive sulfur endpoint pilot

Accepted GFN2-xTB/ALPB-water geometries: 252/262 across 56/56 species; 52 atom/charge-balanced reactions. Completed fixed-geometry PBE reaction energies: 14/14 selected rows and 8 isolated product contrasts. End-to-end contrasts can be evaluated even when a common-reactant calculation is absent.

**Methods shown in the figure:** GFN2-xTB/ALPB water (relaxed structures and conformer ranges); PBE/6-31+G/ddCOSMO water (single points on GFN2-xTB structures).

![Allium endpoint comparison](Allium_endpoint_comparison.png)

**Follow-up:** [Full-glutathione: allicin and the onion E/Z pair](glutathione/) includes product connectivity, restrained scans, path validation attempts and protonation model sensitivity.

## Experimental anchors

- Eric Block, [Garlic and Other Alliums](https://doi.org/10.1039/BK9780854041909-00100), chemistry chapter 4. The chapter was paywalled, so the compound choices used the publisher contents and Block's primary papers.
- [Block, Putman & Zhao](https://doi.org/10.1021/jf00024a018) identified methyl/propyl and E/Z methyl/1-propenyl thiosulfinates across several Alliums. Some reverse S-oxide orientations were observed; the complete matrix of sulfur-chain analogues is a model panel, not an occurrence catalog.
- [Kubec et al.](https://pubmed.ncbi.nlm.nih.gov/20047275/) detected 1-butenyl thiosulfinates from Allium siculum and characterized homoisoalliin. The 1-butenyl motif is experimentally anchored; the exact methyl-capped comparison probes are not all established constituents.
- [Block et al.](https://doi.org/10.1021/jf1000106) detected an S-oxide of diallyl trisulfane in crushed garlic. The model specifically puts oxygen on terminal sulfur.
- [Rabinkov et al.](https://pubmed.ncbi.nlm.nih.gov/11118647/) identified allicin's mixed disulfide with glutathione. That validates thiol modification as a branch, not the methylthiolate model or an effect on cellular aminochrome.

## Methylthiolate branches

Electronic reaction energy for attack at the methyl-bearing sulfur minus attack at the other terminal sulfur. Negative is lower-energy separated products for the methyl-end branch. The S2O table puts O on methyl-bearing S. Common reactants cancel. The S3 central row tests just the cleavage that releases R-thiolate; same-identity exchange was excluded.

| Substituent | S3 xTB | S2O xTB | S2O PBE |
|---|---:|---:|---:|
| propyl | +0.60 | +3.50 | +16.54 |
| allyl | -0.71 | +1.68 | +14.25 |
| (E)-1-propenyl | -3.51 | -4.75 | +11.07 |
| (Z)-1-propenyl | +3.30 | -1.92 | Not checked |
| (E)-1-butenyl | -1.11 | -2.40 | +11.59 |

Both methods move the E-propenyl contrast toward the methyl end relative to propyl: -8.25 kcal/mol at xTB and -5.47 at PBE. They do not establish the same preferred end: xTB crosses zero; PBE does not. That is a method-plus-solvation sensitivity, not a confirmation of site selectivity. The E/Z sign reversal in the unoxidized trisulfide series is xTB-only.

The same-carbon, same-formula allyl to E-1-propenyl contrast changes by -6.43 kcal/mol (xTB) and -3.18 (PBE). That comparison isolates a change of alkene position instead of introducing unsaturation to a saturated comparator.

| Garlic compound | Oxidized minus unoxidized terminal products, xTB | PBE |
|---|---:|---:|
| Allicin | +3.27 | +14.63 |
| Diallyl trisulfane terminal S-oxide | +8.21 | +5.31 |

The central-versus-terminal contrast for the diallyl trisulfane S-oxide is not robust: unoxidized terminal minus central is -17.64 kcal/mol with xTB and +7.22 with fixed-geometry PBE. This is a reason to compare mechanisms with consistent solvent and protonation, not to nominate a winning path.

## Formal C4 aminochrome trapping

Tests the putative products from released thiolate or persulfide anions, not intact garlic compounds against aminochrome. Both alternatives preserve the indoline ring and place the displaced C4 proton on an oxygen, leaving the other oxygen as a phenolate. The table takes the lower of these two selected product energies. No barriers or proton relay were calculated.

| Substituent | Thiolate best ΔE | Persulfide best ΔE |
|---|---:|---:|
| (E)-1-propenyl | -30.99 | -24.49 |
| (Z)-1-propenyl | -31.49 | -30.21 |
| (E)-1-butenyl | -32.06 | -25.26 |

## Reproduce and interpret

- With the pinned requirements installed, run run_panel.py, pbe_check.py, collect_pbe.py, then report.py in this directory. Set OMP_NUM_THREADS, OPENBLAS_NUM_THREADS and MKL_NUM_THREADS to 1. initial_structures.json retains the original structure IDs.
- ETKDGv3 fixed seed 59327, up to six conformers, UFF pre-relaxation, ASE BFGS GFN2-xTB/ALPB water. Acceptance requires max force <0.043 eV/Å and unchanged expected connectivity and alkene stereochemistry. These intervals describe only the geometries sampled.
- PBE/6-31+G density-fitted single points at lowest xTB geometries, ddCOSMO water ε=78.3553, Lebedev order 17, lmax 6, DFT integration grid level 1. This is also a change of continuum model. No explicit water, counterions, thermal corrections or pH-dependent populations. Electronic endpoints are not rates, branching ratios, binding, or evidence of detoxification.
- Cyclic dithiins, E/Z ajoene, zwiebelanes and cysteine sulfoxide precursors were not calculated. [Ajoene source](https://doi.org/10.1021/ja00338a049). A follow-up can test the two sulfur ends with GSH thiolate rather than methylthiolate and track leaving-group protonation before comparing rates.
