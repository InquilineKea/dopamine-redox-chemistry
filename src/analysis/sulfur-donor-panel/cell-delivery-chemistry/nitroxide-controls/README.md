# Matched radical controls: TEMPOL, Trolox and DEPMPO

| Balanced branch | Electronic ΔE (kcal/mol) |
|---|---:|
| TEMPOL + dopamine semiquinone + formic acid → oxoammonium + dopamine + formate | +14.95 |
| TEMPOL + dopamine semiquinone → TEMPOL-H + dopamine-o-quinone | +5.17 |
| TEMPOL-H + dopamine semiquinone → TEMPOL + dopamine | −14.73 |
| Ascorbate + TEMPOL → ascorbyl radical anion + TEMPOL-H | +1.06 |
| Trolox carboxylate H donation → dopamine recovered | −9.06 |
| Trolox carboxylate H donation → leukoaminochrome recovered | +0.11 |
| DEPMPO + HO₂• → DEPMPO–OOH adduct A/B | −23.62 / −21.29 |

Formate is an explicit reference, not a physiological pH model. TEMPOL radical and the reduced hydroxylamine are distinct species. Adding the TEMPOL-H and ascorbate-regeneration rows gives the same net endpoint as direct ascorbate transfer; a shuttle can change kinetics but not that net endpoint. The regeneration energy is near zero at this numerical level; do not infer it is infeasible. The archived April xTB TEMPOL addition screen used dopamine-o-quinone, not the semiquinone. C10 was nonbonded (~3.09 Å in both reported IRC endpoints); C11 had multiple imaginary modes. No validated addition pathway or use of those energies in this comparison; the exact xTB variant and resources were not recorded in the recovered summary.

Trolox transfers radical character to its own phenoxyl state; a near-zero result does not establish a preference. The DEPMPO benchmark tests **neutral hydroperoxyl**, not superoxide anion and not a dopamine radical. Its adduct retains spin; the reaction energy does not prove EPR detectability or rate. [Species-resolved dopamine oxidation precedent](https://pubmed.ncbi.nlm.nih.gov/35058005/). Parent dopamine and ascorbate both confound TEMPOL EPR loss; require dopamine/quinone product checks rather than reporter disappearance alone. [Dopamine control](https://doi.org/10.1021/acsabm.4c01737), [ascorbate control](https://pubmed.ncbi.nlm.nih.gov/15763967/).

Nine new converged endpoints with RDKit ETKDGv3 seeds and best among the first two accepted GFN2-xTB/ALPB-water geometry relaxations (where available); exact connectivity checked. PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water, XC grid level 0 (2,792–30,760 points), 1 CPU thread per job, up to 3 simultaneous, 760 MB configured, 682 MiB max observed peak RSS, 0.7–320.2 seconds per endpoint including geometry preparation. No ΔG, rates, exposure or biological protection inferred. See [geometry, scripts and raw results](evidence.json) and the preceding [ascorbyl study](../ascorbyl-second-step/README.md).
