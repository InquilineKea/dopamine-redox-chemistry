# Can sulfur radicals terminate dopamine-derived semiquinones?

We compared three different meanings of quench on shared archived geometries. **Only two consume both radical reactants. Only covalent trapping avoids directly reforming the quinone in this model.** A lower electronic endpoint does not establish which branch is kinetically accessible.

| Model pathway | Reactants → products | What this endpoint actually does |
|---|---|---|
| H donation | RSH + QH• → RS• + QH₂ | Repairs the semiquinone to catechol but relocates, rather than eliminates, the unpaired electron. |
| H abstraction by sulfur radical | RS• + QH• → RSH + Q | Consumes both radicals on paper but reforms dopamine-o-quinone or aminochrome. |
| C4 coupling | RS• + leukoaminochrome-o-semiquinone → closed-shell C4 conjugate | Tests a specific closed-shell trapping endpoint rather than simply reforming aminochrome. Not a proposed elementary pathway from these starting radicals. |

## Closed-shell C4 coupling to the ring-closed semiquinone

Electronic ΔE in kcal/mol relative to the two separated radicals. The sulfur labels identify the parent hydride; each incoming species is its H-loss radical. Negative means the selected conjugate is lower in electronic energy.

| Sulfur radical (parent) | PBE direct C4 coupling | xTB direct C4 coupling | PBE competing H abstraction → aminochrome |
|---|---:|---:|---:|
| H2S | -35.57 | -55.89 | -28.21 |
| H2S2 | -23.84 | -44.87 | -13.22 |
| H2S3 | -22.36 | -43.47 | -12.67 |
| CysSSH | -18.02 | -38.99 | -14.22 |
| DHLA | -23.53 | -46.30 | -20.95 |
| MeSH | — | — | -24.12 |
| MeSSH | — | — | -10.13 |
| GSH | — | -53.27 | — |
| GSSH | — | -35.65 | — |

This computes **new balanced energy contrasts from archived electronic energies**, not new conformers, kinetics, or reactions observed at the bench. The selected C4 structures were originally generated as aminochrome sulfur-addition products. Their formula and charge also match the two-radical pair, so they are valid endpoints for the comparison, but identity of products does not identify a formation mechanism. C4 covalent trapping was not evaluated for the open-chain dopamine semiquinone; do not transfer its ranking from the ring-closed target.

## Repair by hydrogen donation is a different ranking

The COACH 6‑31+G aqueous screening numbers were **−12.98 / −6.73 kcal/mol** for CysSSH and **−13.77 / −7.52 kcal/mol** for H₂S₃ (open-chain / ring-closed). In the matched PBE panel those became **−8.94 / +0.23** and **−10.49 / −1.32**, respectively. The neutral cysteine-persulfide parent is therefore a better H-donor candidate for the open-chain radical than a robust donor for the ring-closed radical. The small-basis COACH GSSH/GSH comparisons are a separate profile, not a universal ranking.

Experimental [hydropersulfide radical-scavenging work](https://www.nature.com/articles/s41589-022-01145-w) is mechanistic context for some radicals, not evidence for these dopamine targets.

## A discriminating coupled-cluster calculation

Use the CysSS•/ring-closed semiquinone pair: compare the same closed-shell C4 conjugate against the competing aminochrome + CysSSH endpoint. **For the difference between those two channels, the radical reactants cancel exactly.** The PBE product difference is about 3.80 kcal/mol in favor of the conjugate; xTB gives a much larger preference. This is a cleaner first test than treating a two-radical encounter or stretched transition state as a single-reference closed shell. For absolute energies relative to separated radicals, each doublet also needs its own consistent reference and diagnostic checks.

Start with triple-zeta diffuse DFT and matched microstates for the three closed-shell products. A resource-bounded **TightPNO DLPNO‑CCSD(T0)** comparison can then test the electronic product gap; spot-check **(T1)** or canonical CCSD(T) on tractable terms where feasible. Record reference stability and diagnostics, convergence with PNO and basis settings, and solvation convention. Neither triples correction turns an electronic endpoint into a rate. See the [ORCA coupled-cluster documentation](https://www.faccts.de/docs/orca/6.1/manual/contents/modelchemistries/mdci.html).

## Methods and limits

- PBE: 6‑31+G / DF-J / ddCOSMO water, coarse grid0 and archived xTB structures. GFN2-xTB: ALPB water. Spin-polarized separated doublets where applicable; PBE acceptance used the archived <S²> check, SCF convergence and geometry hashes.
- Fixed modeled protonation states and conjugate sites; no pH ensemble, spin-crossing kinetics, reorganization, competing O₂ reactions, solubility, cellular context, rates, or biological efficacy. Model sulfur radicals can have other unmodeled fates.
- See [the complete comparison matrix](radical_quench_comparison.csv). Missing or failed is not zero. New fixed-geometry PBE adduct checks were launched for H₂S₃ and DHLA if corresponding structures were available; report them only when accepted.
