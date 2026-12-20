# GST, GSH, NAC and NACET: distinguish reaction, delivery, and catalysis

The numbers below are **electronic reaction energies (ΔE, kcal/mol)**, not solution ΔG, activation free energies, or protection claims.

## Compared reactions

| Reaction | GSH | GSSH | NAC | Cysteine |
|---|---:|---:|---:|---:|
| H donation to dopamine semiquinone, COACH pilot | −12.38 | −13.62 | — | — |
| H donation to leukoaminochrome semiquinone, COACH pilot | −7.38 | −8.63 | — | — |
| C4 aminochrome conjugation, full peptide, COACH pilot | +7.73 | −2.53 | — | — |
| C4 aminochrome conjugation, GFN2-xTB earlier conformer screen | −37.93 | — | −37.80 | −37.62 |
| Open-chain dopamine-o-quinone 5-S conjugation, GFN2-xTB earlier screen | — | — | −57.11 | −55.81 |
| Subsequent 5-S adduct oxidation exchange with another dopamine-o-quinone, GFN2-xTB selected states | — | — | −6.56 | −11.94 |

Dashes denote no result in the cited matched panel, not zero or absence elsewhere. The last row's conformer envelopes cross zero: NAC −18.85 to +2.12; cysteine −18.90 to +0.71. Do not rank adduct durability from selected conformers. On exactly the **COACH continuation's fixed geometries**, GFN2-xTB gives −32.02 for GSH and −33.18 for GSSH; the earlier −37.93 row is a separate xTB conformer screen, not that matched geometry. COACH: 3-21G/ddCOSMO water, 20×50 semilocal and 12×38 VV10 reduced quadratures; separate electronic endpoint screens. Earlier xTB: xTB 6.8.0, GFN2-xTB/ALPB water, default quadrature, one compute thread, peak RAM not measured. COACH job provenance and resource detail remain in [follow-up](../../coach-metabolite-benchmark/follow-up/README.md) and [matched continuation](../../coach-metabolite-benchmark/follow-up/continuation/README.md); the xTB panel is in the [main thiol report](README.md).

## What to compare next

| Control | Test | What isn't known |
|---|---|---|
| **NACET** | Keep the intact ethyl ester and NAC as separate molecules, with separate thiol/thiolate microstates. Compare neutral-form H donation, then explicit proton-balanced conjugation to dopamine-o-quinone/aminochrome. | No verified NACET ΔE or ΔG in this study. The ester masks the carboxyl group, not sulfur. A [rat and human erythrocyte study](https://pubmed.ncbi.nlm.nih.gov/23000913/) reported uptake and conversion to NAC and cysteine; those results do not establish direct dopamine-radical chemistry or a human brain benefit. |
| **Glutathione monoethyl ester** | Delivery control, compare intact ester with released GSH rather than assigning GSH's numbers to both. | Known conversion to GSH in the [uptake study](https://pubmed.ncbi.nlm.nih.gov/4004275/), not proof of a direct quenching reaction. |
| **Cysteinylglycine and γ-glutamylcysteine** | Truncation controls retaining a free thiol. Compare C–S conjugation and onward oxidation with full GSH, then check enzyme binding separately. | No matched DFT numbers here; truncation also changes binding and acid–base chemistry. |
| **GSSG and S-methylglutathione** | Oxidized/blocked-sulfur controls for direct S–H donation. | No free thiol in these states; do not substitute their redox or binding behavior for GSH. |

## GST can favor a pathway without changing its net equilibrium

Glutathione binds at the GST G-site; [spectroscopy and kinetics](https://pubmed.ncbi.nlm.nih.gov/2742854/) support stabilization of an enzyme-bound thiolate. C–S bond formation followed by proton transfer is a mechanism to test, not an established intermediate sequence for aminochrome. A locally stable, short-lived intermediate is not a transition state; verify minima and saddles separately and check what each downhill path connects. Compare the same overall proton and product balance plus the competing self-oxidation routes. A small solvent cluster can test sensitivity to a proton relay, but enzyme barrier claims need a validated active-site model and sampling.

[The GSTM2-2 study](https://pubmed.ncbi.nlm.nih.gov/9038184/) identified 4-S-glutathionyl-5,6-dihydroxyindoline by NMR and found it stable to oxygen, superoxide, and peroxide under the tested conditions. This is protection by **quinone interception upstream** of radical formation, distinct from hydrogen donation to a radical already present. The study also showed oxidation under a stronger Mn(III) condition; the product is not universally inert.
