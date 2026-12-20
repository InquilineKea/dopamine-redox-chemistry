# COACH metabolite benchmark: dopamine oxidation / sulfur & selenium donors

**[Follow-up: recovered GSH/GSSH, dopaminequinone affinity, and the ascorbate geometry-pair benchmark](follow-up/README.md)**

Completed on SimuBox, Dec 18–19, 2026. **Exploratory electronic endpoint screen, not biological efficacy, rates, solution free energies or validated transition states.** 33 converged method/geometry rows including baseline, and six fixed-density component integrations. Staged but incomplete entries are explicitly recorded in incomplete.json. Existing user repository coordinates are reused; new sulfur/Se donor geometries come from RDKit seeded embedding followed by spin-polarized GFN2-xTB/ALPB(water) relaxation. One conformer/microstate per state, not pH-weighted, no explicit water/proton relay or conformer ensemble; distance-based connectivity proxy unchanged from seed for all 19 new states. Radical products remove one H atom at conserved charge; parent and product are separately relaxed at xTB only, not COACH. Selenium is a selected selenol microstate, not selenolate or dietary selenium.

## Main results

Balanced reaction: donor-H + target radical → donor radical + target-H. Report ΔE (Hartree × 627.509474 kcal/mol), based on accepted SCF endpoints computed with the same basis, medium and numerical profile. Positive = electronically uphill. No ZPE, entropy, standard state, thermal correction, tunneling or kinetics. A negative number does not establish protection or a kinetically accessible reaction. Direct quinone addition, ET, proton transfer, RSS exchange, oxygen side reactions and biological redox cycling are not assessed by these endpoint reactions.

| Donor/site | Basis | Open dopamine SQ | Closed leukoaminochrome SQ |
|---|---|---:|---:|
| Ergothioneine N1 | 6-31+G | +10.785 | +17.036 |
| Ergothioneine N2 | 6-31+G | +14.522 | +20.773 |
| H2S | 6-31+G | -2.862 | +3.388 |
| HS− | 6-31+G | -6.675 | -0.425 |
| H2S2 | 6-31+G | -12.069 | -5.819 |
| H2S3 | 6-31+G | -13.774 | -7.524 |
| CysSSH | 6-31+G | -12.978 | -6.728 |
| Dihydrolipoate site 1 | 6-31+G | -5.316 | +0.934 |
| Dihydrolipoate site 2 | 6-31+G | -2.613 | +3.637 |
| Selenocysteine selenol | 3-21G | -9.119 | -4.120 |
| GSH | 3-21G | incomplete | incomplete |
| GSSH | 3-21G | incomplete | incomplete |

Units kcal/mol. Basis groups are separate. 3-21G lacks diffuse/polarization functions, especially concerning for charged species and Se; no relativistic correction or microstate ensemble. Even 6-31+G lacks polarization, and the small quadratures are not production COACH. Compare qualitative trends with caution. Both ergothioneine radicals put ~67–70% of net Mulliken spin on S; N1 lower than N2 by 3.737 kcal/mol for these endpoints. Selected SecH radical spin on Se ~0.995. Mulliken populations may exceed 1 or be negative locally due to spin polarization and are partition/basis dependent.

Open versus closed SQ contrast is 6.250 kcal/mol for every donor in the 6-31+G group because donor terms cancel; not a set of independent donor-specific observations. Prior corrected PBE0/6-31+G* ddCOSMO endpoint N1 was +4.509 open/+12.214 closed; differing basis/grid means the numerical difference cannot be attributed solely to COACH.

## Method

COACH source pinned to https://github.com/JiashuLiang/COACH/tree/b9fbd8e5f2b34237e93e8581308f07a2b0927b7a/FunctionalCOACH. PySCF 2.15.1, dftd4 4.3.1; pinned source hashes and dependency-wheel metadata under provenance/. Full COACH evaluator includes range-separated exact exchange, semilocal exchange and same-/opposite-spin correlation, VV10 nonlocal correlation, D4 ATM. Baseline direct AC, gas, 6-31+G, unpruned 35×110 semilocal and author 50×194 SG1-pruned VV10: vertical EA 1.266420 eV, prior PBE 1.206139 eV (not matched numerical method). Faster density fitting with 20×50 nominal SG1-pruned VV10 grid gives 1.2663438 eV at same geometry. Validates only this EA under these settings, not other molecules/grids.

Aqueous exploratory tightcap profile: DF def2-universal-jkfit, unpruned 20×50 semilocal, 12×38 VV10, ddCOSMO ε=78.3553, Lebedev order 7, lmax=4, unpruned 20×50 solvent grid; SCF energy tolerance 1e-7 Eh, gradient tolerance 3e-4, max cycles 50, convergence flag required. D4 ATM added separately. These intentionally reduced grids are **not** the author's production (99×590) semilocal grid. Need finer-grid, basis and solvent checks, multiple conformers/tautomers, and state-tracking/stability checks before quantitative inference. 3-21G group uses exactly matched 3-21G DA/DA_SQ and LEUCO/LEUCO_SQ endpoints.

## CGA fixed-density mode component pilot

Original CGA/dopamine radical HAT saddle and the archived +/-0.04 projected displacements, actual step 0.0765707101 bohr, gas-phase converged DF-ROHF/STO-3G orbitals at each point. Evaluated only semilocal COACH exchange, same-spin correlation, opposite-spin correlation and D4 ATM. Central second difference / step squared, converted Eh/bohr² → kcal/mol/Å². Grid 1: -486.96 / -5.49 / -10.24 / +0.041; grid 2: -483.23 / -11.58 / -13.26 / +0.041. Correlation sum -15.74 vs -24.83 kcal/mol/Å² indicates grid sensitivity; compare archived r2SCAN correlation-only -3.37 grid 3 cautiously (different correlation form and grid). No exact exchange or VV10 curvature here; this is not the Hessian, full total curvature, an optimized COACH saddle, or a tunneling prediction. Further grid convergence and full projected total-energy computations needed.

## Reproducibility / status

- hat_reaction_energies.csv: completed energies and explicitly blank unresolved rows.
- energy_results.json: converged energy, charge/spin, basis, SCF and Mulliken data for each recorded state, including AC pilot.
- cga_component_energies.json and cga_component_curvatures.csv: separate component integration results.
- geometries/ and geometry_mapping.json: exact geometry bytes and SHA-256 mapping to original names.
- donor_connectivity_proxy.json: distance threshold bond-connectivity check; does not establish electronic-state identity.
- fast_panel.py, pilot.py, make_donors.py, cga_coach_components.py: run scripts as used on SimuBox; adapt absolute workspace paths and use the mapped local XYZ file. The original ROHF orbitals are in the prior SimuBox CGA run, not in this public archive.
- incomplete.json: high-basis EGT incomplete, GSH radical SCF not converged despite restart, GSSH not admitted, DOQ vertical affinity/CGA full total-energy/ascorbate validated saddle/ET/quinone adduct steps remain uncalculated. No numerical scores for unfinished entries. Disk reserve prevented additional runs; do not recycle unfinished SCF energies as converged.

This is a partial staged research record, not a final candidate ranking or medical advice.
