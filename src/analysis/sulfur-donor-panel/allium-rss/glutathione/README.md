# Full-glutathione follow-up: allicin and onion E/Z thiosulfinates

[Parent Allium screen](../README.md) · [Hybrid benchmarks and saddle figures](hybrid-benchmark/README.md) · [Reproducibility archive](Allium_glutathione_reproducibility.zip) · [Model-labelled protonation plot](protonation_model_sensitivity.png)

![Glutathione paths and endpoints](glutathione_allium.png)

## Result in brief

Ran GFN2-xTB/ALPB-water with full, stereochemically defined glutathione (not methylthiolate): 25/25 species, 64 accepted geometries, 36 balanced endpoint rows including repeated substrate S-enantiomer bookkeeping, and 12 product contrasts. A positive contrast means the oxidized-end products are higher in electronic energy; this does not establish attack-site selectivity.

[Rabinkov et al.](https://pubmed.ncbi.nlm.nih.gov/11118647/) identified the allicin + glutathione mixed disulfide S-allylmercaptoglutathione (GSSA) by NMR and mass spectrometry, with an apparent bimolecular rate constant of 3 M⁻¹ s⁻¹ under their assay conditions. The unoxidized sulfur attack endpoint has that product. This validates product identity as a positive control, not the competing channel's absence or our model's kinetics. A GSH-consuming reaction is not evidence of aminochrome detoxification.

## Endpoint contrasts, kcal/mol

For both substituents the onion reactant is MeS(O)S–CH=CH–Me. For the garlic control it is allyl–S(O)S–allyl. The table takes the lower of the two tested sulfinyl-product stereoisomers. The interval in brackets is the range implied by sampled individual conformers, not a confidence or thermodynamic interval.

| Compound | xTB, anionic leaving group | xTB, neutral leaving group |
|---|---:|---:|
| Garlic allicin | -2.92 [-8.58, +11.08] | -7.40 [-13.78, +8.11] |
| Onion E-1-propenyl | +0.19 [-7.04, +6.63] | +4.74 [-2.49, +11.18] |
| Onion Z-1-propenyl | -0.98 [-9.18, +5.46] | +3.30 [-4.90, +9.74] |

The anionic cycle uses fully deprotonated cysteine sulfur (GS⁻ shorthand; peptide net −2 for the chosen zwitterion), the neutral-leaving-group cycle starts from cysteine S–H (peptide net −1). Both paired product comparisons conserve atoms and charge. The difference between contrasts is an isodesmic proton-transfer difference between the two candidate leaving groups, not a prediction of their populations at a particular pH. No pKa or pH-weighted reaction free energy was calculated.

## Independent electronic check

Accepted PBE single points: 10/13 targets. Diffuse 6-31+G on xTB geometries, density fitting, grid level 0, ddCOSMO water (ε 78.3553, Lebedev 11, lmax 4). The changed functional and solvent model cannot be disentangled; no geometry reoptimization or vibrational free energies. Blank values mean incomplete comparisons. The full-peptide PBE checks reached the 330-second overall wall-time limit without converging; those incomplete SCF energies are excluded. The separate small-fragment PBE grid/solvent checks below are reported independently.

| Contrast | Bookkeeping | Oxidized S stereoisomer | ΔE kcal/mol | Model |
|---|---|---|---:|---|
| allicin oxidized minus unoxidized | thiolate | a | — | PBE/6-31+G / ddCOSMO(water), fixed GFN2-xTB geometries |
| allicin oxidized minus unoxidized | thiolate | b | — | PBE/6-31+G / ddCOSMO(water), fixed GFN2-xTB geometries |
| allicin oxidized minus unoxidized | neutral | a | — | PBE/6-31+G / ddCOSMO(water), fixed GFN2-xTB geometries |
| allicin oxidized minus unoxidized | neutral | b | — | PBE/6-31+G / ddCOSMO(water), fixed GFN2-xTB geometries |
| onion_E protonation effect, charge-proton swap | balanced exchange | n/a | +28.04 | PBE/6-31+G / ddCOSMO(water), fixed GFN2-xTB geometries |
| onion_Z protonation effect, charge-proton swap | balanced exchange | n/a | +29.69 | PBE/6-31+G / ddCOSMO(water), fixed GFN2-xTB geometries |
| onion_E protonation effect, charge-proton swap | balanced exchange | n/a | +31.27 | PBE/6-31+G / gas phase, integration grid 1, fixed GFN2-xTB geometries |
| onion_E protonation effect, charge-proton swap | balanced exchange | n/a | +27.33 | PBE/6-31+G / ddCOSMO(water), integration grid 1, fixed GFN2-xTB geometries |
| onion_Z protonation effect, charge-proton swap | balanced exchange | n/a | +34.56 | PBE/6-31+G / gas phase, integration grid 1, fixed GFN2-xTB geometries |
| onion_Z protonation effect, charge-proton swap | balanced exchange | n/a | +29.10 | PBE/6-31+G / ddCOSMO(water), integration grid 1, fixed GFN2-xTB geometries |

## Reaction-coordinate checks

The progress coordinate independently restrained the forming glutathione S–S distance and the breaking thiosulfinate S–S distance. The plot removes the restraint penalty and subtracts the two separately optimized reactants. The geometry is still biased. Initial starts are a clearance-selected pose and a second angular pose, not a conformational ensemble. Only one substrate S enantiomer was used for scans. Reverse starts came from the most product-like validated point of the first scan. Vibrational saddle/IRC verification was not performed.

| Substrate and attacked end | Forward | Second pose | Reverse | First pose product seed after release | Second pose product seed after release |
|---|---:|---:|---:|---|---|
| Garlic allicin, unoxidized | 6/7 | 7/7 | 6/6 | alternative non-product geometry | retained product-like S–S geometry |
| Garlic allicin, oxidized | 7/7 | 7/7 | 7/7 | alternative non-product geometry | alternative non-product geometry |
| Onion E-1-propenyl, unoxidized | 7/7 | 7/7 | 7/7 | alternative non-product geometry | alternative non-product geometry |
| Onion E-1-propenyl, oxidized | 7/7 | 7/7 | 7/7 | alternative non-product geometry | alternative non-product geometry |
| Onion Z-1-propenyl, unoxidized | 7/7 | 0/7 | 7/7 | retained product-like S–S geometry | not run |
| Onion Z-1-propenyl, oxidized | 7/7 | 7/7 | 7/7 | alternative non-product geometry | alternative non-product geometry |

## Unbiased path attempt: onion Z, unoxidized sulfur

GFN2-xTB/ALPB water, seven-image climbing NEB. Final maximum projected force: 0.067 eV/Å, gate 0.080 eV/Å. The highest path image was 11.36 kcal/mol above the encounter, and was the product endpoint, not an interior saddle. No activation barrier or IRC was assigned.

Allicin positive-control band: GFN2-xTB/ALPB water, seven images, projected force 0.271 eV/Å, acceptance threshold 0.080. No validated saddle or reaction rate was inferred.

[Product connectivity audit](released_product_graph_audit.json) checks all modeled atom-pair bonds for product-like relaxed poses. Full-system proton transfer, explicit buffer, sulfur tautomerization, transition-state frequencies and solution kinetics remain unmeasured. No efficacy or supplementation recommendation follows.

## Reproduce

Use requirements.txt. Set OMP_NUM_THREADS=1, OPENBLAS_NUM_THREADS=1, MKL_NUM_THREADS=1. In order run screen.py, scan.py, release.py and pbe_check.py. For the alternatives (once the first scan finishes), put relative links to ../xyz and ../species inside second_pose and reverse, set PYTHONPATH to this directory, then run scan_second.py and scan_reverse.py in their respective directories, and release_second.py in second_pose. Run neb_check.py after release.py, then neb_allicin.py in allicin_neb, product_audit.py, pbe_sensitivity.py and analyze.py at the end. JSONs include rejected conformers, raw endpoint energies and unbiased electronic energies at constrained geometries.
