# Follow-up plan: test an aminochrome bypass, then test method transfer

**Status: proposed, not run.** The [steric screening pilot](STERICS_SCREEN.md) defines the capture and product comparisons for a bounded Rowan run. The [ascorbate technical note](ASCORBATE_TECHNICAL_NOTE.md) records the anchor and pH audit and defines a matched neutral/anion follow-up. See the [corrected findings](FINDINGS.md), [Hessian evidence ledger](HESSIAN_LEDGER.md), and [original validation record](record/requirements_status.md).

## 1. Test GSTM2/GSH as a bypass in an NQO1-knockout model

Prioritize interception of **aminochrome** over direct H-atom repair of its downstream semiquinone. Purified human GST M2-2 was reported to catalyze formation of **4-S-glutathionyl-5,6-dihydroxyindoline**, which resisted O₂, superoxide, and peroxide under the reported conditions. A separate cell-model study supports protection, but neither result establishes rescue in the proposed NQO1-knockout comparison. [Primary chemistry](https://pubmed.ncbi.nlm.nih.gov/9038184/) · [Primary cell-model evidence](https://pubmed.ncbi.nlm.nih.gov/25403520/)

| Arm | What it distinguishes |
|---|---|
| Isogenic NQO1 wild type and knockout | Baseline effect of NQO1 loss |
| Knockout + NQO1 add-back | Reference rescue and attribution to NQO1 |
| Knockout + active GSTM2 | Candidate conjugation-dependent bypass |
| Knockout + activity-deficient GSTM2, with matched expression | Effect of GSTM2 expression versus catalytic function |

Include unchallenged and matched challenge controls. Confirm enzyme status and comparable expression where relevant. Compare time-resolved aminochrome and authentic conjugate, protein adduct burden, GSH/GSSG, and viability. Treat bulk ROS as a secondary readout, not proof of mechanism. **Support for the bypass:** more authentic conjugate and fewer damaging adducts with active versus inactive GSTM2, without substantial GSH depletion or a viability trade-off. If ROS falls but conjugate and adduct burden do not move as predicted, do not claim that the bypass works.

**Computational priority:** build aminochrome, its semiquinone, and the authentic glutathione conjugate. Map plausible protonation states and conformers before comparing balanced thermodynamic reactions; make the methylthio truncation a control, not a surrogate validation. Separately test the missing semiquinone-to-aminochrome regeneration step and competing sinks before arguing for a futile cycle. A favorable reaction energy is not a cellular flux or a rate.

## 2. Test transfer instead of fitting a universal offset

Among four paired associated-complex electronic barriers in the [panel summary](record/panel_summary.md), the observed ωB97M-V minus r²SCAN-3c differences are approximately **+8.3 to +9.0 kcal/mol**. See [the offset analysis and exact-exchange ladder](FINDINGS.md#2a-why-a-variable-offset-changes-the-scientific-conclusion) for a branch-tracking test. These are only two donor families (ascorbate and catechol), one with two catechol geometries. This is a descriptive comparison, not training or validation. The hybrid-versus-semilocal difference also varies along the ascorbate/leukoaminochrome scan, so a constant energy shift cannot repair its shape. The electrochemical anchor is a separate one-point calibration assumption, not transfer learning.

1. **Check the existing correlated reference before training on it.** The raw ORCA UHF ⟨S²⟩ values are **1.566** (reactant) and **1.453** (saddle), versus **0.750** for a pure doublet; the reported linearized correlated values are near **0.753**. This is a reference-sensitivity flag, not proof that the 14.88 kcal/mol result is wrong. Compare compatible restricted-open-shell and unrestricted references, keeping geometries, basis, solvation, and thresholds fixed where supported. [Raw outputs](record/raw_benchmark/)
2. **Obtain a second chemically distinct validated saddle and correlated benchmark.** Keep the comparison reference state fixed and record Hessian and endpoint evidence. Revisit the two stopped catechol scans without treating single points as transition states.
3. **Compare simple baselines before learning a correction.** Evaluate raw r²SCAN-3c, a training-only constant barrier correction, the ROHF-orbital evaluation, and a matched hybrid calculation. Keep all conformers, orientations, and scan points from a reaction in the same split; hold out whole donor or acceptor families. Report signed and absolute barrier errors, wrong decisions to stop a scan, and failure counts. Keep electronic barriers, thermochemistry, and profile shape as separate targets. Do not fit or claim a transferable model unless there are enough independent families to test it. If a constant or density-swap baseline does not outperform raw calculations out of family, report the negative result.
