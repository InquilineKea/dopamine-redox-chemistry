# Latest outcomes: radical reactions and H-transfer saddle searches

**Follow-up:** [Matched 2×2 audit and cysteine radical termination endpoint](REPAIR_2X2.md) · [Reproduction records](repair-2x2-evidence.json).

Electronic PBE values use PySCF 2.14.0, 6-31+G, DF-J/def2-universal-jfit, ddCOSMO water ε=78.3553 (Lebedev order 7, lmax 3), XC grid 0, 420 MB configured, and one CPU thread per point. See species.csv for actual quadrature points, measured RSS, spin and per-point wall time.

| Donor | Target | Diagnostic | Electronic ΔE (kcal/mol) |
|---|---|---|---:|
| CysSSH | dopamine | net H transfer (pbe) | -11.67 |
| CysSSH | leukoaminochrome | net H transfer (pbe) | -2.50 |
| AscH- | dopamine | net H transfer (pbe) | -12.96 |
| AscH- | dopamine | vertical separated electron transfer (pbe) | +34.91 |
| AscH- | leukoaminochrome | net H transfer (pbe) | -3.79 |
| AscH- | leukoaminochrome | vertical separated electron transfer (pbe) | +48.24 |
| CysSS- | dopamine | vertical separated electron transfer (pbe) | +12.48 |
| CysSS- | leukoaminochrome | vertical separated electron transfer (pbe) | +25.82 |
| CysSSH versus AscH- | both targets cancel | difference in H-transfer endpoints = Cys minus Asc (pbe) | +1.29 |
| allyl methyl sulfide | dopamine | vertical separated electron transfer (pbe) | +56.27 |
| allyl methyl sulfide | dopamine | net C-H transfer (donor atom index 0, zero based) (pbe) | +24.88 |
| allyl methyl sulfide | dopamine | net C-H transfer (donor atom index 2, zero based) (pbe) | +10.69 |
| allyl tetrasulfanide | dopamine | vertical separated electron transfer (pbe) | +14.80 |
| allyl methyl sulfide | leukoaminochrome | vertical separated electron transfer (pbe) | +69.60 |
| allyl methyl sulfide | leukoaminochrome | net C-H transfer (donor atom index 0, zero based) (pbe) | +34.05 |
| allyl methyl sulfide | leukoaminochrome | net C-H transfer (donor atom index 2, zero based) (pbe) | +19.86 |
| allyl tetrasulfanide | leukoaminochrome | vertical separated electron transfer (pbe) | +28.14 |

These fixed-solute, equilibrated-continuum ET values do not measure solvent reorganization or a kinetic barrier. The allyl tetrasulfanide C–H-loss starting trial changed heavy-atom connectivity and was rejected. The net H-transfer contrasts inherit different donor geometry histories and should not be read as accurate solution free energies. The experiment still needed is a product-resolved decay comparison, including secondary oxidation and oxygen controls.

## H-transfer stationary-point pilot

Both donors were seeded against both targets. 60 fixed-scaffold positions were sampled at three donor–acceptor distances and five H positions per pair, using tblite 0.8.0 spin-polarized GFN2-xTB/ALPB water, default quadrature, one requested BLAS thread. Rigid profiles are for starting guesses only. Sella 2.6.0 order-one searches are bounded; an initial Cartesian-mode dimension mismatch was logged and corrected by allowing Sella to initialize the mode. Analyst gate: force convergence, one appreciable imaginary mode, donor/acceptor H-motion signs, and both IRC endpoints. A candidate must then be refined independently at DFT to call it a DFT saddle.

| Donor | Target | Pass | Result | Measured RSS (MiB) |
|---|---|---|---|---:|
| CysH | DA_SQ | saddles_extended | mode verification unsuccessful; donor–H 1.34 Å, acceptor–H 1.81 Å | 296.7 |
| CysH | LAC_SQ | saddles_extended | H-transfer saddle candidate; endpoint audit below; donor–H 1.47 Å, acceptor–H 1.37 Å; forward converged, reverse converged | 295.9 |
| ascH | DA_SQ | saddles_extended | search underway; donor–H 1.08 Å, acceptor–H 1.35 Å | 295.3 |
| CysH | DA_SQ | saddles_retry | optimizer did not converge; donor–H 1.38 Å, acceptor–H 1.59 Å | 295.9 |
| CysH | LAC_SQ | saddles_retry | optimizer did not converge; donor–H 1.48 Å, acceptor–H 1.33 Å | 293.7 |
| ascH | DA_SQ | saddles_retry | optimizer did not converge; donor–H 1.14 Å, acceptor–H 1.27 Å | 295.1 |
| ascH | LAC_SQ | saddles_retry | optimizer did not converge; donor–H 1.19 Å, acceptor–H 1.25 Å | 293.8 |

No validated DFT saddle or rate is claimed in this checkpoint. Remaining runs are documented separately.

## Completed continuation: saddle identity and downhill checks

All four Sella 2.6.0 stationary-point searches on spin-polarized tblite 0.8.0 GFN2-xTB/ALPB water (default quadrature) reached a maximum force below 0.035 eV/Å on the extended pass. These are semiempirical calculations, not DFT. Finite-difference Hessians (±0.01 Å displacement) and mapped hydrogen attachment distinguish three candidates from a fourth result without an appreciable imaginary mode. Smaller imaginary frequencies remain, so the >80 cm⁻¹ gate below is not a strict one-negative-eigenvalue certificate. One BLAS thread requested; peak RSS 296–297 MiB per extended search, 29–35 s wall. Tighter retraces used 208 MiB per process and took 9–14 s.

| Donor → neutral target | Dominant imaginary mode | What the downhill evidence actually shows |
|---|---:|---|
| Cysteine persulfide → dopamine semiquinone | none >80i cm⁻¹ | Stationary candidate did not pass the H-transfer mode gate. |
| Cysteine persulfide → leukoaminochrome semiquinone | 568.8i cm⁻¹ | Correct H motion in the mode, but **both** traces ended with H on the acceptor, even when restarted in opposite directions from the numerical Hessian (acceptor O–H ≈0.977 Å). Not a verified connection. |
| Ascorbate monoanion → dopamine semiquinone | 351.2i cm⁻¹ | The first donor-side IRC stopped near the trial geometry. Using the explicit ± Hessian mode and tighter force criteria, traces reached opposite H attachment states at the step cap; endpoint relaxation independently accepted both as local basins at 0.014 eV/Å. Only the mapped bond to H changed (O30–H39 → O7–H39, zero-based). |
| Ascorbate monoanion → leukoaminochrome semiquinone | 1342.9i cm⁻¹ | The forward and reverse jobs converged to opposite H attachment states (donor O–H 1.002 Å in the reactant; acceptor O–H 0.988 Å in the product). Only the mapped bond to H changed (O28–H37 → O0–H37, zero-based). |

Electronic rise above the corresponding **local encounter complex** is approximately 0.60 and 2.63 kcal/mol, respectively, for the two ascorbate candidates. These small numbers are **exploratory xTB local rises**, not post-optimized DFT barriers, aqueous activation free energies, separated-reactant barriers, or rate predictions. A bounded PySCF PBE electronic-energy and gradient check on the dopamine/ascorbate candidate and its encounter structure was started; surviving converged output and spin/force checks are required before drawing any DFT conclusion.

[Machine-readable numerical Hessian and endpoint records](saddle-evidence.json).

### Independent DFT check: no accepted result

Both frozen ascorbate/dopamine-complex UKS PBE/6-31+G DF-J/ddCOSMO-water calculations (PySCF 2.14.0, grid level 0 requested; one CPU thread and 420 MB configured per point) hit their individual 200-second wall-time caps before returning an accepted energy or gradient. Near-degenerate orbital warnings were logged; they are not by themselves evidence of an incorrect root. Actual grid point counts and peak RSS were not recorded for these timed-out jobs. Do not infer a DFT barrier or rate from them, and do not mix them with the semiempirical estimates above. The next discriminating test is stable, spin-tracked, separately initialized DFT wavefunctions for the two matched geometries, rather than a large unconstrained path search.
