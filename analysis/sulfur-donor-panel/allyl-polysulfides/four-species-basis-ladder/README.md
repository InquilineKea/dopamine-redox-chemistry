# Four-species basis and correlation ladder

**Diallyl tetrasulfide, cysteine-thiolate substitution: contrast between the two product pairs.** Shared reactants cancel, so each stage needs exactly four species:

| Side | Neutral substituted product | Leaving-group ion |
|---|---|---|
| Terminal sulfur | AA_Cys2 | AA_tail3 |
| Carbon | AA_Cys1 | AA_tail4 |

Compute ΔE = E(AA_Cys1) + E(AA_tail4) − E(AA_Cys2) − E(AA_tail3). Charge is −1 on either side and the elemental counts match. Positive means lower-energy terminal-sulfur products. This balanced comparison is not the absolute free energy of either substitution reaction, a barrier, or proof of a dominant reaction pathway.

## Numerical ladder

1. **Baseline verified: +1.9781 kcal/mol.** PySCF COACH + VV10 + ATM-only D4 / 6‑31+G / ddCOSMO water, frozen xTB structures. Archive the four raw results. The CPU calculations were performed in a shared batch, not under controlled timing conditions.
2. **Change only basis:** COACH / def2‑TZVPD, same four frozen geometries, same restricted density-fitting, same grid profiles, same ddCOSMO (ε = 78.3553, Lebedev order 17, lmax 6), same SCF threshold (2e‑8 Eh), same D4 parameters. Each accepted point includes runtime, peak host RSS and orbital count. Do not infer a basis effect until all four converge. Separately test finer quadrature with the same basis if the sign is near zero or unexpectedly sensitive.
3. **Independent long-range hybrid:** ωB97X‑D4 / def2‑TZVPD, same geometries, solvent and 30×110 XC grid. Resolve the PySCF naming ambiguity explicitly: use ωB97X‑V exchange/correlation terms with **VV10 disabled**, adding the DFT‑D4 `wb97x` parameters. Do not combine its D4 with VV10. COACH uses VV10 plus *only* the ATM D4 term; the two models differ in more than exact exchange.
4. **Relax the four species** at one well-defined triple-zeta method. Recheck connectivity, proton placements, and the actual radical/charge state, if applicable. Retain multiple validated minima if accessible. No explicit water clusters or transition-state searches in this ladder.
5. **Full Hessians** at the matching optimized level: verify minima, report any unstable modes, and assess low-frequency entropy sensitivity. These four species are modeled as closed-shell singlets, so spin contamination is not a good discriminator for this benchmark.
6. **Independent correlation check:** basis- and reference-controlled CCSD(T) or clearly labeled DLPNO‑CCSD(T) single points. Check diffuse basis convergence, reference stability, PNO/triples settings if local, and whether the chosen correlated calculation is in the gas or continuum. Do not call DLPNO and canonical results interchangeable or compare gas and aqueous totals directly.
7. **Composite aqueous free energy:** e.g. take matched continuum DFT electronic plus thermal free energies on validated minima and add the gas-phase correlated-minus-DFT electronic correction at those geometries. Do not apply a gas correction twice or append a second continuum term to an already solvated energy. Document standard states, temperature, low-frequency treatment, conformer ensemble and protonation assumptions. Two species are compared on either side, but individual channels relative to separated reactants are not being modeled here.

## CPU/GPU parity checklist

The [GPU4PySCF changelog](https://github.com/pyscf/gpu4pyscf/blob/master/CHANGELOG) lists COACH with VV10 and ATM-only D4. That is evidence of implementation support, not evidence that Rowan exposes the method. First reproduce accepted same-geometry energies and SCF thresholds with identical XC, basis, auxiliary basis, density-fitting mode, grids, continuum/cavity, initial orbitals, dispersion and precision. If CPU/GPU use different implementations, report an interoperability comparison first. Collect per-species idle-host wall time (repeat and report median/range), SCF cycles, peak RSS and GPU VRAM, GPU driver/device and software commit. Report end-to-end and SCF-only timings separately. No paid GPU job was submitted.

Reproduce with the four matching archive inputs and their hashes, PySCF 2.14.0, dftd4, Basis Set Exchange, and CPU COACH at `b9fbd8e5f2b34237e93e8581308f07a2b0927b7a`. From the extracted four-species bundle root set `PYTHONPATH` to the installed COACH repository for COACH, set OpenMP/BLAS thread counts to 1, and run `python basis_ladder/run_basis.py MODEL TAG def2-TZVPD`. Use the same name tag from the table and `COACH` or `wb97x-d4` as MODEL. Then run `python basis_ladder/collect.py`. Raw accepted observations are in the archive; missing numerical results are not zero.
