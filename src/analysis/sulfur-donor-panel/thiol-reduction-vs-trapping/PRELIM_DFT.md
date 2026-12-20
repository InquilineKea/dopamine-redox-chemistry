# Preliminary DFT: thiol trapping and dithiol reduction

**Checkpoint:** 2 accepted species out of 23 planned; 0 of 14 balanced electronic reaction contrasts complete.

## Method

**PySCF 2.14.0, PBE/6-31+G, density-fitted Coulomb (DF-J, def2-universal-jfit), ddCOSMO water (ε = 78.3553, Lebedev order 7, lmax 3), PySCF XC grid level 0.** Closed-shell restricted calculations used fixed geometries from the preceding GFN2-xTB/ALPB-water conformer screen. The SCF energy/gradient thresholds were 3e-8 Eh / 1e-4. No geometry reoptimization, dispersion correction, thermal corrections, explicit solvent or transition states were included.

Runs used one CPU thread sequentially, with 380 MB configured PySCF memory per job (not an RSS cap). Measured per-point wall times and peak RSS are in the species CSV. Numerical XC grid point counts are listed where recorded. The queue guards disk and RAM and uses a 380-second cap per point.

## New balanced results

No complete balanced contrast at this checkpoint. Absolute species energies cannot rank the traps.

The panel separates cysteine/NAC/GSH addition, oxidation exchange of the adducts, and DHLA net two-H reduction. The GSH calculations are enzyme-free. Missing or rejected endpoints are listed explicitly rather than filled with results from a different model. A negative electronic endpoint difference is not a rate, activation barrier, solution free energy, or evidence of cellular detoxification.

## Reproduce

[Species ledger](prelim_dft_species.csv) · [Reaction ledger](prelim_dft_comparison.csv) · [Inputs, scripts and run records](prelim_dft_reproducibility.zip)

Extract the archive into a clean directory. Use Python with PySCF 2.14.0 and ASE. From the extracted root run `mkdir -p thiol-controls/pbe/dft`, `python thiol-controls/pbe/run_serial.py`, then `python thiol-controls/collect_prelim_dft.py`. Existing JSON records are reused; move them aside if you want to recompute. The collector checks geometry hashes, convergence, and balance before combining energies.
