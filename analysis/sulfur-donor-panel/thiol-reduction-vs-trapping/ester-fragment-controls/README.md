# Thiol ester and peptide-fragment controls: interim electronic endpoints

**NAC and NACET favor H donation to the modeled dopamine semiquinone, but not to the modeled cyclic leukoaminochrome-o-semiquinone.** In these selected microstates and geometries, esterification does not reverse either sign. This is not a comparison of cellular uptake or antioxidant efficacy.

| Donor (net charge) | Dopamine SQ ΔE (kcal/mol) | Cyclic leukoaminochrome SQ ΔE (kcal/mol) | Status |
|---|---:|---:|---|
| NAC (−1) | −6.38 | +2.79 | Both donor states converged |
| NACET (0) | −5.23 | +3.94 | Both donor states converged |
| Cysteinylglycine (0) | — | — | Thiyl SCF did not converge; excluded |
| γ-Glutamylcysteine (−1) | — | — | Donor converged; radical not yet accepted |
| Glutathione glycine-carboxyl monoethyl ester (0) | — | — | Incomplete |
| Glutathione (−1) | — | — | Incomplete |

Reaction: RSH + SQ· → RS· + reduced catechol. Atom counts, total charge, and geometry hashes checked; comparing these two donor species is not an ester hydrolysis cycle. These are fixed-geometry electronic energies of separated species, not free energies, barriers, rate constants, GST-assisted conjugation, or products of further sulfur-radical chemistry.

**Model and compute:** PySCF 2.14.0 PBE/6-31+G, DF-J (def2-universal-jfit), ddCOSMO water, XC grid 0. Geometry: ETKDGv3 → GFN2-xTB/ALPB water, lowest of the retained seeds (at most two graph-preserving relaxations); not an exhaustive conformer search. One thread and 760 MB configured per donor job. The four NAC/NACET states used 15,720–21,608 actual XC grid points; measured process peak RSS 452–541 MiB and wall times 67–160 s, including conformer prep. See [evidence.json](evidence.json) for per-state metrics, starting structures, scripts, and the frozen reference energies and geometries. Recover each JSON value into the file named by its key, preserving the relative folder layout, then run `python peptide/summarize.py` with ASE installed.
