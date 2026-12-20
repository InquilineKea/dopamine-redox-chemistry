# Intact aminochrome: trapping is not the same as keeping the adduct reduced

We compared GSH vs. GSSH and NAC vs. NACET, each as S–H and deprotonated at terminal sulfur. Aminochrome is the **closed-shell cyclic quinone**, not its pre-existing semiquinone. The C4 glutathione diol is the **same product identity** assigned in the GSTM2 paper, not an enzyme-containing simulation. An archived coordinate set of that authentic product was included as an independent starting geometry.

**Result:** Fresh S–H GSH and GSSH trapping endpoints are both downhill in the two xTB models, but the redox exchange with a second aminochrome **favors oxidizing the GSSH adduct (−5.24/−4.74 kcal/mol)** and not the GSH adduct (+0.48/+4.07). This is an endpoint distinction, not a measured oxidation rate. NAC and NACET both trap aminochrome in these models; esterification gives no consistent energetic advantage for trapping or avoiding reoxidation. In the thiolate comparison, GFN1-xTB moved an amino proton onto sulfur in all three GSH starts (S–H 1.329–1.334 Å) and rejected the NAC thiolate geometry. GSSH anion magnitudes differ by ~55 kcal/mol between models; do not rank the thiolates using this pilot.

### Reaction accounting

- **SH trap:** donor–SH + aminochrome → C4-linked catechol conjugate.
- **Thiolate/persulfide anion trap:** donor–S⁻ or donor–SS⁻ + aminochrome → C4-linked catechol **phenolate** (O5 and O6 separately). It is not the protonated catechol product used in the SH row.
- **Adduct redox exchange:** reduced conjugate + aminochrome → oxidized conjugate + leukoaminochrome. A matched phenolate row includes formic acid → formate to balance the extra proton; this is not a modeled physiological buffer.
- **Oxygen comparator:** conjugate + triplet O₂ → oxidized conjugate + H₂O₂ (plus the same formic acid/formate reference for phenolate). This is a formal electronic endpoint, not a mechanism for crossing spin surfaces or capturing oxygen. The two oxidant columns differ by a shared acceptor term, not an extra independent observation for each adduct.

### Electronic energies, kcal/mol

| Donor | Model | C4 trap, S–H | C4 trap, S anion O5 / O6 | Reduced adduct oxidation by AC | Reduced adduct oxidation by O₂ |
|---|---|---:|---:|---:|---:|
| GSH | GFN2-xTB | -34.59 | -30.37 / -26.45 | +0.48 | -50.51 |
| GSSH | GFN2-xTB | -34.57 | -24.66 / -25.12 | -5.24 | -56.23 |
| NAC | GFN2-xTB | -38.04 | -28.92 / -35.63 | -7.16 | -58.15 |
| NACET | GFN2-xTB | -36.44 | -36.13 / -31.08 | -7.65 | -58.65 |
| GSH | GFN1-xTB | -44.85 | not accepted / not accepted | +4.07 | -58.86 |
| GSSH | GFN1-xTB | -38.46 | -81.19 / -82.15 | -4.74 | -67.67 |
| NAC | GFN1-xTB | -45.27 | not accepted / not accepted | -6.31 | -69.24 |
| NACET | GFN1-xTB | -41.82 | -79.33 / -75.41 | -5.68 | -68.61 |

### Phenolate reoxidation, with explicit formic acid reference

| Donor | Model | Exchange vs AC O5 / O6 | Exchange vs O₂ O5 / O6 |
|---|---|---:|---:|
| GSH | GFN2-xTB | -13.31 / -17.24 | -64.31 / -68.23 |
| GSSH | GFN2-xTB | -19.29 / -18.83 | -70.28 / -69.83 |
| NAC | GFN2-xTB | -29.83 / -23.12 | -80.82 / -74.11 |
| NACET | GFN2-xTB | -15.94 / -20.98 | -66.93 / -71.98 |
| GSH | GFN1-xTB | -3.45 / -6.30 | -66.38 / -69.23 |
| GSSH | GFN1-xTB | -8.88 / -7.92 | -71.81 / -70.85 |
| NAC | GFN1-xTB | -22.44 / -17.91 | -85.37 / -80.84 |
| NACET | GFN1-xTB | -8.81 / -12.73 | -71.74 / -75.66 |

**The experimental benchmark comes first.** [GSTM2-2 produces the NMR-identified C4 glutathionyl diol](https://doi.org/10.1074/jbc.272.9.5727). It resisted molecular oxygen, superoxide and peroxide under those study conditions, but could be oxidized by Mn(III)–pyrophosphate. No paper located establishes comparable stability of these GSSH, NAC, or NACET adducts. Even an energetically downhill net oxygen endpoint is compatible with slow or absent oxidation in the assay; it does not override the experimental result.

**Earlier direct-aminochrome results, retained:** [CysSSH C4 attachment −3.79, H₂S₂ −10.62, H₂S −7.36 kcal/mol](../reaction_matrix.csv) at PBE/6-31+G, DF-J/ddCOSMO water, XC grid 0. [GSH and GSSH on identical archived geometries](../../coach-metabolite-benchmark/follow-up/continuation/README.md) shifted from −32.02/−33.18 (GFN2-xTB/ALPB water) to +7.73/−2.53 (COACH/3-21G, reduced quadrature and continuum water). These are not measurements or apples-to-apples functional-only tests. [Our intact-AC vs cyclic-radical donor screen](../aminochrome-radical-fork/README.md) answers a different question, H/ET rather than covalent trapping.

**Numerics:** ASE 3.30.0, tblite 0.8.0, GFN2-xTB / GFN1-xTB ALPB water with default quadrature (accuracy 0.18), triplet O₂ spin-polarized, one thread per model job and no explicit RAM cap. ETKDG starts, force threshold 0.065 eV/Å; matched heavy-atom connectivity, H ownership, stereocenter and C4–S bond checks. Lowest accepted sampled geometry is not a global minimum. No thermal or standard-state corrections, pH populations, reaction path or kinetic rates. GFN2-xTB: 30/30 accepted states, 401.4 s, peak 139.3 MiB; GFN1-xTB: 28/30 accepted states, recovered bounded-run state records; full-panel wall time and peak RAM not recorded.

**PBE cross-check, finalized for this attempt.** On the selected GFN2-xTB/ALPB-water geometries, NAC C4 trapping is **−8.85 kcal/mol** and formal reoxidation of the reduced NAC adduct by a second aminochrome is **+3.64 kcal/mol**. The matched PBE trapping step is less downhill than at xTB, and reoxidation changes sign (GFN2-xTB −7.16; GFN1-xTB −6.31 kcal/mol). Thus even the sign of NAC adduct exchange depends on the model. This is an aminochrome exchange calculation, not oxygen oxidation, a rate, or a free energy.

| NAC reaction | Matched PBE electronic ΔE (kcal/mol) |
|---|---:|
| NAC + aminochrome → reduced C4–NAC adduct | −8.85 |
| Reduced C4–NAC adduct + aminochrome → oxidized C4–NAC adduct + leukoaminochrome | +3.64 |

**NACET follow-up: both missing adducts converged.** The earlier reduced-adduct timeout and the interrupted oxidized-adduct attempt were resolved by restarting from their latest orbital checkpoints. No iteration energies are used. The equations are atom- and charge-balanced and reuse the same accepted aminochrome/leukoaminochrome references.

| Fixed-geometry PBE electronic ΔE (kcal/mol) | NAC | NACET | NACET − NAC |
|---|---:|---:|---:|
| Aminochrome C4 trapping | −8.85 | −2.36 | +6.49 |
| Formal reoxidation of reduced adduct by a second aminochrome | +3.64 | −0.71 | −4.35 |

Esterification weakens the modeled trapping endpoint in the same direction as GFN2-xTB (+1.60) and GFN1-xTB (+3.45). The reoxidation contrast is more model-sensitive: GFN2-xTB −0.49, GFN1-xTB +0.63, PBE −4.35. The **−0.71** NACET result is near zero at this level. NAC is represented as a carboxylate with S–H intact and NACET as the neutral ester with S–H intact; this is a comparison of those modeled solution states, not an isolated electronic substituent effect, pH-transformed equilibrium, oxygen assay, or rate.

NACET restart settings: unchanged electronic model and geometry protocol, with **3 threads** and **1,000 MB LOAD** per point. Reduced adduct: **37,872 XC points, 104.0 s, 750.0 MiB peak RSS**. Oxidized adduct: **36,632 XC points, 167.9 s, 747.4 MiB peak RSS**; initial level shift removed before final convergence. The six-point resource summary below refers to the preceding benchmark only.

[Validated component results](pbe-results.json): PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water (Lebedev 7, lmax 3), XC grid 0, one thread, LOAD 650 MB configured per point. Across six accepted points: 16,264–32,600 actual XC points, 399–673 MiB peak RSS, 46–359 s wall time per point. Reused references and checkpoint restarts are kept distinct from the original xTB endpoints.

[Computed energies and per-conformer gates](adduct-results.json) · [Scripts, archived authentic product and accepted structures](reproducibility.json) · [What PBE means](PBE_NOTE.md).
