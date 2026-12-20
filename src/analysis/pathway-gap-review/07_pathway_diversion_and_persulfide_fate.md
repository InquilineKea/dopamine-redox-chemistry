# Pathway Diversion & Post-Handoff Fate of the Cysteine-Persulfide Radical (`CysSS•`)

## Current follow-up: which diversions survived the first checks?

1. **Sulfur radical fate / pH.** The two PBE0 initializations agree for the rigid 2.75 Å methylthiolate contact (−2.22 electronic kcal/mol; roughly 30% Mulliken spin on methylthiolate). At 3.45 Å the contact is still −1.71, so the shorter distance only adds about 0.51 kcal/mol of stabilization; this is not a validated hemibond. The two 2.85 Å O₂ nominal-doublet starts converge to essentially the same broken-symmetry solution (⟨S²⟩ ≈ 1.761 vs 0.750), rejected as a pure doublet. [Full methods, raw results and limits](IMPLEMENTATION_LEDGER.md). Compared with the original pH proposal, the [recalculated scenario](diversion-gate-reanalysis.json) shows why a **77× thiolate decrease is not a 77× reduction in total radical loss**: if the assumed direct O₂ term stays at 102 s⁻¹, shifting pH 7.4 → 5.5 reduces the sum of those two competing terms only **1.09–1.88×**. The model crossover shifts from **32.7–57.0 nM to 30.0–30.4 nM**. With no direct oxygen term the thiolate component scales 77× by construction. This is an assumption sensitivity check, not a prediction of superoxide emission or vesicular chemistry.
2. **DOPAL–carnosine.** A reported reaction signal does not assign the product, and the later [LC–MS/MS study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8527522/) did not detect a DOPAL–carnosine conjugate. The proposed dehydration-product composition C₁₇H₂₀N₄O₅ gives **m/z 361.15065 [M+H]⁺ or 359.13609 [M−H]⁻**. These are theoretical targets, not detections or structural assignments; an open imine and cyclic isomer share them. Use product fragments and authenticated controls before computing named-adduct oxidation. [DOPAL hydrate/explicit-water controls](../redox-mechanism-notes/DOPAL_BRANCH.md) are separate and complete at their stated levels.
3. **Zn/Fe competition.** Under an ideal matched one-ligand, 1:1 model, ( [ZnL]/[FeL]=(K_{Zn}/K_{Fe}) (a_{Zn}/a_{Fe}) ). Even 100× more **free** zinc yields only a tie if iron's conditional affinity is 100× greater. This is a sensitivity example, not a measured zinc or iron affinity. The [aqueous Fe(III) dopamine study](https://pubmed.ncbi.nlm.nih.gov/16634598/) finds pH-dependent mono/bis/tris complexes; the [Zn(II) dopamine study](https://doi.org/10.1002/cjoc.200990179) uses a different solvent/ionic-strength regime. Do not divide those constants or assume the aquo ions dominate, and do not substitute a fixed cluster for a measured competition experiment. A matched speciation/product check is the next gate; no new metal DFT or experiment was run.

The dated proposals below are retained for provenance. Where they give untested product structures, idealized metal exchanges, expected compute times or single-number thresholds, use the gates above. [Numerical inputs and reproducible scenario script](diversion-gate-reanalysis.json).


**Current decisions:** [Queue policy](QUEUE_POLICY.json) specifies what to keep, limit, freeze or prune, without deleting data. [Execution tracker](SWARM_EXECUTION_TRACKER.md) and [implementation ledger](IMPLEMENTATION_LEDGER.md) reflect later accepted, rejected and pending calculations. The pruning table records the original review, not a warrant to ignore newer results.

**Scope:** Independent chemistry audit of this repository's branch snapshots (`DOPAL_BRANCH.md`, `INTERCEPTION_MAP.md`, `GAP_MAP.md`, `recombination-path/`, `matched-donor-fate/`, `polarized-basis/`, `LIPOATE_AND_ANTIOXIDANTS.md`, `thiol-reduction-vs-trapping/`, `oxygen-repair-benchmark/`) cross-checked against existing public campaign logs (`nqo1.wordpress.com` posts #3, #7, #8, #12–13, #42–43) to eliminate duplication and stop low-information queue sprawl.

**Bottom line:** The repo already has clean *endpoint* evidence that `CysSS•` recombination is exothermic (`−20.91 kcal/mol` PBE; `−37.49 kcal/mol` xTB) and that covalent `O₂` addition to an allyl perthiyl analog (`allylSS• + ³O₂ → allylSSOO•`) is strongly *uphill* at DFT (`+14.26` to `+25.76 kcal/mol`). What is **not** resolved is whether `CysSS•` recombination actually *wins* at physiological radical concentrations (`[CysSS•] ≪ nM`), where second-order self-recombination (`2 k_rec [CysSS•]²`) collapses and pseudo-first-order leaks—especially **thiolate `2c–3e⁻` hemibonding followed by `³O₂` electron transfer to superoxide (`O₂•⁻`)**—can dominate even with slow rate constants. On the intervention side, the campaign should stop piling up polyphenol/thiol H-donors and instead test **three mechanistically orthogonal pathway diversions** acting at separate nodes of the network.

---

## 1. Audit of `DOPAL_BRANCH.md` (6 PBE Checks), `INTERCEPTION_MAP.md`, and Target Pruning

### 1.1 Exact Audit of the 6 Completed PBE Endpoints on DOPAL / DOPAC

Source records: `analysis/redox-mechanism-notes/DOPAL_BRANCH.md`, `dopal-pbe-endpoints.json`, and `dopal-branch-evidence.json`.

**What was computed:** Six single-point restricted Kohn–Sham calculations (`PySCF 2.14.0`, `PBE/6-31+G`, `DF-J/def2-universal-jfit`, `ddCOSMO` water `ε = 78.3553`, solvent `Lebedev 7 / lmax 3`, coarse `XC grid 0` with `15,672–17,992` points, 1 thread, 560 MB configured, peak RSS `403–444 MiB`, wall `53–74 s`/point) evaluated on **frozen lowest-energy `GFN2-xTB/ALPB` water geometries** (one conformer per state; no PBE geometry relaxation, no frequencies, no free-energy corrections, no open-shell semiquinone PBE points).

| Species / State | Charge | `2S+1` | `E_PBE` (Eh) | XC Points | Wall (s) | Peak RSS (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| `DOPAL` aldehyde (`cat`, `C₈H₈O₃`) | 0 | 1 | `−534.71415872` | 16,912 | 55.1 | 413.7 |
| `DOPAL` aldehyde (`quinone`, `C₈H₆O₃`) | 0 | 1 | `−533.47636966` | 15,672 | 52.9 | 403.2 |
| `DOPAC` neutral acid (`cat`, `C₈H₈O₄`) | 0 | 1 | `−609.88819243` | 17,992 | 73.6 | 443.9 |
| `DOPAC` neutral acid (`quinone`, `C₈H₆O₄`) | 0 | 1 | `−608.65037353` | 16,752 | 71.4 | 431.9 |
| `DOPAC⁻` carboxylate (`cat`, `C₈H₇O₄⁻`) | −1 | 1 | `−609.43231252` | 17,376 | 66.1 | 437.7 |
| `DOPAC⁻` carboxylate (`quinone`, `C₈H₅O₄⁻`) | −1 | 1 | `−608.20278681` | 16,136 | 63.5 | 427.7 |

Independently recomputed matched two-H ring-oxidation exchanges (`X_cat + DOPAL_quinone → X_quinone + DOPAL_cat`, conversion `627.509474 kcal/mol·Eh`):

| Comparator vs. `DOPAL` aldehyde | `GFN2-xTB` ΔE (kcal/mol) | `GFN2-xTB` conformer envelope | `PBE/6-31+G` ΔE (kcal/mol) | What it actually proves |
|---|---:|---:|---:|---|
| `DOPAC⁻` carboxylate (`q = −1`) | `−8.72` | `[−12.90, −3.52]` | **`−5.185`** | Negative charge on the side chain stabilizes ring oxidation thermodynamically relative to neutral `DOPAL` aldehyde; effect shrinks by `3.53 kcal/mol` moving from xTB to PBE. |
| `DOPAC` neutral acid (`q = 0`) | `+0.35` | `[−6.29, +4.45]` | **`+0.019`** | Removing the aldehyde (→ `−COOH`) without deprotonation leaves ring 2H redox energetics **indistinguishable from zero**. |
| `DOPAL` gem-diol hydrate (`q = 0`) | `−1.09` | `[−7.00, +4.62]` | *not run* | Unresolved at xTB; 1H channels diverge sharply (`+3.26` para, `−0.55` meta) but lack DFT verification. |
| Dopamine free base / ammonium | `−2.69` / `−0.14` | both cross zero | *not run* | Unresolved at xTB; no DFT check yet. |

**Key methodological caveats (do not over-claim these 6 points):**
1. **No polarization functions or fine grid:** `6-31+G` lacks `d/p` polarization functions, and `XC grid 0` (`~16–18k` points) is too coarse for quantitative `±1–2 kcal/mol` claims. Treat `−5.185 kcal/mol` as a robust **sign** check (anion effect survives DFT), not a final redox potential shift (`ΔE° ≈ 112 mV` if naively divided by `2F` — do *not* quote this as aqueous `E°` without solvation/explicit-water/conformer sampling).
2. **Continuum over/under-stabilization of the `−1` carboxylate:** `ddCOSMO` without explicit counterions or H-bonding waters frequently distorts gas-to-water electrostatic shifts between an extended `−CH₂COO⁻` catechol and a dipole-reversed *o*-quinone. A single frozen xTB conformer cannot capture intramolecular `COO⁻···HO` H-bonding differences between `cat` and `quinone`.
3. **Aldehyde vs. ring separation is confirmed—and creates a hidden trap:** ALDH oxidation (`DOPAL → DOPAC⁻`, dominant physiological microstate at pH 7.4 since `pKₐ ≈ 4.7`) detoxifies the *aldehyde electrophile* but leaves the catechol ring **5.2 kcal/mol more easily oxidized** (at this model level) than neutral `DOPAL`! That directly motivates targeting the DOPAL aldehyde via a **non-oxidative route** or testing whether the trap shifts ring `E°` in the opposite direction (Diversion 2 below).
4. **Still open on the DOPAL branch:** (a) single-point `PBE/def2-SVPD` (grid 1) on the **hydrate** (`cat` + `quinone`) and **one-H semiquinone** microstates (`DOPAC⁻` `sq_para`/`sq_meta`), (b) intramolecular H-bond conformer check for `DOPAC⁻`, and (c) experimental/literature population weighting of `DOPAL` aldehyde vs. gem-diol hydrate (~70–90% hydrated in dilute neutral buffer in solution-NMR studies; `DOPAL_BRANCH.md` cites `PMC3143656`).

### 1.2 Audit of `INTERCEPTION_MAP.md` & `GAP_MAP.md`

`INTERCEPTION_MAP.md` is conceptually clean—it correctly separates *upstream quinone interception* (`GSTM2 + GSH`), *two-H dithiol reduction* (`DHLA`), *one-H radical repair* (`AscH⁻`, `CysSSH`, `Trolox`), *reporter controls* (`TEMPOL`, `DEPMPO`, ergothioneine), and *side-chain metabolism* (`DOPAL`/`DOPAC`). Its main blind spot is structural: **it draws the post-handoff branch as a single dotted box (`OX: Propagation, or other products`) without naming the actual cytosolic sink (`[CysSS∴SG]•⁻ + ³O₂ → CysSSSG + O₂•⁻`) or separating `pH`/thiolate effects from direct `RSS• + ³O₂` addition.** It also omits any non-redox electrophilic carbonyl trap or redox-inert metal-competition node.

### 1.3 Ruthless Target Pruning Table (Freeze / Prune / Keep)

Every sprawling side-queue drains VM wall-time from the core mechanistic question (`Does CysSS• terminate safely, and what non-H-donor levers divert the pathway?`).

| Queue / Molecule Family | Repo Location | Current Status | Action | Rationale |
|---|---|---|---|---|
| **Modafinil and sulfone** | `cell-delivery-chemistry/modafinil-path/` | Initial capped PBE attempts failed; later [fixed-geometry electronic checks](../sulfur-donor-panel/cell-delivery-chemistry/modafinil-path/uncapped-search/README.md) do not establish a DFT saddle or product fate. | **PRUNE from active queue** | Keep both negative and converged work. Do not claim a propagation pathway or therapeutic result from an xTB oxygen endpoint. |
| **`selenium-followup` pending matrix (109 rows)** | `analysis/sulfur-donor-panel/selenium-followup/followup.csv` | **116 total rows: 7 accepted, 109 `pending_or_failed`**; full selenoneine selone/selenol & GSH/GSSH adduct DFT failed/lost | **FREEZE** | Head-group `MeSeH` vs `MeSH` (`−8.09` PBE / `−8.21` PBE0) already answers the BDE question; even `MeSeH` is **uphill** on the cyclic radical (`+7.62 kcal/mol` recorded). Do not burn VM cycles on 109 selone/tautomer/ecp rows unless a specific biological lead demands it. |
| **Extra polyphenol / H-donor screens** (resveratrol, curcumin, extra melatonin metabolites, bucillamine repeats, Trolox analogs) | `nqo1.wordpress.com` posts #7, #8, #12, #14; `nitroxide-controls/` | CGA HAT barrier already pinned via **59 ORCA jobs + CASSCF/NEVPT2** (`+10 to +16 kcal/mol`); melatonin metabolites & bucillamine screened in post #7 (`M06-2X`) | **PRUNE / STOP** | Pure diminishing returns and **duplicates `nqo1.wordpress.com`**. The `SQ•` H-donor ladder is saturated; adding a 10th antioxidant will not resolve post-handoff radical fate or non-redox diversion. |
| **Unvalidated `allyl-Sn` / DATS-to-allylH permutations** | `analysis/sulfur-donor-panel/allyl-polysulfides/`, `cell-delivery-chemistry/allyl_saddles_*.json` | 4 Sella allyl-perthiol saddle trials failed IRC (`<30i cm⁻¹` or `forward/reverse: False`); `allyl-O₂` and `allylS₄` already done at PBE/def2-SVPD | **FREEZE (keep `allylS₄` benchmark only)** | `allylSS•` is a clean *computational surrogate* for `RSS• + O₂`, NOT a physiological dopamine-neuron donor. Stop running extra `allylSSH` H-transfer saddles or polysulfide chain-length permutations. |
| **Superoxide vibrational overtone ladder** | `analysis/sulfur-donor-panel/selenium-followup/superoxide-ladder.png` | Calculated `0→1` (`1222 cm⁻¹`) is **`+132 cm⁻¹` off** the `~1090 cm⁻¹` photodetachment benchmark | **PRUNE** | Failed quantitative calibration; off-axis from dopamine interception kinetics. |
| **Peptide fragment truncation panel** (`Cys-Gly`, `γ-Glu-Cys`, `GSHEt`) | `thiol-reduction-vs-trapping/ester-fragment-controls/` | `NAC (−6.38/+2.79)` & `NACET (−5.23/+3.94)` complete; 4 peptide rows incomplete / SCF failed | **FREEZE (keep `NAC`/`NACET`)** | Esterification only shifted H-donation by `+1.15 kcal/mol` without changing signs. Finish the **1 missing oxidized full `GSH–C4` adduct** point (`GAP_MAP.md` order #3) and freeze intermediate truncations. |
| **Intact `DHLA` S-methyl cap matrix** | `LIPOATE_AND_ANTIOXIDANTS.md` | All 4 first-H endpoints to aminochrome uphill at xTB (`+7.83` to `+15.06`); C8-cap PBE confirmed uphill (`+17.70`) | **CAP AT 1–2 POINTS** | Finish the single failed intact `DHLA` C6-radical PBE check (or close on C8-cap + intact distal PBE split `+20.95 / −26.19 → −5.24`) only if testing a *concerted* 2H path; do not expand S-alkyl analogs. |
| **`CysSS•` post-handoff fate & `2×2` repair gate** | `matched-donor-fate/REPAIR_2X2.md`, `recombination-path/` | PBE/PBE0 `2×2` done; `CysSS• → CysS₄Cys` endpoint done (`−20.91` PBE); **Rigid cysteine/O₂ and methylthiolate proxy points are [now archived](IMPLEMENTATION_LEDGER.md); actual glutathione and validated paths are not.** | **KEEP — #1 PRIORITY** | Tests selected electronic states and poses; kinetics and actual product fate remain separate. |
| **Ascorbate + cyclic SQ hybrid midpoint check + Full `GSH–C4` oxidized endpoint + `DOPAL` hydrate PBE** | `GAP_MAP.md` items #2–3; `DOPAL_BRANCH.md` | High leverage, small bounded point counts (`2–4` single points each) | **KEEP (bounded)** | Closes the remaining active contradictions without opening new compound panels. |
| **Non-redox diversions (`DOPAL`–carnosine, `Zn²⁺` vs `Fe²⁺/³⁺`, `pH`/thiolate gate)** | *New — Section 3 below* | Not yet run in repo | **KEEP — NEW TRACK** | Tests genuinely orthogonal mechanisms instead of more H-donors. |

---

## 2. Deep-Dive: Post-Handoff Fate of Cysteine-Persulfide Radical (`CysSS•`)

### 2.1 Exact Repo Baseline: What Is Already Computed (and What Is Not)

1. **Handoff thermochemistry (`matched-donor-fate/REPAIR_2X2.md`):**
   - Matched `PBE/6-31+G` (`DF-J`, `ddCOSMO` water, grid 0): `CysSSH → DA-SQ•` is `−11.67 kcal/mol`; `CysSSH → LAC-SQ•` is `−2.50 kcal/mol`. Ascorbate monoanion is `−12.96 / −3.79 kcal/mol` (Asc leads by `1.29 kcal/mol`).
   - Matched **`PBE0/6-31+G` flips the donor order:** `CysSSH` is `−13.05 / −4.88 kcal/mol` vs. `AscH⁻` `−12.47 / −4.30 kcal/mol` (`CysSSH` leads by `0.58 kcal/mol`). Both functionals keep the shared `LAC−DA` cyclic penalty (`+9.17` PBE; `+8.17` PBE0).
   - **Separated vertical ET control** confirms protonated `CysSSH` does **not** transfer an electron first (`+59.68 / +73.01 kcal/mol`, `⟨S²⟩ = 0.75144`), whereas deprotonated `CysSS⁻` is far easier (`+12.49 / +25.82 kcal/mol`)—note `CysSS⁻` is likely the dominant physiological form because persulfides have `pKₐ ≈ 4.3–6.2`, `1–3` units below parent thiols!
   - **Path status (`cys-saddle-continuation-evidence.json`, `cys-mass-weighted-trace.json`):** The best `GFN2-xTB` dimer candidate for `CysSSH + LAC-SQ•` (`seed R-3`, `fmax = 0.0204 eV/Å`, `S–H = 1.460 Å`, `O–H = 1.394 Å`, one imaginary mode `464.85i cm⁻¹`, `dSH = −0.710`, `dOH = +0.879`) descends to `O–H = 0.978 Å` (`−1628.8551 eV`, acceptor side) and `S–H = 1.406 Å` (`−1628.2234 eV`, donor side — only **`0.062 kcal/mol`** below the saddle). In the bounded discrete mass-weighted trace (`130` steps), the acceptor side reached `O–H = 0.981 Å` (`fmax = 0.329 eV/Å`, step cap), while the **donor side stalled at `S–H = 1.431 Å / O–H = 1.439 Å` (`fmax = 0.0452 eV/Å`)**. Thus the handoff is still candidate-level, not a verified IRC.

2. **Recombination endpoints (`REPAIR_2X2.md`, `recombination-path/README.md`, `polarized-basis/README.md`):**
   - **Intact cysteine tetrasulfide (`2 CysSS• → Cys-S₄-Cys`, S–S ≈ 2.04, 2.08, 2.04 Å):**
     - `GFN2-xTB/ALPB`: **`−37.49 kcal/mol`**
     - `PBE/6-31+G` (`ddCOSMO`, grid 0, `26,920` pts, `237.7 s`, `519.6 MiB`): **`−20.91 kcal/mol`** (`CysRad ⟨S²⟩ = 0.75069`; `ΔE = E_dimer − 2 E_rad = −2237.57496 − 2(−1118.77082) Eh`)
     - *Missing:* `PBE0` dimer energy for `Cys-S₄-Cys`, and a full glutathione reaction. Rigid cysteine/O₂ and methylthiolate geometries are now [tested separately](IMPLEMENTATION_LEDGER.md), not a matched reaction-path benchmark.
   - **Allyl perthiyl analog (`allylSS•`, `fate-dft-final.json`, `polarized-basis/README.md`, `recombination-path/evidence.json`):**
     - Spin delocalization on isolated `allylSS•` (`PBE/6-31+G`, `S_in–S_out = 1.948 Å`): **`S_in = +0.393`, `S_out = +0.617`** — proving the radical is genuinely π*-delocalized across *both* sulfurs (unlike localized `RS•`).
     - Rigid middle-S–S recombination scan (`PBE/6-31+G`, `E − E(triplet, 5.00 Å)`):
       - `5.00 Å`: **BS** `−0.09 kcal/mol` (`⟨S²⟩ = 0.992`, frag spin `+0.99 / −0.99`, accepted); **T** `0.00 kcal/mol` (`⟨S²⟩ = 2.002`, `+1.00 / +1.00`).
       - `3.40 Å`: **BS** **`−5.13 kcal/mol`** (`⟨S²⟩ = 0.410`, `+0.63 / −0.63`, accepted — strong singlet stabilization already `1.3 Å` outside bond distance!); **T** `+0.85 kcal/mol` (`⟨S²⟩ = 2.002`, repulsive).
       - `2.60 Å`: BS collapsed to RKS (`⟨S²⟩ = 0.000`, rejected); **T** `+14.35 kcal/mol` (`⟨S²⟩ = 2.001`).
       - `2.10 Å`: BS collapsed (`⟨S²⟩ = 0.000`, rejected); **RKS** **`−13.72 kcal/mol`** (accepted).
       - Full relaxed `2 allylSS• → allyl-S₄-allyl` (`S–S = 2.031, 2.083, 2.028 Å`): **`−36.55`** (`xTB`), **`−20.20`** (`PBE/6-31+G`), **`−29.90 kcal/mol`** (`PBE/def2-SVPD`, grid 1). `PBE0/def2-SVPD` dimer timed out at 190 s cap.
     - **CRITICAL GEOMETRY CHECK on `cell_allyl_O2_adduct.xyz` (`fate-dft-final.json`):**
       - Bond lengths: `S_in–S_out = 2.007 Å` (lengthened `+0.059 Å` from `1.948 Å`), `S_out–O10 = 1.628 Å`, `O10–O11 = 1.381 Å`, `S_out–O11 = 2.494 Å`, `S_in–O11 = 2.488 Å`. This is a **bent perthiyl-peroxyl (`RSS–O–O•`)** with `O11` leaning back toward `S_in` — **not** a localized `ROO•`! Mulliken spin is spread across four atoms: `S_in +0.166`, `S_out +0.262`, `O10 +0.236`, `O11 +0.337`.
       - Energy vs. separated `allylSS• + ³O₂`: **`−56.21 kcal/mol` (`GFN2-xTB`, massive ~80 kcal/mol failure!)** vs. **`+25.76` (`PBE/6-31+G`)**, **`+14.26` (`PBE/def2-SVPD`)**, and **`+23.06 kcal/mol` (`PBE0/def2-SVPD`)**.
       - *Bottom line from repo data:* Direct covalent `O₂` addition breaks the `~3–4`-electron π* stabilization of `RSS•` and is **endothermic by `+14 to +26 kcal/mol` at DFT**. Note that GFN2-xTB gets the *wrong sign by 70–80 kcal/mol* and must **never** be used for `RSS• + O₂`.

### 2.2 Complete Post-Handoff Reaction Network in Cytosol (`[O₂] ≈ 10–30 µM`, `[GSH] ≈ 1–5 mM`, `[CysSS•] ≪ nM`)

Every equation below is verified for **atom conservation, net charge, and `2S+1` spin-parity** (using physiological zwitterionic `CysSS• = C₃H₆NO₂S₂`, `q = 0`, `2S+1 = 2`; physiological `GSH⁻ = C₁₀H₁₆N₃O₆S⁻`, `q = −1`, `2S+1 = 1`, and its deprotonated thiolate `GS²⁻ = C₁₀H₁₅N₃O₆S²⁻`, `q = −2`, `2S+1 = 1` — written concisely below with sulfur charge noted).

| Branch | Balanced Equation (charge, `2S+1`) | Rate Law | What Literature & Repo Tell Us |
|---|---|---|---|
| **A. Recombination** (termination sink) | `2 CysSS• (0, 2)` → `Cys–S₄–Cys (0, 1)` | `R_A = 2 k_rec [CysSS•]²` | `k_rec ≈ 1.5–1.9 × 10⁹ M⁻¹ s⁻¹` in water (near diffusion-controlled; Pratt/Chauvin). Exothermic (`−20.91` PBE; BS singlet attractive at `3.40 Å`). **But second-order in a trace radical!** |
| **B. Direct `O₂` Addition** (perthiyl-peroxyl) | `CysSS• (0, 2) + ³O₂ (0, 3)` ⇌ `CysSSOO• (0, 2)` → (`+ GSH⁻`) `CysSSOOH + GS•` | `R_B = k_O2^eff [O₂] [CysSS•]` (effective rate limited by pre-equilibrium `K_O2` × downstream trapping) | Historically contested: Everett & Wardman (1995) pulse radiolysis gave `k_O2 ≈ 5.1 × 10⁶ M⁻¹ s⁻¹`, whereas Chauvin & Pratt (2017/2019) saw **no detectable `O₂` effect** on `RSS•` decay. Matches our repo's `allylSS• + O₂` DFT result (`+14.26` to `+25.76 kcal/mol` uphill). Compare vs. localized thiyl `CysS• + ³O₂ ⇌ CysSOO•` (`k ≈ 10⁹ M⁻¹ s⁻¹`, near-thermoneutral). |
| **C. Candidate thiolate `2c–3e⁻` route** (not established) | **(C1)** `CysSS• (0, 2) + GS²⁻ (−2, 1)` ⇌ `[CysSS∴SG]•²⁻ (−2, 2)` <br> **(C2)** `[CysSS∴SG]•²⁻ (−2, 2) + ³O₂ (0, 3)` → `CysSSSG⁻ (−1, 1) + O₂•⁻ (−1, 2)` | `R_C = k_GS^eff [GS⁻] [CysSS•]` | Analogous to the classic **`GSSG•⁻ + ³O₂ → GSSG + O₂•⁻`** radical-sink-to-superoxide leak. Would yield superoxide without an isolable direct oxygen adduct **if both proposed steps occur**. Neither step is established for glutathione here. At pH 7.4 (`pKₐ(GSH) ≈ 8.9`), `3.065%` of `1–5 mM GSH` is `GS⁻` (**`30.7–153.3 µM`** — *higher than cytosolic `[O₂]`!*). |
| **D. Secondary H-Transfer / Sulfane Exchange** | **(D1)** `CysSS• (0, 2) + GSH⁻ (−1, 1)` → `CysSSH (0, 1) + GS•⁻ (−1, 2)` <br> **(D2)** `CysSS• (0, 2) + DA (0, 1)` → `CysSSH (0, 1) + DA-SQ• (0, 2)` <br> **(D3)** `CysSS• (0, 2) + CysSS⁻ (−1, 1)` → `CysSSS• (0, 2) + CysS⁻ (−1, 1)` | `R_D = k_D [X] [CysSS•]` | **D1** is strongly uphill (`BDE(S–H)` of `GSH` `~87` vs. `CysSSH` `~70 kcal/mol`, Δ ≈ `+17 kcal/mol`), unless coupled to `GS⁻`. **D2** (reverse repair of catechol) is uphill by `+11.67` (`PBE`) / `+13.05 kcal/mol` (`PBE0`) for `DA` and **`+2.50 / +4.88 kcal/mol` for `LAC`** — No kinetic inference follows for LAC. **D3** is a sulfur-atom/sulfane exchange that stays on the `RSS_n•` manifold (higher polysulfides have even lower S–H BDEs and greater spin delocalization). |

### 2.3 Explicit Kinetic Competition Inequality (and the Pulse-Radiolysis Trap!)

For recombination (**Branch A**) to beat `O₂`-driven propagation (**Branch B**) or the thiolate hemibond superoxide leak (**Branch C**), we must satisfy:

$$2\,k_{\text{rec}}\,[\text{CysSS}^\bullet] \;\gg\; k_{\text{O}_2}^{\text{eff}}\,[\text{O}_2] \;+\; k_{\text{GS}^-}^{\text{eff}}\,[\text{GS}^-] \;+\; k_{\text{D2}}\,[\text{LAC}]$$

where $k_{\text{O}_2}^{\text{eff}} = k_{\text{O}_2,\text{fwd}}\cdot\frac{k_{\text{trap}}[\text{H-donor}]}{k_{\text{O}_2,\text{rev}} + k_{\text{trap}}[\text{H-donor}]}$ and $k_{\text{GS}^-}^{\text{eff}} = k_{\text{hemi,fwd}}\cdot\frac{k_{\text{ET}}[\text{O}_2]}{k_{\text{hemi,rev}} + k_{\text{ET}}[\text{O}_2]}$.

Plugging in aqueous numbers (`k_rec = 1.7 × 10⁹ M⁻¹ s⁻¹`, `[O₂] = 20 µM`, `[GSH] = 3 mM` at pH 7.4 → **`[GS⁻] = 92 µM`**):

| Regime | `[CysSS•]` | `2 k_rec [CysSS•]` (`s⁻¹`) | Recomb. `t₁/₂` | `k_O2 [O₂]` (if `5.1×10⁶`) | `k_GS⁻ [GS⁻]` (if `10⁵–10⁶`) | Who Wins? |
|---|---:|---:|---:|---:|---:|---|
| Example high-radical pulse scenario | `1–10 µM` | `3,400–34,000` | `29–294 µs` | `102 s⁻¹` | `9.2–92 s⁻¹` | Initial recombination term is 18–306× the sum of the two assumed competitor terms |
| **Crossover with both terms on** | **`32.7–57.1 nM`** | `111.2–194` | `5.15–8.99 ms` | `102 s⁻¹` | `9.2–92 s⁻¹` | Equal initial per-radical loss in this constructed scenario |
| Illustrative dilute regime (not a measured cytosolic range) | `1 pM–1 nM` | `0.0034–3.4` | `0.29–294 s` | `102 s⁻¹` if that rate applies | `9.2–92 s⁻¹` if that effective rate applies | Sensitivity example; pathway ordering is not measured |

The recombination-only half-life is `1/(2 k_rec [R•]₀)`, not the combined-channel lifetime. The separate thiolate-only crossover is **2.7–27.1 nM**, and the oxygen-only crossover is **30.0 nM**. Both labels are conditional: the literature describes other persulfide systems, and the illustrative effective thiolate rate and radical concentrations were not measured for this cysteine system. Neither a positive electronic endpoint nor an unresolved spin state supplies an effective oxygen rate. [Current rigid-contact pilot and its limits](IMPLEMENTATION_LEDGER.md).

### 2.4 One Cheap VM DFT Calculation + One Decisive Bench Measurement

* **One cheap VM DFT calculation (as a bounded single-point pilot):**
  Run **two matched reactions** on **`CysSS•` (zwitterion)**—NOT allyl—at `PySCF 2.14.0`, **`PBE0/def2-SVPD`, `DF-J/def2-universal-jfit`, `ddCOSMO` water, `XC grid 1`** (single thread, `560–700 MB` cap, check `⟨S²⟩` and Mulliken spin):
  1. **Branch B check (perthiyl-peroxyl):** `CysSS• (C₃H₆NO₂S₂, q=0, 2S+1=2) + ³O₂ (O₂, q=0, 2S+1=3) → CysSSOO• (C₃H₆NO₄S₂, q=0, 2S+1=2)`. Recompute isolated triplet O₂ at the identical method, geometry convention, basis, continuum and grid settings used by the complex. Do not reuse a different grid or functional.
  2. **Branch C check (`2c–3e⁻` hemibond + `O₂•⁻` release, using compact `CH₃S⁻` model for `GS⁻` to bound the model size):**
     - `CysSS• (0, 2) + CH₃S⁻ (−1, 1) → [CysSS∴SCH₃]•⁻ (C₄H₉NO₂S₃⁻, −1, 2)` — verify **S–S hemibond distance `~2.6–2.9 Å`** and **delocalized Mulliken spin `~0.5` on `CysSS` / `~0.5` on `SCH₃`** (no unphysical dissociation!).
     - Vertical/adiabatic ET to `O₂·(H₂O)₃` (reusing the **already stability-verified three-water oxygen cluster** in `oxygen-repair-benchmark/README.md`, `q = −1`, `2S+1 = 2`, 98.8% spin on `O₂`!) → `CysSSSCH₃ (0, 1) + [O₂·(H₂O)₃]•⁻ (−1, 2)` (water-balanced!).
  - **Pass/fail rule:** If `ΔE(C1)` is exothermic or within `≤ +3 kcal/mol` *and* `ΔE(C2)` is exothermic (`< 0`), this qualifies Branch C for a relaxed electronic-state/path check; it does not rank rates or demonstrate superoxide release. Note: because `PBE` overstabilizes `2c–3e⁻` odd-electron bonds via self-interaction error (SIE), **PBE0 (or ωB97M-V) is mandatory** for `[CysSS∴SCH₃]•⁻`.

* **One decisive 1-tube bench measurement:**
  Generate `CysSS•` slowly at **sub-nM steady-state flux** (mimicking cytosol, *not* flash photolysis!) — e.g., `CysSSH` (generated in situ from `Cys-S₄-Cys` or `GSSH` donor, `50 µM`) + low-flux one-electron oxidant (slow `HRP/H₂O₂` or xanthine/XO, **or** dopamine semiquinone at pH 7.4 and **pH 5.5**) `± GSH (2 mM)` under **`N₂` vs. air (`~250 µM O₂`)**, measuring **two paired readouts**:
  1. **Product ratio by LC-MS** (after `NEM`/monobromobimane trapping if needed for free `RSH`/`RSSH`): **`Cys-S₄-Cys` (recombination)** vs. **`CysSSSG` (hemibond + `O₂` capture)** vs. **oxidized-S (`CysSSO₂⁻`/`CysSSO₃⁻`)**.
  2. **SOD-inhibitable `O₂•⁻` release** (cytochrome *c* reduction or `DEPMPO-OOH` EPR `± SOD` + catalase) **and** dissolved `O₂` consumption (Clark electrode/Oxygraph).
  - **Kill / pass criterion:** If recombination wins, `Cys-S₄-Cys` dominates under *both* `N₂` and air, and adding `GSH (2 mM)` produces **no SOD-inhibitable `O₂•⁻` burst**. If Branch C dominates, adding `GSH` collapses the `Cys-S₄-Cys : CysSSSG` ratio (`< 0.1`), turns on **air-dependent, SOD-sensitive `O₂•⁻`**, and shows strong **pH 7.4 vs. pH 5.5 suppression** (scaling with `[GS⁻]`, ~77× drop between pH 7.4 and 5.5).

---

## 3. Three Genuinely Different Ways to Divert the Pathway (Strictly NOT Three More H-Donors)

None of the three diversions below donates an `H•` atom to a semiquinone. Each acts on a **different mechanistic node**, uses a **distinct physical chemistry**, and avoids duplicating work already published on `nqo1.wordpress.com`.

| # | Node Intercepted | Mechanism Class | Relation to Existing `nqo1.wordpress.com` Work |
|---|---|---|---|
| **1** | Post-handoff `CysSS•` radical | **Radical-routing / `pH`-thiolate-accessibility gate** (suppressing `2c–3e⁻` hemibond `O₂•⁻` leak) | *New* — posts #3/#7 only examined thiol H-donation and `GSTM2` adduct oxidation. |
| **2** | `DOPAL` side-chain aldehyde (upstream of α-syn crosslinking & `DOPAC⁻`) | **Non-redox electrophilic carbonyl diversion** (carnosine Schiff-base / cyclic adduct) | *New* — extends `DOPAL_BRANCH.md` beyond ALDH; not covered in posts #7/#8. |
| **3** | `DA` / `DOPAL` catechol initiation (upstream of `SQ•⁻` formation) | **Redox-inert cation competition** (`Zn²⁺` displacing labile `Fe²⁺` / blocking metal-catalyzed initiation) | *New* — `GAP_MAP.md` marks metals `P3: Deferred`; orthogonal to `NQO1`/`NQO2` hydride transfer. |

*(Why **not** `BNAH` obligate `2e⁻` hydride bypass or `GSTM2` C4 conjugation as Diversion 3? `GSTM2` is already the repo's experimental positive control and the subject of `nqo1.wordpress.com` post #3; `BNAH`/dihydropyridine `2e⁻` hydride transfer directly overlaps the `NQO1`/`NQO2` flavin hydride-transfer literature in posts #1, #5–7, #21, #23 and creates the well-known NQO2 futile re-oxidation cycle with `O₂`.)*

---

### Diversion 1 — Post-Handoff Radical-Routing Gate: Suppressing the `GS⁻` `2c–3e⁻` Hemibond Superoxide Leak

**Concept:** Once `CysSSH` has already quenched `SQ•`, stop trying to optimize the donor's `S–H` BDE and instead **route the resulting `CysSS•` radical away from cytosolic `GS⁻`** (low-pH vesicular compartmentalization, **pH 5.5** where `[GS⁻]` drops **77.0×** relative to pH 7.4 for `pKₐ = 8.9`, or steric shielding around the `S–S•` site) so that `CysSS•` decays to closed-shell sulfane sulfur (`Cys-S₄-Cys`) instead of leaking superoxide (`O₂•⁻`).

**Balanced reaction equations (atoms, charge, and `2S+1` verified):**

- *Undesired leak pathway (blocked by diversion):*
  $$\text{CysSS}^\bullet\;(\text{C}_3\text{H}_6\text{NO}_2\text{S}_2,\; q=0,\; 2S+1=2) \;+\; \text{GS}^{2-}\;(\text{C}_{10}\text{H}_{15}\text{N}_3\text{O}_6\text{S}^{2-},\; q=-2,\; 2S+1=1) \;\rightleftharpoons\; [\text{CysSS}\therefore\text{SG}]^{\bullet 2-}\;(\text{C}_{13}\text{H}_{21}\text{N}_4\text{O}_8\text{S}_3^{2-},\; q=-2,\; 2S+1=2)$$
  $$[\text{CysSS}\therefore\text{SG}]^{\bullet 2-}\;(-2,\; 2) \;+\; {}^3\text{O}_2\;(\text{O}_2,\; q=0,\; 2S+1=3) \;\longrightarrow\; \text{CysSSSG}^-\;(\text{C}_{13}\text{H}_{21}\text{N}_4\text{O}_8\text{S}_3^-,\; q=-1,\; 2S+1=1) \;+\; \text{O}_2^{\bullet-}\;(\text{O}_2^-,\; q=-1,\; 2S+1=2)$$
- *Target diverted termination pathway:*
  $$2\;\text{CysSS}^\bullet\;(\text{C}_3\text{H}_6\text{NO}_2\text{S}_2,\; q=0,\; 2S+1=2) \;\longrightarrow\; \text{Cys–S}_4\text{–Cys}\;(\text{C}_6\text{H}_{12}\text{N}_2\text{O}_4\text{S}_4,\; q=0,\; 2S+1=1)$$

1. **Starting species:** Zwitterionic cysteine-perthiyl radical `CysSS•` (`C₃H₆NO₂S₂`, `q = 0`, `2S+1 = 2`), contending with cytosolic glutathiolate `GS²⁻` (`C₁₀H₁₅N₃O₆S²⁻`, `q = −2`, `2S+1 = 1`; physiological fraction `3.065%` of total `GSH` at pH 7.4 vs. `0.0398%` at pH 5.5) and triplet dioxygen `³O₂` (`O₂`, `q = 0`, `2S+1 = 3`).
2. **Named products:** Diverted target yields closed-shell **L-cysteine tetrasulfide** (`Cys-S₄-Cys`, `C₆H₁₂N₂O₄S₄`, `q = 0`, `2S+1 = 1`) with no co-product. Competing leak yields **cysteine-glutathione mixed trisulfide** (`CysSSSG⁻`, `C₁₃H₂₁N₄O₈S₃⁻`, `q = −1`, `2S+1 = 1`) and **superoxide radical anion** (`O₂•⁻`, `q = −1`, `2S+1 = 2`).
3. **Strongest alternative explanation:** At physiological `[CysSS•] ≪ nM`, **lowering `[GS⁻]` alone may fail to rescue recombination** because: (a) `2 k_rec [CysSS•]` is still tiny (`< 3.4 s⁻¹`), so **reverse H-transfer** from `CysSS•` to `LAC` (`+2.50` PBE / `+4.88` PBE0 kcal/mol) or direct reaction with *protonated* `GSH`, ascorbate, or protein `Cys-S⁻` (`pKₐ` lowered to `5–6` inside enzyme active sites!) simply takes over as the new pseudo-first-order sink; or (b) `CysSS•` reacts with itself only after diffusing out of the acidic vesicle/microdomain back into neutral cytosol.
4. **One cheap calculation / measurement that could rule it out:**
   - *VM DFT check:* The `PBE0/def2-SVPD` `ddCOSMO` `[CysSS∴SCH₃]•⁻` + `O₂·(H₂O)₃` two-step check in Section 2.4 (`< 5 min` CPU). **Kills the hemibond diversion** if `ΔE(C1) > +8 kcal/mol` (hemibond unbound) or `ΔE(C2) > +5 kcal/mol` (no `O₂•⁻` release).
   - *Bench check:* Compare `Cys-S₄-Cys : CysSSSG` and SOD-inhibitable `O₂•⁻` at **pH 7.4 vs. pH 5.5** with fixed total `GSH = 2 mM`. If `O₂•⁻` does *not* drop by `> 10×` at pH 5.5 (vs. the predicted `77×` drop in `[GS⁻]`), thiolate hemibonding is **not** the controlling leak.

---

### Diversion 2 — Non-Redox Electrophilic Carbonyl Diversion on the `DOPAL` Branch: `Carnosine` Aldehyde Capture

**Concept:** Our PBE audit of `DOPAL_BRANCH.md` shows that ALDH oxidation (`DOPAL → DOPAC⁻`) removes the aldehyde but makes the catechol ring **5.185 kcal/mol easier to oxidize** (2H exchange at `PBE/6-31+G`). **Carnosine** (β-alanyl-L-histidine, an endogenous millimolar brain/muscle dipeptide — *not* an antioxidant H-donor in this mechanism) traps the `DOPAL` aldehyde *directly* via closed-shell condensation (`Schiff base` / imidazole-assisted cyclic adduct), preventing Lys crosslinking on α-synuclein **without** generating a carboxylate anion or a 1e⁻ radical. *(Pyridoxamine is the closest synthetic comparator working by the exact same imine/cyclization node.)*

**Balanced reaction equation (atoms, charge, and `2S+1` verified):**

$$\text{DOPAL}\;(\text{C}_8\text{H}_8\text{O}_3,\; q=0,\; 2S+1=1) \;+\; \text{Carnosine}\;(\text{C}_9\text{H}_{14}\text{N}_4\text{O}_3,\; q=0,\; 2S+1=1) \;\longrightarrow\; \text{DOPAL–Carnosine adduct}\;(\text{C}_{17}\text{H}_{20}\text{N}_4\text{O}_5,\; q=0,\; 2S+1=1) \;+\; \text{H}_2\text{O}\;(\text{H}_2\text{O},\; q=0,\; 2S+1=1)$$

*(Starting from the **DOPAL gem-diol hydrate** `C₈H₁₀O₄` simply releases **`2 H₂O`** — exact same stoichiometry and `q = 0, 2S+1 = 1`! Note that intramolecular ring closure of the imine onto either the imidazole ring or the electron-rich catechol C-2/C-6 position (Pictet–Spengler cyclization) yields a **constitutional isomer with identical formula `C₁₇H₂₀N₄O₅`**, zero net charge, singlet spin, and zero extra `H₂O` lost.)*

1. **Starting species:** Neutral `DOPAL` aldehyde (`C₈H₈O₃`, `q = 0`, `2S+1 = 1`; or hydrated gem-diol `C₈H₁₀O₄`, `q = 0`, `2S+1 = 1`) + physiological zwitterionic **carnosine** (β-alanyl-L-histidine, `C₉H₁₄N₄O₃`, `q = 0`, `2S+1 = 1`; `NH₃⁺`/`COO⁻` zwitterion, neutral imidazole ring is ~79% populated at pH 7.4 since `pKₐ ≈ 6.83`; β-Ala amine `pKₐ ≈ 9.4` supplies the minor neutral nucleophile or imidazole acts as intramolecular general base).
2. **Named products:** Closed-shell **`DOPAL–carnosine` Schiff base / cyclic Pictet–Spengler–imidazole adduct** (`C₁₇H₂₀N₄O₅`, `q = 0`, `2S+1 = 1`) + **water** (`H₂O`, `q = 0`, `2S+1 = 1`; `2 H₂O` from gem-diol).
3. **Strongest alternative explanation:** **Three independent failure modes:**
   - *(a) Intact catechol ring ("the ALDH paradox"):* Just like `DOPAC⁻`, the `DOPAL–carnosine` conjugate **keeps the catechol ring intact**. If neurotoxicity is dominated by *ring oxidation → DOPAL-quinone* rather than *aldehyde-mediated Lys crosslinking*, trapping the aldehyde may merely create a soluble **catechol–carnosine conjugate** that still autoxidizes — or oxidizes *faster* if the tethered imidazole/ammonium stabilizes the semiquinone or quinone!
   - *(b) Kinetic/hydration loss:* `DOPAL` is heavily hydrated in water (gem-diol) and rapidly cleared by `ALDH`; reversible Schiff-base capture may be far too slow at physiological `[carnosine]` (`~0.1–2 mM` in brain vs. high local α-synuclein Lys stoichiometry or `ALDH` `k_cat/K_m`).
   - *(c) Off-target reactivity:* Reversible imine hydrolysis could simply shuttle `DOPAL` onward to protein Lys residues rather than irreversibly sequestering it.
4. **One cheap calculation / measurement that could rule it out:**
   - *VM DFT check:* Run the **exact same `DOPAL_BRANCH.md` matched 2H ring-exchange protocol** (`GFN2-xTB` conformers → `PBE/6-31+G`, `ddCOSMO` water, grid 0; add `def2-SVPD` spot check) on `DOPAL–carnosine` (`cat` vs. `quinone`) relative to `DOPAL` aldehyde (`cat` vs. `quinone`). **Rule out as a *ring-safe* trap** if the 2H exchange is **more negative than `−3 kcal/mol`** (i.e., repeats the `DOPAC⁻` sensitization problem!). Also compute `ΔE` for the cyclic Pictet–Spengler isomer vs. open Schiff base to test irreversibility.
   - *1-tube bench check:* `DOPAL (50 µM)` + model Lys peptide `Ac-Lys-OMe (50 µM)` ± `carnosine (2 mM)` in pH 7.4 buffer, 37 °C. Measure both (i) **LC-MS `DOPAL–Lys` suppression** and (ii) **quinone absorbance (390–400 nm) / `O₂` consumption**. **Pass:** `> 50%` suppression of `DOPAL–Lys` *and* no increase (`≤ 1.1×`) in quinone formation / `O₂` uptake.

---

### Diversion 3 — Redox-Inert Cation Competition: `Zn²⁺` Displacing Labile Iron from Catechol Initiation

**Concept:** Rather than quenching radicals *after* they form or scavenging carbonyls, **block `SQ•⁻` initiation upstream** by competing a **redox-inert closed-shell `3d¹⁰` cation (`Zn²⁺`, or `Mg²⁺` control)** into the bidentate *o*-catecholate binding site of dopamine (`DA`) / `DOPAL`. Displacing redox-active iron stops inner-sphere ligand-to-metal charge transfer (`LMCT`: `Fe³⁺–cat → Fe²⁺ + SQ•`) and local Fenton initiation without introducing *any* radical, H-donor, or covalent bond.

**Balanced reaction equations (atoms, charge, and `2S+1` verified):**

- *Primary realistic reducing-cytosol target (`Fe²⁺` displacement, where Irving–Williams predicts `Zn²⁺ ≥ Fe²⁺`!):*
  $$[\text{Fe}^{\text{II}}(\text{DA}_{\text{cat}})(\text{H}_2\text{O})_4]^+\;(\text{FeC}_8\text{H}_{18}\text{NO}_6^+,\; q=+1,\; 2S+1=5) \;+\; [\text{Zn}^{\text{II}}(\text{H}_2\text{O})_6]^{2+}\;(\text{ZnH}_{12}\text{O}_6^{2+},\; q=+2,\; 2S+1=1) \;\longrightarrow\; [\text{Zn}^{\text{II}}(\text{DA}_{\text{cat}})(\text{H}_2\text{O})_4]^+\;(\text{ZnC}_8\text{H}_{18}\text{NO}_6^+,\; q=+1,\; 2S+1=1) \;+\; [\text{Fe}^{\text{II}}(\text{H}_2\text{O})_6]^{2+}\;(\text{FeH}_{12}\text{O}_6^{2+},\; q=+2,\; 2S+1=5)$$
- *Harder oxidized-iron comparator (`Fe³⁺` displacement — note thermodynamic warning below!):*
  $$[\text{Fe}^{\text{III}}(\text{DA}_{\text{cat}})(\text{H}_2\text{O})_4]^{2+}\;(\text{FeC}_8\text{H}_{18}\text{NO}_6^{2+},\; q=+2,\; 2S+1=6) \;+\; [\text{Zn}^{\text{II}}(\text{H}_2\text{O})_6]^{2+}\;(\text{ZnH}_{12}\text{O}_6^{2+},\; q=+2,\; 2S+1=1) \;\longrightarrow\; [\text{Zn}^{\text{II}}(\text{DA}_{\text{cat}})(\text{H}_2\text{O})_4]^+\;(\text{ZnC}_8\text{H}_{18}\text{NO}_6^+,\; q=+1,\; 2S+1=1) \;+\; [\text{Fe}^{\text{III}}(\text{H}_2\text{O})_6]^{3+}\;(\text{FeH}_{12}\text{O}_6^{3+},\; q=+3,\; 2S+1=6)$$

*(Here `DA_cat` = physiological bidentate *o*-catecholate with protonated side-chain amine, `C₈H₁₀NO₂⁻`, `q = −1`, `2S+1 = 1`; high-spin `Fe²⁺` is `3d⁶`, `S = 2`, `2S+1 = 5`; high-spin `Fe³⁺` is `3d⁵`, `S = 5/2`, `2S+1 = 6`; `Zn²⁺` is `3d¹⁰`, `S = 0`, `2S+1 = 1`. The inner-sphere LMCT pathway being blocked is `HS-[Fe³⁺(DA_cat)(H₂O)₄]²⁺ + 2 H₂O → HS-[Fe²⁺(H₂O)₆]²⁺ + DA-SQ• (0, 2)`, spin-allowed via `5 ⊗ 2 → 6` coupling.)*

1. **Starting species:** High-spin aquated ferrous-dopamine complex `[Fe(II)(DA_cat)(H₂O)₄]⁺` (`FeC₈H₁₈NO₆⁺`, `q = +1`, `2S+1 = 5`; or ferric analog `q = +2`, `2S+1 = 6`) + closed-shell hexaquazinc(II) `[Zn(II)(H₂O)₆]²⁺` (`ZnH₁₂O₆²⁺`, `q = +2`, `2S+1 = 1`).
2. **Named products:** Closed-shell **zinc(II)–dopamine catecholate tetrahydrate complex** `[Zn(II)(DA_cat)(H₂O)₄]⁺` (`ZnC₈H₁₈NO₆⁺`, `q = +1`, `2S+1 = 1`) + **hexaquairon(II)** `[Fe(II)(H₂O)₆]²⁺` (`FeH₁₂O₆²⁺`, `q = +2`, `2S+1 = 5`; or **hexaquairon(III)** `q = +3`, `2S+1 = 6` in the ferric equation).
3. **Strongest alternative explanation (two devastating, testable failure modes):**
   - *(a) Thermodynamic defeat against **`Fe³⁺`**:* Hard Lewis acid `Fe³⁺` binds *o*-catecholates with **`log K₁ ≈ 20`**, roughly **10 orders of magnitude tighter** than borderline `Zn²⁺` (`log K₁ ≈ 9–10` regime)! Thus `Zn²⁺` **cannot** thermodynamically displace pre-formed `Fe³⁺`–dopamine complexes at realistic molar ratios; it can only compete against labile cytosolic **`Fe²⁺`** (or kinetically intercept *free* dopamine before `Fe²⁺` oxidizes to `Fe³⁺`).
   - *(b) Lewis-acid pro-oxidant reversal:* Binding **`Zn²⁺`** to catechol **lowers the phenolic `pKₐ`s** and promotes deprotonation to the catecholate dianion/monoanion — *increasing* outer-sphere electron transfer to `³O₂` and accelerating **dopamine-o-quinone / aminochrome cyclization** even with zero iron present!
4. **One cheap calculation / measurement that could rule it out:**
   - *1-tube bench check (faster and far more reliable than DFT for open-shell `Fe²⁺/Fe³⁺` spin-state energetics!):* Measure **dopamine (`100 µM`) autoxidation** (UV-Vis aminochrome `480 nm` + `O₂` consumption) in Chelex-treated pH 7.4 buffer across a **2×2 grid**: `± Fe²⁺ (10 µM)` × `± Zn²⁺ (10–200 µM)` (add `Mg²⁺` as weak-chelation ionic-strength control).
   - **Immediate kill criterion:** If `Zn²⁺` alone (no `Fe²⁺`) **increases** `480 nm` aminochrome formation or `O₂` consumption by `> 1.2×` over buffer alone, the Lewis-acid pro-oxidant effect kills `Zn²⁺` as a diversion immediately. To pass, `Zn²⁺` must **suppress `Fe²⁺`-driven oxidation by `≥ 50%`** without accelerating basal `O₂` autoxidation. *(If run computationally on a low-memory CPU VM instead, restrict to the **closed-shell `Zn²⁺` vs. `Mg²⁺`** catechol `O–H` `pKₐ`-shift / 2H quinone exchange — zero `Fe` open-shell convergence risk!)*

---

## 4. Current execution order

1. Finish only the already-queued sulfur contact states. Test a relaxed, electronically stable contact before assigning a hemibond. Do not treat a two-point comparison as a rate ranking.
2. Keep DOPAL–carnosine behind product identification. Matched covalent hydrate and explicit-water sensitivity checks are already logged.
3. Keep zinc/iron behind matched speciation and product controls. The simplified competition model is a sensitivity check, not evidence of protection.
4. Follow the [queue policy](QUEUE_POLICY.json). The archived experimental ideas and computational proposals are not completed assays.
