# Dopamine redox chemistry and sulfur interception

Computational studies of dopamine oxidation, ring closure, semiquinone reactions, and sulfur-donor chemistry. The goal is to find which conclusions survive a change of model, not to infer a treatment, a reaction rate, or a cellular mechanism from an electronic energy alone.

[ORCA run ledger: methods, grids, and compute load](analysis/orca-run-ledger/README.md)

## Two findings that changed a decision

**1. Five DFT methods disagree with xTB about the sign for diallyl tetrasulfide.** Across both diallyl and di-n-propyl methylthiolate series, every method favors carbon-channel products for S₂ and S₃. For diallyl S₄, GFN2-xTB/ALPB water differs from all five: carbon minus terminal-sulfur products is −2.02 kcal/mol at xTB, +1.07 at PBE, +1.54 at Skala 1.1 rev1 + D3, +1.97 at COACH, +2.31 at ωB97M-V and +1.42 at PBE0. The same DFT methods split for the saturated di-n-propyl S₄ control. **The crossing at S₄ is not yet secure**: the conformer audit in `conformer_sensitivity.csv` spans −7.03 to +1.62 kcal/mol over 256 pairings for this one case, the only chain whose range crosses zero, and all five DFT numbers are single points on one shared xTB geometry rather than five independent samplings of it. The S₂→S₄ trend survives that audit; the sign at S₄ has not been shown to. These are products compared at fixed archived geometries for the DFT calculations, not transition states or evidence of selectivity in solution.

[Five-model table, visual comparison, and reproducibility bundle](analysis/sulfur-donor-panel/allyl-polysulfides/model-comparison/README.md)

[Matched ORCA speed-test kit](analysis/sulfur-donor-panel/allyl-polysulfides/orca-speed-test/README.md) · Same frozen lead and same ORCA input on both hosts; timings not yet collected.

**2. A cheap H-transfer barrier missed the correlated reference on both geometry pairs tested, by 9.41 and 12.03 kcal/mol.** In the catechol self-exchange benchmark, self-consistent r²SCAN-3c gave 5.47 kcal/mol against 14.88 at DLPNO-CCSD(T)/def2-TZVP; ωB97M-V/def2-TZVP gave 14.33 and r²SCAN-3c on ROHF orbitals gave 14.15. A second donor, phenol, moves the same way and further: 8.11 against 20.14. The two pairs are **not** at matched correlated settings — catechol ran TightPNO, phenol ran NormalPNO after the TightPNO attempt died in the open-shell amplitude code — so they are two data points, not a replicate. The reference is DLPNO-CCSD(T0): a local approximation that optimized under half a percent of the canonical amplitudes, with semicanonical rather than iterative triples and no basis-set extrapolation. It is not canonical CCSD(T), and its own truncation error is not measured here. These are electronic barriers relative to the encounter complex, not a general correction and not a leukoaminochrome barrier.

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

- **[Published index of every finding](https://inquilinekea.github.io/dopamine-redox-chemistry/)** — the site front page, linking both headline results and the rest of the record.
- [H-transfer benchmark page and charts](https://inquilinekea.github.io/dopamine-redox-chemistry/hat-benchmark.html) · [Follow-up plan](FOLLOW_UP_PLAN.md) · [Steric screening pilot](STERICS_SCREEN.md) · [Ascorbate technical note](ASCORBATE_TECHNICAL_NOTE.md).
- [NQO1 project video](analysis/nqo1-loss/media/Dopamine_in_Motion_NQO1_and_Radical.mp4) · [NQO1 code and data](analysis/nqo1-loss/NQO1_Dopamine_Project.zip).

The decision rule throughout is the same: **an electronic endpoint ranks specified products; a saddle with verified connections can identify a candidate pathway; neither alone establishes a rate or a biological outcome.** Blank results were not calculated or did not meet acceptance checks.
