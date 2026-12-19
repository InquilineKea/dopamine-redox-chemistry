# Elemental sulfur, allyl polysulfides and hydrogen tetrasulfide

Dopamine and leukoaminochrome entries refer to the same archived **neutral** semiquinone microstates used in the matched donor panel. The question is whether each sulfur species makes a proposed elementary redox endpoint energetically accessible, not whether it is protective in a cell.

## Results

| Acceptor or partner | Tested channel | GFN2-xTB ΔE | PBE ΔE |
|---|---|---:|---:|
| dopamine | neutral S8 accepts one electron; fixed crown and fixed semiquinone | +51.17 | pending/rejected |
| dopamine | neutral S8 accepts one electron; xTB-relaxed reduced sulfur geometry | +33.80 | +34.69 |
| dopamine | reduced S8 donates one electron; both sulfur charges use the elongated geometry | +19.44 | +8.02 |
| dopamine | reduced S8 donates one electron; xTB-relaxed sulfur geometries for both charges | +0.51 | +4.58 |
| dopamine | allyl trisulfanide donates electron, vertical | +15.43 | +13.20 |
| dopamine | allyl tetrasulfanide donates electron, vertical | +20.14 | +14.81 |
| dopamine | H2S4 transfers H from S-H | -21.08 | -12.26 |
| leukoaminochrome | neutral S8 accepts one electron; fixed crown and fixed semiquinone | +41.23 | pending/rejected |
| leukoaminochrome | neutral S8 accepts one electron; xTB-relaxed reduced sulfur geometry | +23.86 | +23.58 |
| leukoaminochrome | reduced S8 donates one electron; both sulfur charges use the elongated geometry | +31.66 | +21.35 |
| leukoaminochrome | reduced S8 donates one electron; xTB-relaxed sulfur geometries for both charges | +12.73 | +17.91 |
| leukoaminochrome | allyl trisulfanide donates electron, vertical | +27.65 | +26.53 |
| leukoaminochrome | allyl tetrasulfanide donates electron, vertical | +32.35 | +28.14 |
| leukoaminochrome | H2S4 transfers H from S-H | -14.46 | -3.09 |

Electronic energy differences in kcal/mol. Every accepted contrast is atom- and charge-balanced at a single method. S8 has no S–H bond. Neutral S8 accepting an electron forms an *oxidized semiquinone charge state* at fixed geometry, not automatically neutral quinone; subsequent proton transfer was **not** included. Starting with S8 radical anion instead is a different chemical question and presupposes a source of reduced sulfur. Both vertical (fixed sulfur geometry) and sulfur-geometry-relaxed comparisons remain electronic endpoints. Neither includes thermal free energies, oxygen follow-up, solvent reorganization, collision rates, or abundance/speciation.

**S8 structure check:** the longest mapped S–S edge was 2.055 Å in the neutral crown and 2.722 Å after the radical anion was optimized. This corroborates the direction of the prior small-model structural observation, not a verified ring-opening pathway. In the quick GFN2-xTB test, neutral S8 did not accept an electron favorably from either semiquinone even with sulfur relaxed. The reverse role, *pre-reduced* S8 delivering an electron to dopamine semiquinone with sulfur geometry relaxation, is much closer to thermoneutral at this model. Do not treat xTB as the deciding method for radical-ion electron affinities.

**H2S4** was modeled separately as neutral hydrogen tetrasulfide. The relaxed hydro-/radical geometries had the intended S4 chain and terminal S–H connectivity in the selected samples (the radical loses one H by construction). Net H donation is downhill against both targets in both screens, but numerical values differ materially. It relocates an unpaired electron onto sulfur. Do not infer a faster reaction, reliable ranking over H2S2/H2S3 or CysSSH, or physiological availability.

**Allyl trisulfanide** and **allyl tetrasulfanide** are distinct anionic tail species. Shortening the chain lowered the estimated separated vertical ET endpoint by about 1.6 kcal/mol in the PBE profile but did not change its sign. This is not a claim about alternative proton-coupled or covalent routes.

## Computational profiles

- **tblite 0.8.0 GFN2-xTB/ALPB water**, default numerical quadrature, spin polarization enabled for doublets, one CPU thread requested. Candidate sulfur geometries were optimized with ASE BFGS. H2S4/HS4 used eight deterministic torsion starts per species; the lowest accepted geometry was retained. S8 used a symmetric crown start for neutral and a small symmetry-breaking displacement for its radical anion. Per-state wall time and peak RSS are in the raw JSONL.
- **PySCF 2.14.0 PBE/6-31+G**, DF-J with def2-universal-jfit, ddCOSMO water (ε 78.3553, Lebedev order 7, lmax 3), PySCF XC grid 0, SCF gradient/energy tolerances 1e-4 / 3e-8 Eh, 1 CPU thread, 420 MB configured, 140 s cap for the new ring/ET points and 125 s for the H2S4 pair. Actual quadrature points, process peak RSS and spin-square values are in the species ledger. RKS cation endpoints assume a closed-shell solution and are not root-certified. Missing, rejected, or incomplete numbers are not used. A positive orbital HOMO, if present, is a warning and not definitive proof of an unbound state.

[Balanced reaction CSV](reactions.csv) · [PBE species and resource CSV](species.csv) · [Input geometries, logs and scripts](evidence.json).

**DFT closure:** The radical anion at the perfect neutral crown geometry hit its SCF wall cap (140 s); only the elongated anion geometry provided accepted PBE sulfur charge comparisons. That difference limits any fixed-crown inference.
