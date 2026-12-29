# A density-sensitive H-transfer benchmark and what it says about leukoaminochrome

**The clearest result is methodological.** On one catechol self-exchange geometry pair, self-consistent r²SCAN-3c gave an electronic barrier of **5.47 kcal/mol**, versus **14.88** from DLPNO-CCSD(T). A hybrid gave **14.33** at the reference basis, and evaluating r²SCAN-3c on ROHF orbitals gave **14.15**. In a separate leukoaminochrome case, a hybrid re-score changed the shape of a scan enough to invalidate a screening decision. Neither result establishes a universal barrier correction or an NQO1-driven futile cycle.

[Overview](../README.md) · [Validation record](record/requirements_status.md) · [Raw benchmark outputs](record/raw_benchmark/) · [Review brief](REVIEW_BRIEF.md)

> **Corrected polysulfide comparison (diallyl S₄): no robust channel preference.** On the original frozen conformers, the tested DFT models favored terminal-sulfur products and GFN2-xTB favored carbon-channel products. That apparent DFT consensus did **not** survive broader conformer sampling. In the 112-point ORCA 6.1.1 revDSD-PBEP86-D4/2021/def2-TZVPPD, CPCM water re-score (default XC grid; resource data in the run archive), the carbon-minus-terminal contrast moved from **+2.21 kcal/mol** on the historical frozen conformers to **−1.08** for the sampled electronic minima and **−0.56** for the restricted conformer-weighted electronic score. These are near-zero model-dependent contrasts, not a demonstrated reversal in selectivity, reaction barriers, or full aqueous free energies. The original [model matrix](analysis/sulfur-donor-panel/allyl-polysulfides/model-comparison/README.md) is historical; see the [expanded conformer audit and retraction](analysis/sulfur-donor-panel/allyl-polysulfides/conformer-resolved-s4/README.md).

> **Separate mechanical comparison:** See the [six-Hessian dopamine/DOQ/leukoaminochrome/aminochrome pilot](analysis/dopamine-curvature/README.md). It uses GFN2-xTB on monomers and does not validate the radical-transfer barriers or the proposed cycle.

> **Downstream study design:** The [NQO1-loss model](analysis/nqo1-loss/README.md) and [synthetic held-out benchmark](analysis/nqo1-loss/DESIGN_BENCHMARK.md) distinguish the two-electron return, the ring-closed radical and the two GST products. The benchmark compares measurement panels on generated data; it does not establish live-cell flux.

## 1. What the benchmark establishes

This is methodological foundation, not a validated lead or a transferability guarantee. See [the model-and-run record](../docs/methods-and-runs.html) for geometry, solvent, settings, resource use and provenance.

The comparison below uses fixed catechol reactant-complex and saddle geometries with CPCM water. These are **electronic energies relative to the associated reactant complex**, not activation free energies from separated reactants. The deposited reference totals are −763.508958661555 and −763.485249843514 hartree. Subtracting and multiplying by 627.509474 gives **14.8775 kcal/mol**. Both reference jobs terminated normally; the saddle output reports a T₁ diagnostic of 0.01892.

| Method | Electronic barrier (kcal/mol) | Difference from reference |
|---|---:|---:|
| DLPNO-CCSD(T)/def2-TZVP, TightPNO | 14.88 | — |
| ωB97M-V/def2-TZVP | 14.33 | −0.55 |
| ωB97M-V/def2-SVP | 14.49 | −0.39 |
| r²SCAN-3c evaluated on ROHF orbitals | 14.15 | −0.73 |
| r²SCAN-3c, self-consistent | 5.47 | −9.41 |

The matched-basis hybrid comparison is the cleaner one. The large change upon switching orbitals at fixed functional and geometry makes **density sensitivity** the strongest explanation tested. Fragment Mulliken spin populations are consistent with a different localization pattern (about 0.51:0.51 for the semilocal solution versus 1.00:0.01 for the hybrid). They are not an independent measurement of the exact density, and a broken-symmetry solution is not itself proof of physical localization. ROHF is a practical alternative density, not the exact density; agreement here does not uniquely decompose the exact functional and density errors. See [Song et al.](https://pubmed.ncbi.nlm.nih.gov/35048707/) and [Kim et al.](https://pubmed.ncbi.nlm.nih.gov/41665441/).

**The phenol pair, finished 2026-12-19.** The saddle leg that had failed under TightPNO completed after the retry at NormalPNO. Deposited totals are −688.371546254 (reactant complex) and −688.339446091 hartree (saddle), giving **20.143 kcal/mol**; r²SCAN-3c on the same two geometries gives **8.11**, a gap of **+12.03 kcal/mol**. The geometries are the `phenol_stacked` conformer, confirmed by measuring them (O–H 0.974 / H···O 2.042 Å in the reactant complex) rather than by trusting the filename — the two other phenol conformers in the panel log would have given 9.72 and 10.05 instead of 8.11. T₁ diagnostics are 0.01753 and 0.01878. [Raw outputs](record/raw_benchmark/phenol_pair/).

**The phenol reference is in doubt, 2026-12-21.** On the same stacked pair, ωB97M-V/def2-SVP gives **15.65** and r²SCAN evaluated on ROHF orbitals gives **14.98** kcal/mol. They agree within 0.67 and sit 4.49 and 5.17 below the 20.143 reference, while on catechol both land within 0.73 of the reference. That leaves two readings open: the NormalPNO reference is off, or both cheaper methods miss on this pair. Self-consistent r²SCAN-3c, at 8.11, is below all three, so the direction of its error holds and the size of the **+12.03** gap does not yet. Both checks are gas-phase PySCF runs while the reference used CPCM water, and that mismatch has not been removed. A matched ROHF-reference, TightPNO rerun would separate the readings. [Hybrid check](analysis/pathway-gap-review/phenol-stacked-hybrid-check.json) · [Density check](analysis/pathway-gap-review/phenol-stacked-rohf-density-check.json) · [Follow-up plan](FOLLOW_UP_PLAN.md)

**Scope:** two correlated barrier references, on two geometry pairs, **at unmatched settings** — catechol at TightPNO and phenol at NormalPNO, because the TightPNO attempt on phenol died in the open-shell amplitude code. Report them as two data points, not as a replicate. Both are DLPNO-CCSD(T0), not canonical CCSD(T): the local approximation optimized 4,088,746 of 866,153,589 untruncated canonical amplitudes for the catechol saddle (0.47%) and 2,022,784 of 667,164,900 for the phenol reactant complex (0.30%), the triples are semicanonical T₀ rather than iterative T₁, the basis is a single def2-TZVP with no extrapolation, and F12 was off. Canonical CCSD(T) is unreachable at 531–562 basis functions, so the truncation error is **not measured here** and rests on the published DLPNO benchmarks. The catechol monomer/radical bond-strength reference is a separate **DLPNO-CCSD** calculation without triples; none of these is a correlated leukoaminochrome benchmark. The density-swap result is not a transferable correction.

## 2. A screening decision that did not survive re-scoring

Three constrained scans were stopped after r²SCAN-3c showed no interior maximum in the sampled window. That observation alone does not establish a barrierless reaction. For the ascorbate/anion pair, three **unchanged r²SCAN-3c scan geometries** were re-scored with ωB97M-V/def2-TZVPPD:

| Point | O–H distance (Å) | r²SCAN-3c | Hybrid |
|---|---:|---:|---:|
| 1 | 1.750 | 0.00 | 0.00 |
| 8 | 1.143 | +5.11 | +11.15 |
| 10 | 0.970 | +6.96 | +9.40 |

Energies are kcal/mol relative to point 1 at each level. The last sampled segment **rises by 1.85** at the semilocal level and **falls by 1.75** at the hybrid level. The middle hybrid sample is above both ends; the original dismissal is not robust. The effect also survives comparison with the bare semilocal SCF energy rather than its composite total.

**11.15 is not a barrier.** The samples lie on a constrained path relaxed at a different level; no hybrid saddle or downhill connectivity was established for this pair. The fragment spin redistribution is compatible with coupled proton/electron transfer, but cannot settle its temporal ordering or rate-limiting event. This is a dianionic model, not an ensemble at physiological pH. The two catechol-containing closures remain unretested. The separate ascorbate/reference-radical saddles documented in the [validation files](record/validation/) should not be confused with this particular pair. [Scan evidence](record/barrierless_scans/ascorbate__laca.txt)

## 2a. Why a variable offset changes the scientific conclusion

A constant **barrier** offset shared by all reactions changes their absolute barriers but preserves their ranking. A constant **energy** shift applied to every point of a single scan cancels on referencing the scan to its first point. These are different statements, and neither implies that the high-level correction is constant for this panel.

Write the correction to reaction i's barrier as δᵢ = Bᵢ(high) − Bᵢ(low). The change in the barrier gap between routes i and j is **δᵢ − δⱼ**. A shared offset cancels; a difference between offsets can narrow, erase, or reverse the original gap. The same logic applies along a reaction coordinate: if the correction changes between two points, it can change the slope. In the archived ascorbate dianion scan, the last sampled segment is **+1.85** at r²SCAN-3c and **−1.75 kcal/mol** at the hybrid level, a **−3.60 kcal/mol difference in the segment's correction**. Adding +9.4 to every point leaves that segment unchanged. Re-scoring changed the decision to stop, not merely the estimated scale of a barrier. This shows a **method-dependent path shape**, not which path is exact.

### Exact-exchange ladder reported in discussion: hypothesis-generating, not a deposited benchmark

The following def2-SVP values were supplied in discussion for a pair labeled chlorogenic acid / dopamine. The exact structural identities (including any truncated surrogate), charge/protonation states, reactant reference, geometry matching, dispersion/solvation settings, and raw outputs have not been verified here. Do not merge this table with the deposited catechol self-exchange benchmark or the leukoaminochrome dianion scan. Spin values are the reported saddle fragment populations in that order.

| Functional | Exact exchange | Reported barrier (kcal/mol) | Reported fragment spin |
|---|---:|---:|---|
| r²SCAN | 0% | 6.4 | 0.48 / 0.52 |
| r²SCANh | 10% | 9.1 | 0.48 / 0.52 |
| TPSSh | 10% | 8.9 | 0.48 / 0.52 |
| r²SCAN0 | 25% | 13.1 | 0.58 / 0.42 |
| PBE0 | 25% | 11.7 | 0.48 / 0.52 |
| r²SCAN50 | 50% | 15.7 | 0.97 / 0.03 |
| M06-2X | 54% | 14.3 | 0.95 / 0.05 |
| ωB97M-V | Range separated | 15.7 | 0.97 / 0.03 |

Within the r²SCAN family, the barrier rises **2.7 kcal/mol** from 0% to 10% with no change at the precision of the reported fragment spin, and **6.7** by 25% before near-complete localization appears. At nominally 25%, r²SCAN0 and PBE0 differ by **1.4 kcal/mol** and have different spin partitions. These are clues that neither the percentage of exact exchange nor a single fragment-spin number is a universal correction. Changing the functional can affect the energies of both endpoints of the barrier directly as well as via its self-consistent orbitals. A step in localization may instead reflect a switch between SCF solutions. Agreement between two functionals on one value is not a correlated accuracy check. [r²SCAN global hybrid definitions](https://pubs.aip.org/aip/jcp/article-abstract/156/13/134105/2840951/Dispersion-corrected-r2SCAN-based-global-hybrid) · [Density-corrected DFT framework](https://arxiv.org/abs/2110.07849)

**Discriminating calculation, not yet run:** Verify the inputs, then seed localized and delocalized SCF solutions near 25%, an intermediate fraction (about 35%), and 50% exchange within the same functional family. Follow each solution from adjacent exchange values using matched geometries, basis, solvation, dispersion treatment, and barrier reference. Check stability, fragment spin **and charge**, and separate reactant and saddle energies. At a few points cross-evaluate lower- and higher-exchange energy expressions on the **same** compatible orbitals, and each expression on **both** orbital solutions, with consistent treatment of orbital-dependent terms. That separates direct energy-expression sensitivity from orbital sensitivity without claiming access to an exact-density decomposition. Report any branch switch or failure, rather than fitting a single curve through unrelated SCF states.

## 3. Direct radical repair: a useful negative screen, with one open case

The modeled process is donor–H + leukoaminochrome semiquinone → donor radical + leukoaminochrome. For this specified H-atom transfer (HAT), the electronic reaction energy is the donor electronic bond dissociation energy minus that of the acceptor's newly formed bond. Analogously, a difference of bond **free** energies gives a standard reaction free energy for matched microstates and conventions.

At ωB97M-V/def2-TZVPPD, the computed electronic O–H dissociation energies are **73.54** kcal/mol for neutral leukoaminochrome using the puckered radical minimum and **86.41** for neutral catechol, a difference of **12.87**. The earlier 73.63 uses a radical geometry with an imaginary puckering mode. The tested modeled phenolic donors are uphill for direct repair at the reported levels, including **+7.0 kcal/mol** in the diffuse-basis free-energy calculation for catecholate repairing the leukoaminochrome radical anion. The electronic and free-energy comparisons share electronic inputs: agreement shows that thermal corrections are small for these comparisons, not independent validation. This deprioritizes **direct HAT from these tested donors and microstates**, not all polyphenol chemistry, concentrations, or alternative electron/proton-transfer pathways. The reverse formal HAT would require a **donor radical**, not the closed-shell donor. [Bond-strength ladder](record/bde_ladder.txt) · [Donor ranking](record/donor_ranking.md) · [Reaction free energies](record/oxidation_report.md)

**Ascorbate remains unresolved.** The diffuse hybrid gives **−0.7 kcal/mol** for the neutral radical acceptor and **+1.1** for the radical anion. A proposed catechol electrochemical anchor changes the neutral estimate to **+4.3**, but this assumes that a single net model residual transfers to the target reaction. It does not isolate solvation error. The alternative anchor arithmetic uses the same catechol/ascorbate reference and calculated catechol-to-target difference, so +4.2 and +4.3 are not two validations. A common H-atom reference cancels in matched differences; the identities, proton stoichiometry, reference electrode, and pH conventions for the potentials still have to match. Aqueous ascorbate energetics are sensitive to environment; see [Warren & Mayer](https://pmc.ncbi.nlm.nih.gov/articles/PMC2921859/). No validated target-pair saddle or experimental equilibrium closes this case. The separate [PBE/PBE0 repair audit](analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md) puts the same net step downhill, at **−3.79** and **−4.30 kcal/mol**. Those are electronic energies from other functionals, so they widen the disagreement and do not settle it.

## 4. Oxidation and NQO1: a narrower hypothesis

Aminochrome can be reduced by NQO1 to leukoaminochrome. We asked whether the product can formally return to a semiquinone by H donation to oxygen species. Earlier work already linked aminochrome redox chemistry to oxygen and reactive oxygen species; the panel's contribution is a **comparison of specified elementary reaction thermodynamics**, not the discovery of biological redox cycling. [Primary aminochrome experiments](https://pubmed.ncbi.nlm.nih.gov/7551811/)

| Modeled H-transfer acceptor/product | Neutral donor | Anionic donor |
|---|---:|---:|
| O₂ → HO₂• | +10.7 | +9.0 |
| O₂•⁻ → HO₂⁻ | −1.8 | −3.5 |
| O₂•⁻ → H₂O₂, with proton uptake at fixed pH 7.4 | −7.7 | −9.5 |

Values are kcal/mol at 310.15 K, ωB97M-V/def2-TZVPPD, CPCM water. The last row includes uptake of a proton from the buffer and uses the report's peroxide pKa, rather than representing an unbalanced elementary reaction. The non-diffuse SVP calculation even disagrees in sign for the unprotonated superoxide channel. These are thermodynamic comparisons of **specified microstates**, not evidence that the modeled anion dominates at pH 7.4 or that continuum solvation is accurate for the small ions.

Direct HAT to triplet O₂ was uphill in the modeled channel; that does **not** rule out O₂-dependent autoxidation through other paths. The superoxide channel consumes superoxide and may be thermodynamically accessible under the model. Whether it competes kinetically or whether superoxide is regenerated requires further evidence. **Aminochrome itself, the semiquinone-to-aminochrome leg, and NQO1 turnover were not computed.** No self-sustaining cycle, cellular flux, or therapeutic effect was established. [Oxidation evidence](record/oxidation_report.md)

## 4a. Comproportionation: the radical does not need an oxidant

NQO1 reduces aminochrome by two electrons specifically to skip the one-electron semiquinone. Aminochrome was absent from the panel until 18 December; with it built, the comproportionation can be evaluated directly:

    aminochrome + leukoaminochrome  ->  2 semiquinone

Free energies at 310.15 K, CPCM water, kcal/mol. A negative standard free energy favors products at standard activities; it does not establish a rate.

| Method | Neutral | pH 7.4 |
|---|---:|---:|
| r²SCAN-3c | −2.50 | −3.58 |
| ωB97M-V/def2-SVP | +1.69 | +1.71 |
| ωB97M-V/def2-TZVPPD | +3.24 | +1.50 |

The electronic terms were checked against the two successive O–H bond strengths, since `Q + QH2 -> 2 QH.` is `[QH2 -> QH. + H]` minus `[QH. -> Q + H]`. The two routes agree exactly at all three levels. This verifies the stoichiometry and the arithmetic; it reuses the same energies and is not an independent check of them.

**The semilocal and hybrid methods disagree in sign, for the third time in this panel and the first time on something that is not a barrier.** The reaction forms two open-shell radicals from two closed-shell molecules, which is the situation where a self-interaction-prone functional is expected to over-stabilize the products. Converted to an equilibrium population of the whole aminochrome pool, r²SCAN-3c gives 79–90% and the hybrids give 3–13%. That is a qualitative difference, but note that it is a consistency argument from the earlier benchmark, not a correlated reference on this reaction.

Two consequences follow if the hybrid ordering is the right one:

- **The second O–H bond is weaker than the first** (69.63 versus 73.54 kcal/mol at def2-TZVPPD), so the semiquinone is unstable toward disproportionation and does not accumulate past its equilibrium share. r²SCAN-3c inverts this ordering as well.
- **The reaction is uphill but not steeply**, so a standing equilibrium population of the radical exists wherever both oxidation states are present, peaking near 23% of the pool. Because the population goes as √([Q][QH₂]) it vanishes at both ends and is largest at partial reduction, but the curve is broad: 10% reduction already gives 11.3%, half the maximum. This is sensitivity to an assumed starting redox mixture in a closed model, not a relationship between enzyme activity and radical level in cells.
- **A third channel, the 5-*S*-cysteinyl-type thioether couple, was added 18 December and repeats the pattern** (r2SCAN-3c −2.13, ωB97M-V/def2-SVP +1.01, def2-TZVPPD +3.04 kcal/mol). Same sign flip, same size, on a substituted ring — the disagreement does not depend on the parent ring. Across all three channels the hybrid population runs 3.5–23%; the basis-set spread is as wide as the channel spread, so read the range rather than any single entry.
- *Correction, 18 December:* the equilibrium populations here were published wrong twice — once too low by the stoichiometry, then too low again on the pH 7.4 channel by over-applying the fix, because that channel makes one of each radical rather than two of the same. The ΔG values were never affected. See `record/comproportionation.md`.

**Scope:** thermodynamics only. No barrier was computed for this reaction, so these numbers describe an equilibrium population, not a rate or a flux. The population figures assume a closed pool at equilibrium with no other sink, which does not hold in a cell; they are scenario estimates, not cellular predictions or bounds. There is no correlated reference for this reaction, and aminochrome itself has no correlated or experimental comparison in this panel — its structure was verified internally as an *ortho*-quinone (C=O 1.2262 and 1.2425 Å, no imaginary modes), which is a consistency check and not a validation. The thioether thermodynamic scenario is included; its kinetics were not tested.

This narrows §4 rather than supporting it: it does not show a self-sustaining cycle, and it does not show net superoxide production. What it does show is that the one-electron species is thermally accessible without any oxidant, so the absence of an oxidant is not by itself a reason to expect the radical to be absent.

Record and full limits: [`record/comproportionation.md`](record/comproportionation.md). Script: [`comproportionation.py`](comproportionation.py).

## 5. Provenance and priorities

- **Protocol:** ORCA 6.1.1; selected conformers in continuum water, r²SCAN-3c geometries and Hessians, hybrid single points, and a single correlated barrier check. No explicit-solvent ensemble or protein calculation. A valid saddle for a particular model is checked by its imaginary mode and the endpoints reached by displacement; a constrained scan is not equivalent.
- **Status:** seven criteria met, one partial (multiple hybrid SCF solutions for an unstacked phenol geometry), one unmet (held-out donor calibration). The [validation ledger](record/requirements_status.md) has detailed geometry, spin, and decomposition checks. The [run log](record/run_panel.log) preserves retries and failures; not every original ORCA file is deposited.
- **Cost:** in the original workstation log, the matched triple-zeta hybrid comparison took about two hours in total and the correlated saddle alone about 10.5 hours. The three diffuse-basis ascorbate re-scores took 123–237 min each. These timings are job-specific, not a universal cost ratio.
- **Next for the chemistry:** establish protonation equilibria, then test the missing semiquinone-to-aminochrome leg and competing routes. Do not expand the donor screen first.
- **Next for the methods:** obtain a second chemically distinct validated saddle with an independent correlated check; compare matched geometries, basis, and reference states. Re-score the two other stopped scans without calling an unoptimized profile a transition state.

The model [ascorbate/*o*-benzosemiquinone KIE](KIE_REUSE.md) is separate from the leukoaminochrome target and uses recovered r²SCAN-3c Hessians. The files under [record/](record/) preserve historical analyses and may use stronger wording than this corrected interpretation. No calculation outputs were changed in this revision.
