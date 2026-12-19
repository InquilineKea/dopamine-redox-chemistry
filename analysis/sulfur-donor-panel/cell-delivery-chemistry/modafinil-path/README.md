# Modafinil: the proposed pathway is carbon H transfer, not sulfur-radical recombination

`modafinil(C–H) + dopamine semiquinone → modafinil(C•) + dopamine`.

The preferred sampled site in the preliminary screen is the benzhydryl carbon between the phenyl rings and attached to sulfoxide sulfur. The same position was examined in modafinil sulfone, as was an amide-adjacent C–H site in both molecules. The donor product in the benzhydryl route is a **carbon-centered** radical by construction, distinct from an allyl perthiyl radical. Species were modeled as neutral as specified by the archive; no stereospecific cellular pharmacology is inferred from achiral-water isolated endpoints.

| Donor at benzhydryl site | Dopamine semiquinone | Leukoaminochrome semiquinone |
|---|---:|---:|
| Modafinil | −3.45 | +3.17 |
| Modafinil sulfone | −1.98 | +4.64 |

Electronic kcal/mol, **tblite 0.8.0 spin-polarized GFN2-xTB/ALPB water**, default xTB quadrature, one requested CPU thread, selected archived conformers. These small endpoint differences are not robust thermodynamics. An exploratory doublet O2-addition structure for the modafinil-derived radical was also found at that xTB level. Oxygen addition retains an unpaired electron, rather than proving chain termination.

**DFT validation:** recovered the hashed modafinil and benzhydryl radical geometries and reran both at **PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water, XC grid level 0, one thread, 760 MB configured**. Both hit the new 220-second cap with no accepted energy. No DFT reaction difference, barrier or IRC is available for this route. Do not combine xTB terms with DFT target energies or infer an antioxidant role or neuroprotection from these calculations.

[Original endpoint panel](../README.md) · [Radical-fate calculations](../RADICAL_FATE.md) · [Restart inputs and log](modafinil-evidence.json).
