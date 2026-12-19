# Two donors × two neutral semiquinones: matched repair audit

The donor panel is held fixed: ascorbate monoanion and sulfur-protonated cysteine persulfide (the archived zwitterion). The two targets are archived **neutral** dopamine semiquinone (unprotonated amine) and neutral leukoaminochrome-o-semiquinone. These reference microstates do not assign aqueous populations. All numbers in this note are electronic energies, not free energies, transition barriers, or rates.

## Net H-transfer endpoint matrix

Recomputed from the eight archived energies, with geometry SHA-256, elemental balance, total charge, convergence and doublet-spin checks applied. No PBE point was rerun.

| Donor | Dopamine semiquinone | Leukoaminochrome-o-semiquinone |
|---|---:|---:|
| Ascorbate monoanion | −12.96 | −3.79 |
| Cysteine persulfide | −11.67 | −2.50 |

Model: PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water, XC grid 0 (13,464–18,744 actual points for these eight entries); one CPU thread and 420 MB configured per point, observed peaks 354–442 MiB and 31–77 s in the original runs. Fixed archived geometries have different premethod histories. Units: kcal/mol. See [point-level records](species.csv) and [archived source coordinates](reproduction.zip).

For separated species, each entry is a donor term plus a target term. Thus the +9.17 kcal/mol cyclic penalty is **one acceptor contrast**, repeated in two rows; the +1.29 kcal/mol CysSSH-minus-ascorbate contrast is **one donor contrast**, repeated in two columns. The difference of differences is zero by construction. This matrix **cannot** test target-specific selectivity, orientation effects, spin accessibility, or faster repair. The same eight geometries are being rescored with PBE0, holding basis, solvent and XC grid fixed, to test the functional sensitivity of those two contrasts. Unfinished points are not treated as zero.

## ET and path evidence are separate

The [archived vertical separated ET numbers](matched_endpoints.csv) are positive for ascorbate (+34.91/+48.24) and sulfur-deprotonated cysteine persulfide (+12.49/+25.82), dopamine/cyclic order, at the same PBE protocol. These are fixed-solute, equilibrium-continuum electronic contrasts; no non-equilibrium solvent response or electronic coupling was calculated. Sulfur-deprotonated CysSS⁻ is **not** the CysSSH microstate used in the H-transfer matrix. ET for CysSSH itself remained incomplete in the archive; its missing oxidized endpoint is queued separately.

[Prior mode and downhill checks](OUTCOMES.md#completed-continuation-saddle-identity-and-downhill-checks) produced two exploratory ascorbate paths at xTB; neither CysSSH candidate passed the full connection gate. For the cyclic CysSSH candidate, both downhill traces reached the H-on-acceptor side; this is not a verified connection. The [cyclic ascorbate PBE midpoint](../../../redox-mechanism-notes/mapped-pathway-pilots/README.md) is a spin/state diagnostic; its hybrid checks are separate from this isolated-species panel. After resolving the comparable electronic states, the next path work is to start CysSSH from **independently optimized donor-H and acceptor-H encounter basins** rather than rescore an unverified saddle as though it had an IRC.

## New check: cysteine perthiyl radical termination endpoint

The archived intact Cys–S₄–Cys candidate, with three S–S contacts near 2.04, 2.08 and 2.04 Å, gives **−37.49 kcal/mol** relative to two separated cysteine perthiyl radicals. Model: spin-polarized doublet and restricted singlet GFN2-xTB via tblite 0.8.0, ALPB water, default quadrature, one thread, no explicit memory cap, peak process RSS 81.1 MiB; frozen final-energy points took 0.02 and 0.12 s. This is a balanced closed-shell endpoint for one archived dimer geometry, not proof of spontaneous termination, spin pairing, kinetic competitiveness with O₂, cytoprotection, or a solution free energy. A matching PBE point on the intact dimer is queued.
