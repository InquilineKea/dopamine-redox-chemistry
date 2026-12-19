# Follow-up implementation ledger

## Public evidence and presentation

- [Interactive evidence map](https://inquilinekea.github.io/dopamine-redox-chemistry/evidence-map.html): filters for experiment, calculated endpoint, verified path, and negative/retracted evidence; each branch separates reactant disappearance, products and what was actually tested.
- [Motion gallery](https://inquilinekea.github.io/dopamine-redox-chemistry/#motion-gallery): ring closure and hydrogen-transfer imaginary modes near the top of the homepage; a separate normal-mode reel distinguishes real vibrations from transition directions and rigid-body controls. Motion playback is not a reaction trajectory.
- [Research Library](https://nqo1.wordpress.com/research-library/#evidence): cross-links the evidence map and separates protein-rescue work, dopamine chemistry and validation questions.

## 1. Cysteine perthiyl post-handoff chemistry — calculation started

The follow-up uses the archived full cysteine perthiyl radical rather than the previously tested allyl analog. It recomputes the separated CysSS radical, triplet O₂ and methylthiolate references at the same **PySCF PBE0/def2-SVPD, DF-J with exact exchange, ddCOSMO water, XC grid 1** settings as the test geometries. The rigid probes include O₂ contact/short S–O distances on doublet and quartet surfaces and three S···S distances for the methylthiolate proxy. An alternative fragment-spin initialization is queued for the doublet O₂ probes; nonconverged or contaminated solutions are not treated as accepted. One configured CPU thread and 680 MB per point, measured resources to be reported for accepted points.

These are geometry and electronic-state checks first, not validated products, association free energies, an oxygen ET calculation, or rate predictions. The methylthiolate is not glutathione. The next gate for any apparent associated state is consistency across starting spin solutions, orientation and an unconstrained optimization/stability check; a constrained scan or negative electronic energy alone cannot establish a leak.

**First accepted contact:** The 2.75 Å methylthiolate-proxy doublet is **−2.22 kcal/mol electronic ΔE** relative to recomputed separated fragments at the same level. The solution has ⟨S²⟩ = 0.756 and Mulliken fragment spin 0.696 on cysteine perthiyl / 0.304 on methylthiolate, consistent with partial spin sharing in this forced geometry but not a validated hemibond. **PySCF 2.14.0 / PBE0 / def2-SVPD / DF-J with full exact exchange / ddCOSMO water** (solvent Lebedev 7, lmax 3); XC grid 1, **77,400 grid points**, 1 CPU thread, 680 MB configured, **731 MiB peak RSS**, **624 s** wall time. Uncertainty from geometry, BSSE, continuum and electronic-state choice is unquantified. The oxygen probes had no accepted contact energy at this checkpoint, so this cannot rank sinks. [Inputs, raw results and rerun scripts](cysteine-perthiyl-contact-pilot.json).

The [review's kinetic scenario](07_pathway_diversion_and_persulfide_fate.md#23-explicit-kinetic-competition-inequality-and-the-pulse-radiolysis-trap) needs a clear label: with the two rates printed in its table both switched on, `(102 + 9.2…92) / (2 × 1.7 × 10⁹)` yields **32.7–57.1 nM** before including any other sinks. A **2.7–30 nM** range only describes comparing individual channels under the stated assumptions, not the sum or a measured concentration. The radical dose regime matters; the effective rates for the actual cysteine species are not established.

## 2. DOPAL interception — product identity gate

The [2018 primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924506/) observed DOPAL loss and a distinct signal with carnosine. The [2021 characterization study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8527522/) did **not** observe DOPAL–carnosine by its HPLC–ESI–MS method, while it did detect DOPAL–cysteine and DOPEGAL–carnosine signals supported by fragments. That is not proof that no DOPAL–carnosine product forms; it does mean the specific open imine and cyclic products proposed in [the review](07_pathway_diversion_and_persulfide_fate.md#diversion-2--non-redox-electrophilic-carbonyl-diversion-on-the-dopal-branch-carnosine-aldehyde-capture) should remain candidate structures. No result has been attached to a guessed product identity. A product-resolved comparison should start from an assigned structure or explicitly compare named isomers as hypotheses; an experimentally observed signal is not a ring-oxidation measurement. The DOPAL–cysteine and DOPEGAL–carnosine systems are useful positive controls, not substitutes for the DOPAL–carnosine product. Zinc/iron competition is held behind these simpler checks.

## 3. Conjugate shielding — first static control only

One archived conformer each of the authentic C4–GS diol and unmodified leukoaminochrome was tested with a **1.4 Å solvent probe**, Bondi-like radii, and 12,000 surface points per atom. For the C4–GS geometry, the same-position counterfactual omits peptide atoms from the set of occluders; it does not relax or change the ring. Matched sites use equal bond distance from the indoline nitrogen. Areas are Å²:

| Matched site | Conjugate O area: peptide omitted → present | Conjugate H area: peptide omitted → present | Unmodified O / H area |
|---|---:|---:|---:|
| Near the C4 sulfur (GSH O20 / LAC O7) | 35.03 → 8.77 | 17.53 → 15.11 | 25.49 / 23.35 |
| Further site (GSH O23 / LAC O0) | 24.95 → 17.54 | 23.59 → 21.09 | 33.13 / 17.44 |

The peptide masks oxygen surface in this snapshot more than the transferable hydrogen surface. At the farther site, the conjugate H is actually **more** exposed than the matched H of the independent unmodified conformer. This is an atom-specific static geometry observation, not proof of solution shielding or oxidation resistance. [Code, exact SHA-linked inputs and raw results](gst-phenol-exposure-baseline.json). The proposed OpenMM comparison is **not run**: the available executor lacks OpenMM and no validated force-field topology for the authentic conjugate was recovered. Do not reuse unverified radical parameters or label xTB conformers as MD. The remaining gate is a validated C–S conjugate topology and explicit-water benchmark with independent repeats and matched microstates. NQO1 MD is a separate later task behind the reduced-flavin parameter checks.

The prior cysteine H-transfer saddle and asymmetrical DOPAC hydration sensitivity from the earlier gap review are not closed by these three follow-ups. The [repair](../sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md) and [DOPAL](../redox-mechanism-notes/DOPAL_BRANCH.md) ledgers retain those limits.
