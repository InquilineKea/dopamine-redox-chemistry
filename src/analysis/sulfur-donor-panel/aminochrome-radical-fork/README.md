# Can the same donor intercept intact aminochrome or only repair its radical?

**Keep three jobs separate:** bare electron transfer into intact aminochrome; addition of one net H equivalent to make a cyclic semiquinone; and a second H equivalent to regenerate leukoaminochrome. The first process produces a radical anion, the second a neutral radical in the modeled microstates. Neither guarantees chain termination.

## Shared acceptor and donor controls

Intact neutral aminochrome (AC), two neutral cyclic radical microstates (one OH on O0 or O7 of the archived leukoaminochrome coordinates), and neutral leukoaminochrome (LAC) are matched within each model and geometry protocol. D–H + AC → D• + AC–H• is **formal 1H/1e** (not a mechanistic HAT assignment); D–H + AC–H• → D• + LAC is repair. The sum with two donor molecules yields LAC **and two donor radicals**, not a closed-shell reduction. For bare first ET, compare the oxidized donor and AC radical anion on the same nuclei as their parent references, with equilibrium continuum in each charge state. This is not a nonequilibrium vertical solvent response.

| Donor | Model | First H (O0 / O7) | Repair (O0 / O7) | Net two donors | Frozen first ET |
|---|---|---:|---:|---:|---:|
| Ascorbate monoanion | GFN2-xTB | +5.90 / +15.09 | +3.21 / -5.98 | +9.11 | +54.70 |
| Cysteine persulfide, S–H zwitterion | GFN2-xTB | -4.88 / +4.31 | -7.56 / -16.76 | -12.44 | +60.75 |
| Trolox carboxylate | GFN2-xTB | +6.23 / +15.42 | +3.54 / -5.65 | +9.77 | +33.66 |
| Ergothioneine thione N site 1 | GFN2-xTB | +12.14 / +21.33 | +9.45 / +0.26 | +21.59 | +45.91 |
| Ergothioneine thione N site 2 | GFN2-xTB | +10.26 / +19.46 | +7.58 / -1.62 | +17.84 | +45.91 |
| Ascorbate monoanion | GFN1-xTB | +5.82 / +12.19 | -2.82 / -9.18 | +3.01 | +49.98 |
| Cysteine persulfide, S–H zwitterion | GFN1-xTB | +10.83 / +17.20 | +2.19 / -4.17 | +13.03 | +70.99 |
| Trolox carboxylate | GFN1-xTB | +6.81 / +13.18 | -1.82 / -8.19 | +4.99 | +38.00 |
| Ergothioneine thione N site 1 | GFN1-xTB | +11.38 / +17.75 | +2.75 / -3.62 | +14.13 | +43.61 |
| Ergothioneine thione N site 2 | GFN1-xTB | +11.44 / +17.81 | +2.80 / -3.56 | +14.24 | +43.61 |

Values in kcal/mol, electronic ΔE; positive is uphill. “Rejected relaxation” results are not used in the corresponding relaxed ranking. The frozen comparisons remain in the raw dataset. Within a model/microstate the difference between “first” and “repair” is a shared acceptor term, not donor-specific selectivity. The two ergothioneine sites share the same first pure-ET state.

## Where both products go

| Product/branch | GFN2-xTB | GFN1-xTB |
|---|---:|---:|
| Deprotonated CysSS⁻ → CysSS•, plus AC radical anion *(frozen geometry)* | +22.96 *(relaxed: +18.46)* | -12.01 *(relaxation rejected)* |
| Two CysSSH + AC → cysteine tetrasulfide + LAC | -49.92 | -44.89 |
| Ascorbate + AC + formic acid → unhydrated DHA + LAC + formate | +15.56 | +16.87 |
| Same, with added water and bicyclic DHA hydrate A | -47.35 | -42.36 |
| Same, with added water and bicyclic DHA hydrate B | -48.01 | -42.89 |

Formic acid/formate balances the extra proton; it is **not a physiological buffer calculation**. Hydrate estimates can differ greatly by model and say nothing about population or rate. An exergonic-looking terminal sulfur product endpoint does not show that recombination wins against oxygen or other sinks.

## Same archived PBE protocol: primary donors

Two new AC electronic points were paired only with hash-matched archived PBE states. The archived single neutral cyclic microstate and isolated geometries are not the separately relaxed xTB ensemble.

| Comparison | Electronic ΔE (kcal/mol) |
|---|---:|
| ascH first H | +10.20 |
| ascH repair | -3.79 |
| ascH net two donors | +6.41 |
| ascH first ET | +48.22 |
| CysH first H | +11.50 |
| CysH repair | -2.50 |
| CysH net two donors | +9.00 |
| CysSS anion first ET | +25.80 |
| Asc buffered net DHA | +28.77 |
| Asc buffered second DHA | +18.57 |
| Asc buffered net hydrate_A | +15.31 |
| Asc buffered second hydrate_A | +5.11 |
| Asc buffered net hydrate_B | +11.27 |
| Asc buffered second hydrate_B | +1.06 |

Mixed geometry histories are retained as archived. PBE method: PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water (Lebedev 7, lmax 3), XC grid 0, one thread and 420 MB configured per point. See raw records for actual grid, RSS and wall time. The archive labels are electronic, not thermal, pH-transformed or activation free energies.

## What closes the fork?

- For covalent interception, use the [existing Cys/NAC/GSH C4 trapping screen](../thiol-reduction-vs-trapping/README.md) and [NMR-identified GSTM2 conjugate](https://doi.org/10.1074/jbc.272.9.5727) as distinct computational and experimental controls. These are not reductions of free semiquinone.
- For net two-H reduction of AC by DHLA, the [conformer-sensitive endpoint and uphill first H](../LIPOATE_AND_ANTIOXIDANTS.md) remain separate from the pathways on this page.
- A strong endpoint for the fully reduced acceptor cannot overrule an uphill first endpoint or establish a concerted path. Donor oxidation products and oxygen-dependent propagation are still unmeasured in this panel. Cysteine-persulfide sulfur protonation is consequential and should not be inferred from a single microstate.

**Resources:** ASE 3.30.0/tblite 0.8.0 GFN2-xTB and GFN1-xTB, ALPB water, default quadrature (accuracy 0.16), one thread per job, no memory cap. Geometry force threshold 0.055 eV/Å with heavy-connectivity and element-scaled H ownership gates. GFN2-xTB 17.7 s, 118.0 MiB peak; GFN1-xTB 22.6 s, 122.4 MiB peak.

[Semiempirical energies and protocol](semiempirical-results.json) · [Matched PBE reconstruction](pbe-reconstruction.json) · [Inputs, scripts and coordinate provenance](reproducibility.json).
