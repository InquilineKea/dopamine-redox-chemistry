# Latest outcomes: radical reactions and H-transfer saddle searches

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
| CysH | DA_SQ | saddles_extended | search underway; donor–H 1.34 Å, acceptor–H 1.81 Å | 296.7 |
| CysH | DA_SQ | saddles_retry | optimizer did not converge; donor–H 1.38 Å, acceptor–H 1.59 Å | 295.9 |
| CysH | LAC_SQ | saddles_retry | optimizer did not converge; donor–H 1.48 Å, acceptor–H 1.33 Å | 293.7 |
| ascH | DA_SQ | saddles_retry | optimizer did not converge; donor–H 1.14 Å, acceptor–H 1.27 Å | 295.1 |
| ascH | LAC_SQ | saddles_retry | optimizer did not converge; donor–H 1.19 Å, acceptor–H 1.25 Å | 293.8 |

No validated DFT saddle or rate is claimed in this checkpoint. Remaining runs are documented separately.
