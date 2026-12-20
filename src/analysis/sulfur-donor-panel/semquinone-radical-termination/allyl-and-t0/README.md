# Allyl sulfur capture and coupled-cluster feasibility

## Allyl sulfur capture is a distinct test

The archived GFN2-xTB/ALPB-water screen contains 12 C4 aminochrome-addition endpoints: allyl or n-propyl thiolate chains of length S₁–S₃, with O5 or O6 phenolate products. These are **not** intact diallyl tetrasulfide or proven detoxification pathways. The incoming sulfur chain and microstate are explicit. The [source table](archived_xtb_c4_capture.csv) preserves the original electronic differences, including both phenolates.

A new matched ORCA screen checks the same product for two atom- and charge-balanced starting pairs:

1. **Neutral aminochrome + allyl sulfur-chain anion → a C4 phenolate conjugate.**
2. **Aminochrome radical anion + neutral allyl sulfur radical → the same phenolate conjugate.** The two radical geometries here are the archived closed-shell charge-state geometries with their electronic state changed. That is a **vertical-geometry diagnostic**, not the relaxed neutral leukoaminochrome-o-semiquinone and not a kinetic proof of radical trapping.

The input builder checks every formula and charge. The first ORCA pass uses single-thread **ωB97M-V/def2-SVP, RIJCOSX/def2/J, CPCM water, DEFGRID2**, at frozen geometries, beginning with S₂/O5. Do not mix these SVP energies with the older def2-TZVPD RSS or S₄ runs. No implication about biological detoxification is made.

## DLPNO-CCSD(T0) pilot

The intended comparison is the neutral C4 cysteine-persulfide conjugate versus separate aminochrome + cysteine persulfide. The two identical radical reactants cancel. The first electronic-structure feasibility pilot used only closed-shell aminochrome, with **ORCA 6.1.1 DLPNO-CCSD(T) (semicanonical triples/T0), TightPNO, def2-SVP/AutoAux, gas, one process**, on the archived PBE-study geometry. It is not an aqueous result or a complete gap.

**Outcome:** The disk watchdog stopped the calculation at initial local-MP2 amplitudes after about **73 seconds**. The lowest observed free disk was **1,113 MiB**, while available RAM still exceeded **6,900 MiB**. The stopped job had about **736 MiB** on disk, mostly regenerable temporary files. No final DLPNO energy was accepted; the study did not show how much disk a completed conjugate calculation needs. The inputs and watchdog record are retained. Rerun on a roomier drive; use matched gas DFT and gas coupled-cluster only as an electronic anchor, then add a separately documented aqueous correction rather than labeling it an aqueous benchmark.
