# Dopamine redox chemistry and sulfur interception

Computational studies of dopamine oxidation, ring closure, semiquinone reactions, and sulfur-donor chemistry. The goal is to find which conclusions survive a change of model, not to infer a treatment, a reaction rate, or a cellular mechanism from an electronic energy alone.

## Two findings that changed a decision

**1. Four DFT methods reverse xTB's product ranking for diallyl tetrasulfide.** Across both diallyl and di-n-propyl methylthiolate series, all five methods favor carbon-channel products for S₂ and S₃. For diallyl S₄, GFN2-xTB/ALPB water instead differs from every DFT method: carbon minus terminal-sulfur products is −2.02 kcal/mol at xTB, +1.07 at PBE, +1.54 at Skala 1.1 rev1 + D3, +1.97 at COACH, and +2.31 at ωB97M-V. The same DFT methods split for the saturated di-n-propyl S₄ control. These are products compared at fixed archived geometries for the DFT calculations, not transition states or evidence of selectivity in solution.

[Five-model table, visual comparison, and reproducibility bundle](analysis/sulfur-donor-panel/allyl-polysulfides/model-comparison/README.md)

[Matched ORCA speed-test kit](analysis/sulfur-donor-panel/allyl-polysulfides/orca-speed-test/README.md) · Same frozen lead and same ORCA input on both hosts; timings not yet collected.

**2. A cheap H-transfer barrier missed the correlated reference by 9.41 kcal/mol on one geometry pair.** In the catechol self-exchange benchmark, self-consistent r²SCAN-3c gave 5.47 kcal/mol versus 14.88 at DLPNO-CCSD(T)/def2-TZVP. ωB97M-V/def2-TZVP gave 14.33; r²SCAN-3c evaluated on ROHF orbitals gave 14.15. This is an electronic barrier relative to the encounter complex, not a general correction and not a leukoaminochrome barrier.

[Corrected findings](FINDINGS.md) · [Raw correlated outputs](record/raw_benchmark/) · [Validation record](record/requirements_status.md) · [Review brief](REVIEW_BRIEF.md)

## Follow the reaction, not just the energy number

| Question | Start here |
|---|---|
| What actually moves during dopamine-o-quinone ring closure? | [Three archived structures and the Skala rescore](analysis/skala-pathway-expansion/robustness/README.md). The N···C gap closes from 3.20 Å to 1.50 Å. The xTB saddle candidate has one −89.48 cm⁻¹ mode; both downhill runs hit their step limits. [Hessian-derived animations](analysis/dopamine-cyclization/mode-gallery/README.md). |
| Does a better model turn an earlier negative result into a finding? | [Ascorbate scan audit](FINDINGS.md#2-a-screening-decision-that-did-not-survive-re-scoring). The sampled last segment changes sign on hybrid re-scoring. That reopens the search; it does not locate a hybrid saddle. |
| What separates sulfur speciation from reaction branching? | [Sulfur donor screen](analysis/sulfur-donor-panel/README.md) · [Allium species and controls](analysis/sulfur-donor-panel/allium-rss/README.md) · [Onion proton-bookkeeping comparison](analysis/sulfur-donor-panel/allium-rss/glutathione/hybrid-benchmark/README.md). |
| What changes in the vibrations and curvatures on oxidation? | [Six matched monomer Hessians](analysis/dopamine-curvature/README.md) · [Hessian ledger](HESSIAN_LEDGER.md) · [Hessian explainer](HESSIAN_EXPLAINER.md) · [Overtones and softness](analysis/redox-mechanism-notes/README.md). |
| Does the data establish NQO1-dependent cellular rescue or a futile cycle? | **No.** [The pathway model and corrected movie](analysis/nqo1-loss/README.md) distinguish the possible branches. The [design benchmark](analysis/nqo1-loss/DESIGN_BENCHMARK.md) tests measurements against synthetic alternatives and makes no claim about cell flux. |
| What would distinguish repair from redox cycling? | [Radical assay design](analysis/nqo1-loss/radical-assay/README.md) · [Vibrational gating pilot](analysis/nqo1-loss/vibrational-gating/README.md) · [Comproportionation audit](record/comproportionation.md). The EPR/MS assay is not bench-validated; rare compressed configurations have not been shown to dominate rates. |

## Read the evidence in order

- [Findings page and charts](docs/index.html) · [Follow-up plan](FOLLOW_UP_PLAN.md) · [Steric screening pilot](STERICS_SCREEN.md) · [Ascorbate technical note](ASCORBATE_TECHNICAL_NOTE.md).
- [NQO1 project video](analysis/nqo1-loss/media/Dopamine_in_Motion_NQO1_and_Radical.mp4) · [NQO1 code and data](analysis/nqo1-loss/NQO1_Dopamine_Project.zip).

The decision rule throughout is the same: **an electronic endpoint ranks specified products; a saddle with verified connections can identify a candidate pathway; neither alone establishes a rate or a biological outcome.** Blank results were not calculated or did not meet acceptance checks.
