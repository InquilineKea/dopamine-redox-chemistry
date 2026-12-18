# A density-sensitive H-transfer benchmark and what it says about leukoaminochrome

**The clearest result is methodological.** On one catechol self-exchange geometry pair, self-consistent r²SCAN-3c gave an electronic barrier of **5.47 kcal/mol**, versus **14.88** from DLPNO-CCSD(T). A hybrid gave **14.33** at the reference basis, and evaluating r²SCAN-3c on ROHF orbitals gave **14.15**. In a separate leukoaminochrome case, a hybrid re-score changed the shape of a scan enough to invalidate a screening decision. Neither result establishes a universal barrier correction or an NQO1-driven futile cycle.

[Overview](README.md) · [Validation record](record/requirements_status.md) · [Raw benchmark outputs](record/raw_benchmark/) · [Review brief](REVIEW_BRIEF.md)

## 1. What the benchmark establishes

The comparison below uses fixed catechol reactant-complex and saddle geometries with CPCM water. These are **electronic energies relative to the associated reactant complex**, not activation free energies from separated reactants. The deposited reference totals are −763.508958661555 and −763.485249843514 hartree. Subtracting and multiplying by 627.509474 gives **14.8775 kcal/mol**. Both reference jobs terminated normally; the saddle output reports a T₁ diagnostic of 0.01892.

| Method | Electronic barrier (kcal/mol) | Difference from reference |
|---|---:|---:|
| DLPNO-CCSD(T)/def2-TZVP, TightPNO | 14.88 | — |
| ωB97M-V/def2-TZVP | 14.33 | −0.55 |
| ωB97M-V/def2-SVP | 14.49 | −0.39 |
| r²SCAN-3c evaluated on ROHF orbitals | 14.15 | −0.73 |
| r²SCAN-3c, self-consistent | 5.47 | −9.41 |

The matched-basis hybrid comparison is the cleaner one. The large change upon switching orbitals at fixed functional and geometry makes **density sensitivity** the strongest explanation tested. Fragment Mulliken spin populations are consistent with a different localization pattern (about 0.51:0.51 for the semilocal solution versus 1.00:0.01 for the hybrid). They are not an independent measurement of the exact density, and a broken-symmetry solution is not itself proof of physical localization. ROHF is a practical alternative density, not the exact density; agreement here does not uniquely decompose the exact functional and density errors. See [Song et al.](https://pubmed.ncbi.nlm.nih.gov/35048707/) and [Kim et al.](https://pubmed.ncbi.nlm.nih.gov/41665441/).

**Scope:** one correlated barrier reference on one geometry pair. The phenol correlated saddle job did not complete. The catechol monomer/radical bond-strength reference is a separate **DLPNO-CCSD** calculation without triples; neither is a correlated leukoaminochrome benchmark. The density-swap result is not a transferable +9.4 kcal/mol correction.

## 2. A screening decision that did not survive re-scoring

Three constrained scans were stopped after r²SCAN-3c showed no interior maximum in the sampled window. That observation alone does not establish a barrierless reaction. For the ascorbate/anion pair, three **unchanged r²SCAN-3c scan geometries** were re-scored with ωB97M-V/def2-TZVPPD:

| Point | O–H distance (Å) | r²SCAN-3c | Hybrid |
|---|---:|---:|---:|
| 1 | 1.750 | 0.00 | 0.00 |
| 8 | 1.143 | +5.11 | +11.15 |
| 10 | 0.970 | +6.96 | +9.40 |

Energies are kcal/mol relative to point 1 at each level. The last sampled segment **rises by 1.85** at the semilocal level and **falls by 1.75** at the hybrid level. The middle hybrid sample is above both ends; the original dismissal is not robust. The effect also survives comparison with the bare semilocal SCF energy rather than its composite total.

**11.15 is not a barrier.** The samples lie on a constrained path relaxed at a different level; no hybrid saddle or downhill connectivity was established for this pair. The fragment spin redistribution is compatible with coupled proton/electron transfer, but cannot settle its temporal ordering or rate-limiting event. This is a dianionic model, not an ensemble at physiological pH. The two catechol-containing closures remain unretested. The separate ascorbate/reference-radical saddles documented in the [validation files](record/validation/) should not be confused with this particular pair. [Scan evidence](record/barrierless_scans/ascorbate__laca.txt)

## 3. Direct radical repair: a useful negative screen, with one open case

The modeled process is donor–H + leukoaminochrome semiquinone → donor radical + leukoaminochrome. For this specified H-atom transfer (HAT), the electronic reaction energy is the donor electronic bond dissociation energy minus that of the acceptor's newly formed bond. Analogously, a difference of bond **free** energies gives a standard reaction free energy for matched microstates and conventions.

At ωB97M-V/def2-TZVPPD, the computed electronic O–H dissociation energies are **73.63** kcal/mol for neutral leukoaminochrome and **86.41** for neutral catechol, a difference of **12.78**. The tested modeled phenolic donors are uphill for direct repair at the reported levels, including **+7.0 kcal/mol** in the diffuse-basis free-energy calculation for catecholate repairing the leukoaminochrome radical anion. The electronic and free-energy comparisons share electronic inputs: agreement shows that thermal corrections are small for these comparisons, not independent validation. This deprioritizes **direct HAT from these tested donors and microstates**, not all polyphenol chemistry, concentrations, or alternative electron/proton-transfer pathways. The reverse formal HAT would require a **donor radical**, not the closed-shell donor. [Bond-strength ladder](record/bde_ladder.txt) · [Donor ranking](record/donor_ranking.md) · [Reaction free energies](record/oxidation_report.md)

**Ascorbate remains unresolved.** The diffuse hybrid gives **−0.7 kcal/mol** for the neutral radical acceptor and **+1.1** for the radical anion. A proposed catechol electrochemical anchor changes the neutral estimate to **+4.3**, but this assumes that a single net model residual transfers to the target reaction. It does not isolate solvation error. The alternative anchor arithmetic uses the same catechol/ascorbate reference and calculated catechol-to-target difference, so +4.2 and +4.3 are not two validations. A common H-atom reference cancels in matched differences; the identities, proton stoichiometry, reference electrode, and pH conventions for the potentials still have to match. Aqueous ascorbate energetics are sensitive to environment; see [Warren & Mayer](https://pmc.ncbi.nlm.nih.gov/articles/PMC2921859/). No validated target-pair saddle or experimental equilibrium closes this case.

## 4. Oxidation and NQO1: a narrower hypothesis

Aminochrome can be reduced by NQO1 to leukoaminochrome. We asked whether the product can formally return to a semiquinone by H donation to oxygen species. Earlier work already linked aminochrome redox chemistry to oxygen and reactive oxygen species; the panel's contribution is a **comparison of specified elementary reaction thermodynamics**, not the discovery of biological redox cycling. [Primary aminochrome experiments](https://pubmed.ncbi.nlm.nih.gov/7551811/)

| Modeled H-transfer acceptor/product | Neutral donor | Anionic donor |
|---|---:|---:|
| O₂ → HO₂• | +10.7 | +9.0 |
| O₂•⁻ → HO₂⁻ | −1.8 | −3.5 |
| O₂•⁻ → H₂O₂, with proton uptake at fixed pH 7.4 | −7.7 | −9.5 |

Values are kcal/mol at 310.15 K, ωB97M-V/def2-TZVPPD, CPCM water. The last row includes uptake of a proton from the buffer and uses the report's peroxide pKa, rather than representing an unbalanced elementary reaction. The non-diffuse SVP calculation even disagrees in sign for the unprotonated superoxide channel. These are thermodynamic comparisons of **specified microstates**, not evidence that the modeled anion dominates at pH 7.4 or that continuum solvation is accurate for the small ions.

Direct HAT to triplet O₂ was uphill in the modeled channel; that does **not** rule out O₂-dependent autoxidation through other paths. The superoxide channel consumes superoxide and may be thermodynamically accessible under the model. Whether it competes kinetically or whether superoxide is regenerated requires further evidence. **Aminochrome itself, the semiquinone-to-aminochrome leg, and NQO1 turnover were not computed.** No self-sustaining cycle, cellular flux, or therapeutic effect was established. [Oxidation evidence](record/oxidation_report.md)

## 5. Provenance and priorities

- **Protocol:** ORCA 6.1.1; selected conformers in continuum water, r²SCAN-3c geometries and Hessians, hybrid single points, and a single correlated barrier check. No explicit-solvent ensemble or protein calculation. A valid saddle for a particular model is checked by its imaginary mode and the endpoints reached by displacement; a constrained scan is not equivalent.
- **Status:** seven criteria met, one partial (multiple hybrid SCF solutions for an unstacked phenol geometry), one unmet (held-out donor calibration). The [validation ledger](record/requirements_status.md) has detailed geometry, spin, and decomposition checks. The [run log](record/run_panel.log) preserves retries and failures; not every original ORCA file is deposited.
- **Cost:** in the original workstation log, the matched triple-zeta hybrid comparison took about two hours in total and the correlated saddle alone about 10.5 hours. The three diffuse-basis ascorbate re-scores took 123–237 min each. These timings are job-specific, not a universal cost ratio.
- **Next for the chemistry:** establish protonation equilibria, then test the missing semiquinone-to-aminochrome leg and competing routes. Do not expand the donor screen first.
- **Next for the methods:** obtain a second chemically distinct validated saddle with an independent correlated check; compare matched geometries, basis, and reference states. Re-score the two other stopped scans without calling an unoptimized profile a transition state.

The files under [record/](record/) preserve historical analyses and may use stronger wording than this corrected interpretation. No calculation outputs were changed in this revision.
