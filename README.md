# Dopamine redox chemistry: barriers, curvature, and what the models can resolve

**[Sulfur donor endpoint screen: 26 DFT comparisons](analysis/sulfur-donor-panel/README.md).** Includes the full reaction matrix, negative results, and reproducibility archive.

**[New research note: overtones, vibrational gating, and sulfur/selenium alternatives](analysis/redox-mechanism-notes/README.md).** Explains the local 1D overtone estimates, electronic softness and Fukui indices; distinguishes existing gating / IRC evidence from proposed persulfide, garlic-derived sulfur and selenoneine reactions; describes DPPH limitations and a potential comparative longevity experiment.

**[Watch two imaginary modes atom by atom](analysis/dopamine-cyclization/mode-gallery/README.md).** Hessian-derived arrows, animations and displacement tables contrast dopaminequinone N–C ring closure with the archived CGA hydrogen-transfer saddle.

**On one matched catechol H-transfer geometry pair, r²SCAN-3c gave 5.47 kcal/mol and DLPNO-CCSD(T) gave 14.88.** The 9.41 kcal/mol gap is for an electronic barrier relative to an encounter complex, not a rate measurement or a general correction. In a different ascorbate/leukoaminochrome model, hybrid re-scoring reversed the slope of the last sampled scan segment. It reopened a screening decision; it did not identify a saddle.

**New: [What changes when dopamine oxidizes and cyclizes?](analysis/dopamine-curvature/README.md)** Six matched GFN2-xTB Hessians compare dopamine, dopamine-o-quinone, leukoaminochrome, aminochrome, and two protonation controls. Carbonyl motion shifts upward on oxidation; ring closure changes how easily the N–C distance can move. Aminochrome still has soft modes. This is an exploratory monomer study, separate from the ORCA H-transfer benchmark.

**New: [NQO1-loss project, code, and corrected movie](analysis/nqo1-loss/README.md).** The [synthetic held-out design benchmark](analysis/nqo1-loss/DESIGN_BENCHMARK.md) tests what to measure to distinguish the pathways. Aminochrome alone missed all 16 two-route cases; adding a distinct radical readout resolved them in this restricted simulation. Separately measuring both GST products improved held-out predictions. [Benchmark figure](analysis/nqo1-loss/results/Design_Benchmark.png) · [Watch the movie](analysis/nqo1-loss/media/Dopamine_in_Motion_NQO1_and_Radical.mp4) · [Download the reproducible project](analysis/nqo1-loss/NQO1_Dopamine_Project.zip).

**[Radical assay development kit](analysis/nqo1-loss/radical-assay/README.md):** a selective EPR plus orthogonal-MS design, exact-mass interference audit, and a spectrum fitter tested on synthetic traces. Not bench validated.

**[Vibrational gating pilot](analysis/nqo1-loss/vibrational-gating/README.md):** Hessian-projected O···O fluctuations, conditional local electronic barriers, archived IRC widths and H/D diagnostics. The cheap method fails the hybrid benchmark; rare-tail rate dominance remains unresolved.

**[Read the corrected findings →](FINDINGS.md)** · **[Findings page (charts) →](docs/index.html)** · [Review brief](REVIEW_BRIEF.md) · [Follow-up plan](FOLLOW_UP_PLAN.md) · [Steric screening pilot](STERICS_SCREEN.md) · [Ascorbate technical note](ASCORBATE_TECHNICAL_NOTE.md) · [Hessian evidence](HESSIAN_LEDGER.md) · [What a Hessian holds](HESSIAN_EXPLAINER.md) · [Comproportionation](record/comproportionation.md) · [Validation ledger](record/requirements_status.md) · [Raw ORCA benchmark outputs](record/raw_benchmark/)

| Question | What the calculations show |
|---|---|
| Can we trust the cheap barrier? | Not on the benchmark geometry pair. ωB97M-V/def2-TZVP gives **14.33** and r²SCAN-3c evaluated on ROHF orbitals gives **14.15**. The comparison is relative to the reactant complex, not a rate or a universal method correction. |
| Was the ascorbate scan barrierless? | **Not established.** The last sampled segment changes from **+1.85** to **−1.75 kcal/mol** when three fixed geometries are re-scored. That reverses the reason for stopping, but no target-pair hybrid saddle was located. |
| Will the tested donors repair the radical? | The tested phenolic H-donation channels are uphill in the models. **Ascorbate remains unresolved**: the raw free energies straddle zero, and a proposed experimental anchor relies on a transferred correction. |
| Does the radical need an oxidant to appear? | Comproportionation does not require an added oxidant in the model. The hybrid ΔG values are **+1.01 to +3.24 kcal/mol** across three channels, opposite in sign to r²SCAN-3c. The **3.5–23%** radical fractions are closed-pool equilibrium scenarios, not cellular estimates, upper bounds, or rates. |
| Did the NQO1 futile-cycle hypothesis survive? | It was **not tested end to end**. The chosen HAT channel to O₂ is uphill; the superoxide channel is more favorable, particularly with proton uptake by the product. That is not evidence of net superoxide production or a self-sustaining cycle. |

The raw correlated energies, TS minus reactant complex, reproduce 14.8775 kcal/mol. Start there to check the strongest result. The [scan record](record/barrierless_scans/ascorbate__laca.txt), [donor ranking](record/donor_ranking.md), and [oxidation report](record/oxidation_report.md) explain the other observations. The historical ORCA record is unchanged. Use the current findings for interpretation. The separate xTB pilot includes its structures, matrices, scripts, checksums, and frequency tables.
