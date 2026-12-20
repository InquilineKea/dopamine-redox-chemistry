# Thiol trapping and dithiol reduction are different tests

**New:** [GSH/GSSH and NAC/NACET aminochrome adduct-fate panel](../aminochrome-adduct-fate/README.md), including both sulfur protonation states, two phenolate sites, and distinct reoxidation controls.

**New matched comparison:** [Intact aminochrome versus cyclic radical repair](../aminochrome-radical-fork/README.md). Direct C4 trapping is separate from the first H equivalent, electron-only transfer, and a second reduction step.

**Completed:** a local, enzyme-free electronic endpoint panel for cysteine, NAC, GSH, and dihydrolipoate. **Staged:** matching ORCA DFT inputs; no new ORCA energies for this panel. No wet-lab experiments or cell-protection claims.

## Electronic endpoint contrasts

All values below use **xTB 6.8.0, GFN2-xTB/ALPB water, default xTB numerical quadrature (no DFT grid), loose optimization, one compute thread**. RDKit ETKDGv3 generated candidate structures for cysteine and NAC products. Common dopamine metabolites and archived GSH/DHLA structures were reoptimized at the same model. Charge, formulas, and mapped connectivity were checked; individual peak RAM was not measured. Electronic differences are in kcal/mol and omit entropy, kinetics, and biological context.

| Endpoint | Cysteine | NAC | GSH |
|---|---:|---:|---:|
| Open-chain dopamine-o-quinone, 5-S conjugate | −55.81 | −57.11 | not tested |
| Aminochrome, C4 conjugate with incoming thiol form | −37.62 | −37.80 | −37.93 |
| Open-chain adduct oxidation exchange against dopamine-o-quinone | −11.94 | −6.56 | not tested |

**The initial trap energies do not meaningfully separate the three thiols at this model.** The two modeled 5-S adducts can participate in a later oxidation exchange: reduced adduct + a second dopamine-o-quinone → oxidized adduct + dopamine. Lowest sampled states favor the oxidized cysteinyl adduct more than the NAC adduct, but the unweighted ranges across sampled conformer combinations **both cross zero** (Cys −18.90 to +0.71; NAC −18.85 to +2.12). This is a target for better DFT and conformer coverage, not proof of comparative toxicity or durability.

Amino­chrome/GSH oxidation exchange in this model uses a second aminochrome as acceptor, not the oxidants in the GSTM2‑2 experiment. Do not claim a conflict with experimentally observed adduct stability from this model. [GSTM2‑2 experimental positive control](https://pubmed.ncbi.nlm.nih.gov/9038184/) · [Cysteine capture of dopamine quinone](https://pubmed.ncbi.nlm.nih.gov/7909337/).

**Dihydrolipoate is a separate branch.** The same xTB model gives −44.86 for net two-H reduction of aminochrome to leukoaminochrome and −64.19 for dopamine-o-quinone to dopamine, with lipoate as sulfur product. Earlier **PBE/6-31+G/DF-J/ddCOSMO water, grid level 0** electronic endpoints were −5.24 and −29.53 respectively. Agreement on these signs is encouraging only for these fixed microstates; the large magnitude differences rule out using xTB values as quantitative biochemical driving forces. Neither model claims which chemistry is faster or what happens to the catechol afterward. The cystine/cysteine couple, GSSG/GSH couple, NAC disulfide and lipoate/DHLA have not been measured or ranked as absolute aqueous redox potentials here.

## Next DFT check

The staged 23 unique ORCA inputs use **ωB97M-V/def2-SVP/RIJCOSX/CPCM water/DEFGRID2/TightSCF, one process, 750 MB per-process MaxCore set**, at the selected frozen xTB geometries. Complete coherent small reaction groups before extending the matrix. Priority is the Cys/NAC adduct oxidation pair and the DHLA aminochrome net reduction check. Work disk was near its guard; those new DFT jobs were not launched. Inputs exclude GSTM2-2; its known enzyme-catalyzed conjugation is an experimental comparator, not an enzyme-free calculation result.
