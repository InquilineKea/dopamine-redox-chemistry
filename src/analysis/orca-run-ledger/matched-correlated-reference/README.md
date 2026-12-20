# Matched correlated-reference rerun: inputs staged, not executed

[Four archived geometries and eight unrun input decks](workstation-inputs.json). Each input's geometry was recovered from the **Cartesian coordinates printed in Angstrom by the original ORCA output** (six decimal places), with atom order, neutral charge and doublet multiplicity retained. The table below is regenerated from terminal electronic energies in the historical logs; it is not a result of the new decks.

| Historical pair | Archived ΔE (TS − reactant complex) | Archived PNO setting | UHF precursor ⟨S²⟩ reactant / TS |
|---|---:|---|---:|
| Catechol tilted pair | +14.878 kcal/mol | TightPNO, TCutPairs 1e−5 | 1.56638 / 1.45266 |
| Phenol pair | +20.143 kcal/mol | NormalPNO, TCutPairs 1e−4 | 1.57984 / 1.34526 |

These data compare different mechanisms and geometries; the precursor wavefunction diagnostics are not the correlated spin expectation. The point of staging matched pairs is to measure whether the **reference choice** shifts each barrier, not to subtract an empirical constant from every semilocal prediction. This catechol pair is the archived **tilted** pair; it does not establish the stacked barrier.

**Proposed matched settings:** ORCA 6.1.x, ROHF or UHF, DLPNO-CCSD(T) semicanonical triples, def2-TZVP and def2-TZVP/C, CPCM water, TightSCF, TightPNO, two processes and MaxCore 6,400 MB per process. HF reference exchange is not treated with RIJCOSX in either staged arm; this is a common rerun setting, not an exact replay of the older RIJCOSX jobs. No DFT XC grid is applicable to these HF-reference decks. SCF/reference stability, actual PNO/triples thresholds, convergence, final energies, run time and scratch peaks must be recorded during execution. Changing to iterative triples is a separate matched test, not a substitute for the ROHF/UHF comparison. [ORCA manual on open-shell DLPNO](https://www.faccts.de/docs/orca/6.1/manual/contents/modelchemistries/mdci.html).

To run, unpack the JSON's `files` map into a workstation directory with a licensed ORCA installation. Run **one deck at a time**, each in its own scratch directory, with the matching XYZ alongside it. The configured memory alone exceeds the Dot VM's observed RAM; do not launch these workstation settings there. These staged decks are not a software- or license-availability claim. Archive inputs, converged output, orbital/reference diagnostics, and wall/load settings. The matched correlated reference remains an open calculation, rather than a completed gap.
