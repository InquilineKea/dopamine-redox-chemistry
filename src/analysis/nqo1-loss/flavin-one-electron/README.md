# Individual one-electron steps: lumiflavin–aminochrome solution models

**Result:** a first electron without a proton handoff is uphill in both models. Transfer of an electron *with* a proton is much more sensitive to the flavin microstate, acceptor oxygen, and model. These are isolated-solute endpoint energies, not an NQO1 mechanism or measured potential.

Flavin surrogate: [lumiflavin, PubChem CID 66184](https://pubchem.ncbi.nlm.nih.gov/compound/66184), using the N5 semiquinone and N1/N5 hydroquinone microstates documented in [Kılıç and Ensing](https://doi.org/10.1039/C4CP01450B). It omits the adenine dinucleotide tail, protein, salt and explicit water. Aminochrome and leukoaminochrome starts are archived project geometries. O0 and O7 are zero-based oxygen indices in `lac_source.xyz`, not biochemical numbering.

### What the steps mean

- **1e first (neutral flavin):** LFH₂ + AC → LFH₂•⁺ + AC•⁻. Step 2 balances the remaining electron and both protons to LF + LAC. These are separated ions, not a contact radical pair; no solvent-cage contribution was estimated.
- **1e + 1H first (neutral flavin):** LFH₂ + AC → LFH• + ACH•; then LFH• + ACH• → LF + LAC, a second electron/proton equivalent. O0 and O7 give different neutral cyclic radicals.
- **1e + 1H first (anionic flavin):** LFH⁻ + AC → LF•⁻ + ACH•; then LF•⁻ + ACH• → LF + LAC⁻, a bare electron step with the first proton retained on the chosen oxygen. The two final LAC⁻ microstates differ.

### Relaxed ΔE (kcal/mol)

| Flavin start | Route | Model | First | Second | Net |
|---|---|---|---:|---:|---:|
| Neutral hydroquinone | proton at O0 | GFN2-xTB | -12.19 | -9.27 | -21.47 |
| Neutral hydroquinone | proton at O7 | GFN2-xTB | -3.00 | -18.47 | -21.47 |
| Neutral hydroquinone | initial pure ET | GFN2-xTB | +18.46 | -39.92 | -21.47 |
| Neutral hydroquinone | proton at O0 | GFN1-xTB | +0.49 | -12.26 | -11.76 |
| Neutral hydroquinone | proton at O7 | GFN1-xTB | +6.84 | -18.60 | -11.76 |
| Neutral hydroquinone | initial pure ET | GFN1-xTB | +29.87 | -41.63 | -11.76 |
| Anionic hydroquinone | anion O0 PCET then ET | GFN2-xTB | -2.55 | +1.70 | -0.84 |
| Anionic hydroquinone | anion O7 PCET then ET | GFN2-xTB | +6.64 | -1.89 | +4.75 |
| Anionic hydroquinone | anion O0 PCET then ET | GFN1-xTB | +3.02 | -0.41 | +2.61 |
| Anionic hydroquinone | anion O7 PCET then ET | GFN1-xTB | +9.36 | -4.76 | +4.60 |

**Model metadata:** ASE 3.30.0/tblite 0.8.0, GFN2-xTB and GFN1-xTB, ALPB water, default numerical quadrature (accuracy 0.15), spin-polarized doublets, one CPU thread per run, no explicit memory cap. Relaxation target 0.06 eV/Å with connectivity and hydrogen-attachment checks; no frequencies, spin-purity diagnostic, thermal/pH free-energy correction, activation barrier, or coupling calculation. Neutral hydroquinone/GFN2-xTB: 6.4 s, 123.7 MiB peak; Neutral hydroquinone/GFN1-xTB: 8.3 s, 125.8 MiB peak; Anionic hydroquinone/GFN2-xTB: 5.6 s, 123.1 MiB peak; Anionic hydroquinone/GFN1-xTB: 6.6 s, 125.5 MiB peak.

**Decision:** split the pure-electron and proton-coupled hypotheses. The first pure ET is +18.46 to +29.87 kcal/mol, but the proton-coupled first step changes sign across models and microstates. The strongly downhill neutral-flavin net is not consistent with the near-thermoneutral cross-study pocket proxy, and is not a substitute for it. Do not transfer the numeric split or its sign to human enzyme-bound FAD.

[Inputs, relaxed XYZ, and scripts](inputs-and-scripts.json) · [Full energy and numerical diagnostics, including frozen comparisons](semiempirical-results.json). 


**Hybrid follow-up: no validated comparison.** The fixed-geometry run did not leave recoverable output in the cloud workspace at the final check. The intended model was PBE0/6-31+G, RI-JK (def2-universal-jkfit), ddCOSMO water, XC grid 0, on the GFN2-xTB geometries; one thread and 660 MB configured per point, with a 105 s per-point limit. Actual runtime, peak RAM, and XC point counts are unavailable. No SCF iteration or restart energy was used. The sign of the first proton-coupled step remains model-dependent in the available xTB data. See [hybrid audit status](hybrid-results.json).
