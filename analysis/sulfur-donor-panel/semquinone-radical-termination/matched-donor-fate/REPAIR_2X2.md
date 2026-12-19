# Two donors × two neutral semiquinones: matched repair audit

The donor panel is held fixed: ascorbate monoanion and sulfur-protonated cysteine persulfide (the archived zwitterion). The two targets are archived **neutral** dopamine semiquinone (unprotonated amine) and neutral leukoaminochrome-o-semiquinone. These reference microstates do not assign aqueous populations. All numbers in this note are electronic energies, not free energies, transition barriers, or rates.

## Net H-transfer endpoint matrix

Recomputed from the eight archived energies, with geometry SHA-256, elemental balance, total charge, convergence and doublet-spin checks applied. No PBE point was rerun.

| Donor | Dopamine semiquinone | Leukoaminochrome-o-semiquinone |
|---|---:|---:|
| Ascorbate monoanion | −12.96 | −3.79 |
| Cysteine persulfide | −11.67 | −2.50 |

Model: PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water, XC grid 0 (13,464–18,744 actual points for these eight entries); one CPU thread and 420 MB configured per point, observed peaks 354–442 MiB and 31–77 s in the original runs. Fixed archived geometries have different premethod histories. Units: kcal/mol. See [point-level records](species.csv) and [archived source coordinates](reproduction.zip).

For separated species, each entry is a donor term plus a target term. Thus the +9.17 kcal/mol cyclic penalty is **one acceptor contrast**, repeated in two rows; the +1.29 kcal/mol CysSSH-minus-ascorbate contrast is **one donor contrast**, repeated in two columns. The difference of differences is zero by construction. This matrix **cannot** test target-specific selectivity, orientation effects, spin accessibility, or faster repair. All eight exact archived geometries were subsequently rescored at PBE0; results are below.

## ET and path evidence are separate

The [archived vertical separated ET numbers](matched_endpoints.csv) are positive for ascorbate (+34.91/+48.24) and sulfur-deprotonated cysteine persulfide (+12.49/+25.82), dopamine/cyclic order, at the same PBE protocol. These are fixed-solute, equilibrium-continuum electronic contrasts; no non-equilibrium solvent response or electronic coupling was calculated. Sulfur-deprotonated CysSS⁻ is **not** the CysSSH microstate used in the H-transfer matrix. The missing CysSSH oxidation point now converged: same-level vertical separated ET is **+59.68 / +73.01** kcal/mol (dopamine/cyclic), much more uphill than CysSS⁻, without establishing a rate. That new point used 14,080 actual XC points, 420 MB configured, 356 MiB observed peak, one thread, 50.2 s; doublet ⟨S²⟩ = 0.75144.

[Prior mode and downhill checks](OUTCOMES.md#completed-continuation-saddle-identity-and-downhill-checks) produced two exploratory ascorbate paths at xTB; neither CysSSH candidate passed the full connection gate. For the cyclic CysSSH candidate, both downhill traces reached the H-on-acceptor side; this is not a verified connection. The [cyclic ascorbate PBE midpoint](../../../redox-mechanism-notes/mapped-pathway-pilots/README.md) is a spin/state diagnostic; its hybrid checks are separate from this isolated-species panel. After resolving the comparable electronic states, the next path work is to start CysSSH from **independently optimized donor-H and acceptor-H encounter basins** rather than rescore an unverified saddle as though it had an IRC.

## New check: cysteine perthiyl radical termination endpoint

The archived intact Cys–S₄–Cys candidate, with three S–S contacts near 2.04, 2.08 and 2.04 Å, gives **−37.49 kcal/mol** relative to two separated cysteine perthiyl radicals. Model: spin-polarized doublet and restricted singlet GFN2-xTB via tblite 0.8.0, ALPB water, default quadrature, one thread, no explicit memory cap, peak process RSS 81.1 MiB; frozen final-energy points took 0.02 and 0.12 s. This is a balanced closed-shell endpoint for one archived dimer geometry, not proof of spontaneous termination, spin pairing, kinetic competitiveness with O₂, cytoprotection, or a solution free energy. The matched fixed-geometry PBE/6-31+G DF-J/ddCOSMO water grid-0 comparison is **−20.91 kcal/mol**. The new dimer point took 237.7 s, one thread, 420 MB configured and 519.6 MiB observed peak. The sign survives; the electronic driving force is 16.58 kcal/mol smaller at PBE.

## Completed PBE0 sensitivity check

| Donor | Dopamine semiquinone | Leukoaminochrome-o-semiquinone |
|---|---:|---:|
| Ascorbate monoanion | −12.47 | −4.30 |
| Cysteine persulfide | −13.05 | −4.88 |

Electronic kcal/mol. Model: PySCF 2.14.0 PBE0/6-31+G, DF-J/def2-universal-jfit with non-fitted exchange, ddCOSMO water, same XC grid 0 (13,464–18,744 actual points), one thread, 420 MB configured; observed peaks 401–438 MiB, wall 34.8–245.4 s. All eight points passed the recorded geometry, convergence and spin checks. **Donor order reverses:** ascorbate leads by 1.29 kcal/mol at PBE, cysteine persulfide by 0.58 at PBE0. Neither is a robust winner by endpoint energy. Both models retain a substantial cyclic penalty (9.17 PBE, 8.17 PBE0), which remains a shared reference-state contribution, not a donor×target interaction.

## Independent cysteine persulfide path pilot

Separately assembled reactant and product encounter geometries were briefly prepared with a restraint and released. Three donor-H starts converged with intact mapping; one of three O–H starts converged and kept the same off-path H and heavy-atom graph. The other product starts hit the force/step cap or a nonconverged SCF. The mapped CysSSH S–H/O–H distances changed from 1.375/1.635 Å in the selected donor-bound basin to 5.144/0.969 Å in the independently relaxed acceptor-bound basin; maximum forces 0.02155/0.02128 eV/Å. The attempted direct NEB band between these independent basins stopped on nonconverged SCF. Both sides therefore supply geometry seeds, but there is **no validated connecting saddle or IRC**. The same product seeding procedure for ascorbate produced an altered heavy-atom graph and was rejected rather than treated as a comparator endpoint. The prior mapped ascorbate path evidence remains distinct.

Model: GFN2-xTB/tblite 0.8.0, ALPB water, default quadrature, spin-polarized doublet, one thread, no explicit memory cap; basin runs peaked at 88 MiB, the direct NEB pass 126 MiB. See [hybrid and independent-basin evidence](repair-hybrid-basin-evidence.json) for the exact result ledgers and scripts. A separately initialized restrained continuation is a saddle-seeding test, not a barrier.

### Targeted saddle continuation recovered opposite attachment endpoints

Both neighbor-seeded restrained cuts accepted all nine frames (off-path H attachments checked); the offsets are biased sampling, not barriers. One of the two new unrestrained dimer searches converged below the force threshold. The accepted candidate from the donor-side cut has max force **0.02043 eV/Å**, S–H **1.460 Å**, O–H **1.394 Å**, and one substantial imaginary mode (**464.85i cm⁻¹**, finite difference ±0.0075 Å; one above the 25i cm⁻¹ threshold). The mode shortens one bond while lengthening the other. From opposite displacements, unrestricted local descents went to **O–H 0.978 Å** and **S–H 1.406 Å**, respectively, with off-path H attachments unchanged and final max forces 0.0181/0.0192 eV/Å. This resolves the old same-side endpoint ambiguity for this candidate by mode displacement and relaxation, **not** by a strict stationary-point/IRC validation. The second dimer search hit the 150-step cap at 0.0492 eV/Å and is rejected.

The local electronic rise over the descended S–H structure is only **0.062 kcal/mol**, which is too small to use as a credible barrier with these geometry tolerances and this method. Next gate: tighter stationarity and a true path check; then hybrid, spin-tracked calculations on the same mapped complexes before discussing kinetics. Model: spin-polarized GFN2-xTB/tblite 0.8.0, ALPB water, default quadrature, one CPU thread per attempt, no explicit memory cap; accepted candidate Hessian and both mode-displacement descents took 114 s total, 119 MiB process peak. [Coordinates, Hessian diagnostics, endpoint records and code](cys-saddle-continuation-evidence.json).

A [bounded discrete mass-weighted descent check](cys-mass-weighted-trace.json) reached O–H 0.981 Å on one side but stalled at its 130-step cap on the other (S–H 1.431 Å, O–H 1.439 Å, still shared). Both curves decreased monotonically, but the latter does **not** independently verify a donor-bound IRC. Keep the opposite local relaxations as candidate-level evidence, not connected IRCs.
