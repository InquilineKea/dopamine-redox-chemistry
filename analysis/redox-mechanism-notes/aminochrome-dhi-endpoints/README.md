# Aminochrome and 5,6-dihydroxyindole: endpoint pilot

The lowest sampled 5,6-dihydroxyindole (DHI) geometry lies **27.92 kcal/mol below aminochrome** in GFN2-xTB/ALPB water. Both neutral closed-shell models have the same formula, C₈H₇NO₂. The sampled DHI geometries put its endpoint 25.02–27.92 kcal/mol below the single aminochrome seed. All six ETKDG starts relaxed within the geometry/force gate; these are starts, not necessarily six distinct minima.

| Method and geometry | Solvent and grid | Configured load | Measured process RSS | Electronic ΔE, DHI − aminochrome |
|---|---|---|---:|---:|
| GFN2-xTB via tblite 0.8.0; independent LBFGS relaxation, topology gate, max force ≤0.025 eV/Å | ALPB water; default quadrature, actual point count not recorded | 1 CPU thread; memory cap not configured | 119.2 MiB | −27.92 kcal/mol |

This supplies **only the two ends**. It is not evidence that aminochrome rearranges directly, rapidly, or through the proposed quinone-methide tautomer. It does not supply a saddle, neither rate nor free energy, and does not compare aminochrome to **leukoaminochrome** (a different redox state and formula). The polarized-basis DFT check is below; quinone-methide/solvent-relay paths remain separate.

[Reproduction bundle](evidence.json): recover the values into files with the indicated relative paths, then run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python dhi/pilot.py prep` from the restored parent with NumPy, ASE, RDKit and tblite installed. Use `python dhi/pilot.py AC` and `python dhi/pilot.py DHI` for the separate PySCF single points. Record the actual emitted model and grid, and never mix xTB and DFT total energies in one difference.

## Polarized-basis DFT check

Both electronic energies converged at **PBE/def2-SVPD, DF-J/ddCOSMO water, PySCF 2.14.0, XC grid 1 (74,224 points each)** on their respective GFN2-xTB/ALPB-water relaxed geometries. One CPU thread and 800 MB configured per point; measured RSS 806–809 MiB, SCF wall times 111 s (DHI) and 194 s (aminochrome). The matched electronic difference is **−13.04 kcal/mol** versus −27.92 from xTB: the sign survives, while the size drops by 14.87 kcal/mol. The aminochrome DFT energy was reused from the oxygen pilot at its neutral xTB geometry (maximum Cartesian component difference from the xTB endpoint here: 0.00030 Å). [Raw point records and exact geometries](pbe-evidence.json). No transition state, rate, free energy, or intervening tautomer was resolved.
