# Review brief: leukoaminochrome H-atom transfer

The current interpretation is in [FINDINGS.md](FINDINGS.md). This brief identifies the checks that would most change the conclusions. The historical run files are preserved and may contain superseded claims.

## Reproduce the strongest comparison

Use the final electronic energies in [re_dlpno.out](record/raw_benchmark/re_dlpno.out) and [ts_dlpno.out](record/raw_benchmark/ts_dlpno.out). Their difference is 0.023708818041 hartree = **14.8775 kcal/mol**. Both ran DLPNO-CCSD(T)/def2-TZVP with TightPNO and CPCM water. This is relative to the **reactant complex**, not separated reagents. Compare with **14.33** for the matched-basis hybrid and **5.47** for self-consistent r²SCAN-3c. The monomer O–H bond-strength check in the other two raw outputs used DLPNO-CCSD **without triples**.

## Highest-value checks

1. **Density comparison.** Is the r²SCAN@ROHF energy evaluated with consistent dispersion and geometric-counterpoise terms? The earlier 13.39/14.15 discrepancy mixed bare and composite energies. Inspect the one-iteration protocol as described in the [ledger](record/requirements_status.md). The density-swap test is informative, but localization and accuracy are not established by Mulliken populations alone.
2. **Transfer to another reaction.** The benchmark is one catechol geometry pair; the phenol correlated saddle did not finish. A second validated, chemically distinct saddle with a matched correlated check is more informative than fitting a correction with the current donors.
3. **Stopped scans.** For the dianionic ascorbate target pair, inspect the [fixed-geometry hybrid re-score](record/barrierless_scans/ascorbate__laca.txt). Only three points were re-scored, and +11.15 kcal/mol is relative to the first sampled geometry, not a barrier. The independent catechol closures remain untested. Resolve electronic-state continuity and verify endpoints before calling a saddle.
4. **Ascorbate and pH.** Verify the exact aqueous redox couples, proton stoichiometry, electrode reference and pH for the anchor. The two reported routes to the corrected estimate share inputs. Check relevant leukoaminochrome microstates and whether the residual transfers; neither an ascorbate effect nor its exclusion was demonstrated.
5. **Oxygen chemistry.** Check diffuse-basis sensitivity, solvation of small anions, and spin-state treatment. The superoxide step consumes superoxide, and the peroxide comparison includes uptake of a buffer proton. Test other O₂-dependent paths and the missing aminochrome regeneration leg before claiming cycling.

## Evidence available

The [validation ledger](record/requirements_status.md) records seven criteria met, one partial (phenol SCF solutions), and one unmet (held-out donor correction). See the [run log](record/run_panel.log), [panel summary](record/panel_summary.md), [saddle validations](record/validation/), and [scan tables](record/barrierless_scans/). Four unedited correlated ORCA outputs are deposited. Full constrained-scan outputs and large orbital files are not included. [The reference ascorbate Hessian pair is deposited](record/kie_hessians/ascorbate__sqa/); it is not the target leukoaminochrome pair. The [new monomer pilot](analysis/dopamine-curvature/README.md) includes its own xTB Hessians, which must not be read as HAT data. Distinguish values you can reproduce from raw output from values transcribed into the derived tables.
