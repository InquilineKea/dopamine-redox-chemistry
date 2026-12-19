# Independent Verification Report: Site Presentation, Pathway Diversion & Small-Scale MD Pipeline (`06_`–`08_`)

## Follow-up verification of the Report 07 update

This is a new source-and-arithmetic recheck, **not** a reissue of the original independent PASS or a chemical validation. Recomputed the pH fractions, thiolate-only and two-sink crossovers, and DOPAL–carnosine theoretical masses from the [machine-readable scenario bundle](diversion-gate-reanalysis.json); the bundle also sweeps illustrative conditional metal-affinity ratios. Verified the [paired starts and raw spin diagnostics](cysteine-perthiyl-contact-pilot.json). The oxygen contact failed the pure-doublet acceptance criterion under both starts. The methylthiolate contact agrees across starts but has no stationary-point, BSSE, or orbital-stability test. DOPAL–carnosine product identity and zinc/iron speciation remain open. See the [current Report 07 summary](07_pathway_diversion_and_persulfide_fate.md#current-follow-up-which-diversions-survived-the-first-checks).


**Scope and supersessions:** The original PASS applies to the dated review payload at the named commit, not to later calculations or a new deployment. See the [implementation ledger](IMPLEMENTATION_LEDGER.md) for the corrected simultaneous-sink crossover and current scientific results. The current [WordPress manifest](../../data/external_nqo1_wp_manifest.json) supersedes the draft template; its entries stay out of experimental evidence. See the [completed cleanup checklist](PROJECT_CLEANUP.md) and run `python3 scripts/check_site_data.py` against the current site data.

**Audit Role:** Independent Verification
**Date:** 2026-12-19
**Repository Baseline Audited:** `dopamine-redox-chemistry` at commit `952e8cb`
**Reports Verified:**
- `06_site_presentation_pipeline.md`
- `07_pathway_diversion_and_persulfide_fate.md`
- `08_small_scale_md_and_nqo1_pipeline.md`

---

## Overall Verdict: **PASS (after 6 Factual/Formula Fixes + 1 Provenance Note Applied & Re-Verified)**

All three pipeline reports now pass independent verification across:
1. **Repo Number & File Cross-Check (`952e8cb`):** Exact values, JSON keys, provenance notes, and `NQO1_Dopamine_Project.zip` inventory verified directly against repository files (and cited `nqo1.wordpress.com` post titles/dates/URLs verified against the 64-post nqo1.wordpress.com RSS snapshot through 2026-12-19).
2. **Programmatic Chemistry Audit (`07_`):** All 32 species pass electron-count parity (`2S+1` vs. total electrons); all 14 balanced reaction equations (`CysSS•` branches A–D, VM checks C1/C2, Diversions D2/D3) conserve atoms, net charge, and total spin coupling; all 3 proposed diversions are genuinely non-H-donor mechanisms containing all 4 required fields; cytosolic kinetic-competition math verified exact.
3. **Site Brief & JSON Verification (`06_`):** Inline `<script id="branch-data" type="application/json">` parses cleanly (11 branches); 14/14 embedded `source_checks` pass; 0 missing `source_files`; all presentation brief requirements met.
4. **Manifest JSON & Anti-Leakage Check (`08_`):** Embedded `data/external_nqo1_wp_manifest.json` parses cleanly (9 entries); 0 entries set `experimental_evidence_toggle_eligible: true`; 0 missing `linked_repo_paths`.
5. **Strict Zero-Identifier Hygiene Sweep:** **0 hits** across `06_`, `07_`, `08_`, and `09_`.

*(No files in this repository were edited or pushed during verification.)*

---

## 1. Defects Caught During Verification & Confirmed Fixed

Before signing off, independent verification flagged 6 exact formula/factual errors and 1 provenance nuance across `06_` and `08_`. All were corrected by their owning authors and re-verified directly:

| Report & Line | Defect Found | Confirmed Fix |
|---|---|---|
| `06_`, L489 (`doq_cn_closure`) | Listed `C8H7NO2` / `C8H9NO3` (`AC` formulas instead of open-chain `DOQ`) | Updated to **`C8H9NO2 (no explicit water) / C8H11NO3 (+1 H2O control)`** |
| `06_`, L605 (`nqo1_bypass`) | Unbalanced `AC + FADH₂ + H⁺ → LAC + FAD⁺` | Updated to **`AC + FADH₂ → LAC + FAD (or AC + FADH⁻ + H⁺ → LAC + FAD; ...)`** |
| `06_`, L647 (`failed_2w_neb`) | Listed `C8H11NO4` (`AC + 2 H₂O` instead of `DOQ + 2 H₂O`) | Updated to **`C8H13NO4`** |
| `08_`, L54 (`GSTM2` table) | Quoted `GAP_MAP.md` `3/4` PBE states without noting committed snapshot | Added parenthetical noting committed `exchange-checkpoint.json` holds `2/4` (`AC.gst.json`, `LAC.gst.json`; `GSH_C4_red.gst.json` missing) |
| `08_`, L274 (`MD-1` output) | Listed `C₈H₁₁NO₄ / C₈H₁₃NO₅` without separating `AC` vs. `DOQ` | Explicitly lists **`C₈H₁₁NO₄ / C₈H₁₃NO₅` for `AC` (`C₈H₇NO₂`)** and **`C₈H₁₃NO₄ / C₈H₁₅NO₅` for `DOQ` (`C₈H₉NO₂`)** |
| `08_`, L278 (`MD-2` PDBs) | Swapped `1D4A` and `2F1O` ligand identities | Verified against RCSB & fixed: **`1D4A`** = WT apoenzyme w/ FAD, no inhibitor (1.70 Å); **`1DXO`** = WT + FAD + duroquinone (2.50 Å); **`2F1O`** = WT + FAD + dicoumarol (2.75 Å) |
| `08_`, L293 (`MD-3` formula) | Quoted combined complex formula `C₂₆H₃₀N₅O₁₀S⁻` as `4-S-GS-LEUCO⁻` | Fixed to **`4-S-GS-LEUCO⁻` = `C₁₈H₂₃N₄O₈S⁻`** (`4-S-GS-AC⁻` = `C₁₈H₂₁N₄O₈S⁻`; combined exchange total = `C₂₆H₃₀N₅O₁₀S⁻`) |

*(Note: `07_pathway_diversion_and_persulfide_fate.md` passed all checks on the first pass with 0 defects.)*

---

## 2. Check 1 — Repository & External Notebook Cross-Check (`952e8cb`)

- **`DOPAL_BRANCH.md` & `dopal-pbe-endpoints.json`:** Confirmed `DOPAC_carboxylate.DE = -5.1853 kcal/mol` (`06_` & `07_`: `-5.185`) and `DOPAC_acid.DE = +0.0187 kcal/mol` (`06_` & `07_`: `+0.019`).
- **`GAP_MAP.md` vs. `exchange-checkpoint.json`:** Confirmed `GAP_MAP.md:56` states 3/4 matched PBE states complete while `exchange-checkpoint.json` commits `AC.gst.json` and `LAC.gst.json` (plus `hata/` and `relayplus/` logs, omitting `GSH_C4_red.gst.json`). Both `06_` and `08_` (post-fix) surface this provenance gap accurately.
- **`dhla-aminochrome-encounters.json`:** Confirmed all 3 unrestrained `GFN2-xTB/tblite 0.8.0` ALPB closed-shell singlet (`charge=-1`, `multiplicity=1`) encounter entries (`O6-aligned`, `O6-side-on`, `O8-aligned`).
- **`LIPOATE_AND_ANTIOXIDANTS.md`:** Confirmed `DOQ + DHLA` (`−29.53` PBE / `−62.76` orig. xTB / `−64.19` follow-up xTB) and `AC + DHLA` (`−5.24` PBE / `−43.43` orig. xTB / `−44.86` follow-up xTB).
- **`REPAIR_2X2.md`:** Confirmed matched `PBE/6-31+G` matrix (`AscH⁻`: `−12.96 / −3.79`; `CysSSH`: `−11.67 / −2.50 kcal/mol`).
- **`cys-saddle-continuation-evidence.json`:** Confirmed `R-3` saddle converged (`steps=125`, `fmax=0.02043 eV/Å`, `S–H=1.460 Å`, `O–H=1.394 Å`), `P-3` unconverged (`fmax=0.04915 eV/Å`).
- **`polarized-basis/README.md` & `fate-dft-final.json`:** Confirmed `allylSS• + ³O₂` (`−56.21` xTB, `+25.76` PBE/6-31+G, `+14.26` PBE/def2-SVPD, `+23.06` PBE0/def2-SVPD) and `2 allylSS• → dimer` (`−36.55` xTB, `−20.20` PBE/6-31+G, `−29.90` PBE/def2-SVPD).
- **`oxygen-repair-benchmark/README.md` & `aminochrome-dhi-endpoints/README.md` & `first-closure-hydration/README.md` & `mapped-pathway-pilots/README.md`:** Confirmed bare `O₂•⁻` stability failure (`PBE/def2-SVPD`), `DHI − AC = −27.92 kcal/mol` (xTB), near-N 1-water scan rise (`+0.72` / `+0.71` vs. `+2.11` far-water control), and `relayplus` / `ascorbate` 7/7 frame diagnostics.
- **`NQO1_Dopamine_Project.zip`:** Verified read-only via Python `zipfile` — **20 entries** (ODE scripts, tests, benchmark CSVs, PNGs; zero protein MD/FAD coordinates), exact match to `08_`.
- **`nqo1.wordpress.com` 64-post nqo1.wordpress.com RSS snapshot through 2026-12-19:** Verified exact post titles, dates, URLs, and key summary claims for posts #1–#11 (including #1 skin pS129, #2 `14.33 vs 14.15` CGA benchmark, #3 GSTM2 preliminary xTB, #6 P187S chaperone strain gate, #7 melatonin/bucillamine DFT screen, #8 59-job ORCA + CASSCF/NEVPT2 re-check, #9 flavin FF roadmap, #10 Hessian transfer proposal, #11 retracted `0.45 e` product CT).

---

## 3. Check 2 — Programmatic Chemistry & Kinetic Audit (`07_`)

### 3.1 Species Parity & Balanced Reaction Equations
Python verification tested 32 distinct species (**0 parity failures**) and 14 reaction equations (**14/14 PASS**):

| Equation ID | Reaction Summary | Atoms | Charge | Spin Overlap (`S`) |
|---|---|---:|---:|---|
| `BrA` | `2 CysSS• → Cys–S₄–Cys` | ✅ | `0` | `S = 0` |
| `BrB` | `CysSS• + ³O₂ → CysSSOO•` | ✅ | `0` | `S = 1/2` |
| `BrC1` | `CysSS• + GS²⁻ → [CysSS∴SG]•²⁻` | ✅ | `−2` | `S = 1/2` |
| `BrC2` | `[CysSS∴SG]•²⁻ + ³O₂ → CysSSSG⁻ + O₂•⁻` | ✅ | `−2` | `S = 1/2` |
| `BrD1` | `CysSS• + GSH⁻ → CysSSH + GS•⁻` | ✅ | `−1` | `S = 1/2` |
| `BrD2` | `CysSS• + DA → CysSSH + DA-SQ•` | ✅ | `0` | `S = 1/2` |
| `BrD3` | `CysSS• + CysSS⁻ → CysSSS• + CysS⁻` | ✅ | `−1` | `S = 1/2` |
| `VM_C1` | `CysSS• + CH₃S⁻ → [CysSS∴SCH₃]•⁻` | ✅ | `−1` | `S = 1/2` |
| `VM_C2` | `[CysSS∴SCH₃]•⁻ + O₂·(H₂O)₃ → CysSSSCH₃ + [O₂·(H₂O)₃]•⁻` | ✅ | `−1` | `S = 1/2` |
| `D2_ald` | `DOPAL + Carnosine → DOPAL–Carnosine + H₂O` | ✅ | `0` | `S = 0` |
| `D2_hyd` | `DOPAL hydrate + Carnosine → DOPAL–Carnosine + 2 H₂O` | ✅ | `0` | `S = 0` |
| `D3_Fe2` | `[Fe²⁺(DA_cat)(H₂O)₄]⁺ + [Zn²⁺(H₂O)₆]²⁺ → [Zn²⁺(DA_cat)(H₂O)₄]⁺ + [Fe²⁺(H₂O)₆]²⁺` | ✅ | `+3` | `S = 2` |
| `D3_Fe3` | `[Fe³⁺(DA_cat)(H₂O)₄]²⁺ + [Zn²⁺(H₂O)₆]²⁺ → [Zn²⁺(DA_cat)(H₂O)₄]⁺ + [Fe³⁺(H₂O)₆]³⁺` | ✅ | `+4` | `S = 5/2` |
| `D3_LMCT` | `[Fe³⁺(DA_cat)(H₂O)₄]²⁺ + 2 H₂O → [Fe²⁺(H₂O)₆]²⁺ + DA-SQ•` | ✅ | `+2` | `S = 5/2` |

### 3.2 Non-H-Donor Diversity & 4-Field Completeness
- **Diversion 1 (radical-routing / pH-thiolate gate):** Non-H-donor; contains all 4 required fields (`Starting species`, `Named products`, `Strongest alternative explanation`, `One cheap calc/measurement to rule it out`).
- **Diversion 2 (`DOPAL`–carnosine non-redox carbonyl capture):** Non-H-donor; contains all 4 required fields.
- **Diversion 3 (`Zn²⁺` vs. `Fe²⁺`/`Fe³⁺` redox-inert cation competition):** Non-H-donor; explicitly flags `Fe³⁺` `log K₁ ≈ 20` defeat and Lewis-acid pro-oxidant kill criterion; contains all 4 required fields.

### 3.3 Cytosolic `CysSS•` Kinetic-Competition Math
Independently recomputed at `pKₐ(GSH) = 8.9`, `k_rec = 1.7 × 10⁹ M⁻¹ s⁻¹`, `[O₂] = 20 µM`, `[GSH] = 3 mM`:
- `f_GS⁻` at pH 7.4 = **`3.065%`** → **`91.96 µM`** at `3 mM` (`30.7–153.3 µM` across `1–5 mM`; exact match to `07_`).
- `f_GS⁻` at pH 5.5 = **`0.0398%`** → pH 7.4 / 5.5 ratio = **`77.0×`** (exact match).
- `2 k_rec [1–10 µM]` = **`3,400–34,000 s⁻¹`** (exact match).
- `k_O₂ [20 µM]` (`k = 5.1 × 10⁶`) = **`102.0 s⁻¹`** (exact match).
- `k_GS⁻ [92 µM]` (`10⁵–10⁶`) = **`9.2–92.0 s⁻¹`** (exact match).
- Recombination crossover concentration = **`2.71–30.0 nM`** (exact match).
- Trace cytosol (`100 pM`): `2 k_rec [CysSS•] = 0.34 s⁻¹` vs. `10⁴ × 92 µM = 0.92 s⁻¹` (exact match).

---

## 4. Check 3 — Site Presentation Brief & Inline JSON (`06_`)

- **Inline JSON parse:** `<script id="branch-data" type="application/json">` parses cleanly (**11 branches**).
- **File existence:** **0 missing** `source_files` across all 11 branches.
- **Numeric `source_checks`:** **14/14 PASS** against repository JSON bundles (including embedded `controls/panel_results.json` and `gst_step_probe/step_exchange.json`).
- **Editorial & UX brief compliance:**
  - Single-file, zero-build-step, IBM Plex instrument-paper aesthetic preserving `:root` light/dark tokens.
  - Hero opens with *"uphill first step / downhill net"* + *"clearing the starting radical leaves another reactive product behind"*.
  - Leads immediately with **DHLA** and **GSTM2 conjugate (`4-S-glutathionyl-5,6-dihydroxyindoline`)** without sprawling molecule lists.
  - Clickable SVG + `≤680px` mobile fallback cards populate all 3 mandatory inspector slots (*What disappears*, *What forms / left behind*, *What was actually tested + What this does NOT establish*).
  - 3-layer toggle (*Experimental Evidence*, *Computed Endpoints*, *Verified Paths*) + explicit negative/retracted toggle + reserved `md_ensemble` flag.
  - `nqo1.wordpress.com` references strictly isolated in collapsed `<details>` external context strips with non-experimental badges (`xtb_screen`, `md_pilot`, `casscf_check`).

---

## 5. Check 4 — External Manifest JSON (`08_`)

- **JSON parse:** Embedded `data/external_nqo1_wp_manifest.json` parses cleanly (**9 entries**).
- **Anti-leakage policy:** **0/9** entries set `experimental_evidence_toggle_eligible: true`; all computational posts carry `xtb_screen`, `md_pilot`, `dft_endpoint`, or `casscf_check`.
- **Repo path integrity:** **0 missing** `linked_repo_paths` inside this repository.

---

## 6. Check 5 — Strict Zero-Identifier Hygiene Sweep

Case-insensitive regex sweep run across `06_...`, `07_...`, `08_...`, and `09_...` checking for absolute local paths, home prefixes, usernames, workspace/project/session identifiers, local file/sidecar URIs, board references, and internal agent handles:

| File | Matches Found | Status |
|---|---:|---|
| `06_site_presentation_pipeline.md` | **0** | ✅ Clean |
| `07_pathway_diversion_and_persulfide_fate.md` | **0** | ✅ Clean |
| `08_small_scale_md_and_nqo1_pipeline.md` | **0** | ✅ Clean |
| `09_followup_pipeline_verification.md` | **0** | ✅ Clean |
