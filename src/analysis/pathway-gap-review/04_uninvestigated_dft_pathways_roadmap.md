# Integrated Critical Review & Uninvestigated DFT Pathways Roadmap: Follow-Up DFT Campaign

**Target Repository Audited:** `InquilineKea/dopamine-redox-chemistry` (`commit 4c14a15`, single `main` branch, 766 non-`.git` files)
**Companion Inputs Synthesized:**
- Repository & raw-log audit: [`01_repo_full_audit.md`](01_repo_full_audit.md)
- Aminochrome cascade literature map: [`02_aminochrome_mechanistic_map.md`](02_aminochrome_mechanistic_map.md)
- Semiquinone detox & redox-cycling map: [`03_semiquinone_detox_map.md`](03_semiquinone_detox_map.md)
**Date:** 2026-12-19
**Zero-False-Gap Verification:** All pathways marked *uninvestigated* below were cross-checked directly against `dopamine-redox-chemistry/` file listings, CSVs, READMEs, and full-repo regex sweeps (confirming `0` files/runs for `COMT`, `lumiflavin`, `FADH`, `BH4`, `biopterin`, `uric acid`, `melatonin`, `edaravone`, `DHI`, `ONOO`/`peroxynitrite`, `synuclein`, `Marcus`, `VMAT2`, `HPO4`, `HCO3`/`bicarbonate`, `SOD`, `Fe(III)`/`Fe3+`, `Cu(II)`/`Cu2+`, `Mn3+`, and `pH 5`, plus checking exact prose-only mentions of `Mn(III)`, `NACET`, `5,6-dihydroxyindole`, `indole-5,6-quinone`, `GSTM2`, `NQO1`, `4-S-glutathionyl`, and `reorganization`).

---

## Part I — Integrated Critical Review of `dopamine-redox-chemistry`

### 1.1 What Is Actually Modeled & Validated

`dopamine-redox-chemistry` is an unusually candid computational research notebook spanning three distinct compute tiers:

1. **ORCA 6.1.1 Workstation Campaign (`record/`, `analysis/orca-run-ledger/`, `conformer-resolved-s4/`):**
   - **Density-driven self-interaction error (SIE) benchmark** (`record/raw_benchmark/`): On catechol and phenol self-exchange HAT pairs against `o`-benzosemiquinone (`o`-BSQ), self-consistent `r²SCAN-3c` underestimates the correlated `DLPNO-CCSD(T0)/def2-TZVP` barrier by **`9.41 kcal/mol`** (catechol: `5.47` vs `14.88`, `TightPNO`) and **`12.03 kcal/mol`** (phenol stacked: `8.11` vs `20.143`, `NormalPNO`). `ωB97M-V/def2-TZVP` (`14.33`) and `r²SCAN-3c@ROHF` (`14.15`) recover the catechol reference within `~0.7 kcal/mol`.
   - **Validated `r²SCAN-3c` HAT transition states & reference KIE** (`record/validation/*.txt`, `record/kie_hessians/ascorbate__sqa/`): 8 HAT saddles (`ascorbate__sqa`, `ascorbate__daz`, 3× catechol, 3× phenol) with single imaginary modes (`−854` to `−1346 cm⁻¹`), `H_fraction = 0.961–0.980`, `|cos(H, O···O)| = 0.995–1.000`, and ±0.25 Å downhill optimizations (no full IRC). Reference `ascorbate__sqa` (`q = −2`, **no N — NOT leukoaminochrome**) gives semiclassical H/D KIE `4.08` and Wigner `5.16` at `310.15 K`.
   - **BDFE & Comproportionation Thermodynamics** (`record/bde_ladder.txt`, `record/oxidation_report.md`, `comproportionation.py`): `ωB97M-V/def2-TZVPPD` CPCM(water) single points on `r²SCAN-3c` geometries for catechol, dopamine zwitterion, leukoaminochrome (neutral/anion), `5-SMe` (`ms_*`), and `HO₂•/O₂•⁻/HO₂⁻`. Comproportionation (`AC + leuko ↔ 2 lac_sq•`) flips sign from `−2.50` (`r²SCAN-3c`) to `+3.24 kcal/mol` (`ωB97M-V/def2-TZVPPD`, neutral) and `−3.58` to `+1.50` (pH 7.4).
   - **Conformer-resolved S₄ double-hybrid benchmark** (`analysis/sulfur-donor-panel/allyl-polysulfides/conformer-resolved-s4/`): 112/112 `revDSD-PBEP86-D4/2021/def2-TZVPPD` CPCM(water) single points across a `2.0 kcal/mol` `GFN2-xTB/ALPB` band **retracted** the single-conformer S₄ contrast sign from **`+2.21`** to **`−1.0751` (min) / `−0.5611` (ensemble at 310.15 K) kcal/mol**.
   - **ORCA ledger coverage** (`analysis/orca-run-ledger/orca_run_ledger.csv`): 147 staged/executed inputs (`127 not run in scope`, `14 terminated normally`, `4 no normal termination observed`, `2 stopped_resource_guard` double-counted from 1 run).

2. **CPU-Bounded PySCF 2.14/2.15 + `GFN2-xTB/ALPB` Pilots (`analysis/`):**
   - **Monomer curvature & DOQ cyclization** (`dopamine-curvature/`, `dopamine-cyclization/`): `GFN2-xTB/ALPB` Hessians for 6 monomers (`DA`, `DOQ`, `LEUCO`, `AC`, `DAH⁺`, `DOQH⁺`); xTB-only DOQ ring-closure TS candidate (`89.48i cm⁻¹`, N···C `3.20 → 2.10 → 1.50 Å`; **both downhill runs hit 1,800-step limit**); `LEUCO + DOQ → AC + DA` endpoint (`−19.33` xTB / `−17.18` `ωB97M-V/def2-SVP` SP); failed 2-water proton-relay NEB.
   - **Extended sulfur, polysulfide, selenium, ergothioneine & redox-control screens** (`sulfur-donor-panel/`, `coach-metabolite-benchmark/`, `skala-pathway-expansion/`): Bare electronic `ΔE` screens using `PBE/6-31+G` grid 0, `Skala 1.1 rev1` (`30×110`), `COACH` (`6-31+G`/`3-21G`, `20×50` SL / `12×38` VV10, `STO-3G`), and `PBE0/6-31+G*`.
   - **Frozen-nuclei EA & vibrational gating pilots** (`nqo1-loss/one-electron-pilot/`, `nqo1-loss/vibrational-gating/`): Gas-phase `PBE/6-31+G` vertical electron attachment of oxidized quinones (`AC`, `C4_SMe`, `C7_SMe`, `C4_Me`) and harmonic mode-gating diagnostics on CGA/SQA.

3. **ODE Kinetic & Experimental Design Models (`analysis/nqo1-loss/`):**
   - Linear 10-state ODE model (`model.py`, `test_model.py`, parameter sweeps) and synthetic BIC assay benchmark (`DESIGN_BENCHMARK.md`, `radical-assay/spectrum_fit.py`). `NQO1` appears solely as a rate parameter (`nqo1 = 0.8` vs `0.04`), with **zero quantum chemistry** on the enzyme.

### 1.2 Methodological Strengths Worth Retaining
- **Rigorous self-falsification culture:** Explicit negative-result logging, density-swap diagnostics (`r²SCAN@ROHF`), dual-branch symmetry-breaking probes (`wb_acc`/`wb_don`), and conformer-band auditing prevented three major false conclusions (semilocal HAT barriers, `ascorbate__laca` "barrierless" cutoff, and single-conformer S₄ sign).
- **Reproducible isotope-reweighting utility:** `scripts/reweight_orca_hessian.py` cleanly decouples Hessian generation from H/D isotope substitutions (and documents Eckart failure when `V₁ < kT`).
- **Clear separation of endpoint thermodynamics vs. rates:** Docs consistently refuse to conflate favorable `ΔE` with biological flux or cellular rescue.

### 1.3 Key Flaws, Technical Risks & Bugs

| Category | Specific Defect Verified in Repo | Severity & Impact |
|---|---|---|
| **Stale headline retraction** | *(Historical `4c14a15` — fixed in later commits.)* At `4c14a15`, root [`README.md`](../../../README.md) cited `revDSD = +2.21 kcal/mol` and wrote *"not a new revDSD value"*, contradicting the 112-conformer retraction (`−1.0751` min / `−0.5611` ens) in `conformer-resolved-s4/README.md:3-84`. | **Critical at `4c14a15` (closed):** Readers previously risked quoting a retracted conformer-artifact sign. |
| **UHF spin contamination in DLPNO** | All 6 open-shell logs in `record/raw_benchmark/` have UHF `⟨S²⟩ = 1.238–1.580` (vs `0.750`), shifting `0.114–0.235` between RE and TS; `sq_dlpno.out` has `T1 = 0.02320 > 0.02`; catechol (`TightPNO`) and phenol (`NormalPNO`) use **unmatched** PNO cutoffs. No ROHF-DLPNO-CCSD(T) check exists. | **Critical:** Semicanonical `(T0)` triples inherit massive spin contamination. |
| **Silent `LDA,VWN` fallback** | Early `redox.py` omitted `mf.xc` in PySCF 2.15.1, silently running `LDA,VWN` while labeling results `PBE` (`METHOD_CORRECTION.md:3`). | **Critical:** Corrupted initial ergothioneine screen; mandates logging `mf.xc` programmatically. |
| **Failed 2-water NEB** | In `pathways-and-hessians/README.md:19`, transferring `H19` detached into vacuum (`2.86–5.56 Å`); image-1 `137.7i cm⁻¹` is `87.65%` water `H21`, `fmax = 0.231 eV/Å`. | **Critical:** Unphysical; provides zero barrier or proton-shuttle evidence. |
| **Under-converged basis, grid & spin gates** | `PySCF` pilots run `6-31+G` (no polarization) and `grid 0` (non-invariant forces on `modafinil`: net force `[0.504, −0.273, −0.393] eV/Å`, `fmax = 9.540 eV/Å`, 3 overlap eigenvectors dropped); `COACH` uses `3-21G` (no relativistic ECP for Se!), `20×50` SL / `12×38` VV10 grids, `STO-3G`, and loose `|⟨S²⟩−0.75| ≤ 0.23`. | **High:** Cannot separate electronic chemistry (e.g., `GSH` C4 `+7.73` COACH vs `−32.02` xTB) from basis/grid artifacts. |
| **Pure implicit solvation on hard anions** | Zero explicit `H₂O` in any production DFT run. Causes `−4.96 kcal/mol` CPCM residual on `AscH⁻ + CatH•` (`donor_ranking.md:86-88`) and `~8–10 kcal/mol` sign flip on `HO₂•/O₂•⁻` when dropping diffuse functions (`oxidation_report.md:29-33`). `O₂•⁻` SCF stability analysis **diverged** (`oxidation_report.md:86-89`). | **High:** Invalidates unanchored absolute `ΔG` for `−2` dianions and small ROS anions. |
| **Broken screening & driver bugs** | `run_panel2.py:495-497` (`ts_scan_fallback`) mislabels endpoint-peaked `r²SCAN-3c` scans as "barrierless" (hybrid flipped `ascorbate__laca` `8→10` from `+1.85` to `−1.75`); omits `DefGrid3` in `r2_scan`/`r2_tsS`/`freq_inp`; bypasses `stab_fallback()` on `ts_wb_acc`/`ts_wb_don`; `104 *_dc*.out` crash intentionally in `LEANSCF`; `dlpno_job` misclassifies `0xc0000409` as OOM. | **High:** False-negative TS closures and inconsistent integration grids across stages. |
| **Thermochemistry / std-state / pH gaps** | `1 M` correction (`+1.96 kcal/mol` at 310.15 K) applied only in `panel_summary.md` tables (absent from `run_panel2.py` and all PySCF/xTB/COACH/sulfur panels); `comproportionation.py` uses **harmonic** (not qRRHO) `G−E` despite `48.6–57.9 cm⁻¹` modes; `formic acid/formate` used as proxy instead of physiological buffer; **zero pH 5.5 vesicular runs**. | **Medium–High:** Shifts bimolecular barriers/equilibria by `~2–4 kcal/mol` and obscures pH gating. |
| **Missing raw outputs & archival drift** | Only **12 ORCA `.out`** + **2 `.hess`** files in Git (`monomers/` absent; `comproportionation.py` now falls back to archived summaries on laptops); `conformer-resolved-s4/` omits 111 raw `.out` logs; `Gating_Followup_Input_Kit.zip` lacks `.gbw` seeds. *(Historical `4c14a15` drift in `FINDINGS.md:74` `lac_sq_puck`, `orca-run-ledger` double-count, `reaction_matrix.csv` L41/L47, and `REVIEW_BRIEF.md` was closed by later commits.)* `selenium-followup` is 7/116, `prelim_dft_comparison.csv` is 0/14, `cys_skala` 4/4 exit 137. | **Medium:** Blocks independent replay of unarchived workstation logs. |

### 1.4 Immediate Remediation Checklist (Before Launching New Pathways)
1. **Update stale docs & ledgers *(closed after `4c14a15`)*:** Root `README.md` (retracted S₄ sign), `FINDINGS.md` (`lac_sq_puck = 73.54`), `REVIEW_BRIEF.md`, `reaction_matrix.csv` L41/L47, and `orca-run-ledger/build_ledger.py` (`*.loc.inp` + `AA_tail4` reconciliation) were updated in subsequent commits.
2. **Archive missing provenance:** Commit compressed raw `.out`/`.xyz`/`.hess` metadata (or manifest + checksums) for `monomers/` and `conformer-resolved-s4/`, and remove hardcoded relative path assumptions in `comproportionation.py`.
3. **Retire unsafe DFT defaults in campaign templates:** Ban `PySCF grid 0`, `6-31+G`, `3-21G`, `STO-3G`, `r²SCAN-3c` endpoint-only scan cutoffs, and unverified `mf.xc` defaults. Mandate automated JSON logging of `code_version`, `mf.xc`, `basis`, `grid_level`/`defgrid`, `solvation`, `⟨S²⟩`, `STAB` status, `T1` (if CC), and `1 M` + qRRHO thermochemistry flags.
4. **Close the two open methodological controls (P0):**
   - Run **ROHF-reference `DLPNO-CCSD(T)`** (`TightPNO` matched on both catechol and phenol stacked pairs) to test the `⟨S²⟩ = 1.24–1.58` UHF reference bias.
   - Re-score `catechol__lac` and `catechol__sqa` stopped scans at `ωB97M-V/def2-TZVPPD` (`DEFGRID3`) and rerun `O₂•⁻` with converged SCF stability analysis + explicit `H₂O` shell (no bare CPCM).

---

## Part II — Side-by-Side Coverage Matrix (Investigated vs. Partial/Unvalidated vs. Uninvestigated)

**Status Legend:** **✅ Validated / Investigated** · **⚠️ Partial / Unvalidated / Pilot Only** · **❌ Uninvestigated (0 Calculations)**

### II.A Dopamine → Aminochrome → 5,6-DHI → Neuromelanin & Adducts

| Step / Pathway | Repo Status | Best Existing Repo Evidence (Exact Path) | Literature Benchmark / Key Mechanism | Campaign Gap |
|---|---|---|---|---|
| **DA / DAH⁺ / DOQ / DOQH⁺ monomers** | ⚠️ Partial | `analysis/dopamine-curvature/summary.csv` (`GFN2-xTB/ALPB` Hessians; `LEUCO` 1/4, `AC` 2/4 starts) | `pKₐ₁ ≈ 8.9–9.05` (`–NH₃⁺`), `pKₐ₂ ≈ 10.4–10.6` (`–OH`); `H₃DA⁺` dominates pH 5.5 (`>99.95%`) & 7.4 (`~96.8%`) | No DFT monomer Hessians, no full microscopic `pKₐ` / conformer Boltzmann ensemble |
| **DA catecholate zwitterion / BDE** | ✅ Thermochem | `record/bde_ladder.txt:183` (`ωB97M-V/def2-TZVPPD` BDE `78.73`, BDFE `381.4` incl. `G(H•)`) | Zwitterion disfavored `~0.5–1.5 kcal/mol` vs neutral `H₂DA` in water; gas phase flips | No explicit-water neutral vs zwitterion `ΔG` or `pH 5.5` vs `7.4` curve |
| **Stepwise `DA → DASQ• → DAQ` PCET & `E°'`** | ❌ Uninvestigated | None (`DA`, `DAH⁺`, `DAQH⁺` Pourbaix/PCET absent) | `E°'(pH 7) ≈ +0.53–0.60 V` vs NHE; potential inversion; `pKₐ(DASQH•) ≈ 4.5–4.7` (Salomäki 2018) | Missing full square-scheme `ΔG°`, `E°'`, `pKₐ`, and CPET/SPLET kinetics |
| **Uncatalyzed `DA + ³O₂` autoxidation** | ❌ Uninvestigated | None (only `leuko + ³O₂` HAT thermo in `record/oxidation_report.md:30-31`) | Spin-forbidden `¹DA + ³O₂`; `rate = k[O₂][DA][H⁺]⁻¹` (Herlinger 1995) | Missing BS-singlet / triplet PES & MECP for `HDA⁻ + ³O₂` |
| **ROS / RNS initiation (`O₂•⁻`, `HO₂•`, `H₂O₂`, `ONOO⁻/ONOOH`)** | ⚠️ Partial / ❌ | `oxidation_report.md:29-33,58-61` (`leuko` only; `O₂•⁻` stability diverged; `0` `ONOO⁻`) | `k(DA + •OOH) = 2.23e5 M⁻¹s⁻¹` aq (Iuga 2011); `pKₐ(HO₂•)=4.8`, `pKₐ(ONOOH)=6.8` | Missing `DA + HO₂•/O₂•⁻/H₂O₂/ONOO⁻/ONOOH` barriers & pH 5.5 speciation |
| **Transition-metal catalysis (`Fe³⁺/²⁺`, `Cu²⁺/⁺`, `Mn³⁺/²⁺`)** | ❌ Uninvestigated | `0` calcs (`Mn(III)` prose cite only: `GST_GSH_NAC_NACET.md:31`) | `Fe³⁺` LMCT (El-Ayaan 1997; Sun 2016/2018), `Cu²⁺+Cl⁻` (Pham & Waite 2014), `Mn³⁺` (Segura-Aguilar 1989); Umek 2022 (`Mn²⁺` non-catalyst!) | **Completely open:** both ISET oxidation & metal-assisted cyclization |
| **DOQ intramolecular 5-*exo*-trig cyclization (Step 1)** | ⚠️ Unvalidated | `closure_validation.json` (xTB `89.48i cm⁻¹`; **both descents hit 1,800 steps**; `ωB97M-V` SP `fmax=1.508 eV/Å`) | Formally Baldwin-favored **`5-exo-trig`** (not `5-endo-trig`); `k ≈ 0.15 s⁻¹` (`t₁/₂ ≈ 4.7 s`); Umek 2018 `ΔG‡ = 21.0 kcal/mol` | Missing DFT-optimized saddle, IRC, and pH 5.5 `DAQH⁺` comparison |
| **Cyclization Step 2: water/buffer proton relay → leukaminochrome** | ⚠️ Failed | `pathways-and-hessians/README.md:19` (2-water NEB failed: `H19` detached `2.86–5.56 Å`) | Explicit `2–3 H₂O` wire & physiological `HPO₄²⁻`/`HCO₃⁻` bifunctional relays essential | Missing converged water-chain & buffer general acid–base TS + `55.5 M` std state |
| **Leukaminochrome → Aminochrome (`LEUCO + DAQ` vs `³O₂`)** | ⚠️ Endpoint only | `LEUCO + DOQ → AC + DA`: `−17.18` `ωB97M-V/SVP` on xTB; `leuko + ³O₂`: `+10.7/+9.0` (triplet only) | Cross-redox analog `k₃ ≈ 5.3 × 10⁶ M⁻¹ s⁻¹` (Land, Ramsden & Riley) | Missing `LEUCO + DAQ` TS / Marcus `λ` and BS-singlet `leuko + ³O₂` |
| **Aminochrome tautomerism (keto-imine vs QM vs zwitterion)** | ⚠️ *o*-Q only | `AC` `C₈H₇NO₂` canonical *o*-quinone only (`bde_ladder.txt`, `one-electron-pilot/`) | Strong vinylogous-amide zwitterion polarization stabilizes AC; QM links to 5,6-DHI | Missing relative `ΔG` of quinone-methide & zwitterion microstates in water |
| **Aminochrome → 5,6-DHI → Indole-5,6-quinone → Neuromelanin** | ❌ Uninvestigated | `0` calcs (prose only in `STERICS_SCREEN.md:11`, `vibrational-gating/follow-up/README.md:22`) | Rate-limiting `k ≈ 0.06 min⁻¹` (`~150×` slower than cyclization); QM `~+6 kcal/mol` above 5,6-DHI (Pezzella 2009) | **Completely open:** water/buffer/metal C3–H rearrangement TS & `IQ` polymerization |
| **Thiol trapping (`Cys`, `GSH`, `NAC`, `NACET`) & Protein adducts** | ⚠️ Partial / ❌ | `thiol-reduction-vs-trapping/`: xTB 14/14, **`prelim_dft` 0/14**; `COACH/3-21G` C4 AC (`GSH` `+7.73` vs xTB `−32.02`!); `NACET` `0` calcs | `Cys` `~2,100×` & `GSH` `~1,400×` faster than cyclization at DAQ. **Native human α-synuclein lacks Cys!** (`IQ` modifies Lys/Met/non-covalent, Bisaglia 2007) | Missing DFT regioselectivity (`C5` vs `C2/C6`, `C4` vs `C7`), `RS⁻` `pKₐ` weighting, Parkin/DJ-1 Cys vs WT α-synuclein Lys/Met models |

### II.B Semiquinone (`DASQ•⁻`/`DASQH•` & `AC•⁻`) Redox Cycling vs. Detoxification

| Pathway / Detox Channel | Repo Status | Best Existing Repo Evidence (Exact Path) | Literature Benchmark / Key Mechanism | Campaign Gap |
|---|---|---|---|---|
| **Toxic `SQ•⁻ + ³O₂ → Q + O₂•⁻` Marcus ET** | ❌ Uninvestigated | `0` Marcus `λ`/`H_ab` runs (only fixed-geom EA in `one-electron-pilot/`) | Spin-allowed doublet PES; `λ(O₂/O₂•⁻) ≈ 1.97 eV`; `O₂(1 M)/O₂•⁻ = −0.16 to −0.18 V` vs `O₂(g,1 atm) = −0.33 V`; `k(o-SQ•⁻ + O₂) < 10⁵ M⁻¹s⁻¹` | Missing `E°'₇(AC/AC•⁻)` vs `(DAQ/DASQ•⁻)`, 4-point `λ`, & `k_ET` comparison |
| **Disproportionation / Comproportionation (`2 SQ• ↔ Q + HQ`)** | ⚠️ Thermo only | `comproportionation.py`, `record/comproportionation.md` (`ωB97M-V/TZVPPD`: `+3.24` neutral, `+1.50` pH 7.4; harmonic `G−E`) | Strongly exergonic disproportionation (`ΔG°' ≈ −9 to −14 kcal/mol`, `2k ≈ 10⁶–10⁹ M⁻¹s⁻¹`), outcompeted at low `[SQ•⁻]` | Missing barrier, qRRHO thermochemistry, `DASQ•` comproportionation, & CC check |
| **Ascorbate (`AscH⁻`) repair** | ⚠️ Model only | `ascorbate__sqa` (`−2`, no N) & `ascorbate__daz` (`−1`) validated at `r²SCAN-3c`; `ascorbate__laca` (`−2`) 3-pt rescore only; **neutral `AscH⁻ + lac_sq•` (`−1`) has NO TS** | Primary cytosolic repair (`E°'₇ = +0.282 V`, `k ~ 10⁵ M⁻¹s⁻¹`), outcompeting `O₂` `~50–500×` normoxically | Missing validated hybrid TS + IRC + Hessian for physiological `AscH⁻ + lac_sq•` (`−1`) |
| **Glutathione (`GSH/GS⁻`) 1e⁻ repair & `GS•` radical sink** | ⚠️ Endpoint only | `COACH/3-21G` `GSH`/`GSSH` HAT endpoints (`−12.38`/`−7.38` vs `DA_SQ`/`lac_sq`); **no `GS• + GS⁻ → GSSG•⁻` or `GSSG•⁻ + O₂`** | `E°'₇(GS•/GSH) = +0.92 V` (`+9 kcal/mol` uphill!); `GS• + GS⁻ → GSSG•⁻` (`−1.5 V`) + `O₂` (`1.6e8 M⁻¹s⁻¹`) pro-oxidant sink | Missing TS & full DFT Winterbourn/Wardman radical-sink verification |
| **Ergothioneine (`EGT`) repair** | ⚠️ Endpoint only | `PBE0/6-31+G*` (`+4.51` `DA_SQ`, `+12.21` `lac_sq`) & `COACH/6-31+G` (`+10.79`/`+17.04`) after fixing `LDA,VWN` bug | **Revised 2026 `E°' = +0.45 ± 0.02 V`** (Cao, Hondal & Geiger 2026; legacy `−0.06 V` wrong!) | Needs `ωB97M-V/def2-TZVPPD` + explicit `H₂O` anchor against `+0.45 V` + TS/metal-chelation check |
| **Trolox** | ⚠️ Endpoint only | `PySCF PBE/6-31+G` grid 0 (`−9.06` DA, `+0.11` leuko) | `E°'₇ = +0.48 V` (regenerable by `AscH⁻`) | Needs polarized hybrid TS + proper `ΔG` (1 M, pH 7.4) |
| **`BH₄`, `UrateH⁻`, `Melatonin`, `Edaravone`** | ❌ Uninvestigated | `0` calcs (note: regex hits on `BH4`/`urate` were base64/English words) | `BH₄` (`+0.27 V`), `Edaravone⁻` (`pKₐ ~ 7.0`), `UrateH⁻` (`+0.59 V`), `Melatonin` (`+0.95 V`, upstream radical sink only) | **Completely open:** zero DFT benchmarks in repo |
| **NQO1 (DT-diaphorase) obligate 2e⁻ `FADH₂` hydride transfer** | ❌ Uninvestigated | ODE parameter only (`analysis/nqo1-loss/model.py`); `0` QM calcs | `LFH⁻/LFH₂` + `Tyr128'`/`His161` active site (Li 1995; Faig 2000); avoids `SQ•⁻` | **Completely open:** RKS `H⁻` vs UKS/BS(1,1) `SET` cluster comparison |
| **GSTM2-2 active-site catalysis & authentic `4-S-GS-LEUCO` redox** | ❌ Uninvestigated | Proposed in `FOLLOW_UP_PLAN.md`/`STERICS_SCREEN.md`; only `C4_SMe` **oxidized quinone** gas EA (`+0.055 eV`) | `4-S-glutathionyl-5,6-dihydroxyindoline` resists `O₂`/`H₂O₂`/`O₂•⁻` (Baez 1997; Dagnino-Subiabre 2000) | Missing authentic reduced conjugate `E°'₇`/`O₂` Marcus ET + GSTM2-2 Tyr-catalyzed TS |
| **COMT *O*-methylation (`SAM / Mg²⁺`)** | ❌ Uninvestigated | `0` calcs | `DA → 3-MT`; QM/MM `ΔG‡ ≈ 21–22` vs exp `18–19 kcal/mol`; QM `Mg²⁺` mandatory (Patra & Kulik 2016) | **Completely open:** active-site cluster + `E°'₇`/`BDE` shift `DA → 3-MT` |
| **SOD thermodynamic pulling & `SQ•⁻ + O₂•⁻` coupling** | ❌ Uninvestigated | `0` calcs | `k_SOD ≈ 2 × 10⁹ M⁻¹s⁻¹` pulls `SQ•⁻ + O₂`; `SQ• + O₂•⁻` branches ET vs C–O hydroperoxide (`6-OHDA`-like) | **Completely open:** BS(1,1) singlet vs triplet C–O coupling vs ET |
| **VMAT2 acidic vesicular (`pH 5.5`) suppression** | ❌ Uninvestigated | `0` calcs at pH 5.5 | `ΔpH = −1.9` cuts `[DA⁻]` & `[–NH₂]` **`~79×`**, boosts `DASQH•` `0.2% → ~14%` & `HO₂•` `~60×` | **Completely open:** systematic `pH 5.5` vs `6.5` vs `7.4` energy profiles |
| **Sulfur / polysulfide / selenium follow-ups (repo-specific)** | ⚠️ Incomplete | `sulfur-donor-panel/` (460 files): `conformer-resolved-s4` revDSD done; `selenium-followup` **7/116**; `double-ended-h-transfer` **0/6**; `modafinil` failed; `allyl_saddles` 3/4 failed | Radical handoff (`H₂S₄`, `CysSSH`, `S₈`) ≠ chain termination; conformer sensitivity critical | Finish `SecH`/Se relativistic ECPs (`def2-TZVPD` + ECP), IRC on `compressed_allylSSH_DA_SQ`, retire `6-31+G` grid 0 |

---

## Part III — Diverse Uninvestigated DFT Pathway Proposals (Flow-of-Options / Quality-Diversity Framework)

**Frame:** Select a maximally informative, non-redundant portfolio of uninvestigated DFT pathways that closes the core mechanistic gaps across both the dopamine → aminochrome cascade and semiquinone redox-cycling/detoxification without repeating `dopamine-redox-chemistry`'s low-basis/unanchored pilot errors.

**Behavior Axes (3 genuine niches):**
1. **Chemical Regime:** `Aminochrome Cascade (AC)` vs `Semiquinone Detox / Redox Cycling (SQ)`
2. **Mechanistic Class:** `Inner-sphere TS / Proton-Shuttle (IS)` vs `Outer-sphere Marcus ET / PCET (OS)` vs `Metal / Active-site Catalysis (MC)`
3. **Computational Tractability:** `Minimal Small-Molecule SMD + Microsolvation (SM)` vs `Cluster / QM Active-Site Model (CL)`

### 3.1 Quality-Diversity Option Grid (8 Distinct Elites Across Both Domains)

- **`P1 [AC | IS | SM]`** — **Full DFT DOQ 5-*exo*-trig cyclization & explicit `3H₂O` / `HPO₄²⁻` / `HCO₃⁻` proton-relay TS → leukaminochrome**; *wins* by directly replacing the broken xTB TS and detached-H19 2-water NEB at modest cost; *trade-off:* cluster-continuum `1 M → 55.5 M` water entropy bookkeeping is delicate.
- **`P2 [AC | IS | SM]`** — **Aminochrome → 5,6-DHI quinone-methide rearrangement (+ Cys-free WT α-synuclein Lys/Met `IQ` adduct branch)**; *wins* by targeting the true rate-limiting downstream bottleneck (`k ≈ 0.06 min⁻¹`, `0` repo calcs) and avoiding the Cys-α-synuclein error; *trade-off:* multiple competing proton-shuttle regioisomers (`C3`/`C2`).
- **`P3 [AC | MC | CL]`** — **Transition-metal inner-sphere `DA` oxidation & `DAQ` cyclization (`Fe³⁺/²⁺`, `Cu²⁺/⁺ + Cl⁻`, `Mn³⁺/²⁺`, `Mn²⁺` negative control)**; *wins* by capturing the dominant physiological bypass of the spin-forbidden `³O₂` gate; *trade-off:* spin-state splitting, BS/Yamaguchi projection, and 3d functional sensitivity.
- **`P4 [AC | OS | SM]`** — **Spin-resolved `HDA⁻ + ³O₂` initiation, `HO₂•/ONOOH` ROS/RNS branching, & `LEUCO + DAQ → AC + DA` cross-redox Marcus ET (pH 5.5 vs 7.4)**; *wins* by closing the initiation and cross-oxidation kinetic loops with explicit pH-dependent speciation; *trade-off:* requires BS/MECP spin-crossing analysis for `³O₂` and careful `ONOOH` multireference check.
- **`P5 [SQ | OS | SM]`** — **Toxic redox cycling `DASQ•⁻`/`DASQ_zw` & `AC•⁻` + `³O₂ → Q + O₂•⁻` Marcus 4-point outer-sphere ET (+ isodesmic `E°'₇`/`pKₐ` ladder & `4-SMe-LEUCO` stability check)**; *wins* by directly answering whether `AC•⁻` is a far stronger `O₂•⁻` generator than `DASQ•⁻` using clean doublet-surface theory; *trade-off:* `λ_out` for `O₂/O₂•⁻` (`~1.97 eV`) demands explicit `H₂O` shell + dielectric checks.
- **`P6 [SQ | IS | SM]`** — **Physiological non-enzymatic repair hierarchy: neutral `AscH⁻ + lac_sq•` (`−1`) validated TS + `BH₄`, `Edaravone⁻`, `EGT` (2026 `+0.45 V`), `UrateH⁻`, & `GSH → GSSG•⁻` pro-oxidant sink**; *wins* by replacing unvalidated `−2` scans and unanchored pilots with an apples-to-apples barrier ranking vs `O₂`; *trade-off:* large tunneling/corner-cutting sensitivity across diverse H-donors.
- **`P7 [SQ | IS | SM]`** — **`SQ• + O₂•⁻` branching: outer-sphere ET (`Q + H₂O₂`) vs inner-sphere C–O hydroperoxide coupling (`6-OHDA`-like precursor)**; *wins* by testing a completely untouched radical-radical toxicity bifurcation at small-molecule cost; *trade-off:* biradical `BS(1,1)` singlet vs triplet crossing requires careful spin projection and solvation of dianions.
- **`P8 [SQ | MC | CL]`** — **NQO1 (DT-diaphorase) active-site cluster: `LFH⁻/LFH₂ + Tyr128'/His161` obligate 2e⁻ `H⁻` transfer vs. stepwise `SET` (`DAQ` vs. `AC`)**; *wins* as a flagship original enzymatic calculation explaining why NQO1 prevents `SQ•⁻` leakage (no published `DAQ`-vs-`AC` DFT barrier); *trade-off:* highest compute cost (`~80–120` atoms, constrained PDB geometry, `ε = 4–10`).

### 3.2 Stepping Stones (2 Kept Explicitly)
- **`S1 [SQ | MC | CL]` — `COMT` (`Mg²⁺/SAM`) QM Active-Site Cluster (`DA → 3-MT`)**: Looks tangential to `SQ•⁻` repair right now, *but* establishes validated `Mg²⁺`-catecholate charge-transfer protocol and quantifies the `E°'₇`/`BDE` "firewall" gained by *O*-methylation (Patra & Kulik 2016 benchmark: `ΔG‡ ≈ 21–22` vs `18–19 kcal/mol`).
- **`S2 [SQ | MC | CL]` — `GSTM2-2` Authentic `4-S-Glutathionyl-5,6-dihydroxyindoline` Conjugation & Redox-Inertness**: Full `GSH` (not `C4_SMe`) is expensive and conformationally messy, *but* directly tests the experimental `NQO1`-knockout bypass proposed in `FOLLOW_UP_PLAN.md` (Baez 1997; Dagnino-Subiabre 2000).

### 3.3 Detailed Technical Specifications for Every Proposed Pathway

> **Universal Notation & Spin Verification:** Every reaction below was verified programmatically for exact atom conservation (`C, H, N, O, S, P, Cl, Fe, Cu, Mn, Mg`), total charge conservation, and valid spin multiplicity parity (`2S+1` vs electron count). Subscripts denote `(charge, 2S+1)`.
> - `DAH⁺` = `C₈H₁₂NO₂` `(+1, 1)`; `DA` (`H₂DA`) = `C₈H₁₁NO₂` `(0, 1)`; `HDA⁻` = `C₈H₁₀NO₂` `(−1, 1)`; `cat²⁻–NH₃⁺` = `C₈H₁₀NO₂` `(−1, 1)`
> - `DASQH•⁺` = `C₈H₁₁NO₂•⁺` `(+1, 2)`; `DASQ_zw` (`O⁻,O•,NH₃⁺`) & `DASQH•` (`OH,O•,NH₂`) = `C₈H₁₀NO₂•` `(0, 2)`; `DASQ•⁻` (`O⁻,O•,NH₂`) = `C₈H₉NO₂•⁻` `(−1, 2)`
> - `DAQH⁺` = `C₈H₁₀NO₂⁺` `(+1, 1)`; `DAQ` = `C₈H₉NO₂` `(0, 1)`; `ZWIT` = `C₈H₉NO₂` `(0, 1)`; `LEUCO` = `C₈H₉NO₂` `(0, 1)`
> - `AC` = `C₈H₇NO₂` `(0, 1)`; `AC•⁻` (≡ `lac_sqa•⁻`) = `C₈H₇NO₂•⁻` `(−1, 2)`; `lac_sq•` = `C₈H₈NO₂•` `(0, 2)`; `5,6-DHI` = `C₈H₇NO₂` `(0, 1)`; `IQ` = `C₈H₅NO₂` `(0, 1)`

---

#### `P1 [AC | IS | SM]` — Full DFT DOQ 5-*exo*-trig Cyclization & Explicit Water/Buffer Proton-Relay TS

- **Balanced Equations (pH 7.4 vs. pH 5.5 pre-equilibrium + proton relays):**
  - *(P1a — Buffer-assisted amine deprotonation)*
    $$\mathrm{DAQH}^+_{(\mathrm{C_8H_{10}NO_2},\,+1,\,1)} + \mathrm{HPO_4^{2-}}_{(−2,\,1)} \rightleftharpoons \mathrm{DAQ}_{(\mathrm{C_8H_9NO_2},\,0,\,1)} + \mathrm{H_2PO_4^-}_{(−1,\,1)}$$
  - *(P1b — `3H₂O` Grotthuss wire)*
    $$\mathrm{DAQ}_{(0,\,1)} + 3\,\mathrm{H_2O}_{(0,\,1)} \xrightarrow{\text{5-exo-trig}} \mathrm{ZWIT}_{(0,\,1)} + 3\,\mathrm{H_2O}_{(0,\,1)} \xrightarrow{\text{relay TS}} \mathrm{LEUCO}_{(0,\,1)} + 3\,\mathrm{H_2O}_{(0,\,1)}$$
  - *(P1c — Phosphate bifunctional general base/acid relay)*
    $$\mathrm{DAQ}_{(0,\,1)} + \mathrm{HPO_4^{2-}}_{(−2,\,1)} \xrightarrow{\text{TS}} \mathrm{ZWIT}\!\cdots\!\mathrm{HPO_4^{2-}} \xrightarrow{\text{TS}} \mathrm{LEUCO}_{(0,\,1)} + \mathrm{HPO_4^{2-}}_{(−2,\,1)}$$
  - *(P1d — Bicarbonate relay; `HCO₃⁻ ≈ 24 mM` cytosolic)*
    $$\mathrm{DAQ}_{(0,\,1)} + \mathrm{HCO_3^-}_{(−1,\,1)} \xrightarrow{\text{TS}} \mathrm{LEUCO}_{(0,\,1)} + \mathrm{HCO_3^-}_{(−1,\,1)}$$
- **Why Critical & Absent in Repo:** Replaces the unvalidated `GFN2-xTB` TS (`89.48i cm⁻¹`; both descents hit 1,800 steps in `analysis/dopamine-cyclization/mode-gallery/closure_validation.json:51,70`), unoptimized `ωB97M-V` SP (`fmax = 1.508 eV/Å`), and **failed 2-water NEB** (`H19` detached `2.86–5.56 Å` in `pathways-and-hessians/README.md:19`). Repo regex shows `0` files containing `HPO4`, `HCO3`, or `bicarbonate`. Benchmarks directly against Umek (2018) `ΔG‡ = 21.0 kcal/mol` (`OH⁻` cost `11.3` + amine deprotonation `2.96`) and `k_cycl ≈ 0.15 s⁻¹`.
- **Recommended DFT Protocol (ORCA 6.1.1):** Optimize/Freq with `M06-2X/def2-SVPD` (or `ωB97X-D4/def2-SVPD`) `DEFGRID3 TightSCF SMD(Water)`; refine SPs with `ωB97M-V/def2-TZVPPD` `DEFGRID3 SMD(Water)`. Perform **strict NEB-TS → OptTS → Freq (1 imag mode confirmed along C–N or O–H–O wire) → full forward/reverse IRC** (not ±0.25 Å downhill!). Apply qRRHO (`<100 cm⁻¹`), `1 atm → 1 M` (`+1.89 kcal/mol` at 298.15 K / `+1.96` at 310.15 K), and `1 M → 55.5 M` (`−2.38 kcal/mol` at 298.15 K per bulk `H₂O`). Separate `ΔG‡_int` from `ΔG_deprot(pH)` to compare **pH 5.5 vs 7.4**.
- **Key Pitfalls:** Zwitterion (`ZWIT`) collapses or distorts without ≥2–3 explicit `H₂O` stabilizing `–N⁺H₂–` and `–O⁻`; dianion `HPO₄²⁻` requires diffuse functions (`def2-TZVPPD`) + explicit first-shell waters or cluster-continuum calibration; avoid over-penalizing `3H₂O` entropy by benchmarking against `n = 2` vs `n = 3` and explicit-`OH⁻` (Umek 2018).

---

#### `P2 [AC | IS | SM]` — Aminochrome → 5,6-DHI Quinone-Methide Rearrangement (+ WT α-Synuclein Lys/Met `IQ` Branch)

- **Balanced Equations:**
  - *(P2a — Water-shuttle rearrangement)*
    $$\mathrm{AC}_{(\mathrm{C_8H_7NO_2},\,0,\,1)} + 2\,\mathrm{H_2O}_{(0,\,1)} \xrightarrow{\text{TS}} \mathrm{AC\_QM}_{(0,\,1)} + 2\,\mathrm{H_2O}_{(0,\,1)} \xrightarrow{\text{TS}} \mathrm{5,6\text{-}DHI}_{(\mathrm{C_8H_7NO_2},\,0,\,1)} + 2\,\mathrm{H_2O}_{(0,\,1)}$$
  - *(P2b — Phosphate-catalyzed C3–H → O relay)*
    $$\mathrm{AC}_{(0,\,1)} + \mathrm{HPO_4^{2-}}_{(−2,\,1)} \xrightarrow{\text{TS}} \mathrm{AC\_QM}\!\cdots\!\mathrm{HPO_4^{2-}} \xrightarrow{\text{TS}} \mathrm{5,6\text{-}DHI}_{(0,\,1)} + \mathrm{HPO_4^{2-}}_{(−2,\,1)}$$
  - *(P2c — WT α-synuclein **Lys** surrogate [`MeNH₂`] 1,4-Michael addition to `IQ`, yielding reduced catechol adduct `4-NHMe-5,6-DHI`)*
    $$\mathrm{IQ}_{(\mathrm{C_8H_5NO_2},\,0,\,1)} + \mathrm{CH_3NH_2}_{(\mathrm{CH_5N},\,0,\,1)} \xrightarrow{\text{TS}} 4\text{-}\mathrm{NHCH_3\text{-}5,6\text{-}DHI}_{(\mathrm{C_9H_{10}N_2O_2},\,0,\,1)}$$
  - *(P2d — WT α-synuclein **Met** surrogate [`Me₂S`] sulfonium check, proton-assisted)*
    $$\mathrm{IQ}_{(0,\,1)} + (\mathrm{CH_3})_2\mathrm{S}_{(\mathrm{C_2H_6S},\,0,\,1)} + \mathrm{H}^+_{(+1,\,1)} \rightleftharpoons [\mathrm{IQ\text{-}S(CH_3)_2}]^+_{(\mathrm{C_{10}H_{12}NO_2S},\,+1,\,1)}$$
- **Why Critical & Absent in Repo:** **Zero calculations** exist in `dopamine-redox-chemistry/` (`0` hits for `DHI`, `synuclein`; `5,6-dihydroxyindole` and `indole-5,6-quinone` appear once each in prose). Explains **why aminochrome accumulates transiently** (`k_rearr ≈ 0.06 min⁻¹`, `~150×` slower than DAQ cyclization; Bisaglia 2007). **Crucial biological accuracy rule:** native human α-synuclein contains **NO cysteine residues** — model WT α-synuclein adducts with Lys (`MeNH₂`) / Met (`Me₂S`) / His (`4-MeIm`) + `IQ` (reserve Cys/`MeS⁻` for Parkin, DJ-1, UCH-L1, DAT, TH).
- **Recommended DFT Protocol:** Same `ωB97M-V/def2-TZVPPD // M06-2X/def2-SVPD` `SMD(Water) DEFGRID3` inner-sphere TS + IRC workflow as `P1`; compare relative aqueous `ΔG` of canonical *o*-quinone `AC`, vinylogous-amide zwitterion, exocyclic `C3=C3a` quinone-methide (`AC_QM`), and `5,6-DHI` (benchmark: QM `~+6 kcal/mol` above `5,6-DHI`, Pezzella 2009). Include TD-DFT check (optional) if assigning transient QM visible absorption.
- **Key Pitfalls:** Unassisted intramolecular `C3–H → O` 1,3-shift gives unphysically huge barriers (`>50 kcal/mol`); test both `C3` and `C2` deprotonation pathways; for `P2c/P2d`, distinguish **kinetic adduct barrier** vs thermodynamic stability across `C4/C7/C2` sites and apply `pKₐ` correction for `MeNH₃⁺ → MeNH₂` (`pKₐ ≈ 10.6`) at pH 7.4!

---

#### `P3 [AC | MC | CL]` — Transition-Metal Inner-Sphere Catechol Oxidation & Metal-Assisted `DAQ` Cyclization

- **Balanced Equations (Bidentate `cat²⁻–NH₃⁺` = `C₈H₁₀NO₂⁻` ligand; physiological `-NH₃⁺` protonation):**
  - *(P3a — `Fe³⁺/Fe²⁺` inner-sphere LMCT / ISET; `Fe³⁺` `d⁵` HS `S=5/2` → `Fe²⁺` `d⁶` `S=2` + `DASQ_zw` `S=1/2`)*
    $$[\mathrm{Fe^{3+}(cat^{2-}\text{-}NH_3^+)(H_2O)_4}]^{2+}_{(\mathrm{FeC_8H_{18}NO_6},\,+2,\,6)} \xrightarrow{\text{ISET}} [\mathrm{Fe^{2+}(DASQ\_zw)(H_2O)_4}]^{2+}_{(\mathrm{FeC_8H_{18}NO_6},\,+2,\,\text{BS }4\text{ vs }6)}$$
  - *(P3b — `Cu²⁺/Cu⁺` inner-sphere ISET with physiological `Cl⁻` [Pham & Waite 2014])*
    $$[\mathrm{Cu^{2+}(cat^{2-}\text{-}NH_3^+)(H_2O)_2Cl}]^0_{(\mathrm{CuClC_8H_{14}NO_4},\,0,\,2)} \xrightarrow{\text{ISET}} [\mathrm{Cu^+(DASQ\_zw)(H_2O)_2Cl}]^0_{(\mathrm{CuClC_8H_{14}NO_4},\,0,\,2)}$$
  - *(P3c — `Mn³⁺/Mn²⁺` `O₂`-independent initiation; `Mn³⁺` `d⁴` JT-distorted `S=2` → `Mn²⁺` `d⁵` `S=5/2` + `DASQ_zw` `S=1/2`)*
    $$[\mathrm{Mn^{3+}(cat^{2-}\text{-}NH_3^+)(H_2O)_4}]^{2+}_{(\mathrm{MnC_8H_{18}NO_6},\,+2,\,5)} \xrightarrow{\text{ISET}} [\mathrm{Mn^{2+}(DASQ\_zw)(H_2O)_4}]^{2+}_{(\mathrm{MnC_8H_{18}NO_6},\,+2,\,\text{BS }5\text{ vs }7)}$$
  - *(P3d / P3e — Metal-assisted `DAQ` cyclization & **`Mn²⁺` negative control** [Umek 2022])*
    $$[\mathrm{Fe^{3+}(DAQ)(H_2O)_4}]^{3+}_{(\mathrm{FeC_8H_{17}NO_6},\,+3,\,6)} \xrightarrow{\text{TS}} [\mathrm{Fe^{3+}(ZWIT/LEUCO\_taut)(H_2O)_4}]^{3+}_{(+3,\,6)}$$
    $$[\mathrm{Mn^{2+}(DAQ)(H_2O)_4}]^{2+}_{(\mathrm{MnC_8H_{17}NO_6},\,+2,\,6)} \xrightarrow{\text{control}} [\mathrm{Mn^{2+}(ZWIT/LEUCO\_taut)(H_2O)_4}]^{2+}_{(+2,\,6)}$$
- **Why Critical & Absent in Repo:** **Zero calculations** in `dopamine-redox-chemistry/` (`0` hits for `Fe3+`, `Cu2+`, `Mn3+`; only prose mention of `Mn(III)` in `GST_GSH_NAC_NACET.md:31`). Directly resolves the physiological gate that makes dopamine oxidation fast in vivo (El-Ayaan 1997; Sun 2016/2018; Pham & Waite 2014; Segura-Aguilar & Lind 1989) and reproduces Umek's (2022) striking finding that `Mn²⁺` alone fails to catalyze `DAQ` cyclization.
- **Recommended DFT Protocol (ORCA 6.1.1):** **Do NOT use `M06-2X` or `ωB97M-V` alone for 3d metals** (high exact exchange skews spin-state splittings; Umek 2022 switched from `M06-2X` to `M06`). Optimize with **`TPSSh-D3BJ` / `r²SCAN-3c`** + **`M06/def2-TZVPP SMD(Water)`** and cross-check spin-state gaps with **`PBE0-D3BJ/def2-TZVPPD`**. Explicitly compute **broken-symmetry (`FlipSpin`)** antiferromagnetic states (`[Fe²⁺(↓)–DASQ•(↑)]` quartet `BS` vs ferromagnetic sextet; `[Mn²⁺–DASQ•]` quintet `BS` vs septet) and apply **Yamaguchi spin projection**. Track Löwdin/NBO spin density migration (`M(3d) ↔ O(2p)`).
- **Key Pitfalls:** Self-interaction error falsely delocalizes `d`-electrons onto catechol ligands in pure GGAs (producing spurious fractional oxidation states); Jahn–Teller distortion in `Mn³⁺` (`d⁴`) and `Cu²⁺` (`d⁹`); explicit `H₂O` coordination number (`4` vs `5` vs `6` + `Cl⁻` for `Cu`!) changes `E°` drastically; avoid unphysical bare `+3` ions without first-shell waters.

---

#### `P4 [AC | OS | SM]` — Spin-Resolved `HDA⁻ + ³O₂` Initiation, `HO₂•/ONOOH` Branching & `LEUCO + DAQ` Cross-Redox Marcus ET

- **Balanced Equations (pH 7.4 vs. vesicular pH 5.5 speciation):**
  - *(P4a — Uncatalyzed autoxidation rate-determining step [Herlinger 1995: `rate = k[O₂][DA][H⁺]⁻¹`])*
    $$\mathrm{HDA^-}_{(\mathrm{C_8H_{10}NO_2},\,−1,\,1)} + {}^{3}\mathrm{O_2}_{(0,\,3)} \xrightarrow{\text{ET / BS-MECP}} \mathrm{DASQH}^{\bullet}_{(\mathrm{C_8H_{10}NO_2},\,0,\,2)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)}$$
  - *(P4b — Hydroperoxyl `HO₂•` initiation; fraction jumps **~60×** at vesicular pH 5.5 vs 7.4! [Iuga 2011])*
    $$\mathrm{DAH^+}_{(\mathrm{C_8H_{12}NO_2},\,+1,\,1)} + \mathrm{HO_2^{\bullet}}_{(0,\,2)} \xrightarrow{\text{HAT/CPET}} \mathrm{DASQH^{\bullet +}}_{(\mathrm{C_8H_{11}NO_2},\,+1,\,2)} + \mathrm{H_2O_2}_{(0,\,1)}$$
  - *(P4c / P4d — Peroxynitrite `ONOOH` [`pKₐ ≈ 6.8`: ~20% at pH 7.4, ~95% at pH 5.5!])*
    $$\mathrm{DAH^+}_{(+1,\,1)} + \mathrm{ONOOH}_{(\mathrm{HNO_3},\,0,\,1)} \longrightarrow \mathrm{DASQH^{\bullet +}}_{(+1,\,2)} + \mathrm{NO_2^{\bullet}}_{(0,\,2)} + \mathrm{H_2O}_{(0,\,1)}$$
    $$\mathrm{HDA^-}_{(−1,\,1)} + \mathrm{ONOOH}_{(0,\,1)} \longrightarrow \mathrm{DASQH^{\bullet}}_{(0,\,2)} + \mathrm{NO_2^{\bullet}}_{(0,\,2)} + \mathrm{OH^-}_{(−1,\,1)}$$
  - *(P4e / P4f — Cross-redox exchange [analog `k₃ ≈ 5.3 × 10⁶ M⁻¹ s⁻¹`])*
    $$\mathrm{LEUCO}_{(0,\,1)} + \mathrm{DAQ}_{(0,\,1)} \xrightarrow{\text{Marcus ET/PCET}} \mathrm{AC}_{(0,\,1)} + \mathrm{DA}_{(0,\,1)}$$
    $$\mathrm{LEUCO}_{(0,\,1)} + \mathrm{DAQH^+}_{(+1,\,1)} \xrightarrow{\text{pH 5.5–7.4}} \mathrm{AC}_{(0,\,1)} + \mathrm{DAH^+}_{(+1,\,1)}$$
- **Why Critical & Absent in Repo:** Repo has **zero** `DA + ³O₂`, **zero** `ONOO⁻/ONOOH`, **zero** `DA + HO₂•` kinetics, **zero** BS-singlet pairing on `leuko + ³O₂` (`record/oxidation_report.md:80-82`), and **only an endpoint SP** (`−17.18 kcal/mol`) for `LEUCO + DOQ → AC + DA`. Couples directly to `VMAT2` pH 5.5 vs cytosolic pH 7.4 speciation (`79×` drop in `[HDA⁻]` and `[–NH₂]`).
- **Recommended DFT Protocol:** `ωB97M-V/def2-TZVPPD // ωB97X-D4/def2-SVPD` `DEFGRID3 SMD(Water)` + explicit `2–3 H₂O` shell around `O₂•⁻`/`OH⁻`. Use **BS(1,1) singlet vs triplet (`S=1`) scans + MECP** (ORCA `%mecp`) for `P4a`, **4-point Nelsen Marcus `λ_in` + CPCM/SMD `λ_out` + `ΔG°`** (and CDFT `H_ab` if available) for `P4e/P4f`, and **validated TS + IRC + Eckart tunneling** for `P4b` (`k` benchmark: `2.23 × 10⁵ M⁻¹ s⁻¹` aq, Iuga 2011).
- **Key Pitfalls:** **`O₂(g, 1 atm)` vs `O₂(aq, 1 M)` standard-state trap** (`+0.17 V` / `~3.9 kcal/mol` shift; see `P5`); `ONOOH` O–O homolysis carries strong multireference diradical character — benchmark with `BS-DFT` and `CASSCF`/CASPT2 or `DLPNO-CCSD(T)` sanity check; do **not** run bare CPCM on `O₂•⁻` without SCF stability verification (`oxidation_report.md:86-89`).

---

#### `P5 [SQ | OS | SM]` — Toxic Redox Cycling: `DASQ•⁻`/`DASQ_zw` & `AC•⁻` + `³O₂` Marcus Outer-Sphere ET & Redox Ladder

- **Balanced Equations (Spin-allowed on total doublet `S = 1/2` surface!):**
  - *(P5a — Minority free-amine `DASQ•⁻` + `³O₂`)*
    $$\mathrm{DASQ^{\bullet -}}_{(\mathrm{C_8H_9NO_2},\,−1,\,2)} + {}^{3}\mathrm{O_2}_{(0,\,3)} \rightleftharpoons \mathrm{DAQ}_{(0,\,1)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)}$$
  - *(P5b — Dominant pH 7.4 zwitterionic `DASQ_zw` + `³O₂`)*
    $$\mathrm{DASQ\_zw}_{(\mathrm{C_8H_{10}NO_2},\,0,\,2)} + {}^{3}\mathrm{O_2}_{(0,\,3)} \rightleftharpoons \mathrm{DAQH^+}_{(+1,\,1)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)}$$
  - *(P5c — Aminochrome semiquinone `AC•⁻` + `³O₂` [futile redox cycling!])*
    $$\mathrm{AC^{\bullet -}}_{(\mathrm{C_8H_7NO_2},\,−1,\,2)} + {}^{3}\mathrm{O_2}_{(0,\,3)} \rightleftharpoons \mathrm{AC}_{(0,\,1)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)}$$
  - *(P5d — Isodesmic experimental-anchor calibration reaction vs `1,4-BQ / BQ•⁻`)*
    $$\mathrm{DASQ\_zw}_{(0,\,2)} + 1,4\text{-}\mathrm{BQ}_{(\mathrm{C_6H_4O_2},\,0,\,1)} \rightleftharpoons \mathrm{DAQH^+}_{(+1,\,1)} + \mathrm{BQ^{\bullet -}}_{(−1,\,2)}$$
  - *(P5e — Reduced thioether conjugate control vs parent `AC•⁻` [GSTM2-2 stability hypothesis])*
    $$4\text{-}\mathrm{SMe\text{-}AC^{\bullet -}}_{(\mathrm{C_9H_9NO_2S},\,−1,\,2)} + {}^{3}\mathrm{O_2}_{(0,\,3)} \rightleftharpoons 4\text{-}\mathrm{SMe\text{-}AC}_{(\mathrm{C_9H_9NO_2S},\,0,\,1)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)}$$
- **Why Critical & Absent in Repo:** **Zero Marcus `λ`, `H_ab`, or `k_ET` calculations** exist anywhere in `dopamine-redox-chemistry/` (`one-electron-pilot/` computed only gas-phase frozen-nuclei `PBE/6-31+G` EA of *oxidized* `AC` and `C4_SMe`). Directly resolves the #1 open question in [`03_semiquinone_detox_map.md`](03_semiquinone_detox_map.md): **is `AC•⁻` thermodynamically and kinetically a much stronger `O₂•⁻` generator than `DASQ•⁻`**, and does `4-S`-substitution actually quench redox cycling?
- **Recommended DFT Protocol:** `ωB97X-D4` or `M06-2X/def2-TZVPPD` `DEFGRID3 SMD(Water)` + **`2–4` explicit `H₂O`** first-shell H-bond cluster for `O₂•⁻` (benchmarked to `λ(O₂/O₂•⁻) ≈ 1.97 eV`). Compute **4-point Nelsen inner-sphere reorganization energy** `λ_in = 0.5[(E_R(P) − E_R(R)) + (E_P(R) − E_P(P))]` plus equilibrium/non-equilibrium SMD `λ_out` (`ε_s = 78.36`, `ε_∞ = 1.778`), cross-combined via `λ_AB = 0.5(λ_SQ + λ_O2)`. Anchor absolute `E°'₇` to **`1,4-BQ/BQ•⁻`** (`P5d`) and compute `pKₐ(DASQH•⁺/DASQ_zw)` (exp `≈ 4.7`) and `pKₐ(lac_sq•/AC•⁻)` using cluster-continuum proton cycle (`ΔG°_solv(H⁺) = −265.9 kcal/mol` at 1 M).
- **Key Pitfalls:** **Do NOT mix `O₂(g, 1 atm)/O₂•⁻` (`−0.33 V` vs NHE) with `1 M` aqueous DFT solute standard state `O₂(aq, 1 M)/O₂•⁻` (`−0.16 to −0.18 V`)** — a `+0.17 V` (`~3.9 kcal/mol`) error! At physiological brain `[O₂] ≈ 10–30 µM`, apply the Nernst shift (`→ −0.42 to −0.45 V`) separately when interpreting biological reversibility and SOD pulling (`k_SOD ≈ 2 × 10⁹ M⁻¹ s⁻¹`). Watch `⟨S²⟩` (`≤ 0.77`) and charge-transfer SIE on `SQ•⁻` anions; use `ROHF/QRO` checks if `⟨S²⟩ > 0.80`.

---

#### `P6 [SQ | IS | SM]` — Non-Enzymatic Semiquinone Repair Hierarchy & `GSH → GSSG•⁻` Pro-Oxidant Sink

- **Balanced Equations (Matched charge/microstate for `lac_sq•` [`C₈H₈NO₂•`, `0, 2`] and `DASQ_zw` [`C₈H₁₀NO₂•`, `0, 2`]):**
  - *(P6a — **Flagship missing neutral target** `AscH⁻ + lac_sq•`, net charge `−1`)*
    $$\mathrm{AscH^-}_{(\mathrm{C_6H_7O_6},\,−1,\,1)} + \mathrm{lac\_sq^{\bullet}}_{(\mathrm{C_8H_8NO_2},\,0,\,2)} \xrightarrow{\text{cPCET/HAT TS}} \mathrm{Asc^{\bullet -}}_{(\mathrm{C_6H_6O_6},\,−1,\,2)} + \mathrm{LEUCO}_{(0,\,1)}$$
  - *(P6b — Matched `AscH⁻ + DASQ_zw`, net charge `−1`; product tautomerizes/protonates at pH 7.4)*
    $$\mathrm{AscH^-}_{(−1,\,1)} + \mathrm{DASQ\_zw}_{(0,\,2)} \xrightarrow{\text{TS}} \mathrm{Asc^{\bullet -}}_{(−1,\,2)} + \mathrm{DA}_{(\mathrm{C_8H_{11}NO_2},\,0,\,1)}$$
  - *(P6c — `BH₄` [`E°'₇ = +0.27 V`])*
    $$\mathrm{BH_4}_{(\mathrm{C_9H_{15}N_5O_3},\,0,\,1)} + \mathrm{lac\_sq^{\bullet}}_{(0,\,2)} \xrightarrow{\text{TS}} \mathrm{BH_3^{\bullet}}_{(\mathrm{C_9H_{14}N_5O_3},\,0,\,2)} + \mathrm{LEUCO}_{(0,\,1)}$$
  - *(P6d — Active `Edaravone` enolate anion [`pKₐ ≈ 7.0`], direct SPLET/SET + protonation)*
    $$\mathrm{Ed^-}_{(\mathrm{C_{10}H_9N_2O},\,−1,\,1)} + \mathrm{lac\_sq^{\bullet}}_{(0,\,2)} \xrightarrow{\text{ET/PCET}} \mathrm{Ed^{\bullet}}_{(\mathrm{C_{10}H_9N_2O},\,0,\,2)} + \mathrm{LEUCO^-}_{(\mathrm{C_8H_8NO_2},\,−1,\,1)} \xrightarrow{+\mathrm{H_2O}} \mathrm{LEUCO}_{(0,\,1)} + \mathrm{OH^-}_{(−1,\,1)}$$
  - *(P6e — `EGT` thione tautomer [revised 2026 **`E°' = +0.45 ± 0.02 V`**, Cao, Hondal & Geiger 2026])*
    $$\mathrm{EGT}_{(\mathrm{C_9H_{15}N_3O_2S},\,0,\,1)} + \mathrm{lac\_sq^{\bullet}}_{(0,\,2)} \xrightarrow{\text{TS}} \mathrm{EGT(\text{-}H)^{\bullet}}_{(\mathrm{C_9H_{14}N_3O_2S},\,0,\,2)} + \mathrm{LEUCO}_{(0,\,1)}$$
  - *(P6f — `UrateH⁻` [`E°'₇ = +0.59 V`, predicted mildly endergonic])*
    $$\mathrm{UrateH^-}_{(\mathrm{C_5H_3N_4O_3},\,−1,\,1)} + \mathrm{lac\_sq^{\bullet}}_{(0,\,2)} \xrightarrow{\text{TS}} \mathrm{Urate^{\bullet -}}_{(\mathrm{C_5H_2N_4O_3},\,−1,\,2)} + \mathrm{LEUCO}_{(0,\,1)}$$
  - *(P6g–i — `GSH` uphill 1e⁻ repair + Winterbourn/Wardman pro-oxidant radical sink!)*
    $$\mathrm{GSH}_{(\mathrm{C_{10}H_{17}N_3O_6S},\,0,\,1)} + \mathrm{lac\_sq^{\bullet}}_{(0,\,2)} \longrightarrow \mathrm{GS^{\bullet}}_{(0,\,2)} + \mathrm{LEUCO}_{(0,\,1)}$$
    $$\mathrm{GS^{\bullet}}_{(0,\,2)} + \mathrm{GS^-}_{(−1,\,1)} \rightleftharpoons \mathrm{GSSG^{\bullet -}}_{(\mathrm{C_{20}H_{32}N_6O_{12}S_2},\,−1,\,2)} \xrightarrow{+{}^{3}\mathrm{O_2}_{(0,\,3)}} \mathrm{GSSG}_{(0,\,1)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)}$$
- **Why Critical & Absent in Repo:** Replaces the **wrong-charge `−2` 3-pt scan** (`ascorbate__laca`), adds **`BH₄`, `Edaravone⁻`, and `UrateH⁻`** (`0` repo calcs), re-benchmarks **`EGT`** against the **2026 `+0.45 V` revision** (replacing `COACH/6-31+G` and the corrected `LDA,VWN` script), and quantitatively proves why `GSH` (`+0.92 V`) is a *2e⁻ nucleophile* rather than a safe *1e⁻ radical repair agent* (unlike `AscH⁻`). *(Note: `Melatonin` [`+0.95 V`] is excluded from direct `SQ•⁻` 1e⁻ repair here as strongly uphill — reserve it as an optional negative control or upstream `•OH`/`ONOO⁻` scavenger.)*
- **Recommended DFT Protocol:** Optimize/Freq TS with **`ωB97M-V/def2-TZVP`** (`DEFGRID3 SMD(Water)` + dual-branch `wb_acc`/`wb_don` stability checks!), SP at **`ωB97M-V/def2-TZVPPD`**. Follow with **full IRC** + `scripts/reweight_orca_hessian.py` for H/D KIE and tunneling. **Crucial:** Never use `r²SCAN-3c` `ts_scan_fallback()` to abort a search! Compare `ΔG‡_repair` directly against `ΔG‡_O2` from `P5`.
- **Key Pitfalls:** **Eckart tunneling validity check** — as `ascorbate__sqa` already proved (`V₁ = 0.488 < kT = 0.616 kcal/mol` gave `κ_H = 1.409 < κ_D = 1.689`!), reject 1D Eckart whenever the ZPE-corrected barrier `V₁ < 2 kT` and report Wigner / CVT+SCT instead. Watch **ascorbate dianion / zwitterion microsolvation** (`−4.96 kcal/mol` CPCM residual) and **`GS•`/`GSSG•⁻` 2c–3e⁻ S∴S hemibond SIE** (pure GGAs grossly over-stabilize `GSSG•⁻`; range-separated hybrids `ωB97M-V` or `DLPNO-CCSD(T)` check required!).

---

#### `P7 [SQ | IS | SM]` — Superoxide Radical-Radical Cross-Reactivity: `SQ• + O₂•⁻` Outer-Sphere ET vs. Inner-Sphere C–O Hydroperoxide Coupling

- **Balanced Equations (Two competing branches from the same reactant pair!):**
  - *(P7a — Outer-sphere ET → benign `Q + H₂O₂` after protonation [`pKₐ(H₂O₂) = 11.6`, `−6.0 kcal/mol` at pH 7.4])*
    $$\mathrm{DASQ\_zw}_{(\mathrm{C_8H_{10}NO_2},\,0,\,2)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)} \xrightarrow{\text{ET / triplet or BS}} \mathrm{DAQ}_{(0,\,1)} + \mathrm{HO_2^-}_{(−1,\,1)}$$
  - *(P7b — Inner-sphere C–O radical-radical coupling → aryl hydroperoxide, **6-OHDA-like** precursor!)*
    $$\mathrm{DASQ\_zw}_{(0,\,2)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)} \xrightarrow{\text{BS(1,1) singlet C–O}} [6\text{-}\mathrm{OOH\text{-}DA\_anion}]^-_{(\mathrm{C_8H_{10}NO_4},\,−1,\,1)}$$
  - *(P7c / P7d — Aminochrome analog `AC•⁻ + O₂•⁻`, proton-assisted to tame `−2` repulsion)*
    $$\mathrm{AC^{\bullet -}}_{(−1,\,2)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)} + \mathrm{H_2O}_{(0,\,1)} \longrightarrow \mathrm{AC}_{(0,\,1)} + \mathrm{HO_2^-}_{(−1,\,1)} + \mathrm{OH^-}_{(−1,\,1)}$$
    $$\mathrm{AC^{\bullet -}}_{(−1,\,2)} + \mathrm{O_2^{\bullet -}}_{(−1,\,2)} + \mathrm{H^+}_{(+1,\,1)} \xrightarrow{\text{BS(1,1) singlet C–O}} [\mathrm{AC\text{-}OOH}]^-_{(\mathrm{C_8H_8NO_4},\,−1,\,1)}$$
- **Why Critical & Absent in Repo:** **Zero calculations** in `dopamine-redox-chemistry/` (`0` hits for `SOD` or `SQ• + O₂•⁻`). Pulse radiolysis shows `k(SQ• + O₂•⁻) ≈ 10⁸–10⁹ M⁻¹ s⁻¹`, yet **whether this pathway forms harmless `Q + H₂O₂` or toxic C–O coupled hydroperoxides leading to `6-hydroxydopamine` (`6-OHDA`) analogs is unresolved**. Complements `SOD` kinetic competition directly.
- **Recommended DFT Protocol:** Rigid + relaxed `C6···O` (`3.5 → 1.4 Å`) PES scans on **both** the **open-shell broken-symmetry singlet `BS(1,1)` (`S = 0`)** and **triplet (`S = 1`)** surfaces using `ωB97M-V/def2-TZVPPD` (opt at `def2-SVPD`) `DEFGRID3 SMD(Water)` + **`2–3` explicit `H₂O`** bridging `O₂•⁻` (mimicking `recombination-path/`'s smooth BS tracking!). Apply Yamaguchi spin projection across the diradical region (`⟨S²⟩ ≈ 0 → 1.0`). Check `P7b` regioselectivity (`C6` vs `C5` vs `C2` ring carbons).
- **Key Pitfalls:** Bare `BS(1,1)` energies artificially mix singlet and triplet across `2.0–3.5 Å` (always project!); **small-anion `HO₂⁻`/`O₂•⁻` CPCM error** requires explicit `H₂O` shell and verified SCF stability (avoiding `oxidation_report.md:86-89`); **anion–anion Coulomb repulsion** in `AC•⁻ + O₂•⁻` (`−2`) can mask reactive channels unless counterion/explicit `H₂O`/`H⁺` is modeled.

---

#### `P8 [SQ | MC | CL]` — NQO1 (DT-Diaphorase) Active-Site Cluster: Obligate 2e⁻ `FADH₂` Hydride Transfer (`DAQ` vs. `AC`) vs. Stepwise `SET`

- **Balanced Equations (Minimal lumiflavin `LFH⁻`/`LFH₂` + `Tyr128'` + `His161` [`4-MeImH⁺`/`4-MeIm`] cluster, `~80–120 atoms`):**
  - *(P8a — Concerted 2e⁻ hydride transfer `LFH⁻ → DAQH⁺`, net charge `0`, closed-shell RKS)*
    $$\mathrm{LFH^-}_{(\mathrm{C_{13}H_{13}N_4O_2},\,−1,\,1)} + \mathrm{DAQH^+}_{(\mathrm{C_8H_{10}NO_2},\,+1,\,1)} \xrightarrow[\text{Tyr128'/His161}]{\text{RKS H}^-\text{ TS}} \mathrm{LF}_{(\mathrm{C_{13}H_{12}N_4O_2},\,0,\,1)} + \mathrm{DA}_{(\mathrm{C_8H_{11}NO_2},\,0,\,1)}$$
  - *(P8b — Concerted 2e⁻ hydride transfer `LFH⁻ → AC` + `His161` proton relay, net charge `0`)*
    $$\mathrm{LFH^-}_{(−1,\,1)} + \mathrm{AC}_{(0,\,1)} + \mathrm{MeImH^+}_{(\mathrm{C_4H_7N_2},\,+1,\,1)} \xrightarrow{\text{RKS H}^-\text{ TS}} \mathrm{LF}_{(0,\,1)} + \mathrm{LEUCO}_{(0,\,1)} + \mathrm{MeIm}_{(\mathrm{C_4H_6N_2},\,0,\,1)}$$
  - *(P8c — Competing stepwise `SET` radical pair from **identical stoichiometry**, open-shell `BS(1,1)`)*
    $$\mathrm{LFH^-}_{(−1,\,1)} + \mathrm{AC}_{(0,\,1)} + \mathrm{MeImH^+}_{(+1,\,1)} \xrightarrow{\text{UKS/BS SET}} [\mathrm{LFH^{\bullet}}_{(0,\,2)} + \mathrm{AC^{\bullet -}}_{(−1,\,2)} + \mathrm{MeImH^+}_{(+1,\,1)}]$$
  - *(P8d — Neutral `LFH₂ + DAQ` reference comparator)*
    $$\mathrm{LFH_2}_{(\mathrm{C_{13}H_{14}N_4O_2},\,0,\,1)} + \mathrm{DAQ}_{(0,\,1)} \xrightarrow{\text{RKS H}^-\text{ TS}} \mathrm{LF}_{(0,\,1)} + \mathrm{DA}_{(0,\,1)}$$
- **Why Critical & Absent in Repo:** **Zero QM calculations** in `dopamine-redox-chemistry/` (`0` hits for `lumiflavin` or `FADH`; `NQO1` is purely an ODE parameter in `analysis/nqo1-loss/model.py`). **Flagship original calculation:** no consensus published DFT/QM-MM barrier directly compares `FADH₂ → DAQ` vs `FADH₂ → AC` inside human NQO1 (`PDB: 1DXO/1D4A/2F1O`, Li 1995; Faig 2000).
- **Recommended DFT Protocol (ORCA 6.1.1):** Constrain `Cα/Cβ` atoms of `Tyr128'` (`4-MePhOH`), `His161` (`4-MeImH⁺`/`4-MeIm`), optional `Tyr126`, and `N10-Me` of lumiflavin to X-ray coordinates. Optimize/Freq at **`ωB97X-D4/def2-SVP` (`DEFGRID3`, `SMD ε = 4.0` and `ε = 10.0` protein pocket)**, SP at **`ωB97M-V/def2-TZVPPD` (`SMD ε = 4, 10, 78.4`)**. Compare **closed-shell RKS `N5–H···C(=O)` vs `N5–H···O(=C)` hydride TS + IRC** (confirming negative NBO/Hirshfeld charge on transferring `H`) directly against **UKS/`BS(1,1)` vertical & adiabatic `ΔG_SET`**.
- **Key Pitfalls:** **PDB residue numbering traps** (`Tyr128'` from *adjacent* monomer, sometimes cited as `Tyr155/156` or `His162` in reviews — lock atom IDs to one PDB file!). Pure GGAs artificially favor charge-separated `SET` via SIE; low-dielectric protein pocket (`ε = 4–10`) suppresses separated radical pairs relative to bulk water (`ε = 78.4`), so report the **dielectric sweep**. Constrain backbone/anchor atoms gently to prevent artificial hydrophobic collapse while avoiding spurious imaginary modes.

---

#### Stepping Stones (`S1` & `S2`) — Balanced Reference Stoichiometries

- **`S1 [SQ | MC | CL]` — `COMT` (`Mg²⁺/SAM`) Methyl Transfer (`DA → 3-MT`)** *(Patra & Kulik 2016)*:
  $$[\mathrm{Mg^{2+}(HDA^-)(MeCOO^-)_2(H_2O)}]^-_{(\mathrm{MgC_{12}H_{18}NO_7},\,−1,\,1)} + \mathrm{Me_3S^+}_{(\mathrm{C_3H_9S},\,+1,\,1)} \xrightarrow{\text{SN2 TS}} [\mathrm{Mg^{2+}(3\text{-}MT)(MeCOO^-)_2(H_2O)}]^0_{(\mathrm{MgC_{13}H_{21}NO_7},\,0,\,1)} + \mathrm{Me_2S}_{(\mathrm{C_2H_6S},\,0,\,1)}$$
  *Protocol:* Full QM `Mg²⁺` + primary sphere (`Asp141`/`Asp169` acetates, `H₂O`, catecholate) at `B3LYP-D3BJ` or `ωB97X-D4/def2-TZVPD//def2-SVP` (`ε = 4–10`); compare bidentate vs monodentate `Mg²⁺` poses (`~7 kcal/mol` interconversion; benchmark `ΔG‡ ≈ 21–22` vs exp `18–19 kcal/mol`), then compute `ΔE°'₇` and `ΔBDE(O–H)` shift from `DA → 3-MT`.
- **`S2 [SQ | MC | CL]` — `GSTM2-2` Authentic `4-S-Glutathionyl-5,6-dihydroxyindoline` Conjugation & Redox Stability**:
  $$\mathrm{AC}_{(\mathrm{C_8H_7NO_2},\,0,\,1)} + \mathrm{GSH}_{(\mathrm{C_{10}H_{17}N_3O_6S},\,0,\,1)} \xrightarrow{\text{GSTM2-2 Tyr-OH/TS}} 4\text{-}S\text{-}\mathrm{GS\text{-}LEUCO}_{(\mathrm{C_{18}H_{24}N_4O_8S},\,0,\,1)}$$
  $$\mathrm{DAQ}_{(\mathrm{C_8H_9NO_2},\,0,\,1)} + \mathrm{GSH}_{(\mathrm{C_{10}H_{17}N_3O_6S},\,0,\,1)} \xrightarrow{\text{GSTM2-2 / non-enz.}} 5\text{-}S\text{-}\mathrm{GS\text{-}DA}_{(\mathrm{C_{18}H_{26}N_4O_8S},\,0,\,1)}$$
  *Protocol:* First benchmark **full truncated `Cys-Gly` / authentic `GSH`** (upgrading `C4_SMe` and `COACH/3-21G`) at `ωB97M-V/def2-TZVPPD` `SMD(Water)` with conformer sampling (`ETKDGv3 → GFN2-xTB → DFT` band, avoiding the S₄ sign-reversal trap!), then run `P5`-matched `E°'₇` and `O₂` Marcus ET on the authentic reduced conjugate vs `LEUCO`.

### 3.4 Recommendation
**Execute `P5` (`SQ•⁻ + ³O₂` Marcus ET + `E°'₇` ladder) and `P6a` (physiological neutral `AscH⁻ + lac_sq•` TS) FIRST** — paired immediately with **`P0` remediations** — while launching **`P1` (DOQ cyclization + `3H₂O`/`HPO₄²⁻` relay)** in parallel on the small-molecule ORCA queue. **Cheapest decisive pilot:** run the **4-point `ωB97X-D4/def2-TZVPPD` `λ_in` + `ΔG°` vertical/adiabatic test on `DAQ/DASQ_zw` vs `AC/AC•⁻` + `1,4-BQ/BQ•⁻` (`P5` subset)** — if `E°'₇(AC/AC•⁻)` is significantly more negative than `E°'₇(DAQ/DASQ_zw)`, that *immediately* quantifies the molecular trigger for aminochrome futile redox cycling and justifies dedicating GPU/CPU cluster hours to **`P8` (`NQO1`)** and **`P3` (`Fe/Cu/Mn`)**.

---

## Part IV — Prioritized Follow-Up DFT Campaign Execution Order & Cheapest High-Signal Pilots

*Relative compute costs are anchored to `1× ≈ 1 ORCA 6.1.1 CPU-hour` on 8 cores (`def2-SVPD`/`TZVPPD` small-molecule job), calibrated against the repo's archived logs (`ascorbate__sqa` freq, `re_dlpno` `~8h` / `ts_dlpno` `~10.5h` on 2 cores).*

| Tier | Task ID & Scope | Approx. Rel. Cost | Core Engine / Protocol | Explicit Go / No-Go Decision Gate |
|---|---|---:|---|---|
| **P0** *(Remediations & Controls)* | **P0.1** Docs/ledger cleanup (`README.md`, `FINDINGS.md`, `build_ledger.py`, `reaction_matrix.csv`) — **closed after `4c14a15`** | `0×` (editing) | Git/Python cleanup | **Done:** Reconciled in later commits before packaging into `src/`. |
| **P0** | **P0.2** **ROHF-DLPNO-CCSD(T)** (`TightPNO`) on catechol + phenol stacked pairs (`re`/`ts`) | `~15–30×` | ORCA 6.1.1 `def2-TZVP`, `TightPNO` matched | **Go/No-Go:** If `|ΔE‡_ROHF − ΔE‡_UHF| < 1.5 kcal/mol`, keep `ωB97M-V` as gold reference; if `≥ 2 kcal/mol`, freeze CC-based corrections until `ROHF`/`(T)` resolved. |
| **P0** | **P0.3** Re-score `catechol__lac`/`__sqa` + stable `O₂•⁻·(H₂O)₃` SCF check + `mf.xc`/grid guard | `~2–4×` | `ωB97M-V/def2-TZVPPD` `DEFGRID3 SMD` | **Go:** All SCF stability analyses converge (`0` LEANSCF errors); automated metadata JSON active. |
| **P1** *(Fastest High-Signal Pilots)* | **P1.1** **`P5` Pilot:** `E°'₇`, `pKₐ`, & 4-point `λ_in` for `DAQ/DASQ_zw`, `AC/AC•⁻`, `4-SMe-LEUCO`, & `1,4-BQ/BQ•⁻` | `~6–10×` | `ωB97X-D4/def2-TZVPPD SMD` + `2–4 H₂O` | **Go to P5 full / P8:** Test whether `AC•⁻` shifts `E°'₇` negative vs `DASQ_zw` (`≥ 100 mV`?) & reproduces `λ(O₂/O₂•⁻) ≈ 1.97 eV` ± `0.25 eV` and `pKₐ(DASQH•) ≈ 4.7` ± `1.0`. |
| **P1** | **P1.2** **`P6a` Pilot:** Physiological **neutral `AscH⁻ + lac_sq•` (`−1`)** NEB-TS → OptTS → IRC + Hessian | `~8–12×` | `ωB97M-V/def2-TZVP` opt, `TZVPPD` SP, dual-branch | **Go to P6 panel:** Single imag mode (`H_frac > 0.9`), verified full IRC, and `V₁` checked against `2kT` before reporting KIE. |
| **P1** | **P1.3** **`P2` Thermo Pilot:** Aqueous `AC` vs zwitterion vs `AC_QM` vs `5,6-DHI` (+ `P4f` `LEUCO+DAQ`) | `~3–5×` | `ωB97M-V/def2-TZVPPD // M06-2X/def2-SVPD` | **Go to P2 TS:** Confirm `AC_QM` sits `~+4 to +8 kcal/mol` above `5,6-DHI` (matching Pezzella 2009 `~+6`). |
| **P2** *(Core Campaign Pathways)* | **P2.1** **`P1` Full:** DOQ 5-*exo*-trig cyclization + `3H₂O`, `HPO₄²⁻`, & `HCO₃⁻` proton-relay TS + IRC (`pH 5.5` vs `7.4`) | `~25–45×` | `M06-2X/def2-SVPD` → `ωB97M-V/def2-TZVPPD` | **Gate:** Apparent `ΔG‡(pH 7.4)` within `±3 kcal/mol` of Umek 2018 (`21.0`) / exp `k_cycl ≈ 0.15 s⁻¹`; no detached water protons. |
| **P2** | **P2.2** **`P2` Full:** `AC → AC_QM → 5,6-DHI` relay TS + `IQ` + `MeNH₂`/`Me₂S` WT α-synuclein adducts | `~20–35×` | Same as P2.1; compare `C3` vs `C2` & `C4`/`C7` | **Gate:** Predict `ΔG‡(AC → DHI) > ΔG‡(DAQ → LEUCO)` (`~3 kcal/mol` gap matching `~150×` rate ratio!). |
| **P2** | **P2.3** **`P6` Full + `P5` Full:** `BH₄`, `Ed⁻`, `EGT` (2026 `+0.45 V`), `UrateH⁻`, `GSH/GSSG•⁻` TS + `SQ•⁻ + ³O₂` Marcus `k_ET` | `~35–60×` | `ωB97M-V/def2-TZVPPD` + `1 M` / qRRHO | **Gate:** Reproduce `AscH⁻` beating `O₂` normoxically (`~50–500×`), `EGT` near `+0.45 ± 0.15 V`, and `GS• + GS⁻ → GSSG•⁻` strongly reducing. |
| **P2** | **P2.4** **`P4` + `P7`:** `HDA⁻ + ³O₂` (BS/MECP), `HO₂•`/`ONOOH` (pH 5.5 vs 7.4), & `SQ• + O₂•⁻` C–O vs ET | `~30–50×` | `ωB97M-V/def2-TZVPPD` + Yamaguchi `BS(1,1)` | **Gate:** Match Iuga 2011 `k(DA + •OOH) ~ 10⁵ M⁻¹s⁻¹` order of magnitude; clean spin-projected PES across `C–O` bond scan. |
| **P3** *(Large Clusters & Metal Active Sites)* | **P3.1** **`P8` (`NQO1` Cluster):** `LFH⁻/LFH₂ + Tyr128'/His161` (`~100 atoms`, `DAQ` vs `AC`, RKS `H⁻` vs `BS` `SET`) | `~80–150×` | `ωB97X-D4/def2-SVP` → `ωB97M-V/def2-TZVPPD` (`ε=4,10,78`) | **Gate:** Confirm negative partial charge on transferring `H` along IRC; quantify `ΔΔG‡(SET − H⁻) > 0` suppressing `SQ•⁻`. |
| **P3** | **P3.2** **`P3` (3d Metals):** `Fe³⁺/²⁺`, `Cu²⁺/⁺ + Cl⁻`, `Mn³⁺/²⁺` ISET + `DAQ` cyclization (+ `Mn²⁺` negative control) | `~80–140×` | `M06/def2-TZVPP` & `PBE0-D3BJ/def2-TZVPPD`, `BS` | **Gate:** Reproduce `Mn²⁺` failing to accelerate cyclization relative to `Fe³⁺`/`Cu²⁺` (Umek 2022) and `Cl⁻` stabilization of `Cu⁺`. |
| **P3** | **P3.3** **Stepping Stones `S1` (`COMT`) & `S2` (`GSTM2-2` authentic `GSH` conjugate)** | `~100–200×` | QM `Mg²⁺` / conformer-sampled `GSH` (`ETKDG→xTB→DFT`) | **Gate:** `S1` within `±3 kcal/mol` of Patra & Kulik (`21–22`); `S2` resolves authentic `4-S-GS-LEUCO` vs `4-SMe` control rank swap. |

> **Recommended follow-up campaign Stop/Pivot Rule:** Do **not** launch **P3** (`~260–490×` total) until **P0.2–P0.3** and **P1.1–P1.3** pass their quantitative sanity gates (`ROHF` check, `O₂•⁻` SCF stability, `pKₐ(DASQH•) ≈ 4.7`, `λ(O₂/O₂•⁻) ≈ 1.97 eV`, `AC_QM` `+4 to +8 kcal/mol`, and validated neutral `AscH⁻ + lac_sq•` TS). That keeps the highest-signal mechanistic discoveries deliverable within `~16–27×` pilot compute (~1–2 days on a single 8–16 core workstation).


## December 30, 2026 — Rowan workflow update

**Original Lighthaven campaign continuation.** [Interactive Rowan roadmap](https://inquilinekea.github.io/dopamine-redox-chemistry/rowan-followup-roadmap.html). The earlier P0–P8 text remains a historical record of proposed pathways; use the [current execution tracker](SWARM_EXECUTION_TRACKER.md) for later partial results, [queue policy](QUEUE_POLICY.json) for preserved prune/freeze decisions and [original follow-up plan](../../FOLLOW_UP_PLAN.md) for GSTM2 bypass/method-transfer and assay design. The later [Quinone Catchers project](https://inquilinekea.github.io/dopamine-quinone-detox-atlas/) contributes separate neutral closure/thiolate/amine and radical-route references; do not count those as original Lighthaven results or repeat them automatically.

| Path | Current status | Rowan contribution | Boundary and next decision |
|---|---|---|---|
| P0 — Method-transfer / state reliability | Staged; matched ROHF/UHF correlated checks not run | Fixed-geometry single points and spin-density output; benchmark same structure from archived catechol/phenol pair. Check whether different starting densities can be supplied. | ORCA matched ROHF/UHF DLPNO-CCSD(T), PNO, grids; compare actual spin diagnostics. Rowan energies alone don't establish a transferable correction. |
| P1 — DAQ closure and proton relay | Partial; hydrated saddle candidates rejected; companion has neutral closure reference | Double-ended TS + optimization/Hessian/IRC for a distinct balanced hydrated route; reuse companion neutral-closure geometry as a control, not a completed hydrated mechanism. | Verify mapped H and relay connectivity; avoid automatically redoing dry closure. Explicit waters plus standard-state treatment. Separate closure from proton rearrangement. |
| P2 — Aminochrome → DHI rearrangement | Partial; endpoints and first-leg diagnostics; 2-water Rowan jobs capped at 20 credits | Recover prior receipts and intermediate geometries; separately relax candidate basins. If distinct, targeted two-step relay search + path validation. | If minima merge, no connecting TS. DHI identity, tautomer and reference thermochemistry first. Do not automatically retry failed capped runs. |
| P3 — Metal-assisted oxidation / cyclization | Deferred | Spin-state workflow can compare specified multiplicities/optimized structures as triage, not metal catalytic kinetics. | ORCA broken-symmetry, coordination, oxidation state, spin crossings and relevant ligands. Validate one simple matched benchmark before expanding. |
| P4 — Autoxidation initiation, ROS/RNS and cross-redox | Only related endpoint tests | Single points, matched state thermochemistry, one source-anchored chemically defined H-transfer path if needed. | Electron transfer/crossing may require MECP, explicit spin-state treatment or Marcus model. Verify feasibility first; not generic TS or redox-potential scores. |
| P5 — Semiquinone vs oxygen ET | Four-point fixed-nuclei pilot complete; no rates | Matched solvated energy refinements, state and water configuration sensitivity; pKa on appropriate closed-shell reference states. | Four-point inner-sphere reorganization alone is not full Marcus barrier; require solvent contribution, electronic coupling, reference convention and spin stability. Standard Rowan redox runs in MeCN, not aqueous pH-dependent CPET. |
| P6 / P6a — Nonenzymatic repair and cyclic SQ + ascorbate | Partial; near-linear xTB candidate with 1342.86i and 17.23i modes; unmatched constrained PBE geometry not validation | Start on exact mapped candidate and traced endpoints. Complete same-geometry electronic-state controls, then if justified verify a DFT saddle, full Hessian and IRC. Use microstates/solvent conformers of donor controls when needed. | Total −1 doublet is the cyclic target, distinct from older o-benzosemiquinone −2 or dopamine SQ controls. Resolve electronic-state ambiguity before adding donor variants. |
| P7 — SQ + superoxide competing fates | Related endpoints only | Reference-state energy and product-state validation; TS only for chemically defined bond-making branch. | Outer-sphere ET versus bond formation and spin crossing require different methods; not one adiabatic TS per nominal reaction. |
| P8 / S1 — NQO1 catalysis / COMT | Deferred | Conformer and parameter-independent small-molecule reference estimates; docking/cofolding/MD for a separately validated noncovalent structural hypothesis. | FAD redox and active-site chemistry require appropriate QM/MM or calibrated cluster model; FEP cannot calculate hydride transfer or redox catalysis. COMT separate. |
| S2 / MD-3 — Authentic GSTM2 glutathionyl product & shielding | Static geometry and probe-radius checks; full redox exchange incomplete | First recover missing matched oxidized C4 full-adduct endpoint or compute complete four-state set with identical method. Solvent-dependent conformer populations are useful if identity known; descriptor triage, not kinetics. | Authentic NMR product; explicit-water dynamics only with validated C–S topology and replicates. Oxidation by second aminochrome is not same assay as O2/peroxide. |
| D1 — Sulfur radical fate / pH accessibility | Rigid contact pilot; spin-mixed O2 solution rejected; full GS− hybrid retry no recoverable result | Closed-shell thiol pKa and conformer controls; single-point state/geometry checks for actual cysteine perthiyl and GS− where supported. Reuse archived proxy contact as control. | Different multiplicity and charge are separate reactions, not a spin gap from unmatched poses; explicit hydration, ET and product fate. No automatic repeat of capped jobs. |
| D2 — DOPAL carbonyl interception | Numerical hydration checks; carnosine product identity unresolved | NMR and conformer/ion-state calculations can distinguish named, experimentally supported candidate products; no DOPAL–carnosine TS unless identity clarified. | Targeted LC-MS/MS and standard confirmation first. DOPAL–cysteine and DOPEGAL–carnosine are controls, not proof of DOPAL–carnosine. |
| D3 / MD-1 / MD-2 — Metal competition, proton-wire MD, NQO1 MD | Deferred | Small control geometries, solvent-state sensitivity; host MD only if validated parameters/model and scope fit. | No fixed-topology MD interpretation as proton-transfer rate. NQO1 redox-specific flavin parameters, force checks, repeat trajectories; metal competition requires speciation. |

**Order:** recover archives → P0 method and spin-state reliability → P6a exact-frame and distinct basin check (one candidate validated TS/IRC only when justified) → S2 matched full GSH endpoint and D1 actual radical/GS− comparison → P2 and P1 selected hydrated relay paths → P5/P4/P7 separate ET, spin and bond-forming mechanisms → only then broader donors/metals/protein modeling. Reuse the original eight r²SCAN-3c HAT validation summaries while respecting their incomplete IRC and archive limits. Companion cysteine regioselectivity and caffeate search estimates (4–6 first, 10–14 broader) are a separate shared benchmark proposal, not the total original project.

**Credit planning:** example ceilings 250 input/state controls, 450 P6a targeted path, 300 S2/D1 controls, 400 P1/P2, 600 reserve; total 2,000, not a provider quote or approval. Get live estimate per job; maximize local/cached work; no auto-retry of capped runs. Rowan [double-ended TS search](https://docs.rowansci.com/workflows/double-ended-ts-search), [optimization](https://docs.rowansci.com/workflows/transition-state-optimization), [IRC](https://docs.rowansci.com/science/workflows/irc), [pKa](https://docs.rowansci.com/workflows/pka), [macro pKa](https://docs.rowansci.com/workflows/macropka), [single point](https://docs.rowansci.com/workflows/single-point-energy), [solvent conformers](https://docs.rowansci.com/api/python/v3/workflows/solvent-dependent-conformers/) and [spin-state triage](https://docs.rowansci.com/workflows/spin-states) are candidate tools. The standard Rowan [redox workflow](https://docs.rowansci.com/workflows/redox) is a one-electron MeCN prediction, not aqueous CPET. Correlated reference, broken-symmetry/MECP, coupling and enzyme QM/MM need suitable independent engines and evidence; do not substitute docking or FEP. No jobs submitted.
