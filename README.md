# Dopamine redox chemistry and sulfur interception

**New to the project? [Start with the visual teammate guide](https://inquilinekea.github.io/dopamine-redox-chemistry/start-here.html) · [GitHub handoff](START_HERE.md).**

Computational studies of dopamine oxidation, ring closure, semiquinone reactions, and sulfur-donor chemistry. The goal is to find which conclusions survive a change of model, not to infer a treatment, a reaction rate, or a cellular mechanism from an electronic energy alone.

## From screening prototype to a drug lead

**We’re building a screen to find compounds that intercept a reactive dopamine byproduct without blunting dopamine signaling.** The next milestone is a stable, identified product and a protective effect in human dopamine-producing neurons. Start with preformed aminochrome and the known GSTM2 product; check whether a candidate lowers downstream oxidation or protein adducts, and track DOPAL so a shift to a different harmful pathway does not look like success. Compare normal and low NQO1 activity to distinguish enzyme dependence from bypass. No validated candidate, human efficacy, or disease-prevention claim yet.

**Why start with Parkinson’s?** [Human-neuron research](https://pubmed.ncbi.nlm.nih.gov/28882997/) links oxidized dopamine with cellular dysfunction; it does not establish aminochrome as the decisive species. **What extends beyond it:** [related catecholamine quinones](https://pubmed.ncbi.nlm.nih.gov/9164836/) and reactive-metabolite screening in drug discovery. Norepinephrine’s [DOPEGAL–tau chemistry](https://pubmed.ncbi.nlm.nih.gov/35332321/) is a separate, preclinical example, not an indication for this approach.

**What a partner could buy:** a blinded, research-use comparison to make a better lead decision. A validated compound series, an assay, and a dataset are distinct assets. Negotiate pilot ownership, data access and any license option separately; this repository does not assert exclusive drug rights or freedom to operate.

[Open the plain-language judge guide](https://inquilinekea.github.io/dopamine-redox-chemistry/judges.html) · [Open the experimental decision demo](docs/reactive-metabolite-screen/product-fate.html)

## Reactive-metabolite screening: three findings

1. **NAC traps dopamine quinone. The adducts can still oxidize.** An experimental study identified NAC adducts of **dopamine-o-quinone**, not aminochrome, and found those adducts oxidized more readily than dopamine under its electrochemical conditions. NAC is a control for distinguishing capture from durable detoxification. [Adduct case](docs/reactive-metabolite-screen/adduct-case.html) · [Primary study](https://doi.org/10.1006/bioo.1996.0011).
2. **NQO1 P187S makes a low-activity comparison worth testing.** The variant-allele frequency was **46.7%** in the gnomAD v2.1.1 category reported as “Other East Asian.” That implies **about 22% with two copies under Hardy–Weinberg assumptions**, not an observed genotype count, disease-risk estimate, or market size. Test NQO1 dependence separately from a bypass route. [Prevention & NQO1](docs/reactive-metabolite-screen/prevention.html) · [Frequency table](https://onlinelibrary.wiley.com/doi/10.1002/mgg3.2470).
3. **DFT matched the small gap but overestimated both values.** For ortho- and para-benzoquinone, the relaxed electronic PBE gap was **0.047 eV**, versus **0.05 eV** in gas-phase spectroscopy. Each absolute result was about **0.36 eV too high**. PySCF 2.15.1/PBE/def2-SVPD, gas phase, XC grid level 1, 2 threads, 700 MB configured LOAD per run; actual point count and measured peak RAM were not recovered. The five-minute cap interrupted the hybrid follow-up. [Benchmark and records](docs/reactive-metabolite-screen/benchmark.html) · [Primary spectroscopy](https://pubmed.ncbi.nlm.nih.gov/21449549/).

[Explore all six screening pages](docs/reactive-metabolite-screen/index.html).

> **Why there are two research rings.** NQO1 offers a two-electron route for reducing aminochrome without releasing a free semiquinone in that enzyme step. P187S weakens FAD binding and protein stability in biochemical studies ([Pey et al.](https://pubmed.ncbi.nlm.nih.gov/25179580/)); genotype–phenotype work measured low activity in particular samples ([Siegel et al.](https://pubmed.ncbi.nlm.nih.gov/10208650/)). Neither establishes residual NQO1 activity in dopaminergic neurons or tells us which backup branch carries flux. The [NQO1 notebook](https://nqo1.wordpress.com/nqo1-beginners-guide/) asks how to preserve enzyme function; this repo asks what happens to the chemistry when quinones and radicals are intercepted by other routes.

> **Separate prior work, before the hackathon:** [NQO1 P187S structural pocket mapping and MD follow-up](https://nqo1.wordpress.com/2026/12/04/schrodinger-bunsen-site5-long-clamp-matched-redox-dec4/). The goal was to map candidate pockets and the structural details around them, using reported Schrödinger Bunsen/SiteMap results and independent molecular-dynamics checks. [Pocket footprint diagram](docs/nqo1-bunsen-pocket-map.svg). Local shielding was a structural observation, not restored enzyme function. This is background on the protein-engineering approach, not a result of the dopamine-metabolite screening entry.

[ORCA run ledger: methods, grids, and compute load](analysis/orca-run-ledger/README.md) · [Audited gap map and next tests](analysis/redox-mechanism-notes/GAP_MAP.md) · [Repository corrections and checks](analysis/pathway-gap-review/REPOSITORY_REPAIR.md) · [Project cleanup and active scope](analysis/pathway-gap-review/PROJECT_CLEANUP.md)

## Two findings that changed a decision

**1. A broader conformer search reversed the S₄ contrast and made the ranking uncertain.** The frozen-geometry revDSD-PBEP86-D4/2021 result of **+2.21 kcal/mol** is historical. On expanding the conformer search and re-scoring 112 selected structures with revDSD-PBEP86-D4/2021/def2-TZVPPD, CPCM water (ORCA 6.1.1; default grid), the contrast became **−1.08 kcal/mol from sampled minima** and **−0.56 from a restricted 310.15 K conformer ensemble**. The first number is a contrast between sampled electronic minima; the second is a restricted conformer-weighted score built from electronic energies, not a full aqueous free energy. The residual is too small to claim a robust preference. [Expanded conformer audit](analysis/sulfur-donor-panel/allyl-polysulfides/conformer-resolved-s4/README.md).


[Five-model table, visual comparison, and reproducibility bundle](analysis/sulfur-donor-panel/allyl-polysulfides/model-comparison/README.md)

[Matched ORCA speed-test kit](analysis/sulfur-donor-panel/allyl-polysulfides/orca-speed-test/README.md) · Same frozen lead and same ORCA input on both hosts; timings not yet collected.

**2. A cheap H-transfer barrier missed the correlated reference on both geometry pairs tested, by 9.41 and 12.03 kcal/mol.** In the catechol self-exchange benchmark, self-consistent r²SCAN-3c gave 5.47 kcal/mol against 14.88 at DLPNO-CCSD(T)/def2-TZVP; ωB97M-V/def2-TZVP gave 14.33 and r²SCAN-3c on ROHF orbitals gave 14.15. A second donor, phenol, moves the same way and further: 8.11 against 20.14. The two pairs are **not** at matched correlated settings — catechol ran TightPNO, phenol ran NormalPNO after the TightPNO attempt died in the open-shell amplitude code — so they are two data points, not a replicate. The reference is DLPNO-CCSD(T0): a local approximation with semicanonical rather than iterative triples and no basis-set extrapolation. It is not canonical CCSD(T), and its own truncation error is not measured here. The open-shell UHF references were spin contaminated (raw ⟨S²⟩ about 1.24–1.58 for doublets); treat the comparison as provisional pending a matched, spin-appropriate reference check. These are electronic barriers relative to the encounter complex, not a general correction and not a leukoaminochrome barrier.

[Corrected findings](FINDINGS.md) · [Raw correlated outputs](record/raw_benchmark/) · [Validation record](record/requirements_status.md) · [Review brief](REVIEW_BRIEF.md)

## New: radical handoff is not chain termination

- **Cysteine persulfide and ascorbate** are plausible net hydrogen donors in the matched preliminary endpoints for both neutral semiquinones. The modeled donor difference is small and does not rank rates.
- **Allyl methyl sulfide** was uphill for both tested C–H donation sites and for separated electron transfer to both targets. **Allyl tetrasulfanide** has smaller but still uphill separated-electron-transfer differences. Its C–H-loss trial changed connectivity, so no clean C–H endpoint is claimed.
- **[Latest matched repair audit](analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md):** the separated-species panel resolves one donor contrast and one acceptor contrast, not donor-specific selectivity; PBE and PBE0 reverse the small donor preference. Cysteine perthiyl recombination is downhill at xTB and PBE, but the pathway and kinetics remain open. [The matched contact pilot](analysis/pathway-gap-review/IMPLEMENTATION_LEDGER.md#1-cysteine-perthiyl-post-handoff-chemistry--calculation-started) separates oxygen and thiolate proxy electronic tests from product and rate claims. See the [next-run decisions](analysis/redox-mechanism-notes/GAP_MAP.md#next-repair-decision-finish-the-22-before-adding-donors).
- **No detoxification or rate is inferred.** Bond-forming stationary points need the correct imaginary mode and both connected endpoints; the new saddle pilot and the separation between handoff and termination are documented with the [full data and computational load](analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/README.md).

## Elemental sulfur and longer polysulfides

[Full results and model settings](analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/README.md) · [Reaction table](analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/reactions.csv) · [Per-species energies, grid and compute load](analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/species.csv) · [Raw inputs, output records and scripts](analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/evidence.json)

- **Hydrogen tetrasulfide (H₂S₄)** gave net H-transfer electronic energies of **−12.3 and −3.1 kcal/mol** against neutral dopamine and leukoaminochrome semiquinones, respectively. The reaction moves the unpaired electron onto sulfur. It does not establish that the radical chain terminates.
- **Allyl trisulfanide** and **allyl tetrasulfanide** remained uphill for the tested separated, fixed-geometry electron-transfer route. The electronic energies were **+13.2 / +26.5** and **+14.8 / +28.1 kcal/mol**, respectively. These values use PySCF 2.14.0 PBE/6-31+G, DF-J, ddCOSMO water, XC grid 0, one CPU thread and 420 MB configured per job. The linked ledger reports actual quadrature points and measured peak RSS.
- **Elemental S₈** cannot donate H. In the preliminary spin-polarized GFN2-xTB/ALPB-water calculation, neutral S₈ accepting an electron was uphill for both semiquinones. If sulfur was already reduced, electron transfer from S₈•⁻ to dopamine semiquinone was **+0.5 kcal/mol** with separately optimized sulfur geometries, versus **+19.4** on the same elongated sulfur geometry for both charges. These are different electronic comparisons, not an activation barrier or evidence of quenching. The matched **PySCF PBE/6-31+G, DF-J, ddCOSMO water, XC grid 0, 1 thread, 420 MB configured** checks also remain uphill: **+4.58 / +8.02** against dopamine semiquinone and **+17.91 / +21.35** against the cyclic radical (relaxed sulfur geometries / both charges fixed at the elongated geometry). See the linked table for per-species resource measurements and the rejected perfect-crown point.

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

