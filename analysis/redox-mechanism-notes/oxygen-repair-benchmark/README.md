# Oxygen versus repair: first checkpoint

**Bare superoxide failed an internal orbital-stability test.** PySCF converged both O2 states at their GFN2-xTB/ALPB-water starting geometries, and triplet O2 passed internal stability, but the doublet O2 radical anion did not (even though ⟨S²⟩ was 0.75291). Therefore **no superoxide-dependent driving force, reorganization energy, or rate** is admitted from these endpoints. The separately evaluated three-water cluster passes the internal stability tests (see below). A finite solvent cluster cannot just be substituted into a bare-fragment energy cycle without balancing water.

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

## Three-water oxygen comparator cleared the internal stability gate

Both charge-matched O₂·(H₂O)₃ states passed internal orbital stability. The relaxed-geometry anion is a clean doublet (⟨S²⟩ = 0.75265), with **98.8% of the net Mulliken spin** on the two O₂ atoms (98.5% by Löwdin); this is not a water-centered electron. O–O distance increases from **1.217 to 1.328 Å** between the two independently selected xTB geometries.

| Three-water cluster diagnostic | Result |
|---|---:|
| Electronic attachment gain at neutral geometry | 2.342 eV |
| Electronic attachment gain between charge-matched xTB geometries | 4.670 eV |
| Neutral evaluated on the anion geometry, relative to neutral reference | +6.03 kcal/mol |
| Anion evaluated on the neutral geometry, relative to anion reference | +53.67 kcal/mol |

PySCF 2.14.0 **PBE/def2-SVPD**, DF-J/def2-universal-jfit, ddCOSMO water, XC grid 1 (40,736 XC points for each state), one CPU thread and 800 MB configured. The charge-matched anion stability calculation took 379.2 s and peaked at 443 MiB process RSS. Geometry: GFN2-xTB/ALPB water, a single three-water arrangement started and relaxed independently by charge. These electronic distortion costs include local water-shell motion and equilibrium continuum response. They are not a bulk solvent reorganization energy, a Marcus barrier, a redox potential, or a rate. Bare superoxide still fails the earlier gate. Do not equate the cluster result with free oxygen in solution or use unequal water counts in any subsequent energy cycle. [All four records, geometry hashes, and population code](hydrated-oxygen-evidence.json).

## Water-balanced electronic endpoint cycles

All four quinone points now pass convergence, spin and geometry-hash checks. For each quinone Q, the standardized comparison here is **Q·⁻ + O₂·(H₂O)₃ → Q + [O₂·(H₂O)₃]·⁻**, on separated fragment geometries. Both sides contain three waters, net charge −1, the same atom counts, and one doublet fragment. There is no explicit donor–acceptor pair geometry, counterion, or protonation equilibrium. Water is modeled explicitly only on oxygen; this isolated arrangement is not a solvent ensemble.

| Q | Attachment gain on charge-matched xTB geometries, eV | Neutral / anion solute distortion, kcal/mol | Electronic exchange ΔE, kcal/mol |
|---|---:|---:|---:|
| Dopamine-o-quinone | 4.227 | 4.35 / 4.70 | −10.20 |
| Aminochrome | 3.507 | 6.48 / 5.39 | −26.80 |
| 1,4-Benzoquinone | 4.172 | 3.51 / 6.16 | −11.48 |

**The ordering is the better-controlled result:** within these specified charge states, aminochrome radical anion gives up the electron 16.60 kcal/mol more favorably than the DAQ radical anion; the oxygen-cluster term cancels in that contrast. This result still depends on the quinone geometries, electronic states, functional, and equilibrium continuum. Do not equate it with H donation to a neutral cyclic semiquinone or take it as a rate or as proof of redox cycling in cells. Absolute endpoint signs are conditional on this hydrated reference and are not interchangeable with bare O₂. The 53.67 kcal/mol cluster distortion is not a bulk reorganization energy; no solvent dynamical ensemble or electronic coupling was computed.

PySCF 2.14.0, PBE/def2-SVPD, DF-J/def2-universal-jfit, ddCOSMO water, XC grid 1, GFN2-xTB/ALPB-water geometries, one CPU thread per point and 800 MB configured. DAQ/AC/BQ use 79,168/74,224/51,328 points; O₂-water cluster 40,736. Across the quinone points, measured process peaks 611–824 MiB and wall times 44–229 s per point; some restarted from same-geometry orbital guesses (not total elapsed campaign time). Internal orbital stability was checked for the charge-matched hydrated oxygen pair, not all quinone wavefunctions. [Scripts and the complete matched data](matched-cluster-cycles.json).
