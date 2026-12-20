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

## Hydration changes the electronic endpoint sign

NMR supports [C2-hydrated bicyclic DHA in water](https://pubmed.ncbi.nlm.nih.gov/10993151/). We built two candidate C2 configurations with C6–O closure onto C3, checked the full connectivity after xTB optimization and verified retention of the original two stereocenters. Both converged; they were not individually assigned to experimentally observed populations. Add an explicit H₂O to the reactant side and use DHA·H₂O on the product side. Relative to monocyclic DHA + H₂O, the electronic hydration energies are **−13.46** and **−17.51 kcal/mol**. In the same formic acid/formate referenced cycle the net electronic energy becomes **−5.05** and **−9.09 kcal/mol**, respectively, versus +8.41 with dry DHA. This does not show how fast DHA hydration or the initial transfer occurs, nor establish solution Gibbs energies, pH-dependent flux, or protection.

Same PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water, XC grid level 0, GFN2-xTB/ALPB-water geometry optimizations. One thread/job, 650 MB configured, max 479.7 MiB observed RSS; 19,080 grid points per hydrate (2,328 for water); 78.0–78.5 s per hydrate including xTB (0.44 s for water). [Geometry, inputs and logs](hydration-evidence.json).

## Other controls to distinguish mechanisms

- [TEMPOL and related cyclic nitroxides](https://pubmed.ncbi.nlm.nih.gov/12526680/) are persistent radicals with nitroxide/oxoammonium/hydroxylamine chemistry. Test both dopamine-repair and quinone-forming branches, plus an oxygen control; nitroxide EPR signal loss need not indicate dopamine repair. Direct quenching of dopamine semiquinone by TEMPOL remains untested here.
- [Trolox](https://pubmed.ncbi.nlm.nih.gov/4005285/) is a chain-breaking phenolic **peroxyl** control, not an established dopamine-semiquinone positive control.
- [DEPMPO versus DMPO](https://www.sciencedirect.com/science/article/pii/S0003269797920674): nitrone spin traps yield a radical adduct for EPR, answering a detection question, not proving terminal quenching. Use a parallel assay without trap to measure dopamine and quinone products. Do not assign a generic oxygen-radical adduct to dopamine semiquinone.
