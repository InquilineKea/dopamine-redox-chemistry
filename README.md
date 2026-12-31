# Dopamine Quantum Chemistry

What happens to a reactive dopamine quinone once something traps it? Formerly
"Dopamine redox chemistry and sulfur interception".

**An open, self-auditing computational workbench testing hypotheses for intercepting reactive dopamine quinones and examining which conclusions survive model checks.** All numbers come from archived electronic-structure outputs and stay strictly scoped: an electronic energy ranks specified endpoints, not a cellular rate, drug efficacy, or clinical outcome.

**New here?** Read the [plain-language explainer](https://inquilinekea.github.io/dopamine-redox-chemistry/explainer.html) first ([offline copy](docs/explainer.html)).

**Reviewer fast path (90 seconds):** [Decision demo](docs/judges.html#decision-demo) · [Interactive evidence map](docs/evidence-map.html) · [What changed our minds](docs/what-changed-our-minds.html) · [Saddle-mode scrubber](docs/saddle-mode-scrubber.html) · [Submission write-up](docs/write-up.md) · [Visual teammate guide](docs/start-here.html) · [GitHub handoff](src/START_HERE.md)

**Post-hackathon research continuation:** [Rowan follow-up roadmap](https://inquilinekea.github.io/dopamine-redox-chemistry/rowan-followup-roadmap.html) · [Original P0–P8 plan](src/analysis/pathway-gap-review/04_uninvestigated_dft_pathways_roadmap.md) · [Current execution tracker](src/analysis/pathway-gap-review/SWARM_EXECUTION_TRACKER.md). Distinguishes the original hackathon's planned extensions from the later Quinone Catchers companion; no new calculations submitted.

## Why this matters: keep dopamine from wearing down the neurons that make it

**The goal is to make dopamine less neurotoxic, for everyone, so that less of the dopamine system is lost with age and people keep their drive, motivation and energy for longer.** This is not only a project for NQO1 variant carriers.

The research hypothesis is that limiting damaging dopamine-oxidation chemistry could help preserve dopaminergic function; effects on motivation and aging are not established.

- **Oxidized dopamine can generate reactive products.** Some dopamine oxidizes inside cells into reactive quinones such as aminochrome. Their dark end product, neuromelanin, [builds up with age in everyone's substantia nigra](https://doi.org/10.1111/j.1600-0749.2004.00201.x).
- **The dopamine system shrinks with normal aging.** Pigmented nigral neurons fall by [about 4.7% per decade in people without Parkinson's](https://doi.org/10.1093/brain/114.5.2283). Dopamine receptors and transporters fall by [3.7–14% per decade on PET](https://doi.org/10.1016/j.neurobiolaging.2017.05.006).
- **Motivation and dopamine signals change with age.** The contribution of dopamine oxidation to those outcomes is not established. In older adults the brain's reward-learning signal is blunted, and [L-DOPA restored it in some of them](https://doi.org/10.1038/nn.3364).
- **Electronic-structure calculations suggest mechanistic experiments.** The calculations here rank which donors and conjugation routes can intercept dopamine's reactive byproducts without the danger coming back, so lab work starts with the strongest leads rather than guesses.

Low NQO1 activity is modeled as a **stress test**, not the target population: an alternative interception route independent of this enzyme is a mechanistic hypothesis, not established protection. Parkinson's is where the human dopamine-neuron models and assays are, which is why the work starts there — not because it is aging further along. [Fearnley and Lees](https://doi.org/10.1093/brain/114.5.2283) found the regional pattern of aging in the substantia nigra to be the *opposite* of Parkinson's, and concluded that age-related attrition is not an important factor in its pathogenesis. What the two share is dopamine's oxidation chemistry, not one trajectory ([how we would test the link](docs/measuring-motivation.html)). That slowing dopamine oxidation preserves motivation with age is the hypothesis this screen exists to test; it is not yet shown.

**Companion workbenches:** [Dopamine Rust, the spatial model](https://inquilinekea.github.io/dopamine-lab/) · [NQO1 molecular rescue](https://inquilinekea.github.io/nqo1-molecular-rescue-atlas-public/) · [Adductome Atlas](https://inquilinekea.github.io/bioadductomics-atlas/). Different modeling scales, not independent experimental corroboration.

## Headline result: trapping ≠ keeping the adduct reduced

In a matched fixed-geometry **PySCF 2.14.0 PBE/6-31+G** (`DF-J`, `ddCOSMO` water, XC grid 0) comparison of intact **aminochrome**, esterifying **NAC** to **NACET** shifts both steps in the opposite direction of a "cleaner trap":

| Fixed-geometry PBE electronic ΔE (kcal/mol) | NAC *(carboxylate, S–H)* | NACET *(neutral ester, S–H)* | NACET − NAC |
|---|---:|---:|---:|
| Aminochrome C4 trapping | **−8.85** | **−2.36** | +6.49 |
| Formal reoxidation of reduced adduct by a second aminochrome | **+3.64** | **−0.71** | −4.35 |

Esterification weakens the modeled C4 trapping endpoint (same direction as GFN2-xTB `+1.60` and GFN1-xTB `+3.45`) and moves formal adduct reoxidation from uphill (`+3.64`) to near zero (`−0.71`), reversing sign relative to xTB (`NAC`: `−7.16` GFN2 / `−6.31` GFN1). That is why this project separates **capture**, **adduct reoxidation**, and **radical handoff** across independent controls ([full NAC/NACET PBE archive](src/analysis/sulfur-donor-panel/aminochrome-adduct-fate/README.md) · [provenance ledger](docs/methods-and-runs.html)).

## From screening prototype to a drug lead

We are building a research-use comparison screen to find compounds that intercept reactive dopamine byproducts without blunting dopamine signaling. The next milestone is a stable, identified product and protection in human dopamine-producing neurons — comparing preformed aminochrome and the known GSTM2 C4-glutathionyl control while tracking DOPAL so a shift to another reactive branch does not look like success.

- **Why measure in Parkinson's models first?** Because that is where the human dopamine-neuron models, readouts and published chemistry exist. Age-related loss is not established as early Parkinson's, and the regional patterns differ, so the two are treated as separate outcomes rather than one scale. [Human-neuron research](https://pubmed.ncbi.nlm.nih.gov/28882997/) links oxidized dopamine with cellular dysfunction; it does not isolate aminochrome as the sole driver. Related [catecholamine quinones](https://pubmed.ncbi.nlm.nih.gov/9164836/) and [DOPEGAL–tau chemistry](https://pubmed.ncbi.nlm.nih.gov/35332321/) illustrate broader reactive-metabolite interest.
- **Why there are two research rings:** NQO1 performs obligate two-electron reduction of aminochrome, skipping the free semiquinone in that enzyme step; P187S weakens FAD binding and protein stability ([Pey et al.](https://pubmed.ncbi.nlm.nih.gov/25179580/); [Siegel et al.](https://pubmed.ncbi.nlm.nih.gov/10208650/)). The external [NQO1 notebook](https://nqo1.wordpress.com/nqo1-beginners-guide/) asks how to preserve enzyme function; this repo asks what happens chemically to quinones and radicals when backup routes take over. Low NQO1 is used as a hard test case; the interceptors themselves are meant for normal NQO1 too.

## Hackathon submission summary

- **Theme:** `AI for Science`
- **Team:** Dopamine Detox'ers
- **Roster:** Alex K. Chen
- **Repository layout:** `README.md`, `requirements.txt`, `.env.example`, `LICENSE`, `docs/` (judge-facing site & write-up), and `src/` (all code, tests, analysis, records, and supplementary technical notes).
- **Live site (reference mirror):** https://inquilinekea.github.io/dopamine-redox-chemistry/ *(all links below stay local inside `docs/` and `src/` for offline `.zip` judging)*

### Where judges score (`docs/`)

- **Presentation slides:** [docs/slides.pptx](docs/slides.pptx) (9 slides from December 19; slides 1 and 5 to 8 corrected December 29, marked with an asterisk) · [original deck](docs/slides-original-2026-12-19.pptx)
- **3-minute pitch video:** not in this repository; the planned `docs/pitch.mp4` and `docs/pitch-link.txt` were never added
- **Written report:** [docs/write-up.md](docs/write-up.md)
- **Interactive decision demo:** [docs/judges.html#decision-demo](docs/judges.html#decision-demo)
- **Site homepage & full evidence map:** [docs/index.html](docs/index.html) · [docs/evidence-map.html](docs/evidence-map.html)
- **What changed our minds & saddle scrubber:** [docs/what-changed-our-minds.html](docs/what-changed-our-minds.html) · [docs/saddle-mode-scrubber.html](docs/saddle-mode-scrubber.html)
- **Methods, models, and run provenance:** [docs/methods-and-runs.html](docs/methods-and-runs.html) · [docs/reactive-metabolite-screen/index.html](docs/reactive-metabolite-screen/index.html)

### How to run it on a laptop

No ORCA license, GPU, or paid API key is needed to verify the archived data, site integrity, and kinetic model (only `python3` and `node` are required; `numpy>=2.0` is needed for `test_model.py`):

```bash
pip install -r requirements.txt
PYTHONDONTWRITEBYTECODE=1 python3 src/scripts/check_site_data.py
node src/tests/evidence-map-behavior.cjs
PYTHONDONTWRITEBYTECODE=1 python3 src/comproportionation.py
PYTHONDONTWRITEBYTECODE=1 python3 src/analysis/nqo1-loss/test_model.py
PYTHONDONTWRITEBYTECODE=1 python3 src/analysis/model-and-run-provenance/build_inventory.py . /tmp/redox-model-inventory
```

- `check_site_data.py` validates all **21 HTML pages** under `docs/`, local links, fragments, duplicate IDs, inline branch JSON, notebook provenance exclusions, queue policy, and displayed numeric checks.
- `evidence-map-behavior.cjs` runs the offline DOM-contract regression suite for `docs/evidence-map.html` from any working directory.
- `comproportionation.py` runs in laptop-safe mode when workstation-only `monomers/*.out` logs are absent, cross-checking archived BDE and comproportionation values from `src/record/`.
- `test_model.py` runs the NQO1-loss ODE unit tests (`numpy>=2.0` required for `np.trapezoid`).
- `build_inventory.py` regenerates the machine-readable provenance ledger (`12` ORCA `.out` files, `135` explicit JSON energy points, `270` tracked artifacts) into `/tmp/redox-model-inventory`.

### Built before the event

Git history strictly before **Saturday, Dec 19, 2026, 9:00 AM ET** contains **194 commits** (Dec 17–19):

- Pre-event ORCA 6.1.1 workstation runs (including catechol `TightPNO` DLPNO-CCSD(T₀), r²SCAN-3c/ωB97M-V HAT panels, S₄ 112-conformer revDSD-PBEP86-D4/2021 single points, and unarchived workstation-only `.gbw`/`monomers/` logs).
- Pre-event explanatory video [Dopamine_in_Motion_NQO1_and_Radical.mp4](src/analysis/nqo1-loss/media/Dopamine_in_Motion_NQO1_and_Radical.mp4) and bundled [NQO1_Dopamine_Project.zip](src/analysis/nqo1-loss/NQO1_Dopamine_Project.zip).
- Separate prior structural study: [NQO1 P187S pocket mapping](docs/nqo1-pocket-mapping.html) ([markdown reference](src/NQO1_POCKET_MAPPING.md)).
- External background notebook (`https://nqo1.wordpress.com`, strictly quarantined in [external_nqo1_wp_manifest.json](src/data/external_nqo1_wp_manifest.json) with `0/9` entries eligible as primary experimental evidence) and external reference repo `cga-dopamine-semiquinone-hat`.

### Built during the event (Sat, Dec 19, ≥9:00 AM ET)

**235+ sprint commits** produced during the hackathon window:

- Interactive multi-page verification site under `docs/` (20 HTML pages, interactive evidence map, `what-changed-our-minds`, `saddle-mode-scrubber`, judge decision demo, redox ladder, reactive-metabolite sub-site, and submission write-up).
- **Matched `NAC vs. NACET` PBE/6-31+G** aminochrome trapping and formal reoxidation comparison (`−8.85` vs `−2.36`; `+3.64` vs `−0.71` kcal/mol).
- **`DOPAL` / `DOPAC` / covalent hydrate PBE** endpoints (`−5.19` carboxylate, `+0.02` neutral acid, `−0.83` covalent hydrate vs. neutral DOPAL aldehyde).
- **`DHLA`** step-split & encounter checks, **`GSTM2` `4-S-GS-LEUCO`** step-exchange & exposure probes, hydrated **`O₂·(H₂O)₃`** 4-point stability pilot, **`AC → 5,6-DHI`** endpoints, **`CysSS•` fate** & non-H-donor diversion analysis, and completed phenol `NormalPNO` DLPNO-CCSD(T₀) reference (`20.143` vs `8.11` `r²SCAN-3c`, gap `+12.03`; [this reference was later questioned](#two-findings-that-changed-a-decision)).
- Automated provenance inventory (`src/analysis/model-and-run-provenance/`), laptop-safe `src/comproportionation.py` fallback, expanded 20-page `src/scripts/check_site_data.py`, directory-independent `src/tests/evidence-map-behavior.cjs`, and clean `src/` / `docs/` / `requirements.txt` / `.env.example` / `LICENSE` submission packaging.

### AI tools used

- **OpenAI Codex / ChatGPT**, **Anthropic Claude**, **Google Antigravity / Gemini**, and **ScienceClaw** scripts assisted with workflow orchestration, drafting, refactoring, code review, and cross-checking.
- Every quoted energy, reaction equation, atom/charge/spin balance, link, fragment ID, and archive hash in the site and provenance CSVs is checked deterministically by Python and Node.js verification scripts (`check_site_data.py`, `evidence-map-behavior.cjs`, `build_inventory.py`).

### Credits and licenses

- Original repository code, scripts, text, data summaries, and HTML/SVG documentation are released under the **MIT License** ([LICENSE](LICENSE)).
- External scientific software retains its own license/EULA (no third-party binaries are redistributed): **PySCF** (Apache-2.0), **ORCA 6.1.1** (ORCA EULA; external workstation runs only), **tblite / GFN2-xTB** (LGPL-3.0), **RDKit** (BSD-3-Clause), **OpenMM** (MIT/LGPL), **NumPy / SciPy / Matplotlib** (BSD-compatible), and **Schrödinger Bunsen/SiteMap** (commercial license for the separate prior pocket-mapping figure).
- Public data sources & literature: **gnomAD v2.1.1**, **RCSB PDB** (`1D4A`, `1DXO`, `2F1O`), and the primary peer-reviewed studies linked inline throughout `docs/` and `src/`.

---

## Reactive-metabolite screening: three findings

1. **NAC traps dopamine quinone; the adducts can still oxidize.** An experimental study identified NAC adducts of **dopamine-o-quinone** (not aminochrome) that oxidized more readily than dopamine under its electrochemical conditions. [Adduct case](docs/reactive-metabolite-screen/adduct-case.html) · [Primary study](https://doi.org/10.1006/bioo.1996.0011).
2. **NQO1 P187S makes a low-activity comparison worth testing.** Variant-allele frequency was **46.7%** in the gnomAD v2.1.1 category reported as "Other East Asian" (~22% homozygous under Hardy–Weinberg assumptions, not an observed genotype count or disease-risk estimate). [Prevention & NQO1](docs/reactive-metabolite-screen/prevention.html) · [Frequency table](https://onlinelibrary.wiley.com/doi/10.1002/mgg3.2470).
3. **DFT matched the small ortho/para gap but overestimated both values.** For ortho- and para-benzoquinone, relaxed electronic PBE gave a **0.047 eV** gap vs. **0.05 eV** in gas-phase spectroscopy, with each absolute value **~0.36 eV too high** (PySCF 2.15.1 PBE/def2-SVPD, gas phase, XC grid 1, 2 threads, 700 MB configured; hybrid follow-up hit its 5-min cap). [Benchmark](docs/reactive-metabolite-screen/benchmark.html) · [Primary spectroscopy](https://pubmed.ncbi.nlm.nih.gov/21449549/).

[Explore all six screening pages](docs/reactive-metabolite-screen/index.html) · [ORCA run ledger](src/analysis/orca-run-ledger/README.md) · [Audited gap map](src/analysis/redox-mechanism-notes/GAP_MAP.md) · [Repository corrections](src/analysis/pathway-gap-review/REPOSITORY_REPAIR.md) · [Project cleanup & active scope](src/analysis/pathway-gap-review/PROJECT_CLEANUP.md)

## Two findings that changed a decision

1. **A broader conformer search reversed the S₄ contrast.** The old frozen-geometry revDSD-PBEP86-D4/2021 result (**+2.21 kcal/mol**) is historical. Re-scoring 112 conformers with revDSD-PBEP86-D4/2021/def2-TZVPPD, CPCM water (ORCA 6.1.1) moved it to **−1.08 kcal/mol** (sampled minima) and **−0.56** (restricted 310.15 K electronic ensemble) — too small to claim a robust preference. [Expanded conformer audit](src/analysis/sulfur-donor-panel/allyl-polysulfides/conformer-resolved-s4/README.md) · [Five-model comparison](src/analysis/sulfur-donor-panel/allyl-polysulfides/model-comparison/README.md) · [ORCA speed-test kit](src/analysis/sulfur-donor-panel/allyl-polysulfides/orca-speed-test/README.md).
2. **A cheap H-transfer barrier missed the correlated reference by 9.41 kcal/mol on one pair, and by 12.03 on a second whose reference is now in doubt.** Catechol self-exchange: `5.47` (`r²SCAN-3c`) vs. `14.88` (`DLPNO-CCSD(T0)/def2-TZVP`, `TightPNO`), `14.33` (`ωB97M-V`), `14.15` (`r²SCAN@ROHF`). Phenol stacked pair: `8.11` vs. `20.14` (`NormalPNO`, after `TightPNO` failed twice in the open-shell amplitude code). PNO cutoffs are **unmatched** and UHF references carry spin contamination (`⟨S²⟩ ≈ 1.24–1.58`), so treat both as provisional pending a matched spin-appropriate rerun. Since December 21 the phenol reference itself is in doubt: `ωB97M-V` gives `15.65` and `r²SCAN@ROHF` gives `14.98` on that pair, agreeing with each other and not with `20.14`. The direction holds; the size of the phenol gap is unsettled ([record](src/analysis/pathway-gap-review/phenol-stacked-hybrid-check.json)). [Corrected findings](src/FINDINGS.md) · [Raw correlated outputs](src/record/raw_benchmark/) · [Validation record](src/record/requirements_status.md) · [Review brief](src/REVIEW_BRIEF.md).

## Radical handoff, sulfur panels, and reaction tracking

- **Radical handoff is not chain termination:** cysteine persulfide and ascorbate are plausible net H donors in preliminary endpoints, whereas allyl methyl sulfide is uphill and allyl tetrasulfanide stays uphill for separated ET. **Ascorbate (vitamin C) is still open:** PBE and PBE0 put its repair step downhill (`−3.79` / `−4.30`, electronic), while the `ωB97M-V` free-energy estimate is near zero (`−0.7`) and an unvalidated correction would make it uphill (`+4.3`) ([FINDINGS, section 3](src/FINDINGS.md#3-direct-radical-repair-a-useful-negative-screen-with-one-open-case)). PBE and PBE0 flip the small donor preference in the [matched 2×2 repair audit](src/analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md). See [full data & load](src/analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/README.md) and [next-run decisions](src/analysis/redox-mechanism-notes/GAP_MAP.md#next-repair-decision-finish-the-22-before-adding-donors).
- **Elemental sulfur and longer polysulfides:** [Full results](src/analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/README.md) · [reactions.csv](src/analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/reactions.csv) · [species.csv](src/analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/species.csv) · [evidence.json](src/analysis/sulfur-donor-panel/elemental-sulfur-polysulfide/evidence.json). H₂S₄ net H transfer is `−12.3` / `−3.1 kcal/mol` (moving spin to sulfur, not terminating the chain); allyl trisulfanide (`+13.2 / +26.5`), allyl tetrasulfanide (`+14.8 / +28.1`), and S₈•⁻ (`+4.58 / +8.02` relaxed, `+17.91 / +21.35` fixed at PBE/6-31+G) stay uphill.
- **DATS, glutathione, ergothioneine, and sulfoxide comparators:** [Reaction map](src/analysis/sulfur-donor-panel/cell-delivery-chemistry/ROUTE_MAP.md) · [Screens & records](src/analysis/sulfur-donor-panel/cell-delivery-chemistry/README.md) · [Measured speed & timeouts](src/analysis/sulfur-donor-panel/cell-delivery-chemistry/PERFORMANCE.md).

| Question | Start here |
|---|---|
| What moves during dopamine-o-quinone ring closure? | [Three archived structures & Skala rescore](src/analysis/skala-pathway-expansion/robustness/README.md) · [Hessian-derived animations](src/analysis/dopamine-cyclization/mode-gallery/README.md) |
| Does a better model flip an earlier negative scan? | [Ascorbate scan audit](src/FINDINGS.md#2-a-screening-decision-that-did-not-survive-re-scoring) |
| What separates sulfur speciation from branching? | [Sulfur donor screen](src/analysis/sulfur-donor-panel/README.md) · [Allium species](src/analysis/sulfur-donor-panel/allium-rss/README.md) · [Hybrid benchmark](src/analysis/sulfur-donor-panel/allium-rss/glutathione/hybrid-benchmark/README.md) |
| What changes in vibrations and curvatures on oxidation? | [Six monomer Hessians](src/analysis/dopamine-curvature/README.md) · [Hessian ledger](src/HESSIAN_LEDGER.md) · [Hessian explainer](src/HESSIAN_EXPLAINER.md) · [Overtones](src/analysis/redox-mechanism-notes/README.md) |
| Does the data show NQO1 rescue or a futile cycle? | **No.** [Pathway model & movie](src/analysis/nqo1-loss/README.md) · [Design benchmark](src/analysis/nqo1-loss/DESIGN_BENCHMARK.md) |
| What separates repair from redox cycling? | [Radical assay design](src/analysis/nqo1-loss/radical-assay/README.md) · [Vibrational gating](src/analysis/nqo1-loss/vibrational-gating/README.md) · [Comproportionation audit](src/record/comproportionation.md) |

Further reading: [Site front page](docs/index.html) · [H-transfer benchmark](docs/hat-benchmark.html) · [Follow-up plan](src/FOLLOW_UP_PLAN.md) · [Pathway gap review & MD roadmap](src/analysis/pathway-gap-review/README.md) · [Steric screening pilot](src/STERICS_SCREEN.md) · [Ascorbate technical note](src/ASCORBATE_TECHNICAL_NOTE.md).
