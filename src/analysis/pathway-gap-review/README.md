# Review of `dopamine-redox-chemistry` & Uninvestigated DFT Pathway Roadmap

**Start here for current decisions:** [Scientific gap tracker](SWARM_EXECUTION_TRACKER.md) · [Active/frozen/pruned queues](QUEUE_POLICY.json) · [Results and implementation status](IMPLEMENTATION_LEDGER.md). Reports 01–09 below remain readable as dated audits, not a claim that later calculations are already complete. [Report 10](10_donor_screen_campaign.md) is a forward plan with no results attached: its donor, electrophile and nucleophile sets are structure-verified, every barrier and ranking in it is prospective, and it records why the `+9.41` / `+12.03` correlated anchors cannot yet be treated as a calibrated method error.

**Repository Audited:** `InquilineKea/dopamine-redox-chemistry` (`01`–`05` at `4c14a15`, 212 commits, 766 non-`.git` files; follow-up synthesis `06`–`09` anchored at **`952e8cb`**)  
**Verification Verdict:** **PASS** — `01`–`05` verified in [`05_verification_report.md`](05_verification_report.md) (78/78 species electron parity, 49/49 equations atom/charge/spin verified, 11/11 landmark citations + 3 NQO1 PDB IDs verified); `06`–`09` verified in [`09_followup_pipeline_verification.md`](09_followup_pipeline_verification.md) (32/32 species parity, 14/14 reaction equations exact, 14/14 inline JSON checks + 9-entry manifest verified).

---

## Why this chemistry matters

NQO1 offers a two-electron route for reducing aminochrome without releasing a free semiquinone in that enzyme step. P187S weakens FAD binding and protein stability in biochemical studies ([Pey et al.](https://pubmed.ncbi.nlm.nih.gov/25179580/)); genotype–phenotype work measured low activity in particular samples ([Siegel et al.](https://pubmed.ncbi.nlm.nih.gov/10208650/)). Neither establishes residual NQO1 activity in dopaminergic neurons or tells us which backup branch carries flux. Current findings, corrected kinetic scenario arithmetic, and verified follow-up limitations are in the [implementation ledger](IMPLEMENTATION_LEDGER.md). The numbered audits below preserve a historical snapshot, not a current validation verdict. In particular, the old S₄ front-page sign and puckered-radical value have already been corrected, and the watchdog no longer marks the sibling `job.loc.inp` as a second stopped job.

*(Note: commits between `4c14a15` and `952e8cb` advanced the `DOPAL`/`DOPAC` branch, `DHLA` first-H controls and encounters, `GSTM2` formal exchange probe, `O₂•⁻·(H₂O)₃` internal-stability gate, `CysSS•` continuation saddle, and `AC → 5,6-DHI` first-hop PBE diagnostics; the baseline `01`–`05` table below is retained as the historical `4c14a15` audit snapshot.)*

---

---

## 1. Executive Assessment of `dopamine-redox-chemistry`

`dopamine-redox-chemistry` is an unusually transparent, self-critical computational research notebook combining three compute tiers:
1. **ORCA 6.1.1 Benchmarks** ([`record/`](../../record), [`analysis/orca-run-ledger/`](../orca-run-ledger), [`conformer-resolved-s4/`](../sulfur-donor-panel/allyl-polysulfides/conformer-resolved-s4)):
   - **High-value methodological results:** Demonstrates density-driven self-interaction error of **`+9.41 kcal/mol`** (catechol: `5.47` vs `14.88`, `TightPNO`) and **`+12.03 kcal/mol`** (phenol stacked: `8.11` vs `20.143`, `NormalPNO`) for `r²SCAN-3c` vs `DLPNO-CCSD(T0)/def2-TZVP`, comproportionation sign reversal (`AC + leuko ↔ 2 lac_sq•`: `−2.50` `r²SCAN-3c` → `+3.24` `ωB97M-V/def2-TZVPPD`), reference H/D KIE on `ascorbate__sqa` (`4.08` harmonic / `5.16` Wigner at `310.15 K`), and a 112-conformer `revDSD-PBEP86-D4/2021` retraction of the S₄ contrast (`+2.21` → `−1.0751` min / `−0.5611` ensemble kcal/mol).
2. **CPU-Bounded PySCF 2.14/2.15 + `GFN2-xTB/ALPB` Pilots** ([NQO1-loss project index](../nqo1-loss/README.md)):
   - Covers monomer xTB Hessians, an unvalidated xTB DOQ ring-closure TS candidate (`89.48i cm⁻¹`), a failed 2-water NEB, sulfur/polysulfide/selenium/ergothioneine/control screens (`PBE/6-31+G` grid 0, `Skala 1.1 rev1`, `COACH` `6-31+G`/`3-21G`/`STO-3G`), and gas-phase vertical EA pilots.
3. **ODE Kinetic Framework** ([`analysis/nqo1-loss/`](../nqo1-loss)):
   - Linear 10-state ODE model where `NQO1` appears strictly as a scalar rate parameter (`0.8` vs `0.04`), with **zero quantum chemistry**.

### Top Technical Issues & Bugs Verified in the Repo

| Severity | Finding | Exact Location |
|---|---|---|
| **Critical** | **Stale headline retraction *(historical `4c14a15` — fixed in later commits)*:** At `4c14a15`, root README still reported `revDSD = +2.21 kcal/mol`, contradicting the 112-conformer retraction (`−1.0751` min / `−0.5611` ens). | [`README.md`](../../../README.md) vs [`conformer-resolved-s4/README.md`](../sulfur-donor-panel/allyl-polysulfides/conformer-resolved-s4/README.md) |
| **Critical** | **Severe UHF spin contamination in all 6 open-shell DLPNO runs:** `⟨S²⟩ = 1.238–1.580` (vs pure doublet `0.750`), shifting `0.114–0.235` between RE & TS; `sq_dlpno.out` has `T1 = 0.02320 > 0.02`; catechol (`TightPNO`) and phenol (`NormalPNO`) are **unmatched**. No ROHF check exists. | [`record/raw_benchmark/`](../../record/raw_benchmark) |
| **Critical** | **Silent `LDA,VWN` fallback bug:** Early `redox.py` omitted `mf.xc` in PySCF 2.15.1, silently running `LDA,VWN` while labeling output as `PBE` (fixed later in `hybrid_follow.py`). | [`METHOD_CORRECTION.md:3`](../dopamine-cyclization/primary-mode-atlas/overtones-and-ergothioneine/METHOD_CORRECTION.md#L3) |
| **Critical** | **Failed 2-water NEB:** Transferring `H19` detached into vacuum (`2.86–5.56 Å`); `137.7i cm⁻¹` is `87.65%` water `H21`, `fmax = 0.231 eV/Å`. | [`pathways-and-hessians/README.md:19`](../dopamine-cyclization/pathways-and-hessians/README.md#L19) |
| **High** | **Broken scan cutoff & missing `DefGrid3`:** `ts_scan_fallback()` mislabels endpoint-peaked `r²SCAN-3c` scans as "barrierless" (hybrid flipped `ascorbate__laca` `8→10` from `+1.85` to `−1.75`); `r2_scan`, `r2_tsS`, and `freq_inp` omit `DefGrid3`; `ts_wb_*` bypass `stab_fallback()`. | [`record/run_panel2.py:284,484-511,658`](../../record/run_panel2.py) |
| **High** | **Under-converged PySCF/COACH settings:** `6-31+G` (no pol.), `grid 0` (non-invariant forces on `modafinil`: `fmax = 9.54 eV/Å`), `3-21G` (no relativistic ECP for Se!), `20×50`/`12×38` grids, loose `|ΔS²| ≤ 0.23`, and `O₂•⁻` SCF stability divergence. | [`oxidation_report.md:86-89`](../../record/oxidation_report.md#L86-L89), [`coach-metabolite-benchmark/`](../coach-metabolite-benchmark) |
| **Medium** | **Missing raw outputs & archival drift *(historical `4c14a15` — doc/ledger items below fixed in later commits)*:** Only 12 `.out` and 2 `.hess` deposited (`monomers/` absent; [`comproportionation.py`](../../comproportionation.py) now falls back to archived summaries on laptops). At `4c14a15`, [`FINDINGS.md`](../../FINDINGS.md) quoted `lac_sq` saddle (`73.63`) instead of `lac_sq_puck` (`73.54`), `orca-run-ledger` double-counted `job.loc.inp`, and `reaction_matrix.csv` L41/L47 were stale; those were reconciled later. `selenium-followup` (7/116) and `prelim_dft_comparison.csv` (0/14) remain incomplete. | [`01_repo_full_audit.md`](01_repo_full_audit.md) |

---

## 2. Mechanistic Coverage Map (Repo vs. Missing Pathways)

```mermaid
flowchart LR
  subgraph AC["Dopamine -> Aminochrome Cascade"]
    DA["DA / HDA- / H3DA+ (pH 5.5 vs 7.4)"]
    DASQ["DASQ•- / DASQ_zw (pKa ~4.7)"]
    DAQ["DAQ / DAQH+"]
    LEUCO["Leukaminochrome"]
    ACM["Aminochrome (AC)"]
    DHI["5,6-DHI & IQ (WT a-syn Lys/Met)"]
    DA -->|"P4: 3O2 BS/MECP, HO2•, ONOOH [GAP]"| DASQ
    DA -->|"P3: Fe3+, Cu2++Cl-, Mn3+ ISET [GAP]"| DASQ
    DASQ -->|"P4/P5: PCET & E°' [GAP]"| DAQ
    DAQ -->|"P1: 5-exo-trig + 3H2O/HPO42-/HCO3- [FAILED xTB]"| LEUCO
    LEUCO -->|"P4: LEUCO+DAQ cross-redox [ENDPOINT ONLY]"| ACM
    ACM -->|"P2: AC->QM->5,6-DHI [GAP]"| DHI
  end

  subgraph SQ["Semiquinone Redox Cycling & Detox"]
    O2["O2•- / Toxic Redox Cycling"]
    REPAIR["AscH-, BH4, Ed-, EGT (+0.45 V), UrateH-, GSH sink"]
    CO["6-OHDA-like C-O Hydroperoxide"]
    NQO1["NQO1 FADH2 2e- H- vs SET"]
    CAT["COMT (S1) & GSTM2-2 (S2)"]
    DASQ -->|"P5: Marcus ET to 3O2 [GAP]"| O2
    ACM -->|"P5: AC•- + 3O2 [GAP]"| O2
    DASQ -->|"P6: Repair TS panel [PARTIAL / NO -1 TS]"| REPAIR
    DASQ -->|"P7: SQ• + O2•- BS(1,1) [GAP]"| CO
    DAQ -->|"P8: NQO1 Cluster [GAP]"| LEUCO
    ACM -->|"P8: NQO1 Cluster [GAP]"| LEUCO
    DA -.->|"S1: Mg2+/SAM [GAP]"| CAT
    ACM -.->|"S2: 4-S-GS-LEUCO [GAP]"| CAT
  end
```

---

## 3. Diverse Uninvestigated DFT Pathways (Quality-Diversity Portfolio)

All 8 elite pathways (`P1`–`P8`) and 2 stepping stones (`S1`–`S2`) span three axes — **Chemical Regime** (`AC` vs `SQ`), **Mechanistic Class** (inner-sphere TS/relay `IS` vs outer-sphere Marcus ET `OS` vs metal/active-site `MC`), and **Tractability** (small-molecule SMD+microsolvation `SM` vs cluster `CL`):

| ID | Niche | Pathway & Core Uninvestigated Question | Key Verified Protocol & Safeguards |
|---|---|---|---|
| **`P1`** | `AC \| IS \| SM` | **Full DFT DOQ 5-*exo*-trig cyclization + `3H₂O` / `HPO₄²⁻` / `HCO₃⁻` proton relays → leukaminochrome** (pH 5.5 vs 7.4) | `ωB97M-V/def2-TZVPPD // M06-2X/def2-SVPD`, `DEFGRID3 SMD(Water)`, full NEB-TS→OptTS→IRC; `1 M → 55.5 M` (`−2.38` at 298 K / `−2.48` at 310 K). Benchmark: Umek 2018 `ΔG‡ = 21.0 kcal/mol`. |
| **`P2`** | `AC \| IS \| SM` | **Aminochrome → quinone-methide (`AC_QM`) → 5,6-DHI rearrangement + WT α-synuclein Lys/Met `IQ` adducts** (`native human α-synuclein lacks Cys!`) | Same as `P1`; test `C3`/`C2` proton relays & `[4-S⁺(CH₃)₂-5,6-DHI]` tautomer for Met (`P2d`). Benchmark: Pezzella 2009 `QM ≈ +6 kcal/mol` above 5,6-DHI; `k ≈ 0.06 min⁻¹` (`~150×` slower than cyclization). |
| **`P3`** | `AC \| MC \| CL` | **Transition-metal inner-sphere `DA` oxidation & `DAQ` cyclization** (`Fe³⁺/²⁺`, `Cu²⁺/⁺ + Cl⁻`, `Mn³⁺/²⁺`, plus `Mn²⁺` non-catalytic control) | **`M06/def2-TZVPP` & `PBE0-D3BJ/def2-TZVPPD`** (avoid `M06-2X`/`ωB97M-V` alone for 3d metals). **Spin-conserved check:** `Fe³⁺` product is **sextet `6`** (BS `4` is spin-flip); `Mn³⁺` product is **BS quintet `5`** (septet `7` is spin-flip). Benchmark: Umek 2022 (`9` catalytic cations + `Mn²⁺` exception). |
| **`P4`** | `AC \| OS \| SM` | **Spin-resolved `HDA⁻ + ³O₂` initiation (BS/MECP), `HO₂•` (`66.4×` higher at pH 5.5) / `ONOOH` (`95.2%` vs `20.1%`), & `LEUCO + DAQ` cross-redox Marcus ET** | `ωB97M-V/def2-TZVPPD` + `2–3 H₂O` shell around `O₂•⁻`/`OH⁻`; `%mecp` for `³O₂`, 4-pt Nelsen `λ` for cross-redox. Benchmark: Iuga 2011 `k(DA + •OOH) = 2.23e5 M⁻¹s⁻¹`. |
| **`P5`** | `SQ \| OS \| SM` | **Toxic redox cycling `DASQ•⁻`/`DASQ_zw`/`AC•⁻` + `³O₂ → Q + O₂•⁻` Marcus 4-pt outer-sphere ET** + `1,4-BQ` anchor & `4-SMe-AC•⁻/4-SMe-AC` check | `ωB97X-D4`/`M06-2X/def2-TZVPPD SMD` + `2–4 H₂O`; benchmark `λ(O₂/O₂•⁻) ≈ 1.97 eV`. **Critical trap:** `O₂(g,1 atm)/O₂•⁻` (`−0.33 V`) vs `O₂(aq,1 M)/O₂•⁻` (`−0.16 to −0.18 V`, `+0.171 V` shift). |
| **`P6`** | `SQ \| IS \| SM` | **Non-enzymatic repair hierarchy:** neutral **`AscH⁻ + lac_sq•` (`−1`)** validated TS + `BH₄`, `Edaravone⁻`, **`EGT` (revised 2026 `+0.45 ± 0.02 V`)**, `UrateH⁻`, & **`GSH → GSSG•⁻` pro-oxidant sink** | `ωB97M-V/def2-TZVP` TS+IRC → `TZVPPD` SP, dual-branch stability, `reweight_orca_hessian.py`. Reject 1D Eckart when `V₁ < 2kT` (use Wigner/CVT+SCT). |
| **`P7`** | `SQ \| IS \| SM` | **`SQ• + O₂•⁻` branching:** outer-sphere ET (`Q + HO₂⁻`) vs **inner-sphere C–O hydroperoxide coupling (`6-OHDA`-like precursor)** | `BS(1,1)` singlet vs triplet `C···O` scan (`3.5 → 1.4 Å`) at `ωB97M-V/def2-TZVPPD` + Yamaguchi projection + `2–3 H₂O`. |
| **`P8`** | `SQ \| MC \| CL` | **Human NQO1 active-site cluster** (`PDB: 1D4A/1DXO/2F1O`): `LFH⁻/LFH₂ + Tyr128'/His161` obligate 2e⁻ `H⁻` transfer (`DAQ` vs `AC`) vs stepwise `SET` | `~80–120 atoms`, `ωB97X-D4/def2-SVP` → `ωB97M-V/def2-TZVPPD` dielectric sweep (`ε = 4, 10, 78.4`). Closed-shell RKS `H⁻` IRC vs `BS(1,1)` `SET`. |
| **`S1`** | `SQ \| MC \| CL` | *(Stepping Stone)* **`COMT` (`Mg²⁺/SAM`)** *O*-methylation (`DA → 3-MT`) redox firewall | Full QM `Mg²⁺` + primary sphere (Patra & Kulik 2016: `ΔG‡ ≈ 21–22` vs exp `18–19 kcal/mol`). |
| **`S2`** | `SQ \| MC \| CL` | *(Stepping Stone)* **`GSTM2-2` authentic `4-S-GS-LEUCO` conjugation & redox stability** | Full conformer-sampled `GSH` (not `C4_SMe` or `COACH/3-21G`) + `P5`-matched `O₂` Marcus ET. |

> [!TIP]
> **Precision Constants Verified for Follow-Up ORCA Scripts** (from [`05_verification_report.md`](05_verification_report.md)):
> - Exact `1 atm → 1 M` standard-state correction: **`+1.894 kcal/mol`** at `298.15 K` and **`+1.995 kcal/mol`** at `310.15 K` (vs repo-inherited `+1.96`).
> - Exact `1 M → 55.5 M` explicit water correction: **`−2.380 kcal/mol`** at `298.15 K` and **`−2.475 kcal/mol`** at `310.15 K`.
> - Exact pH 5.5 vs 7.4 ratios: `DA` reactive fraction **`79.4×`**, `HO₂•` **`66.4×`**, `ONOOH` **`95.2%` vs `20.1%`**, `DASQH•` **`13.7%` vs `0.2%`**.

---

## 4. Recommended Follow-Up DFT Campaign Order

1. **P0 — Remediations & Controls (`~17–34×`):** *(Doc/ledger cleanups for `README.md`, `FINDINGS.md`, `build_ledger.py`, and `reaction_matrix.csv` from `4c14a15` were already closed by later commits.)* Still open: run matched **ROHF-DLPNO-CCSD(T)/`TightPNO`** on catechol + phenol stacked pairs to bound the UHF `⟨S²⟩ = 1.24–1.58` bias and re-score `catechol__lac`/`__sqa` at `ωB97M-V/def2-TZVPPD` (the 3-water `O₂•⁻·(H₂O)₃` internal-stability pilot is complete).
2. **P1 — Fastest High-Signal Pilots (`~17–27×`, ~1–2 days on 8–16 cores):**
   - **`P1.1` (`P5` pilot):** `E°'₇`, `pKₐ(DASQH•)`, & 4-pt `λ_in` on `DAQ/DASQ_zw`, `AC/AC•⁻`, `4-SMe-LEUCO`, and `1,4-BQ/BQ•⁻`. *(Gate: reproduces `λ(O₂/O₂•⁻) ≈ 1.97 ± 0.25 eV` and `pKₐ ≈ 4.7 ± 1.0`, and tests whether `AC•⁻` shifts `E°'₇` negative vs `DASQ_zw`.)*
   - **`P1.2` (`P6a` pilot):** Physiological neutral **`AscH⁻ + lac_sq•` (`−1`)** NEB-TS → OptTS → IRC + Hessian.
   - **`P1.3` (`P2` thermo pilot):** Aqueous `AC` vs zwitterion vs `AC_QM` vs `5,6-DHI` (gate: `AC_QM` `+4 to +8 kcal/mol` above `5,6-DHI`).
3. **P2 — Core Small-Molecule Pathways (`~110–190×`):** Full **`P1`** (DOQ relays), **`P2`** (`AC→DHI` + WT α-synuclein Lys/Met), **`P6` + `P5`** (full repair panel vs `O₂`), **`P4` + `P7`** (ROS/RNS & `SQ• + O₂•⁻`).
4. **P3 — Large Clusters & 3d Metals (`~260–490×`):** **`P8`** (`NQO1`), **`P3`** (`Fe/Cu/Mn` + `Mn²⁺` control), and Stepping Stones **`S1` (`COMT`) / `S2` (`GSTM2-2`)**.

---

## 5. Mechanistic Synthesis, Non-H-Donor Diversions (`D1`–`D3`), `CysSS•` Post-Handoff Fate & Small-Scale MD Pipeline (`06`–`09`)

Updated at commit **`952e8cb`** for low-memory CPU VMs (`~420–760 MB` RAM, `<1.2 GiB` disk guard) and site presentation:

- **Interactive site presentation (`06_`):** Reframed `docs/index.html` blueprint leading with the `NQO1 P187S` puzzle, **DHLA**, and **GSTM2 `4-S-GS-LEUCO`**, clickable SVG/mobile branch map with 3-slot inspector, 3-layer toggle + negative/retracted lane + reserved `md_ensemble` flag, inline verified `<script id="branch-data" type="application/json">` (11 branches, 14/14 checks), and `scripts/check_site_data.py` spec.
- **Pruning, CysSS• fate and non-H-donor diversions (`07_`):** Proposed rate scenarios and bounded contact checks; see the [corrected crossover table](07_pathway_diversion_and_persulfide_fate.md#23-explicit-kinetic-competition-inequality-and-the-pulse-radiolysis-trap) and [actual work](IMPLEMENTATION_LEDGER.md).
- **External notebook audit & small-scale MD pipeline (`08_`):** Audits the 64-post `nqo1.wordpress.com` RSS snapshot through 2026-12-19 with a strict `data/external_nqo1_wp_manifest.json` anti-leakage template (`0/9` eligible for `[Experimental Evidence]`), and ranks VM-budgeted MD (**`MD-3` → `MD-1` on low-memory CPU VM; `MD-2` full NQO1 `WT`/`P187S` dimer on Colab/T4 GPU**).
- **Independent verification (`09_`):** Full programmatic stoichiometry/spin-parity (32/32 species, 14/14 equations), numeric/JSON cross-check, RCSB PDB check (`1D4A`/`1DXO`/`2F1O`), and strict zero-identifier hygiene sweep — **Verdict: PASS** after 6 factual/formula fixes and 1 provenance note.

## 6. Complete Review Reports

- [`01_repo_full_audit.md`](01_repo_full_audit.md) — File-by-file audit, DFT methodology review, species inventory, and 17-item bug/discrepancy ledger (`4c14a15`).
- [`02_aminochrome_mechanistic_map.md`](02_aminochrome_mechanistic_map.md) — Citation-backed dopamine → aminochrome → 5,6-DHI cascade & DFT benchmark table.
- [`03_semiquinone_detox_map.md`](03_semiquinone_detox_map.md) — Citation-backed semiquinone redox-cycling, non-enzymatic repair (incl. 2026 ergothioneine), NQO1, GSTM2-2, COMT, SOD & VMAT2 map.
- [`04_uninvestigated_dft_pathways_roadmap.md`](04_uninvestigated_dft_pathways_roadmap.md) — Full balanced equations, charge/spin notations, DFT protocols, pitfalls, and P0→P3 execution matrix.
- [`05_verification_report.md`](05_verification_report.md) — Independent verification of `01`–`04` (stoichiometry/spin-parity Python checks, citations, precision constants).
- [`06_site_presentation_pipeline.md`](06_site_presentation_pipeline.md) — Interactive branch-map spec, hero/lead-case reframe (DHLA & GSTM2), inline JSON, and `scripts/check_site_data.py` blueprint.
- [`07_pathway_diversion_and_persulfide_fate.md`](07_pathway_diversion_and_persulfide_fate.md) — `DOPAL` audit, freeze/prune table, `CysSS•` cytosolic fate inequality, and non-H-donor diversions `D1`–`D3`.
- [`08_small_scale_md_and_nqo1_pipeline.md`](08_small_scale_md_and_nqo1_pipeline.md) — `nqo1.wordpress.com` provenance audit, manifest template, and VM-budgeted `MD-1`/`MD-2`/`MD-3` pipeline.
- [`09_followup_pipeline_verification.md`](09_followup_pipeline_verification.md) — Independent verification report for `06`–`08` at `952e8cb` (**PASS**).
