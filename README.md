# Dopamine redox chemistry and sulfur interception

**New to the project? [Start with the visual teammate guide](https://inquilinekea.github.io/dopamine-redox-chemistry/start-here.html) · [GitHub handoff](START_HERE.md).**

Computational studies of dopamine oxidation, ring closure, semiquinone reactions, and sulfur-donor chemistry. The goal is to find which conclusions survive a change of model, not to infer a treatment, a reaction rate, or a cellular mechanism from an electronic energy alone.

> **Why this reaction network matters — the `NQO1 P187S` (`*2/*2`) null-firewall paradox.** Textbook biochemistry treats `NQO1` (DT-diaphorase) as the canonical obligate `2e⁻` hydride firewall converting dopamine quinones (e.g., aminochrome) back to hydroquinones, bypassing `1e⁻` semiquinone radicals and superoxide cycling. Yet the common **`NQO1*2` variant (`rs1800566`, `C609T`, `Pro187Ser` / `P187S`)** destabilizes `FAD` binding and drives rapid proteasomal degradation, leaving **`*2/*2` (`T/T`) homozygotes with near-null (~0–4%) NQO1 protein and activity** in tissues ([Siegel et al. 1999, PMID:10208650](https://pubmed.ncbi.nlm.nih.gov/10208650/)). At an **~42–48% allele frequency in East Asian populations** (gnomAD / 1000 Genomes), roughly **18–22% (~1 in 5) of East Asian individuals are homozygous `*2/*2` near-null** (vs. ~4% European, ~4–5% African, and ~15–16% Indigenous/Latino American) — yet meta-analyses find **no simple baseline surge in sporadic Parkinson's disease risk from `C609T` alone** ([Dai et al. 2014, PMC4106539](https://pmc.ncbi.nlm.nih.gov/articles/PMC4106539/)). That turns detoxification into a sharp chemical question rather than a supplement or clinical claim: what backup chemistry carries the load (`VMAT2` vesicular pH ~5.5 protonation, `GSTM2-2` conjugation, `DOPAL` routing, ascorbate/persulfide repair), and why do naive "antioxidant replacement" ideas run into four mechanistic surprises found here — **(1) downhill overall, uphill first** (`DHLA + AC` `−5.24 kcal/mol` net PBE vs. `+17.70` to `+20.95` first-H), **(2) oxidant identity matters** (`GSTM2-2` `4-S-GS-LEUCO` resists `O₂`/`O₂•⁻`/`H₂O₂` yet oxidizes with `Mn(III)` and is `−7.30 kcal/mol` downhill in formal `AC` exchange), **(3) clearing the starting radical leaves a reactive product behind** (`CysSSH` leaves `CysSS•`, facing `~92 µM` cytosolic `GS⁻` below `2.7–30 nM`), and **(4) aldehyde clearance can sensitize the ring** (`DOPAL → DOPAC⁻` shifts 2H ring oxidation `−5.185 kcal/mol` at PBE)?

[ORCA run ledger: methods, grids, and compute load](analysis/orca-run-ledger/README.md) · [Audited gap map and next tests](analysis/redox-mechanism-notes/GAP_MAP.md)

## Two findings that changed a decision

**1. A missed conformer reversed the apparent S₄ branch preference.** The frozen-geometry revDSD-PBEP86-D4/2021 result of **+2.21 kcal/mol** is historical. On expanding the conformer search and re-scoring 112 selected structures with revDSD-PBEP86-D4/2021/def2-TZVPPD, CPCM water (ORCA 6.1.1; default grid), the contrast became **−1.08 kcal/mol from sampled minima** and **−0.56 from a restricted 310.15 K conformer ensemble**. This supersedes the old sign, but does not establish a solution equilibrium or a rate. [Expanded conformer audit](analysis/sulfur-donor-panel/allyl-polysulfides/conformer-resolved-s4/README.md).


[Five-model table, visual comparison, and reproducibility bundle](analysis/sulfur-donor-panel/allyl-polysulfides/model-comparison/README.md)

[Matched ORCA speed-test kit](analysis/sulfur-donor-panel/allyl-polysulfides/orca-speed-test/README.md) · Same frozen lead and same ORCA input on both hosts; timings not yet collected.

**2. A cheap H-transfer barrier missed the correlated reference on both geometry pairs tested, by 9.41 and 12.03 kcal/mol.** In the catechol self-exchange benchmark, self-consistent r²SCAN-3c gave 5.47 kcal/mol against 14.88 at DLPNO-CCSD(T)/def2-TZVP; ωB97M-V/def2-TZVP gave 14.33 and r²SCAN-3c on ROHF orbitals gave 14.15. A second donor, phenol, moves the same way and further: 8.11 against 20.14. The two pairs are **not** at matched correlated settings — catechol ran TightPNO, phenol ran NormalPNO after the TightPNO attempt died in the open-shell amplitude code — so they are two data points, not a replicate. The reference is DLPNO-CCSD(T0): a local approximation that optimized under half a percent of the canonical amplitudes, with semicanonical rather than iterative triples and no basis-set extrapolation. It is not canonical CCSD(T), and its own truncation error is not measured here. The open-shell UHF references were spin contaminated (raw ⟨S²⟩ about 1.24–1.58 for doublets); treat the comparison as provisional pending a matched, spin-appropriate reference check. These are electronic barriers relative to the encounter complex, not a general correction and not a leukoaminochrome barrier.

[Corrected findings](FINDINGS.md) · [Raw correlated outputs](record/raw_benchmark/) · [Validation record](record/requirements_status.md) · [Review brief](REVIEW_BRIEF.md)

## New: radical handoff is not chain termination

- **Cysteine persulfide and ascorbate** are plausible net hydrogen donors in the matched preliminary endpoints for both neutral semiquinones. The modeled donor difference is small and does not rank rates.
- **Allyl methyl sulfide** was uphill for both tested C–H donation sites and for separated electron transfer to both targets. **Allyl tetrasulfanide** has smaller but still uphill separated-electron-transfer differences. Its C–H-loss trial changed connectivity, so no clean C–H endpoint is claimed.
- **[Latest matched repair audit](analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md):** the same four separated PBE endpoints resolve one donor contrast and one acceptor contrast, not donor-specific selectivity. A cysteine perthiyl recombination product is downhill at xTB; the hybrid endpoint and mechanistic checks remain open. See the [next-run decisions](analysis/redox-mechanism-notes/GAP_MAP.md#next-repair-decision-finish-the-22-before-adding-donors).
- **No detoxification or rate is inferred.** Bond-forming stationary points need the correct imaginary mode and both connected endpoints; the new saddle pilot and the separation between handoff and termination are documented with the [full data and computational load](analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/README.md).

## Elemental sulfur and longer polysulfides

[Full results and model settings](analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/README.md) · [Reaction table](analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/reactions.csv) · [Per-species energies, grid and compute load](analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/species.csv) · [Raw inputs, output records and scripts](analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/evidence.json)

- **Hydrogen tetrasulfide (H₂S₄)** gave net H-transfer electronic energies of **−12.3 and −3.1 kcal/mol** against neutral dopamine and leukoaminochrome semiquinones, respectively. The reaction moves the unpaired electron onto sulfur. It does not establish that the radical chain terminates.
- **Allyl trisulfanide** and **allyl tetrasulfanide** remained uphill for the tested separated, fixed-geometry electron-transfer route. The electronic energies were **+13.2 / +26.5** and **+14.8 / +28.1 kcal/mol**, respectively. These values use PySCF 2.14.0 PBE/6-31+G, DF-J, ddCOSMO water, XC grid 0, one CPU thread and 420 MB configured per job. The linked ledger reports actual quadrature points and measured peak RSS.
- **Elemental S₈** cannot donate H. In the preliminary spin-polarized GFN2-xTB/ALPB-water calculation, neutral S₈ accepting an electron was uphill for both semiquinones. If sulfur was already reduced, electron transfer from S₈•⁻ to dopamine semiquinone was **+0.5 kcal/mol** with separately optimized sulfur geometries, versus **+19.4** on the same elongated sulfur geometry for both charges. These are different electronic comparisons, not an activation barrier or evidence of quenching. See the linked table for the status of the S₈ DFT cross-check.

## DATS, glutathione, ergothioneine, and sulfoxide comparators

[Reaction map](analysis/sulfur-donor-panel/cell-delivery-chemistry/ROUTE_MAP.md) · [All electronic screens and raw records](analysis/sulfur-donor-panel/cell-delivery-chemistry/README.md) · [Measured speed and timeouts](analysis/sulfur-donor-panel/cell-delivery-chemistry/PERFORMANCE.md)

These screens distinguish DATS activation, glutathione quinone trapping, radical handoff, DMSO/DMS/MSM and modafinil/sulfone oxidation, and formal aminochrome reduction. The deliberately coarse single-point profile, polarized-basis DFT cross-checks, and GFN2-xTB results are separate. Model disagreement and incomplete SCF jobs are retained. None of these endpoint comparisons gives a rate or demonstrates cellular protection.

## Follow the reaction, not just the energy number

| Question | Start here |
|---|---|
| What actually moves during dopamine-o-quinone ring closure? | [Three archived structures and the Skala rescore](analysis/skala-pathway-expansion/robustness/README.md). The N···C gap closes from 3.20 Å to 1.50 Å. The xTB saddle candidate has one −89.48 cm⁻¹ mode; both downhill runs hit their step limits. [Hessian-derived animations](analysis/dopamine-cyclization/mode-gallery/README.md). |
| Does a better model turn an earlier negative result into a finding? | [Ascorbate scan audit](FINDINGS.md#2-a-screening-decision-that-did-not-survive-re-scoring). The sampled last segment changes sign on hybrid re-scoring. That reopens the search; it does not locate a hybrid saddle. |
| What separates sulfur speciation from reaction branching? | [Sulfur donor screen](analysis/sulfur-donor-panel/README.md) · [Allium species and controls](analysis/sulfur-donor-panel/allium-rss/README.md) · [Onion proton-bookkeeping comparison](analysis/sulfur-donor-panel/allium-rss/glutathione/hybrid-benchmark/README.md). |
| What changes in the vibrations and curvatures on oxidation? | [Six matched monomer Hessians](analysis/dopamine-curvature/README.md) · [Hessian ledger](HESSIAN_LEDGER.md) · [Hessian explainer](HESSIAN_EXPLAINER.md) · [Overtones and softness](analysis/redox-mechanism-notes/README.md). |
| Does the data establish NQO1-dependent cellular rescue or a futile cycle? | **No.** [The pathway model and corrected movie](analysis/nqo1-loss/README.md) distinguish the possible branches. The [design benchmark](analysis/nqo1-loss/DESIGN_BENCHMARK.md) tests measurements against synthetic alternatives and makes no claim about cell flux. |
| What would distinguish repair from redox cycling? | [Radical assay design](analysis/nqo1-loss/radical-assay/README.md) · [Vibrational gating pilot](analysis/nqo1-loss/vibrational-gating/README.md) · [Comproportionation audit](record/comproportionation.md). The EPR/MS assay is not bench-validated; rare compressed configurations have not been shown to dominate rates. |

## Read the evidence in order

- **[Published index of every finding](https://inquilinekea.github.io/dopamine-redox-chemistry/)** — the site front page, linking both headline results and the rest of the record.
- [H-transfer benchmark page and charts](https://inquilinekea.github.io/dopamine-redox-chemistry/hat-benchmark.html) · [Follow-up plan](FOLLOW_UP_PLAN.md) · [Pathway gap review, P187S mechanistic synthesis, non-H-donor diversions & MD roadmap](analysis/pathway-gap-review/README.md) · [Steric screening pilot](STERICS_SCREEN.md) · [Ascorbate technical note](ASCORBATE_TECHNICAL_NOTE.md).
- [NQO1 project video](analysis/nqo1-loss/media/Dopamine_in_Motion_NQO1_and_Radical.mp4) · [NQO1 code and data](analysis/nqo1-loss/NQO1_Dopamine_Project.zip).

The decision rule throughout is the same: **an electronic endpoint ranks specified products; a saddle with verified connections can identify a candidate pathway; neither alone establishes a rate or a biological outcome.** Blank results were not calculated or did not meet acceptance checks.

