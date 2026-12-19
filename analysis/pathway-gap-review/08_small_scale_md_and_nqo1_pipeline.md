# 08 — External `nqo1.wordpress.com` Audit & VM-Bounded Small-Scale MD Pipeline

**Execution update:** See the [Report 08 addendum](report-08-md-addendum/README.md) for 14 explicit-water feasibility trajectories, four crystallographic preflights and the reproducible data. These results add to the historical plan below; no bulk or protein production MD was validated.

**Implementation status:** The [curated WordPress manifest](../../data/external_nqo1_wp_manifest.json) is now in the repository. The nine canonical post records were checked against WordPress and are excluded from the experimental toggle. The MD order remains **MD-3 → MD-1 → MD-2** ([machine-readable gates](QUEUE_POLICY.json)); only static shielding controls have been demonstrated for MD-3 in this follow-up. The illustrative budgets and decks below are not launches or results.

**Scope:** Independent audit of the 64-post `nqo1.wordpress.com` Research Notebook (64-post nqo1.wordpress.com RSS snapshot through 2026-12-19) against this repository (including `analysis/nqo1-loss/`, `analysis/dopamine-cyclization/first-closure-hydration/`, `analysis/redox-mechanism-notes/aminochrome-dhi-endpoints/`, `analysis/redox-mechanism-notes/GAP_MAP.md`, `analysis/redox-mechanism-notes/mapped-pathway-pilots/`, `analysis/redox-mechanism-notes/oxygen-repair-benchmark/`, `analysis/sulfur-donor-panel/LIPOATE_AND_ANTIOXIDANTS.md`, `analysis/sulfur-donor-panel/cell-delivery-chemistry/PERFORMANCE.md`, and `analysis/orca-run-ledger/`), followed by a VM-budgeted small-scale MD pipeline design for a low-memory CPU VM (~420–760 MB RAM, <1.2 GiB disk guard).

**Path convention:** All repository references below use repo-relative paths rooted at the repository root (two levels up from `analysis/pathway-gap-review/`).

---

## Executive Summary

1. **No duplication, clear tier separation:** The `nqo1.wordpress.com` notebook contains substantial complementary assets — especially a **59-job ORCA + CASSCF/NEVPT2 re-check of chlorogenic acid (CGA) → dopamine semiquinone**, a **redox-specific flavin force-field roadmap (Aleksandrov 2019 CHARMM36)**, **P187S virtual-clamp and CGenFF validation audits**, **explicit-water/FAD valence bug reports**, and a **GSTM2 conjugate xTB shielding screen**. However, none of those computational entries are experimentally validated, and several use different levels of theory (`GFN1/GFN2-xTB`, `M06-2X//xTB`, `r²SCAN-3c`, `ωB97M-V`, `SA-CASSCF(3,2)/QD-NEVPT2`) or conflict quantitatively with this repository (`PBE/6-31+G`, `PBE/def2-SVPD`, `PBE0`, `GFN2-xTB`). **Zero WordPress computational claims may enter the site's `[Experimental Evidence]` toggle.**
2. **High-value cross-campaign discrepancy to preserve:** On the CGA → dopamine semiquinone HAT benchmark, Rowan's `ωB97M-V/def2-TZVPPD` CPCM-water barrier (**+21.6 kcal/mol**) stands as a **~6 kcal/mol outlier** relative to ORCA CPCM (**+15.6 kcal/mol**) and ORCA SMD (**+15.0 kcal/mol**) despite gas-phase agreement to **0.01 kcal/mol** (`14.80` vs `14.81`). This directly warns the this repository queue against mixing Rowan and local/ORCA continuum-solvated energies in one table.
3. **Small-scale MD execution ranking:**
   - **Rank 1 (low-memory CPU VM, immediate):** **MD-3 (Solute-in-box TIP3P OpenMM)** — authentic `4-S-GS-LEUCO` vs `LEUCO` conformational shielding (`1–5 ns`, ~2,200–3,500 atoms) plus `CysSS•` local hydration/thiolate shell (`1–2 ns`, ~1,800 atoms), directly upgrading rigid geometric proxies and informing Lead Case 2.
   - **Rank 2 (low-memory CPU VM, targeted micro-droplet):** **MD-1 (`OpenMM` TIP3P + `GFN2-xTB` NVT proton-wire sampling, `10–50 ps` classical / `10–20 ps` xTB)** — extracts persistent `2–3 H₂O` bridges (plus optional `HPO₄²⁻` arm) to break the deadlock in `first-closure-hydration/`, `pathways-and-hessians/` (detached `H19`), and `aminochrome-dhi-endpoints/` (stalled water 2).
   - **Rank 3 (Colab / T4 GPU recommended; truncated-shell fallback only on a low-memory CPU VM):** **MD-2 (Human NQO1 `WT` vs `P187S` with `FADH₂` + `AC` / `DOQ`)** — full solvated dimer (`~66,000–73,157` atoms) achieves `~51–61 ns/day` on a T4 GPU and **exceeds a low-memory CPU VM's comfortable RAM/CPU throughput**; keep full-dimer work on GPU and allow only a tightly bounded active-site shell (~10–12 Å, restrained outer shell) on a low-memory CPU VM after flavin charge/topology verification.

---

## Part 1: Audit of `nqo1.wordpress.com` Findings Relevant to this repository

### 1.1 High-Signal Post Catalog & Method Provenance

Across the 64 archived posts (29 Nov – 19 Dec 2026), the entries below carry direct technical, methodological, or biomarker relevance to this repository:

| WP # | Date (UTC) | Title & URL | Tier Badge | Key Quantitative / Technical Claims | Primary Caveat / Limitation |
|---:|---|---|---|---|---|
| **1** | 2026-12-19 | [Skin as a Window into Synucleinopathy](https://nqo1.wordpress.com/2026/12/18/skin-alpha-synuclein-nqo1-p187s-aminochrome-biomarkers/) | `literature` | Cutaneous pS129 α-synuclein positivity (Gibbons et al. 2024 *JAMA*: PD 92.7%, MSA 98.2%, DLB 96.0%, PAF 100%, controls 3.3%); Annovis Bio Dec 17 2026 retrospective subgroup follow-up (9.33 vs 16.79 MDS-UPDRS worsening, −44.4%); Muñoz et al. 2015 (NQO1/DT-diaphorase suppresses AC-induced α-syn oligomers); Dai et al. 2014 meta-analysis (**no significant NQO1 C609T/P187S association with PD risk**). | Annovis original Phase 3 missed primary endpoints; biomarker stratification is retrospective & post-randomization. Proposed fibroblast/iPSC validation is unexecuted. |
| **2** | 2026-12-18 | [Antioxidant Mechanistic Plasticity & Density-Corrected DFT Benchmark](https://nqo1.wordpress.com/2026/12/18/antioxidant-mechanistic-plasticity-hat-electron-transfer-cellular-microenvironments-and-the-density-corrected-dft-benchmark/) | `dft_endpoint` | Fixed-geometry CGA benchmark: `ωB97M-V/def2-TZVP` **+14.33** vs `r²SCAN-3c@ROHF` **+14.15 kcal/mol** (`0.18 kcal/mol` gap). Frames cellular microenvironment plasticity (HAT vs ET vs PCET, Born penalty, oriented electric fields). | Values labeled user-reported in post; raw logs not independently audited in that entry. Not a ΔG‡ or rate. |
| **3** | 2026-12-15 | [GSTM2 Conjugate Oxidation, Sulfoxide/Sulfone Fate & NQO1 Cycling (xTB)](https://nqo1.wordpress.com/2026/12/15/gstm2-sulfoxide-sulfone-nqo1-redox-cycling-preliminary-xtb-not-full-dft/) | `xtb_screen` | **221,184** / **270,336** rigid approach geometries (2.8 Å): unmodified catechol **82.01%** vs MeS **69.24%** vs Cys **69.65%** vs GSH **63.33%** (ring-N protonated GSH **53.48%** vs **81.09%**). Site-1 hydration penalty: implicit **+2.10**, 1 H₂O **+3.05 to +3.85**, **2 H₂O −0.13 kcal/mol** (protection collapses). Sulfur oxidation shifts (SO vs SO₂) + **two 20-fs GFN2-xTB MD runs** (no H transfer). `O₂` EA DFT check: `PBE/3-21G` −1.198, `PBE/aug-cc-pVDZ` +0.414, `CAM-B3LYP/aug-cc-pVDZ` +0.514 vs NIST **0.4480 ± 0.0060 eV**. Illustrative 3-state CTMC (144 factorial settings). | Explicitly warns **NOT full DFT**. Diffuse `6-31+G*` NWChem SCF timed out; SO/SO₂ fate in GSTM2 products is unverified experimentally; 20-fs trajectories are unequilibrated feasibility checks only. |
| **6** | 2026-12-14 | [NQO1 P187S Chaperone Campaign: Exact Provenance & Strain Gate](https://nqo1.wordpress.com/2026/12/14/nqo1-p187s-chaperone-campaign-exact-provenance-a-strain-gate-inside-its-own-noise-and-why-no-ligand-is-validated-yet/) | `md_pilot` | Audited 10 Iteration-10 MOE poses (all ≥18.5 Å from FAD). **Strain gate defect:** `CAT_RA_070` external tether strain `6.492` vs repro `7.373 kcal/mol` straddles the `6.5` gate; frozen MMFF94s up to `26.9 kcal/mol`. **CGenFF 5.0 penalties:** `BPPSA_neutral` 39.9/29.8, `BPPSA_anion` **133.5/89.8**, `CAT_DE_014` 51.2/47.4, `CAT_RA_070` 48.4/43.0, `RA10_B44` 0.6/0.53. Neutral BPPSA dipole ~24% below HF target. Measured **Tesla T4 throughput ~51–61 ns/day** (~66k-atom holo dimer). Amber/GAFF queued strictly as sensitivity control. | **No ligand cleared for primary MD.** MP2/6-31G* torsion scans incomplete (BPPSA 5/12, RA10_B20 3/12, CAT_DE_014 1/12). MOE receptors terminate at Arg273 (Lys274 clashes in 3 poses). |
| **7** | 2026-12-14 | [Can Melatonin Metabolites Chemically Replace NQO1? DFT Screen](https://nqo1.wordpress.com/2026/12/14/can-melatonin-metabolites-or-anything-else-chemically-replace-nqo1-a-dft-screen-against-dopamine-quinones/) | `dft_endpoint` | `M06-2X/def2-SVPD` SMD water on `GFN2-xTB` geometries + xTB RRHO (310.15 K, 1 M). Neutral melatonin/AMK/NAS/6OHM cannot initiate DAQp or AC reduction (all uphill vs AC: +12.6 to +31.4 kcal/mol). Net 2e⁻ AC reductants: **bucillamine −14.2**, **DHLA −12.9** (vs DAQp: −34.3, −33.4); **1st H transfer is uphill for both (+1.4 to +13.1)**. **Catechol regeneration hazard:** hydroxytyrosol/caffeate quinones reoxidize leukoaminochrome **−19.7 to −24.5 kcal/mol**. DAQp cyclization ΔG‡ ≈ **12.3 kcal/mol** (vs ~0.15 s⁻¹ exp). AC → 5,6-DHI **−20.3 kcal/mol**. Ascorbate closes radical cascade downhill. | Composite protocol (conformer spread 4–8 kcal/mol; no pKa calculation). Cyclization saddle retains soft ~70i cm⁻¹ second mode. Flags unresolved **C4-SMe (−9.3 kcal/mol vs O₂) vs GSTM2 experimental stability** discrepancy. |
| **8** | 2026-12-14 | [CGA → Dopamine Semiquinone Barrier Re-check](https://nqo1.wordpress.com/2026/12/14/what-the-barrier-re-check-taught-us-r%c2%b2scan-3c-density-errors-and-a-two-state-transition-state-in-chlorogenic-acid-%e2%86%92-dopamine-semiquinone-hydrogen-transfer/) | `casscf_check` | 59 ORCA 6.1.1 SPs + 2 CASSCF/NEVPT2 jobs on 64-atom `r²SCAN-3c`/CPCM TS. Exact-exchange ladder (def2-SVP): `r²SCAN` **+6.4** → `r²SCAN0` +13.1 / `PBE0` +11.7 → `M06-2X` +14.3 → `ωB97M-V` **+15.7** kcal/mol (spin snaps 0.48/0.52 → 0.97/0.03 between 25–50% HFX). Density-corrected DFT: `r²SCAN@ωB97M-V` **+12.4**, `r²SCAN@ROHF` **+14.7**. `ωB97M-V/def2-TZVPPD`: ORCA CPCM **+15.6**, ORCA SMD **+15.0** vs **Rowan CPCM +21.6** (gas phase matches: 14.80 vs 14.81). **SA-CASSCF(3,2): 53:47 two-state TS**, QD-NEVPT2 **+9.9 kcal/mol** (CASSCF alone +19.4). | Small active space (3,2) is diagnostic, not a gold-standard benchmark. Final best estimate remains broad (+10 to +16 kcal/mol electronic; ΔG‡ ≈ +8 to +13.5 at 37 °C). |
| **9** | 2026-12-13 | [Rowan DFT Updates & Redox-Specific Flavin Force Fields](https://nqo1.wordpress.com/2026/12/13/rowan-dft-updates-and-redox-specific-flavin-force-fields-a-validation-roadmap-for-nqo1-and-fad-mechanics/) | `literature` | Flags **Aleksandrov (2019)** CHARMM36-compatible flavin FF (*J. Comput. Chem.* 40:2834–2842) + MacKerell July 2020 CHARMM36 flavin residues; separates 5 flavin ring states (`OX`, `ASQ`, `NSQ`, `FADH⁻/AHQ`, `FADH₂/NHQ`). Summarizes Rowan Aug 2026 analytic Hessian & DF-basis fixes, Mango/RESP, and Skala 1.1. | Roadmap only — no new parameter validation or NQO1 reruns executed in the post. Warns not to transplant CHARMM36 terms directly into AMBER. |
| **10** | 2026-12-13 | [Hessian Transfer Learning Across Molecules and Basis Sets](https://nqo1.wordpress.com/2026/12/13/hessian-transfer-learning-across-molecules-and-basis-sets-curvature-informed-multifidelity-quantum-chemistry-for-nqo1/) | `literature` | 4-tier curvature reuse framework + cross-basis delta-Hessian (`δH = H_large − H_small`), noting ORCA `Hybrid_Hess` and literature precedents (Holm et al. 2023; basis-set frequency extrapolation). | Proposal only; suggested 3–10× TS speedups are untested targets for DAQ. |
| **11** | 2026-12-13 | [CGA Reassessment (Correction Post)](https://nqo1.wordpress.com/2026/12/13/chlorogenic-acid-and-dopamine-semiquinone-reassessing-r%c2%b2scan-3c-radical-barriers-and-electronic-state-uncertainty/) | `dft_endpoint` | **Retracts earlier 0.45 e product CT estimate** (H39 fragment-ownership bug); corrected product CT is **0.13–0.18 e** (reactant 0.04–0.11 e). | Superseded on barrier values by Post #8. |
| **12–13** | 2026-12-13 | [DAQ Antioxidants & Conjugate Paradox](https://nqo1.wordpress.com/2026/12/13/prior-work-dopamine-o-quinone-antioxidants-conjugate-paradox/) · [Experimental Ground Truth Review](https://nqo1.wordpress.com/2026/12/13/prior-work-dopamine-detoxome-dft-wetlab-experimental-ground-truth/) | `literature` | Compiles key experimental calibration anchors: Umek & Mavri 2018 (DAQ cyclization ΔG‡ `21.0` calc vs `18.5` exp kcal/mol; ~63× rate error); 2011 CV (`752 mV` vs SHE, DFT within 30–42 mV); Alfieri et al. 2022 (thiyl radical addition explains `o`-quinone regioselectivity); ascorbate + DAQ `k = 1.5 × 10⁶ M⁻¹ s⁻¹`; DNA adduct suppression (2011) & mitochondrial Complex I/III GSH rescue (2011); Segura-Aguilar 1997 / Dagnino-Subiabre 2000 GSTM2 conjugate stability vs electrochemical oxidation paradox. | Secondary synthesis — primary DOIs/PMIDs must be checked before promoting individual numeric rows to the repo's `[Experimental Evidence]` layer. |
| **29–33** | 2026-12-04/05 | Virtual-clamp campaign (72 × 50 ps + 20 × 150 ps reduced-FADR) | `md_pilot` | Site 5 clamp failed persistent global rescue (tail–core `+0.016 Å` after release); produced local K271 NZ ΔSASA shielding (`−3.12 / −8.68 Å²`) decoupled from whole-side-chain SASA (`+3.95 / +1.47 Å²`); Site 1+5 reversed sign; dose-matching failed offline audit. | Artificial restraints ≠ ligands; short autocorrelated release windows; WT also responded (no mutant selectivity). |
| **35–38** | 2026-12-01/02 | Reduced-state coordinates & 122-feature common-support test | `md_pilot` | Recovered 4 reduced-state ZIP archives (40 frames × 5 ps). Full shared-space common support was **0–1/39 transitions** at 5 ps in reduced NQO1, overturning simple claims of intrinsic dynamical disruption. | Short (~200 ps) trajectories; sampling coverage confounds operator comparisons. |
| **39** | 2026-12-01 | [Reduced & Oxidized Flavin Parameter Validation & Engine Blocker](https://nqo1.wordpress.com/2026/12/01/redox-md-campaign-parameter-validation-engine-blocker/) | `md_pilot` | Closed 4/5 topology audits: **73 CGenFF NBFIX overrides** (8 flavin), **1,431 LJ checks**, **66 COLINEAR lone-pair directives** absent from oxidized/reduced FAD, isolated OpenMM vs ParmEd PSF numerical match. 13/20 replicas complete (200 ps `exploratory_production`, net cofactor charge −2). | **Cross-engine verification blocked** (no independent GROMACS/Amber energy match on host). 200 ps/replica ≠ conformational convergence. |
| **40** | 2026-11-29 | [Water in NQO1 Simulations: PDB Limitations & Explicit Solvent](https://nqo1.wordpress.com/2026/11/29/nqo1-water-pdb-explicit-solvent-charmm-force-field/) | `md_pilot` | Warns sparse crystal waters in P187S (`4CF6`) do not imply a dry pocket. **Post-publication audit correction:** raw `5EA2` has 714 water residues (424 post-prep, not 1,272); `4CF6` has 7 before/after (not 21). | All earlier template water-count figures flagged unreliable until recounted from raw PDBs. |
| **50–51** | 2026-11-29 | [Reproducibility Failures](https://nqo1.wordpress.com/2026/11/29/nqo1-reproducibility-across-computational-environments/) · [FAD Valence & AN8 Identity Collisions](https://nqo1.wordpress.com/2026/11/29/nqo1-wrong-chemistry-fad-valence-an8-identity/) | `md_pilot` | Repaired **oxidized FAD valence error** (sp³ C7 with extra H, N3 −1, N10 +1 → restored oxidized isoalloxazine, 84 atoms, −2 net charge). Documented `AN8` naming collision (pyrrolidine sulfamide vs phenylpiperidine sulfonamide), `H5617 = 5,6-dihydroxyindole`, `H4593 = nicotinamide`. Crystal BPPSA redocking top pose deviated **5.73–5.91 Å** despite 1.3–1.6 Å internal ligand RMSD. | Highlights why exact chemical graph + valence + tautomer audits must precede every MD or QM/MM setup. |
| **61** | 2026-11-29 | [MD Timescale Bottleneck](https://nqo1.wordpress.com/2026/11/29/nqo1-p187s-molecular-dynamics-timescale-bottleneck/) | `literature` | Frames motion hierarchy (bond stretches fs → rotamers ps–ns → hinge ns–µs → CTD unfolding µs–s). Explicitly notes 20 × 200 ps (4 ns total) cannot capture CTD unfolding or FAD dissociation. | Conceptual synthesis; identifies enhanced-sampling CVs (CTD contacts, K262 NZ SASA, core–CTD distance). |

> **Repo baseline note (`analysis/nqo1-loss/`):** The existing `NQO1_Dopamine_Project.zip` bundle inside `analysis/nqo1-loss/` contains 20 files — the linear pulse ODE scripts (`model.py`, `design.py`, `plot.py`, `design_plot.py`, `test_model.py`, `test-log.txt`, `requirements.txt`, `README.md`, `DESIGN_BENCHMARK.md`) and result artifacts (`trajectories.csv` [778 KB], `sweep.csv` [91 KB], `radical_route_sweep.csv` [67 KB], `design_trials.csv` + `noise_2x/`, `summary.json`, `design_summary.json`, `assumptions.csv`, and two PNGs). It has **no protein MD, no FAD coordinates, and no active-site catalysis** — its WT (0.8) vs near-null (0.04, illustrative 5%) rates are dimensionless bookkeeping parameters.

---

### 1.2 Complementary Assets vs Overlaps, Conflicts & Supersessions

| Topic / Reaction | this repository Status & Numbers | `nqo1.wordpress.com` Status & Numbers | Relationship & Action |
|---|---|---|---|
| **CGA → dopamine semiquinone HAT** | Used as external reference in `analysis/nqo1-loss/vibrational-gating/` (CGA `σ_R = 0.167 Å`, saddle `2.398 Å`, `1391i/1068i cm⁻¹`, xTB 5.60 vs hybrid ~15.70 kcal/mol) and `pathways-and-hessians/` (Wigner 2.74/2.02). | **Posts #2, #8, #11:** 59-job ORCA ladder, DC-DFT (+12.4/+14.7), `ωB97M-V/def2-TZVPPD` (+15.6 CPCM, +15.0 SMD vs **Rowan +21.6 outlier**), `SA-CASSCF(3,2)` 53:47 TS, QD-NEVPT2 **+9.9** kcal/mol; retracts 0.45 e CT bug. | **Complementary + Method Conflict Warning.** Cross-link Post #8 for two-state TS and Rowan CPCM discrepancy; **do not** replace this repository's staged `DLPNO-CCSD(T0)` catechol/phenol rerun (`analysis/orca-run-ledger/matched-correlated-reference/`). |
| **GSTM2 `4-S-GS-LEUCO` protection** | `analysis/redox-mechanism-notes/mapped-pathway-pilots/`: full-peptide balanced exchange `4-S-GS-LEUCO⁻ + AC → 4-S-GS-AC⁻ + LEUCO` is **−7.30 kcal/mol** (GFN2-xTB; `GAP_MAP.md` states **3/4 matched PBE/def2-SVPD states done** with oxidized adduct pending, though the committed `exchange-checkpoint.json` currently archives only `2/4` [`AC.gst.json`, `LAC.gst.json`], missing `GSH_C4_red.gst.json`). `analysis/nqo1-loss/one-electron-pilot/`: gas-phase PBE on oxidized methylthio models (`C4_SMe` +0.055 eV, `C7_SMe` +0.204 eV). | **Post #3:** rigid 221k–270k approach-geometry shielding (**63.33% vs 82.01%**, ring-N protonated 53.48%); explicit 2-H₂O collapses apparent site-1 H-transfer penalty (**−0.13 kcal/mol**); hypothetical SO/SO₂ shifts; failed diffuse DFT. **Post #7:** `C4_SMe` O₂ reoxidation −9.3 kcal/mol. | **Complementary (Upgrade via MD-3).** Both converge on *"steric/kinetic/oxidant-specific protection, not simple thermodynamic inertness of the catechol ring"* — anchoring to Segura-Aguilar (1997). Do **not** mix Post #3's GFN2 H₂O₂/SO/SO₂ numbers with repo PBE/def2-SVPD exchange energies. |
| **DHLA + aminochrome 2e⁻ reduction** | `analysis/sulfur-donor-panel/LIPOATE_AND_ANTIOXIDANTS.md`: PBE/6-31+G **−5.24 kcal/mol** (split: +20.95 / −26.19) vs GFN2-xTB **−41.33 to −44.86 kcal/mol**; matched C8-cap first-H PBE **+17.70** vs xTB **+7.83**. Aligned encounter pairs converged at xTB (`O6` 1.913 Å / 164.8° vs `O8` 1.995 Å / 160.3°, ΔE = 0.55 kcal/mol). | **Post #7:** M06-2X/def2-SVPD SMD//xTB **−12.9 kcal/mol** (AC) and **−33.4** (DAQp); adds **bucillamine (−14.2 AC, −34.3 DAQp)** as a second dithiol candidate; confirms 1st H transfer is uphill (+1.4 to +13.1 kcal/mol). | **Quantitatively Divergent — Method-Mismatch Flag.** PBE (**−5.24**), M06-2X//xTB (**−12.9**), and GFN2-xTB (**−41 to −45**) differ massively. Report all side-by-side with exact functional/basis/solvent tags; consider adding **bucillamine** only *after* closing `GAP_MAP.md` Priority 1–3. |
| **AC → 5,6-DHI rearrangement** | `analysis/redox-mechanism-notes/aminochrome-dhi-endpoints/`: neutral endpoint ΔE **−27.92** (GFN2-xTB) vs **−13.04 kcal/mol** (PBE/def2-SVPD); C2 quinone-methide candidate **+5.05** above DHI (PBE). First-leg C3→H₂O xTB saddle `614.2i cm⁻¹` fails stationarity at PBE (`1.109 eV/Å` max force). Rowan pair stopped at 20-credit cap. | **Post #7:** AC → 5,6-DHI reported as **−20.3 kcal/mol** (`M06-2X/def2-SVPD` SMD//xTB). | **Overlaps on endpoints only.** Spread spans −13.04 (PBE) to −20.3 (M06-2X) to −27.92 (xTB). Repo is far ahead on mechanistic path diagnostics; do **not** treat Post #7's endpoint as a resolved path. |
| **Melatonin / polyphenols / catechol hazard** | `DOPAL_BRANCH.md`, `LIPOATE_AND_ANTIOXIDANTS.md`, `REPAIR_2X2.md`: focuses on ascorbate, CysSSH, GSH, NAC/NACET, DHLA, ergothioneine, Trolox, TEMPOL, DEPMPO. **Does not include melatonin metabolites or hydroxytyrosol.** | **Post #7:** neutral melatonin metabolites are thermodynamically unable to reduce DAQp/AC; flags **hydroxytyrosol/caffeate quinone reoxidation of LEUCO (−19.7 to −24.5 kcal/mol)**; ascorbate closes all donor-radical cascades downhill. | **Complementary.** Valuable negative result / antagonism warning to cross-link — no need to duplicate Post #7's melatonin DFT screen in the repo's primary queue. |
| **NQO1 P187S protein MD & FAD parameters** | `analysis/nqo1-loss/`: pure ODE network model (`model.py`), zero protein MD. `GAP_MAP.md` explicitly lists **P8 NQO1 as deferred** pending prerequisite gates. | **Posts #6, #9, #35–#40, #50–#51:** extensive protein MD groundwork, **FAD valence repair**, **CGenFF 73 NBFIX audit**, **Aleksandrov (2019) flavin FF roadmap**, **P187S common-support failure**, **K271 NZ vs side-chain decoupling**, **virtual-clamp null global rescue**. | **Complementary Infrastructure.** Reuse every parameter/valence lesson directly inside **MD-2**; **do not** cite any Iteration-10 ligand or virtual clamp as validated rescue. |
| **Hessian transfer learning** | `analysis/dopamine-cyclization/pathways-and-hessians/`: actual benchmark on 6 xTB Hessians (11-bond stretch transfer: **11–12%** same-redox vs **28–35%** cross-redox Frobenius error; pruning `<0.1 eV/Å²` creates spurious negative mode). | **Post #10:** conceptual 4-tier curvature reuse + cross-basis `δH` proposal; **no numerical DAQ transfer results**. | **Repo supersedes concept with real data.** Cross-link repo benchmark to Post #10; treat Post #10's 3–10× speedup as hypothesis only. |
| **Experimental & biomarker context** | Anchors on Segura-Aguilar (1997), Salomäki et al. (2018, pKa 4.7), Il'ichev & Simon (2003), PMC4833033, PubMed 6097187/10903891/10208650/15193303. | **Posts #1, #12, #13:** adds Gibbons 2024 JAMA skin pS129, Muñoz 2015, Dai 2014 null P187S-PD meta-analysis, Umek & Mavri 2018, Alfieri 2022, ascorbate `k = 1.5×10⁶ M⁻¹ s⁻¹`, Annovis 2026 retrospective release. | **Complementary (`literature` tier with primary-source verification gate).** Only verified peer-reviewed primary experimental metrics (not Annovis press releases or blog tables) are eligible for the `[Experimental Evidence]` toggle. |

### 1.3 Anti-Leakage Guardrail for `[Experimental Evidence]`

To prevent any unvalidated WordPress claim from contaminating the interactive site's `[Experimental Evidence]` toggle:

1. **Strict allowlist:** Only records carrying a verified primary peer-reviewed `doi` or `pmid`, explicit assay conditions (`pH`, `T`, buffer/oxidant, readout), and `experimental_evidence_toggle_eligible: true` may render inside `[Experimental Evidence]`.
2. **Hard exclusions:**
   - All `xtb_screen`, `dft_endpoint`, `casscf_check`, and `md_pilot` rows from `nqo1.wordpress.com` (`experimental_evidence_toggle_eligible: false`).
   - Company press releases (e.g., Annovis Dec 17 2026 retrospective subgroup follow-up) and AI-transcript posts (e.g., Post #4 Gemini archive) — excluded or confined to clearly labeled `literature` context notes.
   - Any post marked superseded or retracted in part (e.g., Post #11's retracted 0.45 e CT; Post #40's uncorrected PDB water counts; Post #6's pre-MP2 ligand MD).
3. **Mandatory cross-method non-mixing tag:** Whenever a WordPress value appears alongside a repo value (e.g., AC → 5,6-DHI or DHLA reduction), the UI **must** display the functional, basis, geometry source, and solvent model inline — never compute a difference across `PBE`, `M06-2X`, `ωB97M-V`, and `GFN2-xTB`.

### 1.4 Cross-Link & Provenance Ingestion Template (`data/external_nqo1_wp_manifest.json`)

The original review template below is retained for provenance. Use the [maintained manifest](../../data/external_nqo1_wp_manifest.json) for current canonical links and eligibility:

```json
{
  "schema_version": "1.0.0",
  "source_site": "https://nqo1.wordpress.com",
  "snapshot_date_utc": "2026-12-19",
  "total_posts_in_feed": 64,
  "allowed_evidence_tiers": [
    "literature",
    "md_pilot",
    "xtb_screen",
    "dft_endpoint",
    "casscf_check"
  ],
  "toggle_policy": {
    "experimental_evidence_toggle_requires": [
      "evidence_tier == 'literature'",
      "verified_primary_citation == true",
      "experimental_evidence_toggle_eligible == true"
    ],
    "never_promote_computational_tiers": true,
    "never_subtract_energies_across_methods": true
  },
  "entries": [
    {
      "id": "nqo1_wp_01_skin_ps129",
      "wp_post_number": 1,
      "date_utc": "2026-12-19",
      "title": "Skin as a Window into Synucleinopathy: From NQO1 P187S and Aminochrome Chemistry to Peripheral Biomarkers",
      "url": "https://nqo1.wordpress.com/2026/12/18/skin-alpha-synuclein-nqo1-p187s-aminochrome-biomarkers/",
      "evidence_tier": "literature",
      "method_tag": "Literature synthesis + biomarker proposal (mixed primary papers + company press release)",
      "linked_repo_paths": ["analysis/nqo1-loss/README.md"],
      "relationship": "complementary",
      "verified_primary_citation": false,
      "experimental_evidence_toggle_eligible": false,
      "promotion_note": "Split out Gibbons 2024 (PMID:38506839), Munoz 2015 (PMID:25634539), and Dai 2014 (PMC4106539) into verified primary citations before enabling toggle; keep Annovis 2026 press release outside Experimental Evidence."
    },
    {
      "id": "nqo1_wp_03_gstm2_xtb",
      "wp_post_number": 3,
      "date_utc": "2026-12-15",
      "title": "GSTM2 conjugate oxidation, sulfoxide and sulfone fate, and NQO1 redox cycling: preliminary xTB screening, NOT full DFT",
      "url": "https://nqo1.wordpress.com/2026/12/15/gstm2-sulfoxide-sulfone-nqo1-redox-cycling-preliminary-xtb-not-full-dft/",
      "evidence_tier": "xtb_screen",
      "method_tag": "GFN2-xTB/ALPB (GFN1 SP cross-check) + 2x20 fs xTB MD + rigid approach grid + O2 EA DFT control",
      "linked_repo_paths": [
        "analysis/redox-mechanism-notes/mapped-pathway-pilots/README.md",
        "analysis/sulfur-donor-panel/thiol-reduction-vs-trapping/GST_GSH_NAC_NACET.md",
        "analysis/nqo1-loss/one-electron-pilot/README.md"
      ],
      "relationship": "complementary_exploratory",
      "verified_primary_citation": false,
      "experimental_evidence_toggle_eligible": false,
      "caveat": "NOT full DFT; diffuse-basis 6-31+G* SCF failed. 2-H2O check collapses site-1 apparent H-transfer penalty to -0.13 kcal/mol. Sulfoxide/sulfone fate in GSTM2 products is unverified experimentally."
    },
    {
      "id": "nqo1_wp_06_p187s_chaperone_provenance",
      "wp_post_number": 6,
      "date_utc": "2026-12-14",
      "title": "NQO1 P187S chaperone campaign: exact provenance, a strain gate inside its own noise, and why no ligand is validated yet",
      "url": "https://nqo1.wordpress.com/2026/12/14/nqo1-p187s-chaperone-campaign-exact-provenance-a-strain-gate-inside-its-own-noise-and-why-no-ligand-is-validated-yet/",
      "evidence_tier": "md_pilot",
      "method_tag": "MOE/MMFF94s audit + CGenFF 5.0 penalties + partial MP2/6-31G* torsion scans + OpenMM T4 control MD",
      "linked_repo_paths": ["analysis/redox-mechanism-notes/GAP_MAP.md"],
      "relationship": "complementary_infrastructure",
      "verified_primary_citation": false,
      "experimental_evidence_toggle_eligible": false,
      "caveat": "Zero ligands cleared for primary MD; CAT_RA_070 tether strain (6.492 vs 7.373) straddles 6.5 gate; BPPSA neutral dipole ~24% below HF."
    },
    {
      "id": "nqo1_wp_07_melatonin_bucillamine_dft",
      "wp_post_number": 7,
      "date_utc": "2026-12-14",
      "title": "Can melatonin metabolites (or anything else) chemically replace NQO1? A DFT screen against dopamine quinones",
      "url": "https://nqo1.wordpress.com/2026/12/14/can-melatonin-metabolites-or-anything-else-chemically-replace-nqo1-a-dft-screen-against-dopamine-quinones/",
      "evidence_tier": "dft_endpoint",
      "method_tag": "M06-2X/def2-SVPD SMD(water) // GFN2-xTB/ALPB + xTB RRHO (310.15 K, 1 M)",
      "linked_repo_paths": [
        "analysis/sulfur-donor-panel/LIPOATE_AND_ANTIOXIDANTS.md",
        "analysis/redox-mechanism-notes/aminochrome-dhi-endpoints/README.md"
      ],
      "relationship": "complementary_with_quantitative_divergence",
      "verified_primary_citation": false,
      "experimental_evidence_toggle_eligible": false,
      "divergences": [
        "DHLA+AC: -12.9 (M06-2X//xTB) vs -5.24 (repo PBE/6-31+G) vs -41.33 to -44.86 (repo xTB)",
        "AC->5,6-DHI: -20.3 (M06-2X//xTB) vs -13.04 (repo PBE/def2-SVPD) vs -27.92 (repo xTB)"
      ]
    },
    {
      "id": "nqo1_wp_08_cga_casscf_recheck",
      "wp_post_number": 8,
      "date_utc": "2026-12-14",
      "title": "What the Barrier Re-check Taught Us: r2SCAN-3c, Density Errors and a Two-State Transition State in Chlorogenic Acid -> Dopamine Semiquinone Hydrogen Transfer",
      "url": "https://nqo1.wordpress.com/2026/12/14/what-the-barrier-re-check-taught-us-r%c2%b2scan-3c-density-errors-and-a-two-state-transition-state-in-chlorogenic-acid-%e2%86%92-dopamine-semiquinone-hydrogen-transfer/",
      "evidence_tier": "casscf_check",
      "method_tag": "ORCA 6.1.1 HFX ladder + DC-DFT + wB97M-V/def2-TZVPPD (CPCM/SMD) + SA-CASSCF(3,2)/QD-NEVPT2",
      "linked_repo_paths": [
        "analysis/nqo1-loss/vibrational-gating/README.md",
        "analysis/dopamine-cyclization/pathways-and-hessians/README.md",
        "analysis/orca-run-ledger/matched-correlated-reference/README.md"
      ],
      "relationship": "supersedes_wp_11_barrier_and_flags_rowan_solvent_outlier",
      "verified_primary_citation": false,
      "experimental_evidence_toggle_eligible": false,
      "caveat": "Rowan CPCM (+21.6) exceeds ORCA CPCM (+15.6) and ORCA SMD (+15.0) despite gas-phase agreement (14.80 vs 14.81). Active space (3,2) is diagnostic only."
    },
    {
      "id": "nqo1_wp_09_flavin_ff_rowan",
      "wp_post_number": 9,
      "date_utc": "2026-12-13",
      "title": "Rowan DFT Updates and Redox-Specific Flavin Force Fields: A Validation Roadmap for NQO1 and FAD Mechanics",
      "url": "https://nqo1.wordpress.com/2026/12/13/rowan-dft-updates-and-redox-specific-flavin-force-fields-a-validation-roadmap-for-nqo1-and-fad-mechanics/",
      "evidence_tier": "literature",
      "method_tag": "Force-field & tool validation roadmap (Aleksandrov 2019 CHARMM36 flavin FF; Rowan 2026 updates)",
      "linked_repo_paths": ["analysis/redox-mechanism-notes/GAP_MAP.md"],
      "relationship": "complementary_protocol_reference",
      "verified_primary_citation": false,
      "experimental_evidence_toggle_eligible": false
    },
    {
      "id": "nqo1_wp_10_hessian_transfer",
      "wp_post_number": 10,
      "date_utc": "2026-12-13",
      "title": "Hessian Transfer Learning Across Molecules and Basis Sets",
      "url": "https://nqo1.wordpress.com/2026/12/13/hessian-transfer-learning-across-molecules-and-basis-sets-curvature-informed-multifidelity-quantum-chemistry-for-nqo1/",
      "evidence_tier": "literature",
      "method_tag": "Conceptual multifidelity curvature-transfer proposal",
      "linked_repo_paths": ["analysis/dopamine-cyclization/pathways-and-hessians/README.md"],
      "relationship": "superseded_by_repo_benchmark_for_daq_numbers",
      "verified_primary_citation": false,
      "experimental_evidence_toggle_eligible": false
    },
    {
      "id": "nqo1_wp_39_flavin_validation",
      "wp_post_number": 39,
      "date_utc": "2026-12-01",
      "title": "Reduced and oxidized flavin: what the parameter work closed, and what is still blocked",
      "url": "https://nqo1.wordpress.com/2026/12/01/redox-md-campaign-parameter-validation-engine-blocker/",
      "evidence_tier": "md_pilot",
      "method_tag": "CHARMM36/CGenFF NBFIX & LJ audit + OpenMM 200 ps exploratory production",
      "linked_repo_paths": ["analysis/redox-mechanism-notes/GAP_MAP.md"],
      "relationship": "complementary_infrastructure",
      "verified_primary_citation": false,
      "experimental_evidence_toggle_eligible": false,
      "caveat": "Cross-engine energy/force validation blocked; 200 ps/replica is stability check only."
    },
    {
      "id": "nqo1_wp_51_fad_valence_audit",
      "wp_post_number": 51,
      "date_utc": "2026-11-29",
      "title": "When Molecular Models Have the Wrong Chemistry: FAD Valence, AN8 Identity Collisions and Chemical-State Validation",
      "url": "https://nqo1.wordpress.com/2026/11/29/nqo1-wrong-chemistry-fad-valence-an8-identity/",
      "evidence_tier": "md_pilot",
      "method_tag": "Chemical-graph & valence audit (FAD sp3-C7 repair, AN8 collision)",
      "linked_repo_paths": ["analysis/redox-mechanism-notes/GAP_MAP.md"],
      "relationship": "mandatory_preflight_lesson",
      "verified_primary_citation": false,
      "experimental_evidence_toggle_eligible": false
    }
  ]
}
```

---

## Part 2: Small-Scale MD Pipeline for a Low-Memory CPU VM (~420–760 MB RAM, <1.2 GiB Disk Guard)

### 2.1 Decision Boundary: Where Small-Scale MD Helps vs Must NOT Be Used

| Use Small-Scale MD Here (Changes a Real Decision) | Do NOT Use Small-Scale MD Here |
|---|---|
| **Explicit water-wire & buffer pre-organization:** discover persistent `2–3 H₂O` bridges (and `HPO₄²⁻` H-bond configurations) to replace hand-placed seeds that caused detached `H19` or two-imaginary-mode artifacts in `first-closure-hydration/`, `pathways-and-hessians/`, and `aminochrome-dhi-endpoints/`. | **Bond-breaking / bond-forming barriers (`ΔE‡`, `ΔG‡`):** fixed-topology classical MD cannot break C–N, O–H, S–H, or C–S bonds; `GFN2-xTB` MD is still semiempirical and systematically underestimates HAT barriers (e.g., CGA `5.60` vs hybrid `~15.7 kcal/mol`). |
| **Conformational shielding & intramolecular H-bonding:** quantify dynamic SASA exposure of phenolic O–H and C4–S sites of authentic `4-S-GS-LEUCO` vs unmodified `LEUCO`, replacing Post #3's static 221k–270k rigid-approach proxy. | **Spin-forbidden or charge-transfer `O₂` electron transfer:** bare `O₂•⁻` fails orbital stability even at `PBE/def2-SVPD` (`oxygen-repair-benchmark/`); classical MM cannot represent doublet spin localization, ET coupling, or Marcus solvent reorganization faithfully. |
| **Active-site pre-organization (WT vs P187S):** generate reactive-encounter cluster snapshots (`d(N5–C_carbonyl)`, `Tyr128'–O`, `His161`) from `FADH₂` holo pockets to seed downstream DFT hydride-transfer single points (`P8`). | **Asserting binding affinities, catalytic turnover, cellular rescue, or proteasomal protection:** ps–ns simulations cannot converge FAD dissociation, CTD unfolding (µs–s), or biological outcomes (Post #61). |
| **Encounter orientation screening:** rank initial donor–acceptor geometries (e.g., `CysSS•` + thiolate/water, or `DHLA` + `AC` extending `LIPOATE_AND_ANTIOXIDANTS.md`) before committing Rowan/ORCA/PySCF compute. | **Replacing matched quantum benchmarks:** do not let MD frames bypass `GAP_MAP.md`'s matched `PBE`/`PBE0`/`ωB97M-V`/`DLPNO-CCSD(T0)` checks. |

**Reference VM guardrails (anchored to `PERFORMANCE.md`, `aminochrome-dhi-endpoints/README.md`, and `orca-run-ledger/README.md`):**
- **Target working RAM:** `~420–760 MB` RSS per serial job (leaving headroom below the ~955–1,121 MiB peaks seen in `PBE/def2-SVPD` grid-1 cluster jobs).
- **Disk guard:** `<1.2 GiB` peak scratch + output combined. **Mandatory streaming policy:** write compact CSV observables every `0.1–1.0 ps`, keep only the last rolling restart checkpoint (`checkpoint.chk` / `.npz`, overwritten atomically) plus `≤5` clustered representative `.pdb`/`.xyz` frames; **delete bulk DCD/TRR trajectory frames on the fly** after metric extraction.
- **Thread & library discipline:** `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1..2`, `OPENMM_CPU_THREADS=1..4` (prefer 1–2 threads when running concurrently with lightweight PySCF jobs; benchmark 4 threads only in dedicated serial mode).
- **Checkpoint/restore gate (per `GAP_MAP.md`):** save input coordinates, exact atom map, formal charge, multiplicity/force-field version, SHA-256 input/output hashes, RNG seed, and a verified restore test (reloading final checkpoint in a fresh Python process reproduces potential energy within `1e-6 kJ/mol` and continues step numbering cleanly). Use explicit status enums: `interrupted`, `unconverged`, `rejected_physical_model`, `md_complete_awaiting_qm`, `promoted_to_dft`.

---

### 2.2 Three Bounded Small-Scale MD Workflows

#### MD-1: Explicit-Water & Buffer (`HPO₄²⁻`) Proton-Wire Persistence for DOQ Closure & `AC → 5,6-DHI` First Hop

- **Target repo bottlenecks:**
  1. `analysis/dopamine-cyclization/first-closure-hydration/README.md`: restrained 1-H₂O cuts lowered sampled rise by `~1.4 kcal/mol` near N, **but both unrestrained dimer candidates retained two imaginary modes (`−141/−67` and `−102/−83 cm⁻¹`)**.
  2. `analysis/dopamine-cyclization/pathways-and-hessians/README.md`: 2-H₂O post-closure NEB suffered **detached `H19` (`2.860–5.564 Å` from any heavy atom)** and a wrong `137.7i cm⁻¹` water-H mode.
  3. `analysis/redox-mechanism-notes/aminochrome-dhi-endpoints/README.md`: first-leg `C3 → H₂O` xTB saddle (`614.2i cm⁻¹`) failed PBE stationarity (`1.109 eV/Å` max force); **water 2 stalled at `4.09–4.20 Å` from `O5`** vs `2.71–2.75 Å` in accepted preorganized wires; Rowan pair hit 20-credit cap.
- **Two-stage design (CPU-safe):**
  - **Stage 1A (Classical pre-sampling — `OpenMM` TIP3P + GAFF2/AM1-BCC or RESP charges on solute):** solute (`DOQ` neutral, `AC` neutral, or post-closure `DOQ`-closed intermediate) + cubic box (`~20–24 Å` edge, **`~1,200–1,800` atoms**; optional `1× HPO₄²⁻` + `2× Na⁺` buffer-acid arm for `AC → 5,6-DHI` and `DOQ` proton-relay sensitivity). Run NVT (`310.15 K`, LangevinMiddle, `1–2 fs` step with SHAKE/HBonds, **`50 ps` classical equilibration + `200–500 ps` production** or `10–50 ps` quick screen). *Bonus:* use weak distance restraint (`10 kJ/mol/nm²`, or unrestrained two-arm control) only if testing pre-encounter sampling; record unrestrained occupancy separately.
  - **Stage 1B (Tight reactive-shell `GFN2-xTB/ALPB` NVT MD — `tblite`/`ase`):** extract top 3 classical frames, strip to solute + **nearest `2–4 H₂O` (24–30 atoms)** (optional `1× HPO₄²⁻`, **~31–37 atoms**), run **`10–20 ps` NVT (`0.5 fs` step = 20,000–40,000 steps, `310.15 K`, Berendsen/Langevin thermostat, spherical wall harmonic boundary at `6.0 Å`)**. *Strictly do NOT run 50 ps of `GFN2-xTB` on a >100-atom droplet on a low-memory CPU VM* (would exceed timeout budgets).
- **Primary observables (streaming CSV):** `t_ps`, `arm_id`, `d_CN_A` (DOQ), `d_C3_Ow1_A` / `d_Ow2_O5_A` (AC), `wire_count_2w` / `wire_count_3w` (contiguous heavy-atom donor–O–(O)–acceptor ≤ `3.1 Å`, H···O ≤ `2.2 Å`, angle ≥ `135°`), `wire_lifetime_ps`, `hpo4_contact_flag`, `nearest_H_heavy_max_A` (anti-detachment sentinel: must stay `≤ 1.35 Å` in xTB MD), `E_pot_kJmol`, `T_K`.
- **Output handed to DFT/Rowan:** top **3 medoid snapshots per arm** (with **matched stoichiometry**: exact `2 H₂O` or `3 H₂O` stripped to `C₈H₁₁NO₄` / `C₈H₁₃NO₅` for **`AC` [`C₈H₇NO₂`]** and `C₈H₁₃NO₄` / `C₈H₁₅NO₅` for **`DOQ` [`C₈H₉NO₂`]**, verified zero atom-order drift, intact off-path bond graph), ready to seed: (a) Rowan double-ended TS search for `DOQ` first C–N closure (`GAP_MAP.md` #4) and (b) `AC → quinone-methide` matched PBE/ωB97M-V basin relaxation (`GAP_MAP.md` #1).

#### MD-2: Human NQO1 Active-Site Pocket Pre-Organization — `WT` vs `P187S` (`C609T`) with `FADH₂` + `AC` / `DOQ`

- **Target & structural templates:** Human NQO1 homodimer (`PDB: 1D4A` [WT apoenzyme with bound FAD, no inhibitor, 1.70 Å], `1DXO` [WT + FAD + duroquinone, catalytic-orientation proxy, 2.50 Å], `2F1O` [WT + FAD + competitive inhibitor dicoumarol, 2.75 Å], optionally cross-checked against `4CF6` [P187S, note **Post #40 sparse crystal waters and Post #6 Arg273 truncation**]). Remember **NQO1's catalytic site sits at the homodimer interface**: `His161`, `Tyr126'`, `Tyr128'`, and `Phe178'` derive from **both chains** — never truncate to a monomer!
- **Chemical & cofactor pre-flight (integrating Posts #6, #9, #39, #51):**
  1. Verify **exact oxidized vs reduced flavin identity** before building topology: `FADH₂` (doubly protonated NHQ, neutral isoalloxazine ring, `-2` diphosphate total charge) vs `FADH⁻` (AHQ, `-3` total charge) — **Post #51 caught an `sp³`-C7 valence error** in earlier prepared templates! Validate heavy-atom graph, formal charge, bond orders, and explicit `N1`/`N5` hydrogens with RDKit.
  2. **Force-field pairing rule (Post #9):**
     - **Preferred route (GPU / CHARMM36):** `CHARMM36m` + **Aleksandrov (2019) redox-specific flavin parameters** (check exact residue/state provenance vs MacKerell July 2020 CHARMM36 port) + `TIP3P` (CHARMM-modified).
     - **Lighter CPU sensitivity arm (AMBER):** `Amber14SB` + `TIP3P` + **DFT-derived `RESP` charges** (computed on capped reduced isoalloxazine + `AC`/`DOQ` at `HF/6-31G*` or `ωB97X-D/def2-SVP`!) + **GAFF2/OpenFF** bonded terms checked against isoalloxazine butterfly bending. **Never transplant CHARMM36 flavin parameters into AMBER** (1–4 scaling, LJ combining rules, and water models are incompatible).
  3. **Model size split (critical for the low-memory CPU VM budget):**
     - **Full solvated homodimer (`~66,000–73,157` atoms):** Measured **Tesla T4 throughput is `~51–61 ns/day`** (Post #6). **Do NOT run on low-memory CPU VM.** Route full-dimer `WT` vs `P187S` runs (`3×` independent velocity/structure seeds, `2–5 ns` pilot) to Colab/T4 GPU.
     - **low-memory CPU VM fallback — Restrained Active-Site Shell (`~2,800–4,200` atoms total):** Carve a `12–14 Å` sphere around `FADH₂ N5` **retaining both-chain catalytic pocket residues** (`His161`, `Tyr126`, `Tyr128`, `Phe178`, `Trp105`, `Gly149–151`, `Pro187/Ser187` environment if within outer shell — *note: check exact distance from `Ser187` to `FAD N5`; if >14 Å, `P187S` cannot be tested in the small sphere directly without a pre-equilibrated full-dimer parent from GPU!*). Cap severed backbones with `ACE`/`NME`, harmonic-restrain outer `3 Å` shell (`500 kJ/mol/nm²`), fill pocket cavity with explicit `TIP3P` droplet (`~500–800` waters). Run `100–250 ps` NVT at `310.15 K` per substrate (`AC` vs `DOQ`) × state (`WT` vs `P187S`-derived parent).
- **Primary observables (streaming CSV, frames deleted after extraction):** `t_ps`, `genotype`, `substrate` (`AC`/`DOQ`), `d_N5_Ccarbonyl_A` (hydride transfer attack distance; reactive window `< 3.8 Å`), `angle_N5_H_Ccarbonyl_deg` (`≥ 140°`), `d_Tyr128p_OH_O_A` (proton-relay / H-bond anchor), `d_His161_NE2_O_A`, `FAD_isoalloxazine_RMSD_A`, `FAD_butterfly_angle_deg`, `pocket_water_count_5A`, `substrate_heavy_RMSD_A`, `E_pot_kJmol`, `T_K`.
- **Output handed to `P8` DFT hydride-transfer single points:** top **3 reactive cluster frames** (lowest `d(N5–C_carbonyl)` with intact `Tyr128'`/`His161` H-bonds and clean `FAD` butterfly geometry), carved to a **~120–160 atom active-site cluster** (capped residues + `FADH₂` isoalloxazine ring + `AC`/`DOQ` + 1–2 crystal/pocket waters) for `P8` single points (`r²SCAN-3c` / `ωB97M-V/def2-SVP` on GPU/workstation, **not** full low-memory CPU VM Hessian).

#### MD-3: Explicit-Water Conformational Shielding of Authentic `4-S-GS-LEUCO` & `CysSS•` Local Solvation Shell

- **Target repo bottlenecks:**
  1. `analysis/redox-mechanism-notes/mapped-pathway-pilots/README.md` & `analysis/sulfur-donor-panel/thiol-reduction-vs-trapping/GST_GSH_NAC_NACET.md` (**Lead Case 2**): authentic GSTM2 product `4-S-glutathionyl-5,6-dihydroxyindoline` (`4-S-GS-LEUCO⁻`, `C₁₈H₂₃N₄O₈S⁻`, charge `−1` at carboxylate / zwitterion check; oxidized `4-S-GS-AC⁻` = `C₁₈H₂₁N₄O₈S⁻`; combined exchange total with `AC`/`LEUCO` = `C₂₆H₃₀N₅O₁₀S⁻`) shows balanced xTB exchange **−7.30 kcal/mol** vs unmodified `LEUCO`, yet resists `O₂`, `O₂•⁻`, and `H₂O₂` experimentally (Segura-Aguilar 1997). Post #3's rigid-approach proxy (`63.33%` vs `82.01%`) lacked **dynamic explicit-water GSH peptide folding / intramolecular H-bonding**.
  2. `analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md`: `CysSS•` radical termination (`−37.49` xTB / `−20.91` PBE dimer endpoint) lacks explicit-water solvation-shell structure and `CysSS•`/`CysSS⁻` (or `H₂O`) encounter distances.
  3. **Optional mini-arm (`LIPOATE_AND_ANTIOXIDANTS.md`):** `DHLA` + `AC` encounter stability (`O6`-aligned `1.913 Å` vs `O8`-aligned `1.995 Å`, only `0.55 kcal/mol` apart at xTB) — `1 ns` box confirms whether `S–H···O` alignment persists in competing bulk water or immediately dissociates.
- **System setup (tiny solute-in-box — ideal for low-memory CPU VM!):**
  - **Arm 3A (`4-S-GS-LEUCO⁻` vs `LEUCO` matched control):** `OpenMM` `TIP3P` + `GAFF2` (or `OpenFF 2.1/2.2` + `AM1-BCC` / `RESP` charges; `1× Na⁺` counterion for `-1` net charge; optional ring-N protonated sensitivity arm matching Post #3!). Cubic box `32–34 Å` (`~3,200–3,800` atoms for `4-S-GS-LEUCO⁻`, `~1,800–2,200` atoms for `LEUCO`). Run `100 ps` NPT equilibration (`1 bar`, `310.15 K`) + **`2–5 ns` production (`2 fs` step, HBonds constrained, 2 independent RNG seeds)**.
  - **Arm 3B (`CysSS•` local solvation shell):** `OpenMM` `TIP3P` + custom GAFF2 radical-sulfur partial charges (DFT `ESP`/`RESP` from converged doublet `PBE/6-31+G` or `ωB97M-V/def2-SVP` density — **verify exact charge sum & spin-free MM limitation**!). Add `1×` co-solute `CysSS•` or `CysSS⁻` or pure water shell (`~1,800–2,400` atoms, `26–28 Å` box). Run `1–2 ns` NVT/NPT (`310.15 K`). *Explicit caveat:* classical MM tracks only steric approach, H-bond lifetime, and radial distribution `g(r)` of water/co-solute around `S_terminal`; it **does not** simulate S–S bond formation or triplet/singlet spin pairing.
- **Primary observables (streaming CSV):**
  - **Arm 3A:** `t_ps`, `species` (`4SGS_LEUCO`/`LEUCO`/`4SGS_LEUCO_NHp`), `SASA_O5_A2`, `SASA_O6_A2`, `SASA_C4S_A2` (high-resolution Shrake–Rupley, `≥960` sphere points — lesson from Post #33's quadrature drift!), `SASA_catechol_total_A2`, `intramol_GSH_catechol_hbonds`, `GSH_Rg_A`, `d_Glu_CO_to_O5O6_A`, `d_Gly_CO_to_O5O6_A`, `water_count_O5O6_3p5A`, `E_pot_kJmol`.
  - **Arm 3B:** `t_ps`, `rdf_Sterm_Ow_first_peak_A`, `coord_Ow_3p8A`, `d_Sterm_Sterm_A` (encounter arm), `intramol_NH3_Sterm_A`, `SASA_Sterm_A2`, `E_pot_kJmol`.
- **Decision value:** Quantifies whether authentic GSH peptide **dynamically shields the catechol `O5/O6` face** in explicit water (e.g., `≥20%` SASA reduction or persistent `>30%` occupancy GSH→catechol H-bond across both seeds) — if *not*, shielding fails as the dominant mechanism and **post-conjugation barrier/redox kinetics or enzymatic control** takes priority! Exports top **3 solvated cluster shells** (solute + nearest 3–4 waters) for matched `PBE/def2-SVPD` single-point checks.

---

### 2.3 Exact VM Resource Budget, Streaming CSV Schema & Wall-Time Estimates

Estimates assume standard virtualized x86_64/ARM CPU cores without GPU acceleration (`~420–760 MB` target RAM, `<1.2 GiB` peak disk).

| Workflow | Engine & Solvent | Atom Count | Sim Length / Step | Wall Time (1 CPU) | Wall Time (4 CPU) | Peak RAM | Peak Disk (streaming) | Recommended Host |
|---|---|---:|---|---:|---:|---:|---:|---|
| **MD-1A (classical)** | `OpenMM` TIP3P + GAFF2 | `1,200–1,800` | `200–500 ps` (`2 fs`) | `6–20 min` | `2–8 min` | `~260–420 MB` | `<40 MB` | **low-memory CPU VM** |
| **MD-1B (reactive droplet)** | `GFN2-xTB`/ALPB (`tblite`/`ase`) | `24–37` | `10–20 ps` (`0.5 fs`) | `4–15 min` | `3–10 min` | `~90–140 MB` | `<25 MB` | **low-memory CPU VM** |
| **MD-2 (shell fallback)** | `OpenMM` Amber14SB + TIP3P | `2,800–4,200` | `100–250 ps` (`2 fs`) | `12–45 min` | `5–18 min` | `~420–620 MB` | `<80 MB` | low-memory CPU VM *only* for shell pilot |
| **MD-2 (full dimer)** | `OpenMM` CHARMM36m + Aleksandrov FAD | `66,000–73,157` | `2–50 ns` (`2 fs`) | *Unfeasible (days–wks)* | *Unfeasible (~1–3 ns/day max)* | `~1.2–2.2 GB` | `~0.5–1.5 GB` | **Colab / T4 GPU** (`~51–61 ns/day` measured!) |
| **MD-3A (`4-S-GS-LEUCO` vs `LEUCO`)** | `OpenMM` TIP3P + GAFF2 | `1,800–3,800` | `1–5 ns` (`2 fs`) | `30–180 min` | `12–65 min` | `~320–560 MB` | `<75 MB` | **low-memory CPU VM** |
| **MD-3B (`CysSS•` shell)** | `OpenMM` TIP3P + RESP/GAFF2 | `1,800–2,400` | `1–2 ns` (`2 fs`) | `18–65 min` | `8–25 min` | `~280–460 MB` | `<50 MB` | **low-memory CPU VM** |

*Note on wall times:* OpenMM CPU scaling from 1 → 4 cores on tiny boxes (`<4,000` atoms) typically gives `2–3×` speedup (not linear `4×`) due to PME/thread-sync overhead. Always run a **1 ps timing benchmark first** and extrapolate before launching `>15 min` jobs. If `OMP_NUM_THREADS > 1` shows `<1.2×` speedup, drop back to 1–2 threads and keep the spare cores free.

**Standardized streaming CSV header (shared across MD-1 / MD-2 / MD-3 with workflow-specific columns appended):**
```text
run_id,workflow,system_id,seed,step,time_ps,phase,temp_k,epot_kjmol,ekin_kjmol,density_gmL,box_vol_nm3,max_atom_disp_A,metric_1,metric_2,metric_3,metric_4,flag_ok
```
**Disk-cleanup rule per window:** after every `50 ps` (MD-1/2) or `250 ps` (MD-3) chunk: (1) append summary rows to `metrics.csv`, (2) update `latest.chk` atomically (`tmp → fsync → rename`), (3) update rolling cluster medoids (`top3_frame_<i>.pdb`, total `<5 MB`), (4) **delete raw chunk coordinate array**, and (5) verify `df -k` free space remains `>1.2 GiB` margin.

---

### 2.4 Force-Field, Charge & Protonation Pitfalls (Learned from `nqo1.wordpress.com`)

1. **Redox-state-dependent flavin charges & ring stiffness (Posts #9, #39, #51):** Never rename `FAD` to `FADH₂` or slap two hydrogens onto oxidized parameters. Reduced isoalloxazine (`NHQ`/`AHQ`) bends along `N5–N10` (butterfly angle) and redistributes partial charges heavily onto `N5`, `N1`, `O2`, `O4`. Audit **exact valence, bond orders, `C7` hybridization, atom count (`84` oxidized vs `86` reduced `FADH₂`), and net charge (`−2` for `FAD`/`FADH₂`, `−3` for `FADH⁻`)**.
2. **`CGenFF`/GAFF2 strain & charge noise (Post #6):** Automated penalties (`BPPSA_anion` `133.5/89.8`, `CAT_DE_014` `51.2/47.4`, dipole errors ~24%) warn that off-the-shelf small-molecule parameters can distort ring torsions and polar H-bonds. Before trusting **MD-2** (`AC`/`DOQ`) or **MD-3** (`4-S-GS-LEUCO⁻`), run a **single-point dipole & minimized-geometry RMSD sanity check** against the existing repo `GFN2-xTB` or `PBE` geometry.
3. **Radical force-field caveat (`CysSS•` in MD-3B):** Standard `GAFF2`/`AM1-BCC` refuses or misparameterizes open-shell radicals! Derive `CysSS•` partial charges directly from the **converged doublet DFT wavefunction (`PBE/6-31+G` or `ωB97M-V/def2-SVP` ESP/RESP or CM5)** and explicitly copy standard thiol/disulfide bonded terms as a documented approximation — label MD-3B strictly as *steric/hydration-shell geometry*, never radical reactivity.
4. **SASA quadrature resolution & decoupling (Post #33):** Coarse Shrake–Rupley grids drifted up to `3.21 Å²` on lysine side chains; use **`≥960` sphere points** (`n_sphere_points=960` in MDTraj/FreeSASA) and report **per-atom (`O5`, `O6`, `S4`) and whole-moiety SASA separately**.
5. **`P187S` dimer stability & crystal-water sparsity (Posts #6, #40, #51):** NQO1 is an obligate homodimer; `P187S` destabilizes the dimer/CTD interface on long timescales (`µs–s`), and `4CF6` has only ~7 crystal waters (`Arg273` truncation vs `Lys274`). Always complete missing termini uniformly across `WT` and `P187S`, retain `His` protonation checks across both chains, and never interpret sparse PDB waters as a dry pocket.
6. **Protonation microstates at pH 7.4 vs 5.5:** In `MD-3A`, keep GSH carboxylate/ammonium state (`−1` total zwitterion+carboxylate for reduced `4-S-GS-LEUCO⁻`, matching `mapped-pathway-pilots/README.md`) and test `ring-N` neutral vs protonated (`NH⁺`) as a separate arm (Post #3 showed protonation shifts rigid shielding from `63.33%` to `53.48%`). In `MD-1`, treat neutral vs `HPO₄²⁻`-assisted proton relay as distinct stoichiometric arms.

---

### 2.5 Quantitative Go/No-Go Gates Before Promoting MD Frames to DFT / Rowan / ORCA

A frame exported from **MD-1**, **MD-2**, or **MD-3** may be promoted to quantum calculations **only if ALL applicable gates pass**:

| Gate | Quantitative Threshold | Failure Action |
|---|---|---|
| **G1 · Thermodynamic & Integrator Stability** | Finite `E_pot`/`E_kin`; `|⟨T⟩ − 310.15 K| ≤ 5 K` (classical) / `≤ 15 K` (xTB droplet); density `0.97–1.05 g/mL` (periodic NPT); zero LINCS/SHAKE warnings or NaN forces. | Reject trajectory; halve `dt` (`2 → 1 fs` or `0.5 → 0.25 fs`), re-equilibrate. |
| **G2 · Chemical Identity & Bond Graph** | Exact formula, net charge, multiplicity, chirality, and off-path covalent bond graph match reference (`Δr ≤ 0.25 Å` for spectator covalent bonds; **no detached H `> 1.35 Å`** from nearest heavy atom in xTB MD). | Quarantine frame (`rejected_physical_model`); fix protonation/restraint. |
| **G3 · Structural / Reactivity Geometry** | **MD-1:** contiguous donor–water(s)–acceptor chain with heavy-atom `O···O / C···O / N···O ≤ 3.1 Å`, `H···O ≤ 2.2 Å`, angle `≥ 135°`, persistent **`≥ 10%` of production** (or top 3 if all `<10%`, labeled *rare*). **MD-2:** `d(N5–C_carbonyl) ≤ 3.8 Å`, angle `N5–H–C ≥ 140°`, `Tyr128'`–`O ≤ 3.3 Å`, substrate RMSD drift `< 2.5 Å`. **MD-3:** replicate block-mean difference reproducible in sign across **≥2 independent RNG seeds** (`|diff| > 2×` block SE for claiming shielding). | Do **not** promote to expensive DFT/TS search; report null/non-persistent result honestly. |
| **G4 · Stoichiometry & Method Matching** | Exported QM cluster retains **identical atom count, water count, charge, and atom order** across both endpoints (`R`, `P`, and TS seed). Document exact source frame time, RNG seed, and MD SHA-256. | Block submission to Rowan/PySCF/ORCA; never compare mismatched water counts. |
| **G5 · Duplicate & Budget Check** | Check against `GAP_MAP.md` active queue and `orca-run-ledger/` before launching QM. Confirm Rowan credit cap (`≤20` credits per pilot only after dry-run geometry check) or PySCF RSS cap (`≤850–950 MB`). | Defer to workstation/GPU or local checkpoint queue if cap would be exceeded. |

---

## Part 3: Recommended Execution Sequence & Compute Routing

Ranking optimizes **scientific decision value per compute-minute** relative to `GAP_MAP.md`'s Dec 19 queue (without displacing P0/P1 DFT fixes already ahead in line):

| Rank | Workflow | Where to Run | Why This Rank / Dependency | Deliverable Unblocked |
|---:|---|---|---|---|
| **1** | **MD-3A (`4-S-GS-LEUCO⁻` vs `LEUCO` shielding) + MD-3B (`CysSS•` shell)** | **low-memory CPU VM** (`2–4` threads, `<560 MB` RAM, `~15–90 min` total) | Tiny solute boxes fit Dot's budget effortlessly; **no force-field blocker** (GAFF2/OpenFF + quick DFT charge check); directly answers whether GSH *dynamically* shields the catechol face (Lead Case 2) and complements the missing 4th `PBE/def2-SVPD` oxidized adduct point in `GAP_MAP.md` #3. MD-3B gives clean water/encounter geometry for `REPAIR_2X2.md` without faking ET. | Lead Case 2 dynamic SASA shielding verdict + 3 hydrated cluster seeds; `CysSS•` RDF/solvation summary. |
| **2** | **MD-1A (classical TIP3P) → MD-1B (`GFN2-xTB` 24–37 atom droplet)** | **low-memory CPU VM** (`1–2` threads, `<420 MB` RAM, `~10–35 min` per substrate) | Directly unblocks `GAP_MAP.md` #1 (`AC → 5,6-DHI` water relay) and #4 (`DOQ` first C–N closure) by replacing hand-placed water seeds that produced detached `H19` and two-imaginary-mode artifacts. **Run *after* verifying whether the stopped Rowan `AC + 2 H₂O` pair can be resumed from saved coordinates** so work isn't duplicated. | Top 3 persistent `2–3 H₂O` (+ optional `HPO₄²⁻`) bridge seeds with exact atom maps for Rowan/PySCF TS searches. |
| **3** | **MD-2 (Full dimer `WT` vs `P187S`, `FADH₂` + `AC`/`DOQ`)** | **Colab / T4 GPU** (`~51–61 ns/day`; ~2–5 ns × 3 seeds = ~3–6 GPU-hours total). *low-memory CPU VM only for 12 Å shell smoke tests.* | Highest biological leverage long-term, but **explicitly deferred as `P8` in `GAP_MAP.md`** and blocked until: (a) **Aleksandrov (2019) CHARMM36** or validated AMBER/RESP `FADH₂` parameters pass butterfly/dipole QC, and (b) **cross-engine energy check** closes the Post #39 blocker. Full homodimer (`~66–73k` atoms) is wasted on a low-memory CPU VM. | `d(N5–C_carbonyl)` / `Tyr128'` / `His161` pre-organization ensembles + 3 reactive cluster frames for `P8` DFT hydride-transfer single points. |
| **4 (Parallel, off-VM)** | **Workstation `DLPNO-CCSD(T0)` matched reference + Rowan targeted pilots** | **Licensed ORCA workstation** (12.8 GB+ configured RAM, not the low-memory CPU VM) & **Rowan GPU** (credit-capped) | Per `GAP_MAP.md` #5 and `matched-correlated-reference/README.md`, staged catechol/phenol ROHF vs UHF `DLPNO-CCSD(T0)` decks anchor functional error before expanding new panels. Reconcile Rowan's CPCM solvent offset (`Post #8`: +21.6 vs +15.6 ORCA) before submitting multi-job campaigns. | Definitive H-transfer reference barrier + matched continuum-solvent protocol. |

### Immediate Next 3 Actions (Low-Memory CPU VM)
1. **Ingest** `data/external_nqo1_wp_manifest.json` (Section 1.4) with `experimental_evidence_toggle_eligible: false` on all computational posts; promote primary DOIs/PMIDs individually only after checking assay conditions.
2. **Benchmark & execute MD-3A** (`1 ps` timing probe → `2 ns × 2` seeds for `4-S-GS-LEUCO⁻` vs `LEUCO`, streaming CSV, high-res `960`-point SASA), then **MD-3B** (`CysSS•` hydration shell using DFT-derived charges).
3. **Run MD-1A/1B** on `DOQ` closure and `AC → quinone-methide` first hop (`2–3 H₂O` + optional `HPO₄²⁻`) to export clean, atom-mapped saddle seeds for `GAP_MAP.md` #1 and #4 — keeping `MD-2` full-dimer NQO1 queued for Colab/T4 GPU once `FADH₂` parameterization passes Post #9/#51 QC gates.
