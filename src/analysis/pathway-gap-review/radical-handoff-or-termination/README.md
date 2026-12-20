# Did we stop the oxidation chain, or hand off the radical?

## Evidence comparison

| Route | What is actually supported | What would demonstrate termination |
|---|---|---|
| **Cysteine persulfide after a semiquinone forms** | Calculated hydrogen-transfer endpoints are compatible with radical handoff. The methylthiolate PBE0 contact pilot is not a full glutathione result. Full glutathiolate xTB fails the long-range charge-state check. | Identify and quantify downstream sulfur products, including possible cysteine tetrasulfide and mixed cysteine–glutathione trisulfide; also account for restored catechol and new quinone and reactive oxygen products. A sulfur product alone does not exclude oxygen propagation. |
| **GSTM2/GSH interception of aminochrome** | [Segura-Aguilar et al. (1997)](https://doi.org/10.1074/jbc.272.9.5727) assigned 4-S-glutathionyl-5,6-dihydroxyindoline by NMR. The isolated conjugate resisted oxygen, superoxide and peroxide under the reported conditions. A stronger Mn(III) oxidation challenge gave a distinct conjugated quinone, so it is not universally oxidation-proof. The enzyme also suppressed the ROS response in their competing reductase system. | Use the authentic reduced conjugate as the positive product reference and track its oxidized form separately. This supports interception of the cyclic quinone, not general proof of which route dominates in a cell. |

These routes start at different points in the pathway. Do not compare percentage loss of each starting compound as if it were the same outcome. For a future matched comparison, account separately for catechol/quinone mass balance and background-corrected oxygen-product formation relative to input substrate. Distinguish donor-only oxygen chemistry and nonenzymatic GSH background from productive interception. Confirm identity with authentic standards and orthogonal evidence; calculated exact mass is a target, not proof. No new wet-lab data were generated.

**Decision from current evidence:** use GSTM2 interception as the evidence anchor. Keep the cysteine-persulfide route a hypothesis until the handoff products and propagation are distinguished. A stable electronic contact, even if found, cannot by itself move this to demonstrated termination. DOPAL–carnosine stays behind its product-identity gate. No expanded donor or NQO1 dynamics work and no Rowan spend.

**Parallel two-electron route:** [How bound FAD lets NQO1 reduce aminochrome](../../nqo1-loss/README.md#how-bound-fad-lets-nqo1-reduce-aminochrome). The return to leukoaminochrome bypasses release of the semiquinone for that turnover; it is not the covalent GSTM2 trap.

## Bounded hybrid check

Run the two full-pair 16 Å states plus matched isolated fragment references. The entrance is CysSS• (neutral doublet) plus glutathiolate (dianion singlet); the alternate seed moves charge and spin between the fragments without changing total charge or spin. Only advance to 2.75 Å if both far starts recover the entrance-state charges/spin and match the separated energy within 2 kcal/mol. This strict acceptance rule prevents subtracting energies of different electronic states. It is a necessary screen, not a proof of internal stability. In particular there is no rate, free-energy or BSSE correction in this check.

The calculation uses PySCF PBE0/def2-SVPD with density-fitted J and K (def2-universal-jkfit), ddCOSMO water, XC grid 0, 2 CPU threads and 1,200 MB configured per job. This is a matched new protocol, not a numeric extension of the previous exact-K proxy benchmark. Per-job cap 420 s, no more than two concurrent jobs. Input geometries are rigid and starting guesses are not final assignments.

[Reproducibility bundle](reproducibility.json) includes the input coordinates, runner, gate and theoretical product targets.

**Final status of this attempt: no validated hybrid result.** The initial 16 Å runs exhausted default temporary storage. The [serial workspace-scratch retry](retry-workspace.sh) and one bounded recovery did not leave recoverable outputs or checkpoints in the cloud workspace at the final check. The intended model was PBE0/def2-SVPD, RI-JK/def2-universal-jkfit, ddCOSMO water, XC grid 0 (44,952 points for the far setup), two CPU threads and 1,200 MB configured per job; 420 s was a per-job limit, not a measured run time. Peak RAM and completed runtime are not available for the retry. The 16 Å acceptance gate remains unevaluated, so no 2.75 Å energy is accepted. This is a compute failure, not evidence against termination.
