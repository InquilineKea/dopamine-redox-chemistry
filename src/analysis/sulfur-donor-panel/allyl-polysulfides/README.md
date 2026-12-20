# Allyl versus saturated polysulfides

> **Start with the [five-model comparison](model-comparison/README.md).** All four DFT methods reverse xTB's diallyl S₄ methylthiolate endpoint ranking; propyl S₄ is model-sensitive. The tables below preserve the original xTB/PBE screen and its conformer audit. The new comparison is a matched fixed-geometry rescore, not a replacement for that audit.

I separately varied the terminal carbon scaffold (allyl versus n-propyl), the sulfur chain length, and the incoming thiolate. Allyl means the double bond is one carbon away from sulfur: S–CH₂–CH=CH₂. This is not directly S-bound vinyl. There are 46 atom/charge-balanced, graph-preserving GFN2-xTB/ALPB-water endpoint comparisons and 0 complete PBE reaction comparisons. A blank denotes an incomplete or rejected calculation, never a zero.

[Liang et al.](https://pubmed.ncbi.nlm.nih.gov/26301500/) found different reaction routes for diallyl trisulfide and disulfide with GSH. That is experimental mechanistic context. The present computation compares potential endpoint products and selected contacts, not release rates, preparation, exposures, antioxidant activity, or the behavior of mixtures.

## 1. Alkene versus chain length in competing substitution endpoints

Results below are **carbon substitution minus terminal-sulfur substitution** electronic energy differences (kcal/mol); a negative value favors the chosen carbon-channel product pair in the model. This difference does not compare transition states. Atom and charge balance were checked in each complete reaction.

| Sulfur atoms | Incoming thiolate | Allyl | Propyl | Allyl − propyl |
|---|---|---:|---:|---:|
| 2 | Me | -11.58 | -12.27 | +0.69 |
| 2 | Cys | -12.55 | -5.93 | -6.62 |
| 3 | Me | -5.13 | -6.20 | +1.07 |
| 3 | Cys | -6.10 | +0.14 | -6.24 |
| 4 | Me | -2.02 | -1.87 | -0.14 |
| 4 | Cys | -2.99 | +4.47 | -7.46 |

The chosen minimum conformers show a small alkene shift for methylthiolate and a larger shift for cysteine thiolate. But **all six alkene-effect ranges span zero** when every retained product conformer is paired with each other retained conformer (conformer_sensitivity.csv). These are observed ranges, not confidence intervals or Boltzmann populations. In contrast, the methylthiolate disulfide-to-tetrasulfide shift towards the terminal-S branch persists across the staged conformers in both allyl and propyl series. The inward-S substitution endpoint is also tracked for the longer chains.

**Independent PBE terminal-S versus carbon product check (3 sulfur atoms).** Carbon minus terminal-S is -1.11 kcal/mol in allyl and -5.71 in propyl; matched difference +4.60. These contrasts cancel the common reactants in each branch. If a full separate starting-molecule PBE energy is unavailable, this product-pair cancellation does not turn it into a complete PBE reaction energy.

## 2. Direct capture of aminochrome by the corresponding sulfur-chain anions

These are endpoints for the chosen C4 adduct family with either O5 or O6 left deprotonated. The minimum of the two sampled phenolates is used below, not a pH average.

| Incoming sulfur atoms | Allyl (kcal/mol) | Propyl (kcal/mol) |
|---|---:|---:|
| 1 | -36.43 | -36.23 |
| 2 | -23.95 | -25.95 |
| 3 | -21.04 | -23.50 |

The comparatively clean question is whether the double bond changes a *matched* sulfur-count, charge and protonation state. The O5 and O6 rows are kept separately: comparing different phenolic proton arrangements can obscure an alkene effect. Neither a negative endpoint nor a short contact proves that a free sulfur-chain anion is present in cells.

## 3. Elemental sulfur reference branch

S₈ is not a hydrogen donor. I tested formal chain endpoints with methylthiolate, cysteine thiolate and glutathione thiolate (one bond opens, sulfur atom count is conserved). These are elementary-stoichiometry endpoints only, not an experimental synthesis route.

| Thiolate | Formal S₈ ring-addition electronic ΔE (kcal/mol) |
|---|---:|
| Me | -47.93 |
| Cys | not accepted |
| GSH | -56.86 |

The relaxed xTB longest S–S bond changed from **2.104 Å** neutral to **2.774 Å** anion. This independently tests the structural trend, not the previously reported COACH electron energies.
- At the same relaxed radical-anion geometry the formal second attachment yields ΔE **-9.126 eV** for spin multiplicity 1 in the continuum model. No solvated-electron reference, counterion, or aqueous reduction potential was computed. At the first attachment the absolute xTB result is far stronger than the earlier reported COACH estimate, so these uncalibrated xTB second-attachment values should not be treated as a real electron affinity.
- At the same relaxed radical-anion geometry the formal second attachment yields ΔE **-7.827 eV** for spin multiplicity 3 in the continuum model. No solvated-electron reference, counterion, or aqueous reduction potential was computed. At the first attachment the absolute xTB result is far stronger than the earlier reported COACH estimate, so these uncalibrated xTB second-attachment values should not be treated as a real electron affinity.
- **PBE first vertical electron attachment**, fixed intact geometry: **-3.057 eV** electronic product minus reactant under the water continuum. This is not an electrochemical potential.
- **PBE second vertical electron attachment**, fixed relaxed geometry: **-3.007 eV** electronic product minus reactant under the water continuum. This is not an electrochemical potential.
- At the same geometry the PBE triplet dianion is +0.855 eV relative to the restricted singlet. Testing these two determinants does not establish the true ground state.
- Same-charge constrained S–S stretch 2.08→2.75 Å, q=0: **+18.22 kcal/mol**; not an activation barrier.
- Same-charge constrained S–S stretch 2.08→2.75 Å, q=-1: **-0.53 kcal/mol**; not an activation barrier.

The S–S distance profiles are constrained deformations. Even an apparently smooth one-coordinate curve cannot establish a ring-opening barrier, especially if another bond stretches or electronic state changes.

## Reproduction

The CSVs separate accepted xTB and PBE endpoints, product-pair contrasts, and exact charged reaction formulas. Each xTB optimization retains atom order, the intended SMILES graph, accepted or failed conformers, and the original objective. PBE uses fixed xTB geometries, 6-31+G DF-J/ddCOSMO water, an explicit PBE XC setting and reduced quadrature. No conclusion is based on an unconverged energy. Inline-contact scans use fifteen frozen orientations in a distance series; they provide pose sensitivity only. No paid compute was used.
