# ORCA validation: the diallyl tetrasulfide sign change

**Prepared, not executed.** ORCA was not available on the Dot VM at preparation time. Use a properly licensed ORCA installation. No software binary, credentials, or third-party account data is included.

The test isolates three questions in order:

1. **Grid:** Compare the same frozen, hash-checked GFN2-xTB structures in `tz_grid2` and `tz_grid3`. Both use ORCA ωB97M‑V/def2-TZVPD, RIJCOSX/def2/J, TightSCF, CPCM water. Complete both sides before calling the sign robust; PBE0/PySCF and the prior ddCOSMO matches are separate profiles.
2. **Basis:** Compare `qz_grid3_products` with the corresponding `tz_grid3` product contrasts, not with separated-reactant energies. Only product-pair contrasts can be completed at QZ with this deck. Analyze diallyl and the n-propyl near-tie alongside each other, with both methyl- and cysteine-thiolate model sets.
3. **Geometry:** If the sign survives both, regenerate or recover alternative conformers and optimize the lowest distinct structures with one fixed model. The public archive supplied one validated chosen geometry per species, not a full coordinate ensemble. The existing xTB conformer ranges cross zero, so no grid/basis result alone establishes robustness to conformers. Compare the same charge, atom balance and proton arrangement. Only then pursue a transition-state/IRC comparison if it addresses the remaining question.

From each species directory, run `/full/path/to/orca job.inp > job.out` using a shell and an existing [licensed ORCA installation](https://www.faccts.de/docs/orca/6.1/tutorials/first_steps/install.html). Start with the `tz_grid3` four product terms for one ranking; don't launch everything at once on the small VM. A converged energy is not a barrier. Run `python read_s4_results.py decks` from the bundle root to build `decks/results.json`. It rejects absent/unconverged runs, verifies the input hash, and does not subtract energies from different profiles or ORCA versions.

The [ORCA basis-set reference](https://www.faccts.de/docs/orca/6.1/manual/contents/essentialelements/basisset.html) documents the diffuse triple- and quadruple-zeta choices. To regenerate the decks, extract the published polysulfide reproduction bundle and pass that directory to `python build_s4_decks.py INPUT_BUNDLE decks`.
