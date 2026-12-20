# Modafinil benzhydryl H-transfer: restarted without a wall-clock cap

The first short attempts in the parent directory were stopped by an explicitly configured 220-second timeout. This campaign has **no elapsed-time cutoff**. It retains RAM and disk guards and finite SCF/geometry/IRC iteration limits. Runs checkpoint orbitals and log SCF residuals. A converged level-shifted solution is not reported as a final result: each accepted endpoint is re-solved at zero level shift.

- **Separated endpoints:** PySCF 2.14.0 PBE/6-31+G, DF-J / def2-universal-jfit, ddCOSMO water, XC grid level 0; two CPU threads per point, 1,300 MB configured (not a measured resident-set limit). The new solver uses level shift during initial SCF, then removes it and runs a second SCF. Geometry files are inherited from the parent modafinil screen.
- **Saddle search:** Sella order-one optimization with the spin-polarized tblite 0.8.0 GFN2-xTB/ALPB-water model, default quadrature, one CPU thread requested. The modeled target is the archived neutral dopamine semiquinone. Several approach alignments connect benzhydryl C–H to the open phenolic oxygen. An optimized candidate must have an appreciable imaginary H-transfer mode and opposite verified donor-/acceptor-H bond endpoints. A guarded DFT-gradient and order-one refinement is conditional on that gate. Even a force-converged DFT candidate will not be called a verified DFT saddle without its own curvature and connectivity checks.
- This is a molecular test, not evidence of neuroprotection. Endpoint electronic differences, local saddle heights, solution rate constants and cellular behavior are different results.

## Snapshot

- Mod_benz_rad_cycles: SCF iteration 4, orbital gradient norm 6.84e-06. A running iterate is not an energy result.
- Mod_cycles: SCF iteration 4, orbital gradient norm 3.72e-06. A running iterate is not an energy result.
- Search DA_SQ_00: stationary search step cap; no saddle.
- Search DA_SQ_01: candidate failed strict two-endpoint validation.
- Search DA_SQ_02: H-transfer candidate; connectivity check pending.
- Search DA_SQ_04: candidate failed strict two-endpoint validation.
- Mod: converged.
- Mod_benz_rad: converged.
- Extended DFT force check: interrupted during the first shifted SCF; no accepted gradient or refined saddle.

**Matched electronic H-transfer endpoint:** +9.379 kcal/mol for modafinil + neutral dopamine semiquinone → modafinil benzhydryl radical + dopamine. Spin, convergence and all four coordinate hashes verified. This difference is between separated fixed-geometry states, not an activation energy or Gibbs energy. The archived target calculations used the same electronic settings with a different process resource configuration.

**Seed 04:** the semiempirical candidate had one appreciable hydrogen-transfer mode near 1487i cm⁻¹. The direct IRC runs hit their step limits; separate continuation/endpoint relaxations then converged to opposite minima and changed only the mapped C–H/O–H connectivity. This is sufficient to seed a DFT refinement, not evidence that the original IRC fully converged. No DFT transition state has been validated.

[Reproduction inputs, scripts and checkpoint logs](evidence.json).

## DFT force check outcome

The process was no longer running on follow-up. The [SCF trace](extended-force-scf-iterations.jsonl) ends at zero-based cycle 28 (29 iterations, 1,099 s logged) of the initial level-shifted SCF (0.25 Eh; orbital gradient norm 2.08e-4). There is no final SCF record, zero-shift solution, accepted gradient, or Sella refinement output for this seed. The executor session could not be recovered; the precise interruption cause is unknown. No elapsed-time cap was configured. The run was not relaunched.

Method: PySCF 2.14.0 PBE/6-31+G, DF-J / def2-universal-jfit, ddCOSMO water, XC grid level 0; two CPU threads and 1,300 MB configured (no final peak RAM measurement). The last logged energy is an SCF iterate, not a transition-state energy. The separated endpoint result above remains unchanged.

## Checkpoint restart outcome

The first checkpoint restart was interrupted after four zero-shift SCF iterations. The final retry read those orbitals and **converged the unshifted electronic energy at the xTB seed geometry**: −1698.25077895263 Eh, ⟨S²⟩ = 0.75340363. Same PySCF PBE/6-31+G DF-J/ddCOSMO water model, XC grid level 0, two CPU threads, 1,300 MB configured, no wall-time cap. The worker was no longer running at the next check and did not save a nuclear gradient, optimized geometry, DFT Hessian, or IRC. The cause of the interruption was not established. The retry limit was reached; no new run was launched. This energy is for one fixed candidate geometry, **not a DFT saddle or activation barrier**. [SCF trace and convergence output](resumed-force-check.log).

## Force-only run from converged orbitals

The [checkpoint-only calculation](force_only.py) now completed the nuclear gradient at the exact xTB seed after verifying the saved geometry, charge, multiplicity, energy and spin. The [per-atom forces](force_only.json) give a maximum of **9.843 eV/Å**, on modafinil sulfoxide oxygen (zero-based atom 26); sulfur (25) is next at **8.557 eV/Å**. The seed is not stationary under this PBE setup and this is not a barrier. No saddle Hessian or IRC was run. The gradient used PySCF's default XC-grid response setting (off); the net force is about 0.70 eV/Å. Check full grid response and grid convergence before quantitative optimizer steps or interpreting small components. Model: PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water, XC grid level 0 (48,576 points), two CPU threads, 1,300 MB configured, 3,878 MiB measured peak RSS; 229.6 s including setup.

## Full XC-grid response check

At the same seed and converged orbitals, [enabling grid response](force_grid_response.py) eliminated the spurious net force (0.696 to 1.25e-10 eV/Å) but did not change the conclusion. In the [corrected gradient](force_grid_response.json), the sulfoxide oxygen and sulfur are still the most displaced from stationarity by force, at 9.540 and 8.445 eV/Å; the transferred H is at 0.442 eV/Å. The force difference projected along the S–O bond favors lengthening the 1.491 Å bond. This is a local force at the seed, not a rupture prediction. Same PySCF 2.14.0 PBE/6-31+G DF-J/def2-universal-jfit ddCOSMO water XC grid 0 (48,576 points), two threads, 1,300 MB configured, 3,918 MiB peak RSS and 252.0 s wall. This is not a grid-density convergence test. The seed is not a verified DFT stationary point or barrier; relax heavy-atom geometry before Hessian or IRC calculations.

## Heavy-atom relaxation attempt

Held the two transfer distances at C–H 1.401125 Å and O–H 1.145123 Å. The first geometry trial moved S–O from 1.491 to 1.613 Å, but **no geometry step was accepted**: the worker stopped before a final SCF and nuclear force record, including on the one checkpoint restart. The final logged orbital residual was 5.67e-5, but the last iterative SCF energy is not an accepted electronic energy or evidence of a relaxed structure. The interruption cause is unconfirmed. Same PBE/6-31+G/DF-J/ddCOSMO-water XC grid 0 with grid response planned, two CPU threads and 1,300 MB configured (no measured trial peak RAM). [Script and raw incomplete trace](heavy-relaxation-interrupted.json).
