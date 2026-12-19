# Low-disk ORCA DFT pass

**One additional serial lane**, gated behind the five pre-existing allyl S₂ pilot jobs; do not start this launcher twice. The run list contains 60 distinct additional fixed-geometry jobs spanning allyl and propyl C4 capture, competing sulfur donors/radicals for both semiquinones, and the methyl- and cysteine-thiolate S₄ endpoint comparison. Prioritize complete balanced product or reaction sets over isolated total energies.

Model: **ORCA 6.1.1 / ωB97M‑V / def2‑SVP / RIJCOSX (def2/J) / CPCM water / DEFGRID2**, one ORCA process with `%maxcore 750`. This is a lower-cost check, not a substitute for the separate **def2‑TZVPD/DEFGRID3** dataset. Compare only atom- and charge-balanced outputs from the same profile. The allyl radical-anion comparisons use vertical geometries; they do not describe neutral semiquinone trapping.

The watchdog checks available disk and memory every second and sends a process-group stop if disk falls below **1200 MiB**, available RAM below **1800 MiB**, or a single job exceeds **420 s**. These are guard thresholds, not a guarantee against an abrupt spike. Keep inputs, outputs, version, energies and status; remove only this lane's temporary files after each job exits. No coupled cluster, Hessians, conformer search, geometry optimization or paid compute in this pass.

At queue creation, the aminochrome SVP pilot point converged normally in **134 s**. Other projects were active, so this is not a fair hardware benchmark. Longer cases can hit the cap; the serial queue can take hours. A stopped or blank result is not zero.
