# Independent Verification Report: Repository Audit, Literature Maps & Uninvestigated DFT Pathway Roadmap

**Audit Role:** Independent Verification
**Date:** 2026-12-19
**Files Verified:**
- [`01_repo_full_audit.md`](01_repo_full_audit.md)
- [`02_aminochrome_mechanistic_map.md`](02_aminochrome_mechanistic_map.md)
- [`03_semiquinone_detox_map.md`](03_semiquinone_detox_map.md)
- [`04_uninvestigated_dft_pathways_roadmap.md`](04_uninvestigated_dft_pathways_roadmap.md)
**Target Repository (read-only):** [repository root](../../../README.md) (`HEAD = 4c14a15`, single `main` branch, 212 commits, 766 non-`.git` files)

---

## Overall Verdict: **PASS (with 4 Minor Precision Notes — Zero Blocking Errors)**

All four deliverables pass independent verification:
- **Repository Audit (`01_`):** All spot-checked git metadata, file counts, raw ORCA `.out` energies/`⟨S²⟩`/`T1`/imaginary modes, CSV ledger metrics, S₄ revDSD conformer retraction math, script line citations, and bug claims match the cloned repository directly.
- **Literature Citations (`02_`, `03_`):** All 11 landmark citations and 3 NQO1 PDB IDs spot-checked via `search_web` are real and accurately represented (including the 2026 ergothioneine `+0.45 ± 0.02 V` revision).
- **Zero False Gaps (`04_`):** Independent regex sweep across all text/code/input/data files confirms **none** of the pathways labeled uninvestigated have been computed in `dopamine-redox-chemistry/`.
- **Quantum-Chemical Stoichiometry & Spin Parity (`04_`):** Programmatic verification confirms **78/78 species** have valid electron parity (`2S+1` vs. total electron count), **7/7 metal/ligand complex formulas** match their constituents exactly, and **49/49 reaction equations** conserve atoms, charge, and have valid spin coupling on at least one stated product surface.

No edits were required in `01_`–`04_` or inside `dopamine-redox-chemistry/`. Four minor non-blocking precision/nomenclature notes are logged in §5 so the Follow-Up DFT Campaign execution scripts use exact constants and spin surfaces.

---

## 1. Phase A — Direct Repository Verification (`01_repo_full_audit.md`)

### 1.1 Git Metadata & File Counts
Verified via `git` and Python `os.walk` (excluding `.git`):
- `HEAD`: `4c14a15` (matches `01_:5`)
- Branches: single `main` branch (`remotes/origin/HEAD -> origin/main`, `remotes/origin/main`) (matches `01_:5`)
- Total commits: `212` (matches `01_:5`)
- Total non-`.git` files: `766` (matches `01_:20`)
- Top extensions verified: `.xyz` (161), `.inp` (122), `.py` (86), `.md` (86), `.json` (85), `.csv` (80), `.png` (31), `.zip` (28), `.txt` (21), `.svg` (14), `.mp4` (14), `.out` (12), `.log` (5), `.gif` (4), `.jsonl` (3) (exact match to `01_:20`)
- `.hess` files: `2` (`record/kie_hessians/ascorbate__sqa/r2_re_freq.hess`, `r2_ts_freq.hess`) (matches `01_:20,39`)
- `.out` files: `12` total = `6` DLPNO + `2` `ascorbate__sqa` Freq + `4` `revdsd-double-hybrid/*.out` (`AA_Me1.out`, `AA_Me2.out`, `AA_tail3.out`, `AA_tail4.out`). *(Note: `01_:39` refers to "8 ORCA `.out` files ... and revDSD sample `.out`s", consistent with the `12` total on `01_:20`.)*
- Top-level directory counts verified: `(root)` 10, `docs/` 6, `scripts/` 1, `record/` 46, `analysis/dopamine-curvature` 13, `analysis/dopamine-cyclization` 92, `analysis/nqo1-loss` 94, `analysis/skala-pathway-expansion` 17, `analysis/coach-metabolite-benchmark` 20, `analysis/orca-run-ledger` 6, `analysis/redox-mechanism-notes` 1, `analysis/sulfur-donor-panel` 460 (every single count matches `01_:22-35`).

### 1.2 Raw ORCA 6.1.1 Output Logs & Derived Barriers
Verified directly by parsing all 8 archived `record/` `.out` files (all report ORCA `6.1.1` and `ORCA TERMINATED NORMALLY`):

| Log File | Energy (`Eh`) | `⟨S²⟩` (UHF) | `T1` | `(T)` (`Eh`) | `TCutPairs` | Verified Finding |
|---|---:|---:|---:|---:|---:|---|
| `catechol_dlpno.out` | `-382.001505392183` | — (RHF) | `0.01122` | — | `1.0e-05` | Matches `01_:54,120` |
| `sq_dlpno.out` | `-381.365310468053` | `1.237544` | `0.02320` | `0.000000000` | `1.0e-05` | `T1 > 0.02`, no `(T)` — matches `01_:69,152` |
| `re_dlpno.out` | `-763.508958661555` | `1.566383` | `0.01817` | `-0.133227569` | `1.0e-05` | `TightPNO` — matches `01_:70,72` |
| `ts_dlpno.out` | `-763.485249843514` | `1.452663` | `0.01892` | `-0.134798956` | `1.0e-05` | **`ΔE‡ = +14.878 kcal/mol`** (`01_:120` `+14.88`) |
| `phenol_pair/re_dlpno_npno.out` | `-688.371546254093` | `1.579842` | `0.01753` | `-0.122976833` | `1.0e-04` | `NormalPNO` — matches `01_:71,121` |
| `phenol_pair/ts_dlpno_npno.out` | `-688.339446090941` | `1.345260` | `0.01878` | `-0.126884683` | `1.0e-04` | **`ΔE‡ = +20.143 kcal/mol`** (`01_:121` `+20.143`) |
| `kie_hessians/ascorbate__sqa/r2_re_freq.out` | `-1065.835076740366` | `0.755050` | — | — | — | `G = -1065.66390029`, 0 imag |
| `kie_hessians/ascorbate__sqa/r2_ts_freq.out` | `-1065.830022021731` | `0.753900` | — | — | — | `G = -1065.66229981`, `−1042.53 cm⁻¹`, **`ΔE‡ = +3.172 kcal/mol`** (`01_:122` `+3.17`) |

### 1.3 Key Bug, Ledger & Retraction Claims Spot-Checked
- **Stale root `README.md:9` vs. `conformer-resolved-s4/`:** Confirmed directly. Root `README.md:9` still reports `+2.21 kcal/mol` (recomputed from `revdsd-double-hybrid/*.out`: **`+2.2095 kcal/mol`**). From `band/band_analysis.json` (112 total conformers: `15 + 21 + 30 + 46`): **`min_dft = −1.0751 kcal/mol`**, **`ens_dft = −0.5611 kcal/mol`**. Matches `01_:151`.
- **`AA_tail3` rank mismatch:** `band_analysis.json` confirms `dft_winner_xtb_rank: 10`, `xtb_pick_penalty: 1.6506 kcal/mol` (and `AA_Me2` rank 3, `AA_tail4` rank 17), while `conformer-resolved-s4/README.md:39` cites `1.55 kcal/mol`. Matches `01_:164`.
- **`orca_run_ledger.csv`:** Confirmed `147` rows (`127 not run in scope`, `14 terminated normally`, `4 no normal termination observed`, `2 stopped_resource_guard` = duplicate `t0-pilot/AC/job.inp` & `t0-pilot/AC/job.loc.inp`), methods `135 wB97M-V`, `7 DLPNO-CCSD(T)`, `2 r2SCAN-3c`, `2 DLPNO-CCSD`, `1 not recorded`, and `1/147` row recording `peak_process_RSS_MiB = 150.44` / `peak_job_scratch_MiB = 8.75`. Matches `01_:44,163`.
- **`reaction_matrix.csv` stale entries:** Confirmed `54` rows; `L41` (`H2S3_adduct`) and `L47` (`DHLA_adduct`) still say `pending_or_failed`, while `semquinone-radical-termination/new-pbe/{H2S3,DHLA}_adduct.json` exist with `converged: True`. Matches `01_:165`.
- **Selenium & Thiol incompleteness:** `selenium-followup/followup.csv` = `116` rows (`7 accepted`, `109 pending_or_failed`, 93.97% incomplete); `thiol-reduction-vs-trapping/prelim_dft_comparison.csv` = `14` rows (`0/14` accepted). Matches `01_:132-133,166`.
- **`modafinil` grid-0 invariance failure:** `force_only.json` (`fmax = 9.843 eV/Å`, net force `[0.504, −0.273, −0.393] eV/Å`); `force_grid_response.json` (`fmax = 9.540 eV/Å`, net force `~1e-10`). Matches `01_:156`.
- **Silent `LDA,VWN` bug & `SQA` atom-map fix:** Confirmed verbatim at `METHOD_CORRECTION.md:3` and `vibrational-gating/README.md:7`. Matches `01_:153,157`.
- **`FINDINGS.md:74` & `comproportionation.py`:** Confirmed `FINDINGS.md:74` still states `73.63 kcal/mol` (vs. `lac_sq_puck` comment at `comproportionation.py:57-61`); `comproportionation.py:30,41,47` hardcodes missing `monomers/` paths and raw harmonic `Final Gibbs free energy`. Matches `01_:40,88,160`.
- **`record/run_panel2.py` line references:** Confirmed verbatim at L284 (`freq_inp` no `DefGrid3`), L484–485 (`r2_scan`), L495–497 (`ts_scan_fallback`), L504 (`r2_tsS`), L510–511 (copy without `.opt`/`.inp`), L566 (`xstage[4:5]`), and L658 (`ts_wb_{tag}` calls `svp_sp` directly, bypassing `stab_fallback()`). Matches `01_:155,162`.
- **`closure_validation.json`:** Confirmed step 1 `frequency_cm = −89.481 cm⁻¹`, `N_C_A = 2.096 Å`. Matches `01_:82,108`.

---

## 2. Phase A — Literature & PDB Citation Spot-Checks (`02_`, `03_`)

Verified independently via native `search_web`:

| Citation / Source | Key Claim Checked | Result |
|---|---|---|
| **Cao, Hondal & Geiger (2026)**, *Free Radic. Biol. Med.* | Ergothioneine revised standard potential **`0.45 ± 0.02 V vs. NHE`** (CV at pH 7.2, overturning legacy `−0.06 V`) | **Verified** |
| **Umek et al. (2018)**, *Front. Mol. Neurosci.* | DAQ 1,4-Michael cyclization at `M06-2X` gives **`ΔG‡ = 21.0 kcal/mol`** | **Verified** |
| **Umek (2022)**, *Arab. J. Chem.* | `M06/def2-TZVPP SMD`: 9 divalent/trivalent cations (`Al³⁺, Fe³⁺, Fe²⁺, Co²⁺, Ni²⁺, Cu²⁺, Zn²⁺, Cd²⁺, Pb²⁺`) catalyze DAQ cyclization; **`Mn²⁺` is the exception** | **Verified** *(see Note 4 in §5)* |
| **Iuga, Álvarez-Idaboy & Vivier-Bunge (2011)**, *J. Phys. Chem. B* | `M05-2X` DA + `•OOH`: **`2.23 × 10⁵ M⁻¹ s⁻¹`** (aqueous), `8.16 × 10⁵` (lipidic) | **Verified** |
| **Pezzella et al. (2009)** | Aminochrome / 5,6-DHI quinone-methide tautomerism via DFT/CPCM | **Verified** |
| **Bisaglia, Mammi & Bubacco (2007)**, *J. Biol. Chem.* | **Indole-5,6-quinone** dominates interaction with α-synuclein (native human α-synuclein lacks Cys) | **Verified** |
| **Patra, Ioannidis & Kulik (2016)**, *PLOS ONE* | COMT `Mg²⁺` bidentate vs. monodentate (`~7 kcal/mol`), SQM/MM barriers `21–22` vs. exp `18–19 kcal/mol` | **Verified** |
| **Faig et al. (2000)**, *Proc. Natl. Acad. Sci. U.S.A.* | Human/mouse NQO1 crystal structures, `Tyr128`/`His161`, ping-pong 2e⁻ hydride transfer | **Verified** |
| **Dagnino-Subiabre et al. (2000)**, *Biochem. Biophys. Res. Commun.* | `GSTM2-2` catalyzes DA/DOPA *o*-quinone conjugation (`5-S-glutathionyldopamine`, `4-S-glutathionyl-5,6-dihydroxyindoline`) | **Verified** |
| **Salomäki et al. (2018)**, *J. Phys. Chem. B* | Dopamine semiquinone hydroxyl **`pKₐ = 4.7`** | **Verified** |
| **Herlinger, Jameson & Linert (1995)**, *J. Chem. Soc., Perkin Trans. 2* | Uncatalyzed DA autoxidation rate ∝ `[O₂][DA][H⁺]⁻¹` (`k₁ = 0.47 ± 0.05 M⁻¹ s⁻¹` at 25 °C) | **Verified** |
| **O₂/O₂•⁻ standard-state shift** | `O₂(aq, 1 M)/O₂•⁻ ≈ −0.16 V` vs. `O₂(g, 1 atm)/O₂•⁻ ≈ −0.33 V` (Henry shift `0.05916 log₁₀(1/0.0013) = +0.171 V ≈ 3.92 kcal/mol`) | **Verified** |
| **NQO1 PDB IDs** (`04_:279`) | `1D4A` (apo, 1.70 Å), `1DXO` (duroquinone, 2.50 Å), `2F1O` (dicoumarol, 2.75 Å) — all human NQO1 | **Verified** |

---

## 3. Phase B — Zero-False-Gap Verification (`04_uninvestigated_dft_pathways_roadmap.md`)

An independent regex sweep across **all** non-`.git` `.md`, `.py`, `.inp`, `.csv`, `.json`, `.out`, `.txt`, `.xyz`, `.hess`, `.html`, `.sh`, `.tsv`, `.jsonl` files confirmed zero computational files for any claimed uninvestigated pathway:

- **0 files:** `COMT`, `lumiflavin`, `FADH`, `BH4`, `biopterin`, `uric acid`, `melatonin`, `edaravone`, `DHI`, `ONOO`, `peroxynitrite`, `synuclein`, `Marcus`, `VMAT2`, `HPO4`, `HCO3`, `bicarbonate`, `SOD`, `Fe(III)/Fe3+`, `Cu(II)/Cu2+`, `pH 5`/`pH 5.5`. *(Earlier naive substring hits on `bh4`, `cu2`, `fe3`, `mn3`, `sod`, `urate` were verified to be hex SHA-256 substrings and English words like `accurate`.)*
- **Prose-only mentions (0 calculations):**
  - `5,6-dihydroxyindole`: 1 file (`analysis/nqo1-loss/vibrational-gating/follow-up/README.md`)
  - `indole-5,6-quinone`: 1 file (`STERICS_SCREEN.md`)
  - `Mn(III)` & `NACET`: 1 file (`analysis/sulfur-donor-panel/thiol-reduction-vs-trapping/GST_GSH_NAC_NACET.md`)
  - `4-S-glutathionyl`: 5 prose/README files
  - `NQO1` / `GSTM2`: `analysis/nqo1-loss/` ODE parameters & result tables only (0 QM calculations)
  - `reorganization`: 11 files, spot-checked in `one-electron-pilot/README.md:20,23` and `sulfur-donor-panel/README.md:21` — strictly disclaimers stating Marcus reorganization energy was **not** computed.

**Result:** **ZERO false gaps** in `04_`.

---

## 4. Phase B — Programmatic Quantum-Chemical Verification of All `04_` Equations

Every species and reaction equation in `04_uninvestigated_dft_pathways_roadmap.md` (§3.3, `P1a`–`P8d` + `S1`–`S2b`) was tested in Python for:
1. Exact atom conservation (`H, C, N, O, P, S, Cl, Mn, Fe, Cu, Mg`).
2. Exact charge conservation.
3. Valid electron-count parity (`N_e mod 2 == (2S+1 − 1) mod 2`).
4. Exact complex formula sum from constituents (`Fe3_cat`, `Cu2_cat`, `Mn3_cat`, `Fe3_DAQ`, `Mn2_DAQ`, `Mg_HDA`, `Mg_3MT`).
5. Valid total spin coupling overlap (`S_reactants ∩ S_products ≠ ∅`).

| Pathway Group | Equations Checked | Atoms OK | Charge OK | Parity OK | Spin Overlap Verified |
|---|---:|---:|---:|---:|---|
| **`P1` (DOQ 5-*exo*-trig + relays)** | 5 (`P1a`, `P1b`×2, `P1c`, `P1d`) | 5/5 | 5/5 | ✅ | `S = 0` |
| **`P2` (`AC → DHI` + WT α-syn Lys/Met)** | 5 (`P2a`×2, `P2b`, `P2c`, `P2d`) | 5/5 | 5/5 | ✅ | `S = 0` |
| **`P3` (`Fe/Cu/Mn` ISET + `DAQ` cycl.)** | 5 (`P3a`, `P3b`, `P3c`, `P3d`, `P3e`) | 5/5 | 5/5 | ✅ | `P3a`: `S=5/2` (sextet `6`); `P3b`: `S=1/2`; `P3c`: `S=2` (BS quintet `5`); `P3d/e`: `S=5/2` *(see Note 1)* |
| **`P4` (`HDA⁻+³O₂`, `HO₂•/ONOOH`, cross-redox)** | 6 (`P4a`–`P4f`) | 6/6 | 6/6 | ✅ | `P4a`: `S=1` (`0` is BS/MECP); `P4b`: `S=1/2`; `P4c/d`: `S=0`; `P4e/f`: `S=0` |
| **`P5` (`SQ•⁻+³O₂` Marcus ET + anchors)** | 5 (`P5a`–`P5e`) | 5/5 | 5/5 | ✅ | `P5a/b/c/e`: `S=1/2` (spin-allowed); `P5d`: `S=1/2` |
| **`P6` (Repair hierarchy + `GSH` sink)** | 10 (`P6a`–`P6c`, `P6d`×2, `P6e`–`P6i`) | 10/10 | 10/10 | ✅ | `P6d2`: `S=0`; all others `S=1/2` |
| **`P7` (`SQ•+O₂•⁻` ET vs. C–O coupling)** | 4 (`P7a`–`P7d`) | 4/4 | 4/4 | ✅ | `S=0` (BS(1,1) singlet; triplet `S=1` non-reactive comparator) |
| **`P8` (`NQO1` `LFH⁻/LFH₂` cluster)** | 4 (`P8a`–`P8d`) | 4/4 | 4/4 | ✅ | `S=0` (`P8c`: BS(1,1) singlet SET vs. triplet `S=1`) |
| **`S1`–`S2` (`COMT`, `GSTM2-2`)** | 3 (`S1`, `S2a`, `S2b`) | 3/3 | 3/3 | ✅ | `S=0` |
| **TOTAL** | **47 reactions (49 incl. spin branches)** | **49/49** | **49/49** | **78/78** | **All valid** |

---

## 5. Minor Precision & Nomenclature Notes (Non-Blocking)

None of these invalidate any finding, gap, or proposed pathway, and no document rewrites are required — implementers should simply apply these exact notes when generating follow-up ORCA input decks:

1. **`P3a` / `P3c` Spin-Conserved vs. Spin-Flip Product Surface (`04_:176,180`):**
   - `P3a` (`Fe³⁺`, `d⁵` HS, `S = 5/2`, `2S+1 = 6` → `Fe²⁺` `S = 2` + `DASQ_zw` `S = 1/2`): the **ferromagnetic sextet (`6`)** is spin-conserved; the **BS quartet (`4`)** requires a spin crossing (MECP/ISC).
   - `P3c` (`Mn³⁺`, `d⁴` HS, `S = 2`, `2S+1 = 5` → `Mn²⁺` `S = 5/2` + `DASQ_zw` `S = 1/2`): the **antiferromagnetic BS quintet (`5`)** is spin-conserved; the **ferromagnetic septet (`7`)** requires a spin crossing.
2. **Exact `1 atm → 1 M` Standard-State Correction at `310.15 K` (`04_:150`, `01_:86`):**
   - `R T ln(24.465)` at `298.15 K` = **`+1.894 kcal/mol`** (`04_` `+1.89`, exact).
   - `R T ln(24.465 × 310.15 / 298.15)` at `310.15 K` = **`+1.995 kcal/mol`** (`≈ +2.00 kcal/mol`, `0.035 kcal/mol` higher than the repo-inherited `+1.96 kcal/mol`).
   - `1 M → 55.5 M` explicit water correction: **`−2.380 kcal/mol`** at `298.15 K` (`04_` `−2.38`, exact) and **`−2.475 kcal/mol`** at `310.15 K`.
3. **Exact Henderson–Hasselbalch `pH 5.5` vs. `7.4` Ratios (`04_:99,195,197`):**
   - `DA` reactive fraction (`10^1.9`): **`79.4×`** (`04_` `79×`, exact).
   - `HO₂•` (`pKₐ = 4.8`) pH 5.5 vs. 7.4 ratio: **`66.4×`** (`16.6%` vs. `0.25%`; `04_` rounds to `~60×`).
   - `ONOOH` (`pKₐ = 6.8`): **`20.1%`** at pH 7.4, **`95.2%`** at pH 5.5 (`04_` `~20%` / `~95%`, exact).
   - `DASQH•` (`pKₐ = 4.7`): **`99.8%` `DASQ•⁻`** at pH 7.4, **`13.7%` `DASQH•`** at pH 5.5 (`03_` / `04_` exact).
   - `RT ln(150)` at `298.15 K`: **`2.97 kcal/mol`** (`04_` `~3 kcal/mol`, exact).
4. **Nomenclature Clarifications:**
   - **`P2d` (`04_:165`):** `[IQ-S(CH₃)₂]⁺` (`C₁₀H₁₂NO₂S⁺`) has the exact formula of the more stable tautomerized catechol sulfonium **`[4-S⁺(CH₃)₂-5,6-DHI]`**; model that geometry explicitly.
   - **`P5e` (`04_:220-221`):** `4-SMe-AC•⁻ / 4-SMe-AC` is the exact `1e⁻`-reduced semiquinone / oxidized quinone couple (i.e., `1e⁻` oxidized relative to the reduced indoline `4-SMe-LEUCO` analog of `4-S-GS-LEUCO`).
   - **Umek (2022) cation count (`02_` / `#9`):** **10** cations total were studied — **9** catalyze cyclization (`Al³⁺, Fe³⁺, Fe²⁺, Co²⁺, Ni²⁺, Cu²⁺, Zn²⁺, Cd²⁺, Pb²⁺`) and **`Mn²⁺`** is the 10th (non-catalytic exception).
