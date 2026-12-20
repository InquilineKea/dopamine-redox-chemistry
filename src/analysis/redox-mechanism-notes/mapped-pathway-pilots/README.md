# Parallel pilots from the gap map

These are constrained **GFN2-xTB/ALPB water** geometry searches (tblite 0.8.0, default quadrature, one thread per point, 40 eV/Å² harmonic restraints, peak ≤87 MiB observed per point), not DFT saddles. The listed energies recompute the xTB potential without the bias term at biased geometries. A frame was eligible only if relaxed at the constrained force tolerance, retained off-path covalent connectivity, and no H had its nearest heavy atom beyond 1.48 Å. Passing this filter is not a proof of a continuous elementary path or the correct electronic state.

| Scan | Eligible frames | Important finding |
|---|---:|---|
| Original-water placement, two proton labels exchanged | 3/7 | Rejected due to off-path topology or convergence. Those waters were spectators relative to the intended relay. |
| Repositioned bridging water, first orientation | 7/7 | Maximum nearest H–heavy distance 1.275 Å across frames. Unbiased sampled interior rise +12.74 kcal/mol relative to its constrained first image; **not a barrier**. |
| Repositioned bridging water, opposite orientation | 0/7 | Off-path connectivity or force gate failed despite no fully detached H; not a candidate. |
| Ascorbate + neutral cyclic semiquinone, approach A | 7/7 | Charge −1 doublet, sampled interior rise +16.59 kcal/mol. |
| Same radical pair, approach B | 7/7 | Sampled interior rise +15.11 kcal/mol. Neither rise is a saddle, barrier, or rate. |

The water-relay scan starts **after** C–N closure; it does not validate the preceding closure saddle. Its swapped labels test a water molecule replacing one H by handing off another, not the same H teleporting between endpoints. The ascorbate test uses the neutral cyclic radical and AscH⁻, not the historical dianion. The neutral radical geometry is the archived 0/2 microstate; this is not a population weighting.

Matched PBE/def2-SVPD DF-J/ddCOSMO water grid-1 rescoring of representative frames is in progress. A separate enzyme-free branch compares the authentic full-length C4 glutathionyl diol and quinone conjugates by balanced oxidation exchange with aminochrome, on archived geometries. It is not an active-site GST reaction. The status of the separate electronic endpoint comparison is below. [Scripts, atom-mapped coordinates and per-frame diagnostics](evidence.json).

## Full-length C4 glutathionyl adduct: first balanced exchange

`reduced C4–GS conjugate⁻ + aminochrome → oxidized C4–GS conjugate⁻ + leukoaminochrome`. Both sides contain C₂₆H₃₀N₅O₁₀S and total charge −1, with closed-shell fragments. The glutathionyl C–S linkage is retained. On the four archived geometries, **ΔE = −7.30 kcal/mol** with **GFN2-xTB via tblite 0.8.0 / ALPB water, default quadrature** (1 thread, no explicit memory cap, 84.5 MiB process peak, 0.01–0.25 s per point). In this model, the conjugated diol is not protected against the *specific formal exchange* with aminochrome on thermodynamic grounds. That does not demonstrate spontaneous oxidation, identify the kinetics or mechanism, model reaction with O₂/superoxide, or contradict experimental resistance to particular oxidants.

For the matched PBE/def2-SVPD DF-J/ddCOSMO-water, XC grid-1 exchange, unmodified aminochrome and leukoaminochrome have converged (1 thread, 1,000 MB configured, 74,224–79,168 actual XC points, 82–156 s, 948–955 MiB process peaks). **The DFT exchange is not yet accepted:** both conjugate energies are required. The first DFT relay pair is reported below. [Inputs, point records, and restart scripts](exchange-checkpoint.json).

## DFT recut: post-closure water relay

Both selected structures (frames 0 and 3 of `relayplus`) pass the same atom order, charge, multiplicity, input hash and SCF convergence checks. **Frame 3 lies +7.53 kcal/mol above frame 0 in PBE**, versus **+12.74** in GFN2-xTB on the *same* constrained geometries. PBE retains the uphill direction for this pair but lowers the gap by 5.21 kcal/mol. PySCF 2.14.0 PBE/def2-SVPD DF-J/ddCOSMO water, XC grid 1 (99,416 points each), one thread, 850 MB configured; wall times 134 and 301 s, measured peak RSS 871 and 899 MiB. The frame-0 SCF restart used orbitals from the interrupted same-geometry checkpoint as a guess; frame 3 ran from scratch.

This is after C–N closure, **not a ring-closure barrier**. A two-point recut has no local maximum or validated saddle; the two H labels are mapped, but the minimum-energy route, effect of adding the relay relative to a water-matched control, and kinetics are still open.

## Neutral cyclic radical + ascorbate encounter: electronic state gate

The first DFT snapshot converged (⟨S²⟩ 0.75593, total charge −1). The cyclic radical fragment carries 99.32% of net Mulliken spin (99.85% by Löwdin); there is no appreciable initial spin leakage to ascorbate. This is an **encounter geometry**, not a handoff result. The matching interior point is reported below; product relaxation and a saddle remain unverified. PySCF 2.14.0 PBE/def2-SVPD, DF-J/ddCOSMO water, XC grid 1 (156,160 points), two threads, 850 MB configured (1,116 MiB measured process peak), 944 s this restart including reconvergence from a same-geometry orbital guess. [Inputs and fragment spin results](ascorbate-encounter-frame.json).

## Matched ascorbate transfer-region diagnostic

On the same atom-mapped, constrained geometries, the **frame-3 minus frame-0** energy difference is **+19.95 kcal/mol at PBE** versus **+16.59 at GFN2-xTB**. The nominally transferring H is 1.446 Å from the ascorbate O and 1.397 Å from the cyclic O at frame 3. Net spin goes from ~99% on the cyclic fragment in the encounter geometry to **approximately 50:50 on the two molecular fragments** at frame 3 by both Mulliken and Löwdin populations, with little spin on H itself. This is a change in an adiabatic semilocal electronic state, not proof of a completed radical handoff. The midpoint charge/spin distribution needs a hybrid/density sensitivity check; a related system showed semilocal spin-delocalization sensitivity.

Model: charge −1 doublet, PySCF 2.14.0 PBE/def2-SVPD DF-J/ddCOSMO water, XC grid level 1 (156,160 points at each), two threads, 850 MB configured per point, measured 1,116–1,121 MiB peak and 885–944 s in the recorded runs. Both SCFs passed the numerical/spin and geometry-hash gates (⟨S²⟩ 0.75593 and 0.75278). No internal stability check was run on these two states, and two fixed geometries do not define a barrier, a saddle or a rate. [Matched points and fragment spin code](ascorbate-matched-frames.json).

### Reoxidation follow-up: measured oxidant resistance vs formal exchange

[Segura-Aguilar et al. (1997)](https://pubmed.ncbi.nlm.nih.gov/9038184/) identified the C4-S glutathionyl diol by NMR and found it stable against O₂, superoxide and hydrogen peroxide under their conditions. A Mn(III)–pyrophosphate complex did oxidize it to the glutathionyl quinone. That is an oxidant-specific experimental finding, not universal redox inertness.

The separate computational comparison partitions the balanced aminochrome exchange into two formal H-equivalent transfers through isolated semiquinone states. The first leg is reduced C4–GS + unmodified semiquinone → C4–GS semiquinone + unmodified leukoaminochrome; the second is C4–GS semiquinone + aminochrome → C4–GS quinone + unmodified semiquinone. Atoms and total charge balance separately for each leg. For the comparisons below, oxygens were matched by the bond distance to the indoline nitrogen; crossed-site reference comparisons are in the source ledger, not replicates.

| Matched formal exchange, relaxed endpoints | Electronic ΔE (kcal/mol) |
|---|---:|
| First H equivalent, GSH O20 vs parent O7 (zero-based atom indices) | −1.74 |
| Second H equivalent, same site bookkeeping | −5.56 |
| First H equivalent, GSH O23 vs parent O0 | −5.54 |
| Second H equivalent, same site bookkeeping | −1.76 |
| Net two-H exchange, independent of intermediate | −7.30 |

Model: GFN2-xTB/tblite 0.8.0, ALPB water, default quadrature, spin-polarized doublets, one thread, no explicit memory cap, peak 93.3 MiB. All eight selected states passed the 0.035 eV/Å relaxation and distance-based connectivity gates. The O20 first leg changes from +1.05 on fixed inherited geometries to −1.74 when relaxed; do not assign a robust site preference. The earlier −7.30 frozen exchange is reproduced to 0.001 kcal/mol. The model does not predict a generic energetic block to this exchange; it does not have O₂, peroxide, superoxide, metal, rate or a connecting pathway. The exact matched four-species PBE/def2-SVPD exchange remains pending the oxidized adduct. [Scripts, geometry, resource settings and exact point records](glutathionyl-reoxidation-step-probe.json).
