# ORCA run ledger: model, grid, and compute load

[CSV ledger](orca_run_ledger.csv) · [Coverage snapshot](summary.json)

This snapshot inventories the exposed historical ORCA inputs/outputs in the project and the current Dot ORCA inputs/outputs. An input-only or staged job is not a completed calculation. A normal program exit is not sufficient to accept a chemical contrast: check SCF convergence, charge, multiplicity, and the full matched reaction set. ORCA logs absent from the public archive or active workspace were not reconstructed.

## Label conventions

- **Model:** ORCA version, functional/correlation method, orbital basis, solvent, geometry/job type, and charge/multiplicity where recorded. Comparisons should also state whether geometries were frozen, optimized, or sampled along a path; this cannot always be inferred from a single-point input.
- **Grid:** input grid preset when explicitly set; actual logged XC, COSX (separate stages), and VV10/NL point counts when available. These are distinct grids, not interchangeable measures of precision. The point counts vary with the molecule. For multiple printed grids, the ledger lists distinct counts; it does not mistake them for a single grid.
- **Compute load:** requested process count and `%maxcore` (per-process ORCA setting, not a measured RAM peak or a hard global cap); ORCA program wall-clock time, SCF cycles, and watchdog times / capacity samples when recorded. New monitored jobs also sample job-process RSS and allocated scratch-directory blocks at one-second intervals. Summed RSS can count shared memory more than once, and samples can miss brief peaks. Minimum available VM RAM/free disk measures headroom across all processes, not the footprint of this job.
- **Missing values** are labeled `not recorded`; an implicit grid preset is not reconstructed from point counts. Hashes tie each label to the known original inputs and accepted output bytes.

## Concrete example

**Aminochrome fixed-geometry single point:** ORCA 6.1.1, ωB97M-V/def2-SVP, RIJCOSX/def2/J, CPCM water, TightSCF, DEFGRID2. The actual log shows **88,610 XC points**, **55,108 final COSX stage-3 points**, and **28,770 nonlocal VV10 points**. One process and **750 MB configured MaxCore**. **15 SCF cycles; 133.619 s** ORCA wall time. This run had workspace headroom monitoring, not per-process RSS sampling; its process RAM peak is unmeasured. This is a single-point energy, not a reaction result.

**Archived coupled-cluster reference:** the catechol saddle output records ORCA 6.1.1, UHF/DLPNO-CCSD(T), def2-TZVP, RIJCOSX, CPCM water, TightSCF and TightPNO, **2 processes**, **6,400 MB configured MaxCore per process**, and **10 h 32 min 33.013 s** wall time. The input does not explicitly set a grid keyword; use the actual printed grids in the CSV. Do not use this runtime as a like-for-like comparison with the fixed-geometry DFT batch.

## Refresh

Run `python orca-ledger/build_ledger.py . orca-ledger` from the calculation workspace. The [watchdog](watchdog.py) is the monitored wrapper for subsequent serial jobs; earlier jobs do not gain retroactive resource measurements. Raw historical sources remain in `record/`. Check source outputs before crediting an exit status or accepting an energy.
