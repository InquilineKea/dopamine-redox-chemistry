# Aminochrome and 5,6-dihydroxyindole: endpoint pilot

The lowest sampled 5,6-dihydroxyindole (DHI) geometry lies **27.92 kcal/mol below aminochrome** in GFN2-xTB/ALPB water. Both neutral closed-shell models have the same formula, C₈H₇NO₂. The sampled DHI geometries put its endpoint 25.02–27.92 kcal/mol below the single aminochrome seed. All six ETKDG starts relaxed within the geometry/force gate; these are starts, not necessarily six distinct minima.

| Method and geometry | Solvent and grid | Configured load | Measured process RSS | Electronic ΔE, DHI − aminochrome |
|---|---|---|---:|---:|
| GFN2-xTB via tblite 0.8.0; independent LBFGS relaxation, topology gate, max force ≤0.025 eV/Å | ALPB water; default quadrature, actual point count not recorded | 1 CPU thread; memory cap not configured | 119.2 MiB | −27.92 kcal/mol |

This supplies **only the two ends**. It is not evidence that aminochrome rearranges directly, rapidly, or through the proposed quinone-methide tautomer. It does not supply a saddle, neither rate nor free energy, and does not compare aminochrome to **leukoaminochrome** (a different redox state and formula). The polarized-basis DFT check is below; quinone-methide/solvent-relay paths remain separate.

[Reproduction bundle](evidence.json): recover the values into files with the indicated relative paths, then run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python dhi/pilot.py prep` from the restored parent with NumPy, ASE, RDKit and tblite installed. Use `python dhi/pilot.py AC` and `python dhi/pilot.py DHI` for the separate PySCF single points. Record the actual emitted model and grid, and never mix xTB and DFT total energies in one difference.

## Polarized-basis DFT check

Both electronic energies converged at **PBE/def2-SVPD, DF-J/ddCOSMO water, PySCF 2.14.0, XC grid 1 (74,224 points each)** on their respective GFN2-xTB/ALPB-water relaxed geometries. One CPU thread and 800 MB configured per point; measured RSS 806–809 MiB, SCF wall times 111 s (DHI) and 194 s (aminochrome). The matched electronic difference is **−13.04 kcal/mol** versus −27.92 from xTB: the sign survives, while the size drops by 14.87 kcal/mol. The aminochrome DFT energy was reused from the oxygen pilot at its neutral xTB geometry (maximum Cartesian component difference from the xTB endpoint here: 0.00030 Å). [Raw point records and exact geometries](pbe-evidence.json). No transition state, rate, free energy, or intervening tautomer was resolved.

## Same-formula quinone-methide candidate

On the neutral DHI scaffold, enumerate valid closed-shell valences after moving one phenolic proton to C2 or C3 while retaining N–H. Among those four targeted H-location assignments, one furnished a neutral closed-shell Kekulé structure on the unchanged heavy-atom graph: **O6 → C2**, `O=C1C=C2NCC=C2C=C1O`. This is a neutral C₈H₇NO₂ quinone-methide **candidate**, not a borrowed literature atom map. Four ETKDG starts retained the intended connectivity after GFN2-xTB/ALPB water relaxation.

| Model | Candidate relative to DHI | Candidate relative to aminochrome |
|---|---:|---:|
| GFN2-xTB / ALPB water; default quadrature | +16.76 | −11.15 |
| PySCF 2.14.0 PBE/def2-SVPD DF-J/ddCOSMO water, XC grid 1 | +5.05 | −7.99 |

Units are kcal/mol, electronic energies. Both methods put the candidate between aminochrome and DHI, with a substantial model dependence in spacing. PBE reuses the two previously converged matching reference points; the candidate used 74,224 XC points, 1 CPU thread, 800 MB configured, 807 MiB measured peak RSS and 156 s. The xTB relaxation used 1 thread, no explicit memory cap, and 119 MiB measured process peak. [Exact geometries, results and scripts](quinone-methide-evidence.json).

**Reference correction:** the approximately +6 kcal/mol aqueous DHI-tautomer comparison in the roadmap comes from [Il’ichev and Simon (2003)](https://doi.org/10.1021/jp034702x), not a measured barrier or a 2009 Pezzella result. Their comparison uses B3LYP/PBE0 and CPCM; the close PBE number here does not establish the identical geometry, an intermediate on the native aminochrome route, or a rate. [Isotopic evidence in a related dopachrome system](https://www.sciencedirect.com/science/article/abs/pii/S0040403900793944) is separate from a verified native dopamine aminochrome path. The next gate is an atom-mapped, proton-balanced relay with connectivity checked on both sides of a saddle.

## Mapped relay cuts

The three separately relaxed structures were reordered against one checked heavy-atom scaffold. In the isolated-fragment bookkeeping, AC → candidate moves one H from C3 to O5, while candidate → DHI moves one H from C2 to O6. In a water relay, the actual labeled H atoms are exchanged stepwise with water rather than one H crossing the full donor–acceptor distance. AC and the quinone-methide starting donor–acceptor separations are 4.91 and 5.87 Å respectively.

| Leg | One water, +/− orientations | Two waters, +/− orientations |
|---|---:|---:|
| Aminochrome → candidate | 4/5, 4/5 | 4/5, 4/5 |
| Candidate → DHI | 4/5, 4/5 | 4/5, **5/5** |

Five biased geometry frames for each leg/orientation, GFN2-xTB/tblite 0.8.0, ALPB water default quadrature, 40 eV/Å² distance restraints, 1 CPU thread, no configured memory cap, up to 83.1 MiB measured process peak. An eligible frame met the constrained force criterion, kept off-path bonds of the mapped molecule and spectator water hydrogens, and put each H within 1.48 Å of its closest heavy atom. Off-path topology was referenced to the isolated endpoints plus intact waters, not to potentially clashing assembled coordinates. Rejected cuts are missing the central frame; high apparent energies from those frames are not interpreted.

For the sole intact cut (second leg, two waters, negative normal), the unbiased xTB points relative to the first constrained frame are 0, +14.04, +26.88, +7.36, and −8.24 kcal/mol. This establishes **a candidate for that leg**, not a continuous minimum-energy path, not a transition state, and not evidence two waters beat one thermodynamically. The first-leg midpoint remains rejected even with two waters; strengthen sampling or change the relay geometry rather than calculating a barrier from those frames. [Atom maps, point records and accepted geometries](native-water-relays.json).

## First-leg recovery: resolved initial proton hop, not the whole leg

**Neighbor-seeded continuation rescued the missing midpoint.** Holding the non-transferring X–H distances in the geometric search, trying three progress schedules for the three proton movements, and scanning from both ends gave **12/12 midpoint seeds and 108/108 constrained frames** that passed the explicitly stated graph, distance and force gates. The sampled unbiased energies rise 6.93–10.93 kcal/mol along those *biased geometry* cuts; those numbers are not barriers. The independent unrestrained seven-image NEB bands both converged in the non-climbing phase, but climbing image searches failed the force target; their two sampled rises (21.52 and 21.77) are not accepted barriers either.

The uphill region nevertheless seeded an **unrestrained, locally optimized xTB first-order saddle for the initial C3→water proton motion**. Two dimer attempts from biased cuts failed; an unrestrained band seed and projected Newton refinement reached **0.00133 eV/Å maximum force**, with one internal imaginary mode **614.2i cm⁻¹** (613.5i with a smaller finite-difference step, Cartesian mode overlap >0.99999). C3's departing H accounts for **78.8%** of the squared Cartesian mode norm; the O5-bound proton in the proposed complete relay barely participates. A small displacement in either direction lowers the electronic energy.

The mass-weighted descent traces move in the intended directions. Separate optimizations of their endpoints give C3–H / H–water-O distances **1.094/2.079 Å** (C-bound) and **1.714/1.026 Å** (water-bound). The downhill trace on the C-bound side hit its step cap before the endpoint optimization; its relaxed endpoint retained a soft **16.5i cm⁻¹** mode. The water-bound endpoint's lowest mode was +25.4 cm⁻¹, but the energy well is shallow: **0.20 kcal/mol** below the saddle, versus **19.48 kcal/mol** relative electronic energy of the saddle above the relaxed C-bound geometry. This brackets the local proton-transfer event at xTB level. The water-bound geometry **is not quinone methide** (the last H remains on water, >3.2 Å from O5), and there is no full IRC to the quinone-methide or DHI products. The local barrier estimate is not a free-energy barrier or a rate, and the shallow well could disappear with a different method or solvent arrangement.

All calculations in this section use **GFN2-xTB via tblite 0.8.0 / ALPB water**, default quadrature, one CPU thread, no explicit memory cap, with per-process peak RSS under 90 MiB in the saddle diagnostics. Constraining forces were used only in the geometry scans, not the final stationary-point search, its Hessian, or downhill calculations. [Point records, code, saddle and end geometries](first-hop-stationary-point.json).

## Robust to small water displacements at GFN2, not to a method change

At GFN2-xTB/ALPB water, **13/13** starts from the C3-bound geometry returned to C3 and **13/13** starts from the first-water-bound geometry stayed water-bound. This included each unperturbed point and separate translations of water 2 by ±0.12 or ±0.25 Å along and perpendicular to the water–water axis, or rotations by ±12° or ±25°. All converged, preserved off-path graph, and retained attached hydrogens. In the water-bound group, water 2 remained **4.09–4.20 Å from O5**, not positioned to finish the relay. This is a local basin test, not independent solvent-microstate or ensemble sampling.

| Method scored on the same three GFN2-water geometries | Candidate minus C3-bound point | Candidate minus water-bound point |
|---|---:|---:|
| GFN2-xTB / ALPB water | +19.48 | +0.20 |
| GFN1-xTB / ALPB water | +36.18 | −3.50 |
| GFN2-xTB / gas | +43.20 | −9.05 |

Numbers are electronic kcal/mol; comparisons at GFN1 and in gas do **not** identify a stationary point or a barrier. More importantly, **unrestrained GFN1-xTB/ALPB-water relaxation returned both starting geometries to C3-bound H** (C3–H ≈1.093 Å in each). The unchanged off-path covalent graph and atom counts were verified. This does not rule out another water-bound minimum elsewhere, but the specific shallow GFN2 state is not robust to changing xTB model. Gas is a fixed-geometry dielectric control only.

Both xTB variants use tblite 0.8.0, default quadrature, one CPU thread, no configured memory cap, and up to 86.2 MiB measured process peak across this sensitivity check. [Seeds, protocols, outcome and position statistics](first-hop-sensitivity.json). The next discriminating step is to compare **the same three geometries at matched DFT**, then test the gradient and separately relax both endpoints using that method. Only a stationary DFT saddle, mode analysis and connected path could establish the DFT mechanism.

## Preorganized water wires and the first matched DFT force

**O5 capture is geometrically accessible in the two-water xTB model.** Starting from the same 12 mapped two-water conformations (four wire placements, three initial proton maps), 7/12 passed the geometry and convergence gates and ended with the O5 proton after a restrained wire preparation followed by unrestrained release; 5/12 passed and had the same O5-bound map after direct, unrestrained relaxation. The two extra qualifying contrasted controls also put H nearest O5, but one failed force convergence and one failed off-path geometry/attachment checks. This is a difference in *accepted relaxed structures*, not a statistically measured effect of preorganization on reaction probability. All 12 tested three-water seeds failed at least one checkpoint; these starts do not establish a water-count preference. In accepted two-water products, the final water is 2.71–2.75 Å from O5, versus 4.09–4.20 Å in the stalled first-water basin. These are different relaxed structures, not a controlled distance-only causal comparison. Geometry setup and release are not an IRC or simulated reaction.

Model for the wire tests: GFN2-xTB/tblite 0.8.0, ALPB water, default quadrature, one CPU thread, no explicit memory cap, measured peak ≤86 MiB. Preparation uses 2.5 eV/Å² restraints on successive donor/water/acceptor heavy-atom distances; both final arms are unrestrained.

**The xTB saddle geometry fails stationarity at PBE.** The matched single point converged, and the analytic gradient at that exact geometry (from the saved converged orbitals) gave maximum force **1.109 eV/Å** (on C5) versus **0.00133 eV/Å** at xTB. The PBE force projects **−0.878 eV/Å** onto the normalized Cartesian xTB mode oriented toward opening C3–H and forming water–H; locally it pushes the proton back toward carbon along that mode. Energy reconstructed from the saved density agrees within 3.64×10⁻¹² Eh; vector net force is <3×10⁻¹¹ eV/Å per Cartesian component with grid response enabled. This rejects the **geometry** as a PBE stationary point; a distinct saddle or water-bound minimum elsewhere is not ruled out. Matched PBE endpoint energies and endpoint relaxation are separate tests.

DFT: PySCF 2.14.0 PBE/def2-SVPD, DF-J/def2-universal-jfit, ddCOSMO water, XC grid 1 (94,472 points), one CPU thread, 950 MB configured. At the candidate: convergence wall 306 s, 977 MiB peak; force wall 101 s, 955 MiB peak. [Inputs, raw result records and scripts](preorganized-water-and-pbe-force.json).

## Matched PBE endpoint comparison completed

All three PBE electronic states converged on the original xTB geometries (intact neutral C₈H₁₁NO₄ two-water clusters, identical atom mapping and method).

| Geometry (from xTB) | GFN2-xTB ΔE | PBE ΔE |
|---|---:|---:|
| C3-bound relaxed endpoint | 0.00 | 0.00 |
| First-hop xTB saddle | +19.48 | +21.29 |
| First-water-bound relaxed endpoint | +19.28 | **+22.86** |

Units are kcal/mol relative to the C3-bound geometry separately at each level. Thus the PBE water-bound geometry is **1.57 kcal/mol above** the xTB saddle geometry, reversing the shallow ordering. It is also not stationary under PBE: grid-response analytic force peaks at **1.251 eV/Å on H15**. Projecting relative forces along the current separations gives −1.440 eV/Å along increasing C3–H and +2.332 eV/Å along increasing water-O–H, favoring the return direction at this geometry. Rebuilt SCF energy error 1.59×10⁻¹² Eh; net force negligible. A proposed step with **0.080 Å maximum atomic displacement** shortened C3–H from 1.714 to 1.623 Å and stretched water–H from 1.026 to 1.175 Å, but the reconverged energy increased **8.49 kcal/mol**. Reject that geometry change as an optimization step. The analytic force describes the local slope, not a valid finite step of arbitrary size; the next check is a smaller trust-region step and eventual separate endpoint relaxations. No disappearance of all water-bound basins or rate is asserted.

Electronic model: PySCF 2.14.0 PBE/def2-SVPD, DF-J/def2-universal-jfit, ddCOSMO water, XC grid 1 (94,472 points), 950 MB configured. The three matched single points used 1 thread and took 295–334 s, with 977–978 MiB process peaks. The water-bound force used 1 thread, 101 s and 955 MiB peak; the 0.080 Å trial used 2 threads, 157 s and 957 MiB peak. [Raw points, gradient and input checksums](first-hop-matched-pbe-endpoints.json).

### The small trial passed its energy test

Reducing the same force-directed trial from 0.080 to **0.012 Å maximum displacement** makes the reconverged PBE energy fall **2.02 kcal/mol** (local first-order prediction −2.70). C3–H15 shortened **1.714 → 1.701 Å**, and water1–H15 stretched **1.026 → 1.048 Å**. This is a verified downhill step **with a local component toward returning that proton**, not a completed relaxation, a basin assignment, or a DFT reaction path. The coupled water motions are part of this step, not frozen.

PySCF 2.14.0 PBE/def2-SVPD, DF-J/ddCOSMO water, XC grid 1 (94,472 points), two threads and 950 MB configured, 957 MiB process peak, 126 s for the small-trial SCF. [Trial coordinates, hashes and restart scripts](waterbound-pbe-small-step.json).

### Second accepted PBE relaxation step

A second grid-responsive gradient calculation and a **0.012 Å** maximum-displacement trial lowered the electronic energy by a further **1.29 kcal/mol**. After the two accepted steps, C3–H15 has shortened **1.714 → 1.683 Å**, and first-water–H15 has lengthened **1.026 → 1.068 Å**; this is continued motion toward C3 but **the proton is still closer to water**. Maximum force at the first accepted trial was 0.830 eV/Å; no stopping geometry is claimed. Model: PySCF 2.14.0 PBE/def2-SVPD DF-J/ddCOSMO water, grid 1 (94,472 points), 1 thread, 950 MB configured and 956 MiB process peak on the continuation; restarted SCF wall time 252 s, separate from earlier force evaluation. [Accepted point and saved force](waterbound-pbe-second-step.json).

## Matched Rowan hybrid pilot: both runs reached the credit cap

The two archived neutral singlet, 24-atom aminochrome + 2 H₂O starts were sent as optimizations only. Rowan logged **GPU4PySCF, ωB97M-V/def2-SVPD/CPCM water, Rapid**, with a 20-credit limit on each workflow; XC grid, compute load and per-run billed total were not exposed in the checked result. No frequencies were requested.

| Start | Rowan stop | Last displayed step | Last step energy (Eh) | RMS / max gradient (Eh/Å) |
|---|---|---:|---:|---:|
| C3-bound | Credit limit exceeded | 17 / 17 | −666.4676970 | 0.001241 / 0.005024 |
| Water-bound | Credit limit exceeded | 15 / 15 | −666.4308610 | 0.004397 / 0.026021 |

Neither workflow returned a converged optimization. The last saved energies are not relative energies of minima, and the result does not decide whether the two starts relax to the same basin. Do not launch a connecting saddle or frequency jobs on these incomplete outputs. Resume both from saved geometries if those can be exported, at one common level and under an explicit credit budget, or continue local optimization with its different model clearly labeled. No additional runs were submitted on this check.
