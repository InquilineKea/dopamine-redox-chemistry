# Does ascorbyl give dopamine semiquinone a second reduction?

Separately relaxed endpoints; energies in kcal/mol. All formula and charge balances were verified computationally.

| Model reaction | ΔE |
|---|---:|
| Dopamine semiquinone + ascorbyl radical anion + formic acid → dopamine + unhydrated DHA + formate | +8.41 |
| Dopamine semiquinone + ascorbyl radical anion → dopamine-o-quinone + ascorbate | +4.10 |
| 2 dopamine semiquinone → dopamine + dopamine-o-quinone | −9.57 |
| First product branch relative to the second, with the same formic acid/formate reference | +4.31 |

The +4.10 branch is the opposite direction of **radical-to-radical redox handoff**, not the literal reverse of the proton-buffered branch (which is −8.41 by arithmetic). Formic acid is only a defined proton reference, not a pH 7 solution model. DHA is the unhydrated monocycle; the major aqueous species can be the bicyclic hydrate [by NMR](https://pubmed.ncbi.nlm.nih.gov/10993151/). The screen omits DHA hydration, pH populations, explicit water, spin-dependent encounter surfaces, kinetics, and subsequent consumption of dopamine quinone. Do not infer which route dominates in solution or biology.

PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water, XC grid level 0, on GFN2-xTB/ALPB-water geometries. Four new endpoints converged, one CPU thread and 650 MB configured per job, max 437.2 MiB observed RSS, 3,880–17,504 XC points, 1.4–66.0 seconds per endpoint including xTB. [New inputs and outputs](evidence.json); [ascorbate reference](../standard-controls/README.md).
