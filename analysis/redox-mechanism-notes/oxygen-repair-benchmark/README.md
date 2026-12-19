# Oxygen versus repair: first checkpoint

**Bare superoxide failed an internal orbital-stability test.** PySCF converged both O2 states at their GFN2-xTB/ALPB-water starting geometries, and triplet O2 passed internal stability, but the doublet O2 radical anion did not (even though ⟨S²⟩ was 0.75291). Therefore **no superoxide-dependent driving force, reorganization energy, or rate** is admitted from these endpoints. A three-water cluster is being tested separately, including stability-followed starting orbitals. A finite solvent cluster cannot just be substituted into a bare-fragment energy cycle without balancing water.

Electronic pilot: PySCF 2.14.0, PBE/def2-SVPD, DF-J/def2-universal-jfit, ddCOSMO water, XC grid level 1 (10,360 points for the rejected superoxide endpoint), one CPU thread, 800 MB configured; rejected calculation 3.99 s, 165 MiB process peak. Geometry distortion costs for dopamine-o-quinone and aminochrome will be separated from solvent reorganization and are not a Marcus activation barrier.

**Checkpoint restore test passed** for a separate H₂ smoke test at PBE/def2-SVPD/DF-J/ddCOSMO water grid 1. The orbital data was saved outside the VM, read back byte-for-byte, and loaded in a fresh Python process. That process reproduced the energy within 4.44×10⁻¹⁶ Eh and evaluated a nuclear gradient without repeating SCF. This demonstrates the transfer mechanism at small scale, not a recovered modafinil wavefunction or a guarantee about every future long job. [Public test script, inputs, and oxygen outputs](initial-checkpoint.json).

## Matched vertical electron-attachment pilot

At the respective **neutral xTB-relaxed geometry**, the PBE electronic energy gained on adding one electron is:

| Quinone | Energy gain (eV) | Anion ⟨S²⟩ | Actual XC grid points | Wall time neutral/anion (s) | Peak process RSS (MiB) |
|---|---:|---:|---:|---:|---:|
| Dopamine-o-quinone (DAQ) | 4.024 | 0.75178 | 79,168 | 229 / 229 | 823 |
| Aminochrome (AC) | 3.273 | 0.75239 | 74,224 | 194 / 212 | 811 |
| 1,4-Benzoquinone (BQ) | 3.905 | 0.75179 | 51,328 | 44 / 56 | 623 |

PySCF 2.14.0 PBE/def2-SVPD, DF-J/def2-universal-jfit, ddCOSMO water, XC grid 1, one thread and 800 MB configured per point. Convergence, spin and input hashes verified; internal orbital stability was **not tested for these quinone points**. Polarization is relaxed by the equilibrium continuum at each charge; 'vertical' refers to fixed **solute nuclear geometry**, not frozen solvent polarization. DAQ gains ~0.75 eV more than AC in this restricted comparison. Same-nuclei anions, not protonated HAT radicals; no absolute electrode reference, pH population, reorganization energy, oxygen competition rate, or validated AC or DAQ radical mechanism follows. See [inputs, scripts, and raw point records](quinone-vertical-evidence.json).

## Benzoquinone four-point control

All four states converge and pass atom, geometry-hash and spin gates. On the xTB-relaxed reference geometries, charge-matched electron-attachment energy gain is **4.172 eV** versus **3.905 eV** at the neutral geometry. Evaluating the neutral on the anion geometry costs **3.51 kcal/mol**; evaluating the anion on the neutral geometry costs **6.16 kcal/mol**. Each uses the same PBE/def2-SVPD, DF-J/ddCOSMO water, XC grid 1 (51,328 points), one thread, and 800 MB configured; 44–56 s per point, up to 623 MiB peak process RSS. These are solute-geometry distortion estimates on xTB geometries with equilibrium continuum, not a full Marcus reorganization or ET barrier. [Four-point data and geometry hashes](benzoquinone-fourpoint.json). Still no accepted oxygen-dependent driving force.
