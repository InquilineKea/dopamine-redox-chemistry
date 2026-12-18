# Leukoaminochrome H-atom transfer: when a cheap DFT screen says stop

**An electronic barrier was 5.47 kcal/mol with self-consistent r²SCAN-3c and 14.88 kcal/mol with the correlated reference.** That is a 9.41 kcal/mol underestimate on one matched catechol self-exchange case. In a separate calculation, the choice of method also changed whether a scan appeared to peak. This repository records both results and their limits.

**[Read the corrected findings →](FINDINGS.md)** · **[Findings page (charts) →](docs/index.html)** · [Review brief](REVIEW_BRIEF.md) · [Follow-up plan](FOLLOW_UP_PLAN.md) · [Steric screening pilot](STERICS_SCREEN.md) · [Ascorbate technical note](ASCORBATE_TECHNICAL_NOTE.md) · [Hessian evidence](HESSIAN_LEDGER.md) · [What a Hessian holds](HESSIAN_EXPLAINER.md) · [Comproportionation](record/comproportionation.md) · [Validation ledger](record/requirements_status.md) · [Raw ORCA benchmark outputs](record/raw_benchmark/)

| Question | What the calculations show |
|---|---|
| Can we trust the cheap barrier? | Not on the benchmark geometry pair. ωB97M-V/def2-TZVP gives **14.33** and r²SCAN-3c evaluated on ROHF orbitals gives **14.15**. The comparison is relative to the reactant complex, not a rate or a universal method correction. |
| Was the ascorbate scan barrierless? | **Not established.** The last sampled segment changes from **+1.85** to **−1.75 kcal/mol** when three fixed geometries are re-scored. That reverses the reason for stopping, but no target-pair hybrid saddle was located. |
| Will the tested donors repair the radical? | The tested phenolic H-donation channels are uphill in the models. **Ascorbate remains unresolved**: the raw free energies straddle zero, and a proposed experimental anchor relies on a transferred correction. |
| Does the radical need an oxidant to appear? | **No, if the hybrid ordering holds.** Comproportionation of aminochrome with leukoaminochrome is uphill by **+1.01 to +3.24 kcal/mol** across three channels, which still leaves an equilibrium population of **3.5–23%** of the pool. r²SCAN-3c puts it at 74–95%, a third sign disagreement. Thermodynamics only, no barrier, closed pool. |
| Did the NQO1 futile-cycle hypothesis survive? | It was **not tested end to end**. The chosen HAT channel to O₂ is uphill; the superoxide channel is more favorable, particularly with proton uptake by the product. That is not evidence of net superoxide production or a self-sustaining cycle. |

The raw correlated energies, TS minus reactant complex, reproduce 14.8775 kcal/mol. Start there to check the strongest result. The [scan record](record/barrierless_scans/ascorbate__laca.txt), [donor ranking](record/donor_ranking.md), and [oxidation report](record/oxidation_report.md) explain the other observations. The historical record was preserved unchanged; use the corrected findings for interpretation. ORCA 6.1.1, continuum water, one workstation. No new calculations were run for this revision.
