# Site Presentation Pipeline: Reframing `dopamine-redox-chemistry` Around an Interactive Branch Map

## Implemented overhaul

The [homepage](../../../docs/index.html#branch-map) embeds the same [interactive evidence map](../../../docs/evidence-map.html) that can open on its own. Full DHLA and GSTM2 cases, a consolidated failure index, and a mobile branch-card view are implemented. Notebook citations are explicitly badged and separated from experimental evidence. The archive and local motion animations remain available; the optional full movie still requires an internet connection. Verify locally with `python3 scripts/check_site_data.py` and `node tests/evidence-map-behavior.cjs`. The historical specifications below are retained for provenance.

**Implemented version:** The [project home](https://inquilinekea.github.io/dopamine-redox-chemistry/) carries the two lead cases and links to negative/retracted evidence. The interactive payload lives in [evidence-map.html](../../../docs/evidence-map.html), not in the project home; [redox-ladder.html](../../../docs/redox-ladder.html) is separate. The inline data and hero draft below are historical specifications, not second live copies. Keep the current site and sources synchronized rather than pasting this template over them.

**Target repository:** `dopamine-redox-chemistry` (published from `docs/` via GitHub Pages)
**Constraint:** Single-file, zero-build-step, no-framework HTML/CSS/SVG/vanilla-JS preserving the IBM Plex instrument-paper aesthetic and `:root` light/dark tokens documented in `docs/README.md` and `docs/index.html`.
**Editorial brief:** Do **not** expand the site into a longer molecule catalog. Organize the front page around one sharp result:

> A reaction can look favorable overall while its proposed first step is uphill — and making the starting radical disappear can leave another reactive product behind.

Everything on `docs/index.html` funnels into an interactive branch map where clicking any branch shows **(i) what disappears**, **(ii) what forms**, and **(iii) what was actually tested**, with reader toggles between **Experimental Evidence**, **Computed Endpoints**, and **Verified Paths** (plus an explicit lane for retracted, failed, and incomplete results, and an optional schema hook `"layer": "md_ensemble"` for future NQO1/water-wire MD work).

---

## 1. Editorial Reframe of `docs/index.html`

### 1.1 Exact Hero Rewrite

Replace the current masthead copy in `docs/index.html` (which currently opens with the retracted S₄ conformer story and the r²SCAN-3c barrier gap) with a thesis-first opening.

- **Eyebrow:**
  `Working research record · Literature, xTB, DFT & DLPNO-CCSD(T0) · December 2026`
- **H1 (`<h1>`):**
  `Downhill overall, uphill first — and what gets left behind`
- **Lede (`<p class="lede">`):**
  `The interesting result in this repository is not a winning antioxidant. It is that a proposed detoxification reaction can look favorable from start to finish while its first step is uphill, and clearing the starting radical can leave another reactive species behind. Click any branch in the map below to see what disappears, what forms, and what was actually tested — separating experimental evidence, computed endpoints, and verified paths.`
- **Meta bar (`.meta`):**
  `2 lead case studies` · `1 interactive branch map` · `3 evidence layers` · `negative & retracted results kept`
- **Human-scale motivation callout (`<p class="callout">` immediately under the masthead, zero clinical/supplement hype):**
  `Why care when NQO1 is gone? The common East Asian NQO1*2 variant (rs1800566, C609T, P187S; ~42–48% allele frequency) leaves roughly 18–22% (~1 in 5) of East Asian individuals homozygous near-null (~0–4% protein/activity; Siegel et al. 1999, PMID:10208650) — vs. ~4% European, ~4–5% African, and ~15–16% Indigenous/Latino American. Yet meta-analyses find no simple baseline surge in sporadic Parkinson's disease risk from C609T alone (Dai et al. 2014, PMC4106539). That turns catecholamine detoxification into a sharp chemistry question rather than a supplement pitch: which backup reactions actually carry the load when NQO1's 2e⁻ firewall is missing (vesicular pH ~5.5 protonation, GSTM2-2 conjugation, DOPAL routing, ascorbate/persulfide repair), and why do intuitive "antioxidant" shortcuts break down under closer inspection?`

### 1.2 Section Reordering (Top to Bottom)

| Order | Section ID | Heading / Role | Status vs. current `docs/index.html` |
|---|---|---|---|
| 1 | `#masthead` | Hero headline, thesis lede, compact `NQO1 P187S` (`*2/*2`) human-scale puzzle callout (`PMID:10208650`, `PMC4106539`), quick jump links to `#branch-map`, `#case-dhla`, `#case-gstm2` | **Rewritten** (method-switch framing moved below) |
| 2 | `#case-leads` | **Two Anchor Case Studies** side-by-side summary cards linking to full detail panels (`#case-dhla` and `#case-gstm2`) | **New — above the fold / immediately after masthead** |
| 3 | `#branch-map` | **Interactive Branch Map** with 3-layer toggle (`Experimental Evidence` · `Computed Endpoints` · `Verified Paths`), negative/retracted filter indicator, SVG backbone + side-chain + interceptions, and 3-slot inspector drawer | **New — primary interactive artifact** |
| 4 | `#case-dhla` | **Lead Case 1 — DHLA vs. Aminochrome**: 4 tested first-H contrasts, balanced PBE decomposition (`+20.95` / `−26.19` / `−5.24`), encounter relaxations, what remains untested | **New — pulled from `analysis/sulfur-donor-panel/LIPOATE_AND_ANTIOXIDANTS.md`** |
| 5 | `#case-gstm2` | **Lead Case 2 — GSTM2 Conjugate (`4-S-glutathionyl-5,6-dihydroxyindoline`)**: experimental oxidant resistance (`O₂`, `O₂•⁻`, `H₂O₂`) vs. `Mn(III)` and the modeled DOQ/AC formal exchange (`−7.30 kcal/mol` xTB; 2-leg partition) | **New — pulled from `mapped-pathway-pilots/README.md` & `GST_GSH_NAC_NACET.md`** |
| 6 | `#negative-and-retracted` | **What Failed, Retracted, or Moved When Re-Checked**: compact combined audit housing the retracted S₄ `+2.21` sign, the `r²SCAN-3c` vs. `DLPNO-CCSD(T0)` barrier gap (`+9.41` / `+12.03 kcal/mol`), the detached-H19 2-water NEB, bare `O₂•⁻` instability, and the credit-capped Rowan `AC + 2 H₂O` pair | **Demoted from slots 1–2 and consolidated** (keeps intellectual honesty front-and-center without burying the chemistry) |
| 7 | `#modes` | Two imaginary modes GIFs (`89.5i cm⁻¹` C–N closure vs. `1391.5i cm⁻¹` CGA H-transfer) | **Kept**, tightened caption pointing back to the `#branch-map` nodes |
| 8 | `#record` | "The rest of the record" compact link table + external notebook references (`nqo1.wordpress.com`, tagged strictly outside repo DFT claims) | **Kept**, updated with `DOPAL_BRANCH.md`, `GAP_MAP.md`, `INTERCEPTION_MAP.md`, `REPAIR_2X2.md`, `oxygen-repair-benchmark/`, `aminochrome-dhi-endpoints/` |
| 9 | `#limits` | "What none of this establishes" | **Kept**, verbatim guardrails |

---

### 1.3 Lead Case 1 — DHLA (Exact Verified Numbers & Provenance)

**Primary sources:**
- `analysis/sulfur-donor-panel/LIPOATE_AND_ANTIOXIDANTS.md`
- `analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json`
- `analysis/sulfur-donor-panel/dhla-aminochrome-encounters.json`
- `analysis/sulfur-donor-panel/reaction_matrix.csv`

**Core message:** The two-H net reduction of aminochrome by dihydrolipoate (`DHLA`, carboxylate form `C₈H₁₅O₂S₂⁻`) looks exothermic across every tested model, yet **every tested first-H transfer from DHLA or its mono-S-methyl controls to aminochrome is strongly uphill** at both GFN2-xTB and the completed PBE cap check.

#### Net 2-H Endpoint vs. Formal Step Split (Separated Species, `kcal/mol`, Electronic Only)

| Model / Source | Formal 1st H (`DHLA⁻ + AC → DHLA•⁻ + LAC_SQ`) | Formal 2nd H (`DHLA•⁻ + LAC_SQ → lipoate⁻ + LAC`) | Net 2-H (`DHLA⁻ + AC → lipoate⁻ + LAC`) | Microstate / Basis / Solvent |
|---|---:|---:|---:|---|
| **Archived distal pair — PBE** (`lipoate-thiol-controls-evidence.json`) | **+20.95** (`+20.946`) | **−26.19** (`−26.188`) | **−5.24** (`−5.242`) | PySCF PBE/6-31+G, DF-J/ddCOSMO water, XC grid 0, Lebedev 7 / lmax 3 |
| **Archived distal pair — GFN2-xTB** (original screen / reoptimized) | `+12.26` (`+12.263`, original) | — | `−43.43` (orig.) / `−44.86` (xTB 6.8.0 follow-up) | GFN2-xTB / ALPB water, default quadrature |
| **New intact donor — GFN2-xTB** (C6 site, `panel_results.json`) | **+15.06** (`+15.059`) | **−56.39** (`−56.394`) | **−41.33** (`−41.334`) | GFN2-xTB/tblite 0.8.0, ALPB water, spin-polarized doublets, 1 thread |
| **New intact donor — GFN2-xTB** (C8 site, `panel_results.json`) | **+14.86** (`+14.857`) | **−56.19** (`−56.191`) | **−41.33** (`−41.334`) | Same |

*(For reference, `DHLA⁻ + DOQ → lipoate⁻ + dopamine` is `−29.53` at PBE vs. `−62.76` original xTB / `−64.19` follow-up xTB — also net downhill, with the same magnitude gap.)*

#### Exact 4 Tested First-H Contrasts (Aminochrome Target, `C₈H₇NO₂`, Neutral Singlet → `LAC_SQ`, `C₈H₈NO₂•`, Neutral Doublet)

| Donor Model (`charge = −1`, RDKit CIP `S`) | Formula (Parent → Radical) | Surviving Site | GFN2-xTB ΔE (`kcal/mol`) | Matched PBE ΔE (`kcal/mol`) | Notes |
|---|---|---:|---:|---:|---|
| Intact DHLA (`O=C([O-])CCCC[C@H](S)CCS`) | `C₈H₁₅O₂S₂⁻ → C₈H₁₄O₂S₂•⁻` | C6 (secondary) | **+15.06** | *pending* (SCF missed convergence gate) | Archived distal PBE is `+20.95` |
| Intact DHLA | `C₈H₁₅O₂S₂⁻ → C₈H₁₄O₂S₂•⁻` | C8 (terminal) | **+14.86** | *pending* | — |
| C8 S-methyl cap (`O=C([O-])CCCC[C@H](S)CCSC`) | `C₉H₁₇O₂S₂⁻ → C₉H₁₆O₂S₂•⁻` | C6 (secondary) | **+7.83** | **+17.70** | Individual xTB starts span `+6.28` to `+13.91`; PBE/6-31+G DF-J/ddCOSMO grid 0 (25,736/25,120 XC pts, 503/534 MiB, 140/141 s) |
| C6 S-methyl cap (`O=C([O-])CCCC[C@H](SC)CCS`) | `C₉H₁₇O₂S₂⁻ → C₉H₁₆O₂S₂•⁻` | C8 (terminal) | **+14.35** | *pending* | Only `−0.51` shift vs. intact C8 at xTB |

#### Encounter Relaxations (`dhla-aminochrome-encounters.json`)

Intact DHLA (`charge = −1`) + aminochrome (`charge = 0`), assembled as a **closed-shell singlet, total charge `−1`**, unrestrained GFN2-xTB/tblite 0.8.0 ALPB water (`fmax ≤ 0.030 eV/Å`, all 3 kept the full distance-based covalent bond graph including S–H, peak `85.1 MiB`, `0.68–9.03 s`):

| Start Orientation | Final H···O (Å) | Final S–H···O (°) | Relative Electronic ΔE (`kcal/mol`) |
|---|---:|---:|---:|
| `O6-aligned` | `1.913` | `164.8` | `0.00` |
| `O8-aligned` | `1.995` | `160.3` | `+0.55` *(not a reliable site ranking)* |
| `O6-side-on` | `3.514` | `67.1` | `+8.53` |

**Guardrail (must appear verbatim in inspector):** Separated-species splitting is *not* evidence for a sequential mechanism, a kinetic barrier, or an isolated disulfide-ring contribution. Encounter alignment does *not* prove H transfer occurs. **Still untested:** concerted/coupled 2-H or proton-coupled ET pathways, verified saddle/IRC, the 6 remaining PBE donor/cap single points (especially converged intact C6 radical), and any solution free energy or cellular rate.

---

### 1.4 Lead Case 2 — GSTM2 Conjugate (`4-S-glutathionyl-5,6-dihydroxyindoline`)

**Primary sources:**
- `analysis/redox-mechanism-notes/mapped-pathway-pilots/README.md`
- `analysis/redox-mechanism-notes/mapped-pathway-pilots/glutathionyl-reoxidation-step-probe.json`
- `analysis/redox-mechanism-notes/mapped-pathway-pilots/exchange-checkpoint.json`
- `analysis/sulfur-donor-panel/thiol-reduction-vs-trapping/GST_GSH_NAC_NACET.md`
- `analysis/redox-mechanism-notes/INTERCEPTION_MAP.md`
- Primary experiment: Segura-Aguilar et al. (1997), `https://pubmed.ncbi.nlm.nih.gov/9038184/`

**Core message:** Experimental GSTM2-2 conjugation yields authentic `4-S-glutathionyl-5,6-dihydroxyindoline`, which is **stable against O₂, O₂•⁻, and H₂O₂** under the tested experimental conditions — yet is **oxidized by Mn(III)–pyrophosphate**, and our repo's balanced formal exchange model finds **oxidation by aminochrome thermodynamically favorable (`−7.30 kcal/mol`)** with no energetic block on either H-equivalent leg. **Oxidant identity matters.**

#### Side-by-Side Comparison: Experimental Oxidants vs. Modeled Exchange

| Oxidant / Reaction | Layer | Result | Species / Formula / Charge |
|---|---|---|---|
| **O₂, O₂•⁻, H₂O₂** vs. `4-S-GS-leukoaminochrome` (NMR, Segura-Aguilar 1997) | `experimental` | **Stable** under tested conditions | Authentic `4-S-glutathionyl-5,6-dihydroxyindoline` |
| **Mn(III)–pyrophosphate** vs. `4-S-GS-leukoaminochrome` (Segura-Aguilar 1997) | `experimental` | **Oxidized** to glutathionyl quinone | Proves product is *not* universally redox-inert |
| **Full-length exchange (net 2-H):** `GSH_C4_red⁻ + AC → GSH_ox_ref⁻ + LAC` | `endpoint` | **−7.30 kcal/mol** (frozen `−7.297`, relaxed `−7.296`) | Both sides: **`C₂₆H₃₀N₅O₁₀S`, charge `−1`**, singlet (`GSH_C4_red`: `C₁₈H₂₃N₄O₈S⁻`, `GSH_ox_ref`: `C₁₈H₂₁N₄O₈S⁻`, `AC`: `C₈H₇NO₂`, `LAC`: `C₈H₉NO₂`). GFN2-xTB/tblite 0.8.0 ALPB water, 1 thread, `84.5–93.3 MiB`. **Matched PBE/def2-SVPD grid-1 pending** (`AC` & `LAC` converged; both conjugates pending; `GSH_C4_red.gst.json` missing in `exchange-checkpoint.json`). |
| **Step 1 / Step 2 partition — O20 vs. parent O7** (matched by N-distance) | `endpoint` | **−1.74** / **−5.56** kcal/mol (relaxed); `+1.05` / `−8.35` (frozen) | `GSH_SQ_O20` (`C₁₈H₂₂N₄O₈S•⁻`, doublet) & `LAC_SQ_O7` (`C₈H₈NO₂•`, doublet) |
| **Step 1 / Step 2 partition — O23 vs. parent O0** (matched by N-distance) | `endpoint` | **−5.54** / **−1.76** kcal/mol (relaxed); `−4.58` / `−2.72` (frozen) | `GSH_SQ_O23` (`C₁₈H₂₂N₄O₈S•⁻`, doublet) & `LAC_SQ_O0` (`C₈H₈NO₂•`, doublet) |
| **Non-enzymatic comparator (xTB):** `5-S-NAC` / `5-S-Cys` DAQ adduct + DOQ exchange | `endpoint` | `−6.56` / `−11.94` kcal/mol (selected conformers; envelopes cross zero: `−18.85` to `+2.12`, `−18.90` to `+0.71`) | Earlier xTB 6.8.0 screen (`GST_GSH_NAC_NACET.md`) |

**Note on `GAP_MAP.md` reconciliation:** `GAP_MAP.md` line 56 states "three of four matched PBE states are complete (aminochrome, leukoaminochrome and reduced C4 glutathionyl adduct)", while the committed `exchange-checkpoint.json` snapshot records only `AC.gst.json` and `LAC.gst.json` (`gst_exchange.blocked` on missing `GSH_C4_red.gst.json`). Surface that provenance gap cleanly on the card rather than silently assuming all three JSONs are in the archive.

**External notebook context (`nqo1.wordpress.com`, strictly tagged `xtb_screen` — NOT inside `Experimental Evidence`):**
- *GSTM2 conjugate oxidation, sulfoxide and sulfone fate, and NQO1 redox cycling: preliminary xTB screening, NOT full DFT* (`https://nqo1.wordpress.com/2026/12/15/gstm2-sulfoxide-sulfone-nqo1-redox-cycling-preliminary-xtb-not-full-dft/`, Dec 15, 2026) — exploratory GFN1/GFN2-xTB log noting encounter shielding, peroxide pathways, sulfoxide/sulfone fate, and failed validation attempts. Cite exclusively as a tagged **external exploratory xTB note**, never merged into DFT or experimental claims.

**Guardrail:** This model contains **no O₂, O₂•⁻, H₂O₂, Mn(III), GST active site, barrier, or rate**. It does not contradict Segura-Aguilar (1997); it shows that thermodynamic protection against one oxidant cannot be inferred from a different exchange, and vice versa.

---

## 2. Interactive Clickable Branch Map Specification

### 2.1 Compact Topology (No Sprawling Catalog)

Keep the SVG graph under **14 nodes and 13 clickable edges** on a `viewBox="0 0 840 460"` canvas — readable in one glance at desktop width, degrading to a stacked branch-card list below `680px`.

```mermaid
flowchart LR
    DA["Dopamine (DA)"] -->|side-chain deamination| DOPAL["DOPAL / hydrate"]
    DOPAL -->|aldehyde oxidation| DOPAC["DOPAC / carboxylate"]
    DOPAL -. "ring ox. exchange" .-> DOPALQ["DOPAL SQ / quinone"]
    DOPAC -. "ring ox. exchange" .-> DOPACQ["DOPAC SQ / quinone"]

    DA --> DASQ["DASQ (semiquinone)"]
    DASQ --> DOQ["DOQ (o-quinone)"]
    DOQ -->|"1st C–N closure"| LAC["Leukoaminochrome (LAC)"]
    LAC <-->|"2e⁻ / NQO1 & autox."| AC["Aminochrome (AC)"]
    AC -->|"rearr. (incomplete)"| DHI["5,6-DHI"]
    LAC --- LSQ["Cyclic SQ (LAC_SQ)"]

    AC -. "DHLA → lipoate (Lead 1)" .-> LAC
    AC -. "GSTM2 + GSH → C4-GS (Lead 2)" .-> C4GS["4-S-GS-LAC"]
    C4GS -. "reox. exchange / Mn(III)" .-> C4GSOX["4-S-GS-quinone"]
    LSQ -. "AscH⁻ → Asc•⁻" .-> LAC
    LSQ -. "CysSSH → CysSS• → Cys–S₄–Cys" .-> LAC
    LAC -. "O₂ / O₂•⁻" .-> LSQ
```

**Core Backbone (horizontal center spine, `y ≈ 215`):**
`Dopamine (DA)` → `DASQ` → `DOQ` → `Leukoaminochrome (LAC)` ↔ `Aminochrome (AC)` → `5,6-DHI` (with `Cyclic SQ / LAC_SQ` offset directly beneath `LAC ↔ AC`).

**Upper Lane — Side-Chain Metabolism (`y ≈ 80`):**
- `DA → DOPAL / hydrate → DOPAC / carboxylate` (`MAO` / `ALDH`, experimental pathway framing)
- Ring oxidation exchange branch showing aldehyde removal does **not** remove ring redox chemistry (`DOPAL_BRANCH.md`: carboxylate `−8.72` xTB / `−5.185` PBE vs. neutral acid `+0.35` xTB / `+0.019` PBE).

**Lower Lane — Interception & Competing Fate Branches (`y ≈ 350`):**
- `DHLA → lipoate` (Lead Case 1, targeting `AC → LAC`)
- `GSTM2 / GSH → 4-S-GS-LAC ↔ 4-S-GS-quinone` (Lead Case 2, targeting `AC`)
- `AscH⁻ → Asc•⁻` (unresolved microstate/spin-state diagnostic, targeting `LSQ`)
- `CysSSH → CysSS• → Cys–S₄–Cys` (repair leaves `CysSS•`; dimerization endpoint `−37.49` xTB / `−20.91` PBE does not prove kinetic win over `O₂`)
- `NQO1` (enzyme 2e⁻ bypass annotation on `AC → LAC`; explicit *"no protein TS in this repo"*)
- `O₂ / O₂•⁻` (bare `O₂•⁻` rejected; `O₂·(H₂O)₃` cluster passes internal stability; `Q•⁻` exchange `AC −26.80` vs. `DAQ −10.20` kcal/mol)

**Explicitly excluded from the main map** (linked only in the footer table): selenium controls, allium polysulfides, modafinil, ergothioneine, TEMPOL/DEPMPO, NACET delivery controls, full peptide panels.

### 2.2 Mandatory 3-Slot Branch Inspector Panel

Clicking (or pressing `Enter`/`Space` on) any branch node or edge updates a single `<aside id="branch-inspector" aria-live="polite">` panel containing:

1. **Header bar:** Branch title · layer chip(s) · status badge (`experimental` / `endpoint` / `verified-path` / `incomplete` / `failed` / `retracted` / optional `md_ensemble`) · close/prev/next buttons.
2. **Slot 1 — What disappears:** Starting species name, formula, charge, spin multiplicity / microstate, and the exact reaction equation.
3. **Slot 2 — What forms (and what is left behind):** Target product **plus** an explicit highlighted sub-field `co_product_left_behind` (e.g., `CysSS•`, `Asc•⁻`, `DHLA•⁻`, `HO₂•`, `4-S-GS-quinone`, or *"none — covalent adduct retained; still oxidizable by Mn(III)"*). Never hide the radical co-product!
4. **Slot 3 — What was actually tested:**
   - Exact engine, version, functional, basis, aux basis, solvent model, XC grid/quadrature, geometry provenance, and headline numbers (units explicit: `kcal/mol` electronic vs. `ΔG`).
   - Direct repo-relative source link (and GitHub blob URL for Pages deployment).
   - Amber-bordered **`What this does NOT establish`** guardrail box.
5. **External Context Strip (collapsed `<details>` when present):** Clearly separated from repo DFT claims — houses peer-reviewed literature links (PubMed/PMC) and strictly badged `nqo1.wordpress.com` citations (e.g. `xtb_screen`, `md_pilot`, `casscf_check`, `literature`).

### 2.3 Three-Layer Reader Toggle + Negative-Result Styling

Render a segmented pill bar (`role="group" aria-label="Evidence layer"`) using `aria-pressed="true|false"` buttons:

| Button Label | `data-layer` key | Visual Encoding on SVG Edges | Default State |
|---|---|---|---|
| **Experimental Evidence** | `experimental` | Solid thick stroke in `--good` (`#0f6b63` / `#4fb3a6`) | On |
| **Computed Endpoints** | `endpoint` | Dashed stroke in `--accent` (`#1c4f7c` / `#7fb3dd`) | On |
| **Verified Paths** | `verified_path` | Double / solid-with-dot-marker stroke in `--ink` with diamond saddle icon | On |
| *(Toggle pill)* **Show failed & retracted** | `show_negative` | Dotted wavy/crossed stroke in `--bad` (`#b4331f` / `#e8775f`) or muted strikethrough (`opacity: 0.65`) — **never silently hidden by default** | On |
| *(Reserved schema flag, hidden until data exists)* | `md_ensemble` | Future pill enabled automatically if JSON contains ≥1 record with `"layer": "md_ensemble"` (e.g., NQO1 P187S pocket or explicit-water-wire MD persistence) | Hidden (`0` records) |

**Interaction rules:**
- Toggling a layer **dims non-matching branches (`opacity: 0.16`, still clickable)** rather than deleting them, so the pathway topology stays legible and readers immediately see *where evidence is missing* (e.g., toggling **Verified Paths** alone leaves almost the entire map dimmed — visually proving how few steps have an IRC-verified saddle!).
- Clicking a failed/retracted branch (e.g., *2-water post-closure NEB*, *DOQ 1-water hydrated saddles*, *bare `O₂•⁻`*, *archived S₄ `+2.21` sign*, *Rowan credit-capped `AC + 2 H₂O`*) opens the inspector with a red `--bad` left border stating *why* it was rejected.

---

### 2.4 External `nqo1.wordpress.com` Citation Policy

Surface selected notebook posts strictly inside the inspector's **External Context** `<details>` strip and the bottom **External Notebook Notes** subsection — **never** inside the `[Experimental Evidence]` layer toggle and **never** mixed into repository DFT tables. Every citation carries an explicit provenance badge (`xtb_screen`, `md_pilot`, `casscf_check`, `literature`):

| Notebook Post (external URL) | Date | Badge | Where to Attach | Boundary Note |
|---|---|---|---|---|
| [GSTM2 conjugate oxidation, sulfoxide and sulfone fate, and NQO1 redox cycling: preliminary xTB screening, NOT full DFT](https://nqo1.wordpress.com/2026/12/15/gstm2-sulfoxide-sulfone-nqo1-redox-cycling-preliminary-xtb-not-full-dft/) | 2026-12-15 | `xtb_screen` | Lead Case 2 (`gstm2_reox`) external `<details>` | Semiempirical GFN1/GFN2-xTB log only; not full DFT or wet-lab evidence |
| [NQO1 P187S chaperone campaign: exact provenance, a strain gate inside its own noise, and why no ligand is validated yet](https://nqo1.wordpress.com/2026/12/14/nqo1-p187s-chaperone-campaign-exact-provenance-a-strain-gate-inside-its-own-noise-and-why-no-ligand-is-validated-yet/) | 2026-12-14 | `md_pilot` | `nqo1_bypass` node external `<details>` | Separate P187S/BPPSA MD campaign; no ligand validated; not in `dopamine-redox-chemistry` |
| [What the Barrier Re-check Taught Us: r²SCAN-3c, Density Errors and a Two-State Transition State in Chlorogenic Acid → Dopamine Semiquinone Hydrogen Transfer](https://nqo1.wordpress.com/2026/12/14/what-the-barrier-re-check-taught-us-r%c2%b2scan-3c-density-errors-and-a-two-state-transition-state-in-chlorogenic-acid-%e2%86%92-dopamine-semiquinone-hydrogen-transfer/) | 2026-12-14 | `casscf_check` | `#modes` CGA GIF & `#negative-and-retracted` external `<details>` | 59 ORCA jobs + density-corrected DFT + CASSCF/NEVPT2 re-check putting CGA→DASQ at ~`+10` to `+16 kcal/mol` electronic; distinct from the repo's catechol/phenol DLPNO-CCSD(T0) pairs |

*(Optional future cross-link: `Rowan DFT Updates and Redox-Specific Flavin Force Fields`, 2026-12-13, when the `"layer": "md_ensemble"` NQO1 pocket pilot lands.)*

---

## 3. Exact Implementation Pipeline for the Site Automation Pipeline (4 Clean Commits)

Keep zero build steps and zero new npm/JS dependencies. (Per workspace rules, no npm install is needed at all.)

### Commit Breakdown

| Commit | Files Touched | What Changes | Verification Gate |
|---|---|---|---|
| **Commit 1 — Data & Verifier** | `docs/branch-data.json` *(optional mirror)* or inline `<script id="branch-data" type="application/json">` in `docs/index.html`, plus `scripts/check_site_data.py` | Populate all branch records with exact `repo_path`, `source_checks`, formulas, charges, spins, numbers, and guardrails. Add Python verifier script. | `python3 scripts/check_site_data.py` exits `0` |
| **Commit 2 — Branch Map UI & CSS** | `docs/index.html` | Add semantic CSS matching existing `:root` tokens (light/dark), `<svg id="branch-svg">`, 3-layer toggle buttons (`aria-pressed`), `<aside id="branch-inspector">`, mobile stacked card fallback (`@media (max-width:680px)`), and vanilla JS keyboard + click wiring. | Manual check at 1280px, 680px, 375px; keyboard Tab + Enter + Arrow navigation; light & dark mode contrast |
| **Commit 3 — Editorial Reframe & Lead Cases** | `docs/index.html` | Rewrite hero headline/lede, insert `#case-dhla` and `#case-gstm2` with compact numeric tables, move retracted S₄ + `r²SCAN-3c` + failed 2-water NEB + bare `O₂•⁻` + Rowan credit-cap into `#negative-and-retracted`, attach external `nqo1.wordpress.com` `<details>` citations. | Re-run `python3 scripts/check_site_data.py`; confirm every link resolves locally or on GitHub `main` |
| **Commit 4 — Cross-link & Polish** | `docs/README.md`, `docs/hat-benchmark.html` | Update `docs/README.md` to document the branch map + verifier command. Add a 1-line back-banner in `docs/hat-benchmark.html` pointing to `./#branch-map`. | Verify zero external JS, zero console errors, valid HTML |

> **Important GitHub Pages note:** Inline the JSON in `<script id="branch-data" type="application/json">` directly inside `docs/index.html` rather than using `fetch("branch-data.json")`, because `docs/README.md` promises the page works when **opened directly from local disk** with no server.

---

### 3.1 Copy-Paste-Ready `<script id="branch-data" type="application/json">`

This block contains fully populated, verified entries for **DHLA**, **GSTM2 conjugate**, **DOPAL/DOPAC**, **CysSSH/CysSS•**, **AscH⁻**, **DOQ closure**, **AC → 5,6-DHI**, **O₂/O₂•⁻**, **NQO1**, and **negative/retracted** branches.

```html
<script id="branch-data" type="application/json">
{
  "schema_version": "1.0",
  "updated": "2026-12-19",
  "github_base": "https://github.com/InquilineKea/dopamine-redox-chemistry/blob/main/",
  "layers": [
    { "id": "experimental", "label": "Experimental Evidence", "active_default": true },
    { "id": "endpoint", "label": "Computed Endpoints", "active_default": true },
    { "id": "verified_path", "label": "Verified Paths", "active_default": true },
    { "id": "md_ensemble", "label": "MD Ensembles", "active_default": false, "reserved": true }
  ],
  "branches": [
    {
      "id": "dhla_ac_reduction",
      "title": "DHLA → lipoate (Lead Case 1)",
      "short_label": "DHLA → lipoate",
      "group": "lead",
      "from_node": "AC",
      "to_node": "LAC",
      "layers": ["endpoint"],
      "status": "incomplete",
      "is_negative_or_retracted": false,
      "lead_rank": 1,
      "equation": "DHLA⁻ + AC → [DHLA•⁻ + LAC_SQ] → lipoate⁻ + LAC",
      "what_disappears": {
        "species": "Aminochrome (AC) + dihydrolipoate carboxylate (DHLA⁻)",
        "formula": "C8H7NO2 + C8H15O2S2⁻",
        "microstate": "AC neutral singlet; DHLA⁻ carboxylate, both S–H protonated, CIP (S), charge −1 singlet"
      },
      "what_forms": {
        "primary_product": "Leukoaminochrome (LAC, C8H9NO2) + lipoate cyclic disulfide (C8H13O2S2⁻)",
        "co_product_left_behind": "At the proposed first H-transfer step: a sulfur-centered thiyl radical (DHLA•⁻, C8H14O2S2•⁻, doublet) plus neutral cyclic semiquinone (LAC_SQ, C8H8NO2•, doublet)."
      },
      "what_was_tested": {
        "summary": "The net 2-H endpoint is downhill across every tested model, but every tested first-H transfer from DHLA or mono-S-methyl controls to aminochrome is uphill. Three unrestrained xTB encounter geometries converge with intact S–H bonds (O6-aligned H···O 1.913 Å, 164.8°).",
        "engine": "PySCF PBE/6-31+G (DF-J/ddCOSMO water, XC grid 0, Lebedev 7/lmax 3) & GFN2-xTB/tblite 0.8.0 (ALPB water, default quadrature, 1 thread)",
        "energy_type": "electronic ΔE (kcal/mol), separated species",
        "metrics": [
          { "label": "Archived distal PBE: 1st H / 2nd H / Net 2-H", "value": "+20.95 / −26.19 / −5.24 kcal/mol" },
          { "label": "Archived xTB: Net 2-H (orig. / xTB 6.8.0 follow-up)", "value": "−43.43 / −44.86 kcal/mol" },
          { "label": "New intact xTB: 1st H (C6 / C8)", "value": "+15.06 / +14.86 kcal/mol" },
          { "label": "New intact xTB: 2nd H formal (C6 / C8) / Net", "value": "−56.39 / −56.19 / −41.33 kcal/mol" },
          { "label": "C8 S-methyl cap (C6 S–H): xTB / matched PBE", "value": "+7.83 / +17.70 kcal/mol" },
          { "label": "C6 S-methyl cap (C8 S–H): xTB", "value": "+14.35 kcal/mol" },
          { "label": "Encounter relaxations (O6-aligned / O8-aligned / O6-side-on)", "value": "0.00 / +0.55 / +8.53 kcal/mol" }
        ],
        "source_files": [
          "analysis/sulfur-donor-panel/LIPOATE_AND_ANTIOXIDANTS.md",
          "analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json",
          "analysis/sulfur-donor-panel/dhla-aminochrome-encounters.json"
        ],
        "source_checks": [
          { "file": "analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json", "embedded_json": "controls/panel_results.json", "path": "pbe.electronic_kcal_mol.1H_archived_distal", "expected": 20.95, "tol": 0.01 },
          { "file": "analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json", "embedded_json": "controls/panel_results.json", "path": "pbe.electronic_kcal_mol.2H_archived", "expected": -5.24, "tol": 0.01 },
          { "file": "analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json", "embedded_json": "controls/panel_results.json", "path": "xtb.electronic_kcal_mol.first_H.DHLA_C6", "expected": 15.06, "tol": 0.01 },
          { "file": "analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json", "embedded_json": "controls/panel_results.json", "path": "xtb.electronic_kcal_mol.first_H.DHLA_C8", "expected": 14.86, "tol": 0.01 },
          { "file": "analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json", "embedded_json": "controls/panel_results.json", "path": "xtb.electronic_kcal_mol.first_H.capC8_C6", "expected": 7.83, "tol": 0.01 },
          { "file": "analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json", "embedded_json": "controls/panel_results.json", "path": "xtb.electronic_kcal_mol.first_H.capC6_C8", "expected": 14.35, "tol": 0.01 },
          { "file": "analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json", "embedded_json": "controls/panel_results.json", "path": "xtb.electronic_kcal_mol.2H_new_intact_donor", "expected": -41.33, "tol": 0.01 }
        ],
        "does_not_establish": "Does not prove sequential feasibility, rule out a concerted/coupled 2-H route, isolate a disulfide-ring energy term, or provide a barrier, rate, free energy, or cellular protection claim. Six of seven new donor/cap PBE points remain pending (intact C6 radical SCF missed convergence)."
      },
      "external_context": []
    },
    {
      "id": "gstm2_c4_conjugate",
      "title": "GSTM2 C4-GS conjugate & reoxidation (Lead Case 2)",
      "short_label": "GSTM2 / C4-GS",
      "group": "lead",
      "from_node": "AC",
      "to_node": "C4GS",
      "layers": ["experimental", "endpoint"],
      "status": "incomplete",
      "is_negative_or_retracted": false,
      "lead_rank": 2,
      "equation": "GSH_C4_red⁻ + AC → GSH_ox_reference⁻ + LAC  (both sides C26H30N5O10S⁻)",
      "what_disappears": {
        "species": "Reduced 4-S-glutathionyl-5,6-dihydroxyindoline (C4-GS conjugate) + aminochrome",
        "formula": "C18H23N4O8S⁻ + C8H7NO2",
        "microstate": "Full-length glutathionyl diol anion (charge −1, singlet) + neutral AC (charge 0, singlet)"
      },
      "what_forms": {
        "primary_product": "Oxidized C4-GS quinone (C18H21N4O8S⁻, singlet) + leukoaminochrome (C8H9NO2, singlet)",
        "co_product_left_behind": "Experimentally resistant to O₂, O₂•⁻, and H₂O₂ under Segura-Aguilar (1997) conditions, but oxidized by Mn(III)–pyrophosphate. In our formal exchange model, the conjugate is NOT protected against aminochrome (−7.30 kcal/mol xTB)."
      },
      "what_was_tested": {
        "summary": "Balanced enzyme-free formal exchange of the authentic full-length C4 glutathionyl conjugate against aminochrome, plus both 2-leg semiquinone partitions. Oxidant identity separates experimental stability from computed exchange favorability.",
        "engine": "GFN2-xTB/tblite 0.8.0, ALPB water, default quadrature, spin-polarized doublets, 1 thread (84.5–93.3 MiB peak); PBE/def2-SVPD grid-1 matched check pending conjugate endpoint(s)",
        "energy_type": "electronic ΔE (kcal/mol); NMR literature observation for O₂/O₂•⁻/H₂O₂/Mn(III)",
        "metrics": [
          { "label": "Net 2-H formal exchange (frozen / relaxed xTB)", "value": "−7.30 / −7.30 kcal/mol" },
          { "label": "O20/O7 split (relaxed 1st / 2nd H)", "value": "−1.74 / −5.56 kcal/mol" },
          { "label": "O23/O0 split (relaxed 1st / 2nd H)", "value": "−5.54 / −1.76 kcal/mol" },
          { "label": "Experimental O₂, O₂•⁻, H₂O₂ (Segura-Aguilar 1997)", "value": "stable (NMR)" },
          { "label": "Experimental Mn(III)–pyrophosphate (Segura-Aguilar 1997)", "value": "oxidized to quinone" }
        ],
        "source_files": [
          "analysis/redox-mechanism-notes/mapped-pathway-pilots/README.md",
          "analysis/redox-mechanism-notes/mapped-pathway-pilots/glutathionyl-reoxidation-step-probe.json",
          "analysis/redox-mechanism-notes/mapped-pathway-pilots/exchange-checkpoint.json",
          "analysis/sulfur-donor-panel/thiol-reduction-vs-trapping/GST_GSH_NAC_NACET.md"
        ],
        "source_checks": [
          { "file": "analysis/redox-mechanism-notes/mapped-pathway-pilots/glutathionyl-reoxidation-step-probe.json", "embedded_json": "gst_step_probe/step_exchange.json", "path": "summary.relaxed.net", "expected": -7.30, "tol": 0.01 },
          { "file": "analysis/redox-mechanism-notes/mapped-pathway-pilots/glutathionyl-reoxidation-step-probe.json", "embedded_json": "gst_step_probe/step_exchange.json", "path": "summary.relaxed.GSH_SQ_O20/LAC_SQ_O7.0", "expected": -1.74, "tol": 0.01 },
          { "file": "analysis/redox-mechanism-notes/mapped-pathway-pilots/glutathionyl-reoxidation-step-probe.json", "embedded_json": "gst_step_probe/step_exchange.json", "path": "summary.relaxed.GSH_SQ_O20/LAC_SQ_O7.1", "expected": -5.56, "tol": 0.01 },
          { "file": "analysis/redox-mechanism-notes/mapped-pathway-pilots/glutathionyl-reoxidation-step-probe.json", "embedded_json": "gst_step_probe/step_exchange.json", "path": "summary.relaxed.GSH_SQ_O23/LAC_SQ_O0.0", "expected": -5.54, "tol": 0.01 },
          { "file": "analysis/redox-mechanism-notes/mapped-pathway-pilots/glutathionyl-reoxidation-step-probe.json", "embedded_json": "gst_step_probe/step_exchange.json", "path": "summary.relaxed.GSH_SQ_O23/LAC_SQ_O0.1", "expected": -1.76, "tol": 0.01 }
        ],
        "does_not_establish": "Contains no O₂, O₂•⁻, H₂O₂, Mn(III), GST active site, barrier, or rate. Does not contradict Segura-Aguilar (1997). Note provenance gap: GAP_MAP.md lists 3/4 PBE states complete, while exchange-checkpoint.json archives AC and LAC only (oxidized and reduced conjugate PBE outputs not yet committed together)."
      },
      "external_context": [
        { "badge": "literature", "title": "Segura-Aguilar et al. (1997) — GSTM2-2 NMR identification & oxidant tests", "url": "https://pubmed.ncbi.nlm.nih.gov/9038184/", "note": "Primary experimental reference." },
        { "badge": "xtb_screen", "title": "GSTM2 conjugate oxidation, sulfoxide & sulfone fate (preliminary xTB, NOT full DFT)", "url": "https://nqo1.wordpress.com/2026/12/15/gstm2-sulfoxide-sulfone-nqo1-redox-cycling-preliminary-xtb-not-full-dft/", "note": "External exploratory notebook log (2026-12-15); not DFT or experimental evidence." }
      ]
    },
    {
      "id": "dopal_dopac_branch",
      "title": "DOPAL / DOPAC side-chain branch",
      "short_label": "DOPAL → DOPAC",
      "group": "sidechain",
      "from_node": "DA",
      "to_node": "DOPAC",
      "layers": ["experimental", "endpoint"],
      "status": "endpoint",
      "is_negative_or_retracted": false,
      "equation": "X_red + DOPAL_ox → X_ox + DOPAL_red  (neutral aldehyde reference)",
      "what_disappears": {
        "species": "Reduced DOPAL (C8H8O3), DOPAL gem-diol hydrate (C8H10O4), or DOPAC (C8H8O4 / C8H7O4⁻)",
        "formula": "C8H8O3 / C8H10O4 / C8H8O4 / C8H7O4⁻",
        "microstate": "Separate fixed charge/microstate per row; neutral aldehyde reference"
      },
      "what_forms": {
        "primary_product": "Corresponding ring-oxidized semiquinone (para/meta) or ortho-quinone",
        "co_product_left_behind": "ALDH oxidizes the aldehyde side chain to DOPAC without removing the catechol ring; deprotonated DOPAC carboxylate stays markedly easier to oxidize (2-H) than neutral DOPAL aldehyde."
      },
      "what_was_tested": {
        "summary": "MAO → DOPAL → ALDH → DOPAC is experimentally grounded. Matched xTB ring-oxidation exchanges (104 relaxations, 24 states) plus 6 converged PySCF PBE/6-31+G single points show the carboxylate vs. neutral-acid split survives the change from xTB to PBE.",
        "engine": "GFN2-xTB/tblite 0.8.0 (ALPB water, 6 ETKDGv3 starts, seed 20261219); PySCF 2.14.0 PBE/6-31+G DF-J/ddCOSMO water XC grid 0 (15,672–17,992 pts, 403–444 MiB)",
        "energy_type": "electronic ΔE (kcal/mol), continuum solvent",
        "metrics": [
          { "label": "DOPAC carboxylate 2-H vs. DOPAL (xTB / PBE)", "value": "−8.72 / −5.185 kcal/mol" },
          { "label": "DOPAC neutral acid 2-H vs. DOPAL (xTB / PBE)", "value": "+0.35 / +0.019 kcal/mol" },
          { "label": "DOPAC carboxylate 1-H para / meta (xTB)", "value": "−6.73 / −4.21 kcal/mol" },
          { "label": "DOPAL hydrate 2-H / para / meta (xTB)", "value": "−1.09 / +3.26 / −0.55 kcal/mol" },
          { "label": "DA free base / ammonium 2-H vs. DOPAL (xTB)", "value": "−2.69 / −0.14 kcal/mol" }
        ],
        "source_files": [
          "analysis/redox-mechanism-notes/DOPAL_BRANCH.md",
          "analysis/redox-mechanism-notes/dopal-pbe-endpoints.json",
          "analysis/redox-mechanism-notes/dopal-branch-evidence.json"
        ],
        "source_checks": [
          { "file": "analysis/redox-mechanism-notes/dopal-pbe-endpoints.json", "path": "data.DOPAC_carboxylate.DE", "expected": -5.185, "tol": 0.005 },
          { "file": "analysis/redox-mechanism-notes/dopal-pbe-endpoints.json", "path": "data.DOPAC_acid.DE", "expected": 0.019, "tol": 0.005 }
        ],
        "does_not_establish": "No pH population weighting, explicit counterions, electron acceptor, enzyme turnover, kinetics, or claim that DOPAC is more hazardous in cells. Only the carboxylate/acid 2-H contrasts were checked at PBE."
      },
      "external_context": [
        { "badge": "literature", "title": "ALDH / DOPAL perturbation study (PubMed 25045800)", "url": "https://pubmed.ncbi.nlm.nih.gov/25045800/", "note": "Experimental metabolic pathway grounding." },
        { "badge": "literature", "title": "Primary DOPAL oxidation & hydration NMR study (PMC3143656)", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3143656/", "note": "Documents aldehyde/hydrate equilibrium." }
      ]
    },
    {
      "id": "cysssh_repair",
      "title": "CysSSH repair → CysSS• → tetrasulfide",
      "short_label": "CysSSH → CysSS•",
      "group": "interception",
      "from_node": "LSQ",
      "to_node": "LAC",
      "layers": ["endpoint"],
      "status": "incomplete",
      "is_negative_or_retracted": false,
      "equation": "CysSSH + LAC_SQ → CysSS• + LAC;  2 CysSS• → Cys–S4–Cys",
      "what_disappears": {
        "species": "Neutral cyclic semiquinone (LAC_SQ) + sulfur-protonated cysteine persulfide (CysSSH zwitterion)",
        "formula": "C8H8NO2• + C3H7NO2S2",
        "microstate": "Neutral doublet target + zwitterionic CysSSH (charge 0, singlet); CysSS⁻ ET control kept separate"
      },
      "what_forms": {
        "primary_product": "Leukoaminochrome (LAC, C8H9NO2)",
        "co_product_left_behind": "Cysteine perthiyl radical (CysSS•, doublet). Two CysSS• can formally recombine to Cys–S₄–Cys (−37.49 xTB / −20.91 PBE), but dimerization endpoint alone does not prove it outcompetes O₂."
      },
      "what_was_tested": {
        "summary": "Matched 2×2 PBE/PBE0 endpoint matrix (all 8 hybrid points complete), missing CysSSH vertical ET control, tetrasulfide dimerization check, and an unrestrained xTB dimer saddle candidate (464.85i cm⁻¹) whose mass-weighted donor-side descent stalled before reaching the donor basin.",
        "engine": "PySCF 2.14.0 PBE & PBE0 / 6-31+G (DF-J/ddCOSMO water, XC grid 0); GFN2-xTB/tblite 0.8.0 (ALPB water) for saddle pilot",
        "energy_type": "electronic ΔE (kcal/mol)",
        "metrics": [
          { "label": "Net H-transfer vs. DA_SQ (PBE / PBE0)", "value": "−11.67 / −13.05 kcal/mol" },
          { "label": "Net H-transfer vs. LAC_SQ (PBE / PBE0)", "value": "−2.50 / −4.88 kcal/mol" },
          { "label": "Vertical ET: CysSSH (DA_SQ / LAC_SQ, PBE)", "value": "+59.68 / +73.01 kcal/mol" },
          { "label": "Vertical ET: CysSS⁻ anion (DA_SQ / LAC_SQ, PBE)", "value": "+12.49 / +25.82 kcal/mol" },
          { "label": "2 CysSS• → Cys–S₄–Cys (xTB / PBE)", "value": "−37.49 / −20.91 kcal/mol" },
          { "label": "xTB saddle candidate (local rise / mode)", "value": "+0.062 kcal/mol / 464.85i cm⁻¹" }
        ],
        "source_files": [
          "analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md",
          "analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/cys-saddle-continuation-evidence.json"
        ],
        "source_checks": [],
        "does_not_establish": "Donor ranking flips between PBE (AscH⁻ leads by 1.29) and PBE0 (CysSSH leads by 0.58). Shared cyclic penalty (+9.17 PBE / +8.17 PBE0) is one acceptor contrast repeated twice. Saddle candidate is NOT a connected IRC, and exothermic dimerization does not prove kinetic victory over O₂."
      },
      "external_context": []
    },
    {
      "id": "ascorbate_repair",
      "title": "Ascorbate (AscH⁻) repair — unresolved",
      "short_label": "AscH⁻ → Asc•⁻",
      "group": "interception",
      "from_node": "LSQ",
      "to_node": "LAC",
      "layers": ["endpoint"],
      "status": "incomplete",
      "is_negative_or_retracted": false,
      "equation": "AscH⁻ + LAC_SQ → Asc•⁻ + LAC",
      "what_disappears": {
        "species": "Ascorbate monoanion (AscH⁻) + neutral cyclic semiquinone (LAC_SQ)",
        "formula": "C6H7O6⁻ + C8H8NO2•",
        "microstate": "Charge −1 doublet overall (distinct from historical dianionic scan)"
      },
      "what_forms": {
        "primary_product": "Leukoaminochrome (LAC, C8H9NO2)",
        "co_product_left_behind": "Ascorbyl radical anion (Asc•⁻, C6H6O6•⁻, doublet). In the PBE midpoint frame, spin shifts from ~99.3% Mulliken (99.85% Löwdin) on LAC_SQ to ~50:50 across both fragments."
      },
      "what_was_tested": {
        "summary": "2×2 PBE/PBE0 endpoints are downhill, while the matched PBE/def2-SVPD encounter-to-midpoint diagnostic rises +19.95 kcal/mol (vs. +16.59 xTB) with ~50:50 spin sharing. Hybrid sensitivity (PBE0/ωB97M-V) with localized vs. shared starting guesses is still open.",
        "engine": "PySCF 2.14.0 PBE/6-31+G & PBE0/6-31+G (2×2); PBE/def2-SVPD grid 1 (matched frames, ⟨S²⟩ 0.75593 / 0.75278)",
        "energy_type": "electronic ΔE (kcal/mol)",
        "metrics": [
          { "label": "Net H-transfer vs. DA_SQ (PBE / PBE0)", "value": "−12.96 / −12.47 kcal/mol" },
          { "label": "Net H-transfer vs. LAC_SQ (PBE / PBE0)", "value": "−3.79 / −4.30 kcal/mol" },
          { "label": "Vertical ET (DA_SQ / LAC_SQ, PBE)", "value": "+34.91 / +48.24 kcal/mol" },
          { "label": "Matched frame 3 − frame 0 (xTB / PBE/def2-SVPD)", "value": "+16.59 / +19.95 kcal/mol" }
        ],
        "source_files": [
          "analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md",
          "analysis/redox-mechanism-notes/mapped-pathway-pilots/README.md",
          "docs/hat-benchmark.html"
        ],
        "source_checks": [],
        "does_not_establish": "Unresolved rather than ruled out. Cross-reaction free-energy correction transfer moves one neutral-target estimate from −0.7 to +4.3 kcal/mol (unvalidated). Two fixed frames do not establish a barrier, saddle, or rate."
      },
      "external_context": []
    },
    {
      "id": "doq_cn_closure",
      "title": "DOQ first C–N ring closure",
      "short_label": "C–N closure (89.5i)",
      "group": "backbone",
      "from_node": "DOQ",
      "to_node": "LAC",
      "layers": ["endpoint"],
      "status": "incomplete",
      "is_negative_or_retracted": false,
      "equation": "DOQ (open neutral) → closed-ring intermediate → [post-closure proton relay] → LAC",
      "what_disappears": {
        "species": "Neutral open-chain dopamine-o-quinone (DOQ)",
        "formula": "C8H9NO2 (no explicit water) / C8H11NO3 (+1 H2O control)",
        "microstate": "Neutral closed-shell singlet; C–N ≈ 3.15 → 1.53 Å"
      },
      "what_forms": {
        "primary_product": "Closed C–N bicyclic intermediate (before proton transfer to leukoaminochrome)",
        "co_product_left_behind": "Heavy-atom N0/C10 closure precedes H transfer (47.1% of the 89.5i cm⁻¹ mode norm; N–H/C–H move +0.004/+0.006 Å)."
      },
      "what_was_tested": {
        "summary": "Unwatered xTB saddle (89.5i cm⁻¹) has matched ωB97M-V single-point rise +13.07 vs. xTB +2.11 kcal/mol. One-water restrained scans (28/28 frames) lower the rise near N (+0.72 vs. +2.11 far water), but unrestrained hydrated dimer candidates retain two imaginary modes (−141/−67 and −102/−83 cm⁻¹). Post-closure 2-frame relay recut: +7.53 PBE vs. +12.74 xTB.",
        "engine": "GFN2-xTB/tblite 0.8.0 (ALPB water); PySCF ωB97M-V & PBE/def2-SVPD grid 1 single points",
        "energy_type": "electronic ΔE (kcal/mol)",
        "metrics": [
          { "label": "No-water closure rise (xTB / ωB97M-V SP)", "value": "+2.11 / +13.07 kcal/mol" },
          { "label": "1-H₂O scan peak (far / near-N / near-O, xTB)", "value": "+2.11 / +0.72 / +1.80 kcal/mol" },
          { "label": "Hydrated dimer modes (rejected)", "value": "−141/−67 & −102/−83 cm⁻¹" },
          { "label": "Post-closure relay+ frame 3−0 (xTB / PBE)", "value": "+12.74 / +7.53 kcal/mol" }
        ],
        "source_files": [
          "analysis/dopamine-cyclization/first-closure-hydration/README.md",
          "analysis/dopamine-cyclization/pathways-and-hessians/README.md",
          "analysis/redox-mechanism-notes/mapped-pathway-pilots/README.md"
        ],
        "source_checks": [],
        "does_not_establish": "No validated hybrid-DFT saddle or IRC for ring closure or post-closure proton transfer. Both hydrated dimer candidates failed the index-one saddle test."
      },
      "external_context": []
    },
    {
      "id": "ac_dhi_rearrangement",
      "title": "Aminochrome → 5,6-DHI rearrangement",
      "short_label": "AC → 5,6-DHI",
      "group": "backbone",
      "from_node": "AC",
      "to_node": "DHI",
      "layers": ["endpoint"],
      "status": "incomplete",
      "is_negative_or_retracted": false,
      "equation": "AC → [C2 quinone-methide candidate] → 5,6-DHI  (neutral C8H7NO2)",
      "what_disappears": {
        "species": "Neutral aminochrome (AC, +2 H₂O in relay pilot)",
        "formula": "C8H7NO2 (+ 2 H2O = C8H11NO4)",
        "microstate": "Neutral closed-shell singlet"
      },
      "what_forms": {
        "primary_product": "5,6-Dihydroxyindole (5,6-DHI, C8H7NO2)",
        "co_product_left_behind": "First-hop C3→water xTB saddle (614.2i cm⁻¹) stalls with H on water (>3.2 Å from O5), NOT quinone methide; PBE analytic force pushes H back toward C3 (1.109 eV/Å max force on C5)."
      },
      "what_was_tested": {
        "summary": "Matched endpoints favor DHI (−27.92 xTB / −13.04 PBE/def2-SVPD). C2 quinone-methide sits +5.05 above DHI at PBE. The xTB first-hop saddle fails stationarity at PBE and reverses the shallow well ordering (+21.29 saddle, +22.86 water-bound). Matched Rowan ωB97M-V/def2-SVPD optimizations hit the 20-credit cap (steps 17 and 15).",
        "engine": "GFN2-xTB/tblite 0.8.0 (ALPB water); PySCF 2.14.0 PBE/def2-SVPD grid 1; Rowan GPU4PySCF ωB97M-V/def2-SVPD (stopped at credit cap)",
        "energy_type": "electronic ΔE (kcal/mol)",
        "metrics": [
          { "label": "DHI − AC (xTB / PBE/def2-SVPD)", "value": "−27.92 / −13.04 kcal/mol" },
          { "label": "QM candidate vs. DHI (xTB / PBE)", "value": "+16.76 / +5.05 kcal/mol" },
          { "label": "1st-hop C3→water: GFN2 / PBE SP (water-bound)", "value": "+19.28 / +22.86 kcal/mol" },
          { "label": "Rowan ωB97M-V pair (steps 17 / 15)", "value": "STOPPED at 20-credit cap" }
        ],
        "source_files": [
          "analysis/redox-mechanism-notes/aminochrome-dhi-endpoints/README.md"
        ],
        "source_checks": [],
        "does_not_establish": "No validated DFT minimum-energy path, saddle, barrier, or rate for AC → DHI. Two accepted 0.012 Å PBE steps move H15 back toward C3 (−2.02 then −1.29 kcal/mol), not yet converged."
      },
      "external_context": [
        { "badge": "literature", "title": "Il’ichev & Simon (2003) — aqueous DHI tautomer comparison", "url": "https://doi.org/10.1021/jp034702x", "note": "B3LYP/PBE0 CPCM reference (~+6 kcal/mol), not a measured barrier." }
      ]
    },
    {
      "id": "oxygen_superoxide",
      "title": "O₂ / O₂•⁻ competition & bare-superoxide rejection",
      "short_label": "O₂ / O₂•⁻",
      "group": "interception",
      "from_node": "LAC",
      "to_node": "LSQ",
      "layers": ["endpoint"],
      "status": "failed",
      "is_negative_or_retracted": true,
      "equation": "Q•⁻ + O2·(H2O)3 → Q + [O2·(H2O)3]•⁻  (water-balanced cycle)",
      "what_disappears": {
        "species": "Quinone radical anion (DAQ•⁻ / AC•⁻ / BQ•⁻) + O₂·(H₂O)₃",
        "formula": "Q•⁻ + H6O5",
        "microstate": "Charge −1 doublet overall; bare O₂•⁻ REJECTED on internal orbital instability"
      },
      "what_forms": {
        "primary_product": "Neutral quinone (Q) + microsolvated superoxide [O₂·(H₂O)₃]•⁻",
        "co_product_left_behind": "Superoxide radical anion (98.8% Mulliken / 98.5% Löwdin spin on O₂; O–O 1.217 → 1.328 Å)."
      },
      "what_was_tested": {
        "summary": "Bare O₂•⁻ failed internal orbital stability at PBE/def2-SVPD (⟨S²⟩ 0.75291) and is rejected. Adding three explicit waters clears stability (⟨S²⟩ 0.75265). AC•⁻ donates an electron 16.60 kcal/mol more favorably than DAQ•⁻ in the water-balanced cycle.",
        "engine": "PySCF 2.14.0 PBE/def2-SVPD (DF-J/ddCOSMO water, grid 1); ωB97M-V/def2-TZVPPD 310.15 K CPCM in hat-benchmark.html",
        "energy_type": "electronic ΔE (kcal/mol) for cluster cycles; ΔG (kcal/mol) for hat-benchmark Result 4",
        "metrics": [
          { "label": "Water-balanced exchange (DAQ / BQ / AC)", "value": "−10.20 / −11.48 / −26.80 kcal/mol" },
          { "label": "LAC + O₂ → SQ + HO₂• (ωB97M-V, neutral / anion ΔG)", "value": "+10.7 / +9.0 kcal/mol" },
          { "label": "LAC + O₂•⁻ (+H⁺) → SQ + H₂O₂ (neutral / anion ΔG)", "value": "−7.7 / −9.5 kcal/mol" },
          { "label": "Bare O₂•⁻ internal stability (PBE/def2-SVPD)", "value": "FAILED (rejected)" }
        ],
        "source_files": [
          "analysis/redox-mechanism-notes/oxygen-repair-benchmark/README.md",
          "docs/hat-benchmark.html"
        ],
        "source_checks": [],
        "does_not_establish": "No Marcus activation barrier, electronic coupling, bulk solvent reorganization energy, or cellular redox-cycling rate. Cluster distortion (+53.67 kcal/mol) is not bulk λ."
      },
      "external_context": []
    },
    {
      "id": "nqo1_bypass",
      "title": "NQO1 2-electron bypass (no protein TS in repo)",
      "short_label": "NQO1 (2e⁻)",
      "group": "interception",
      "from_node": "AC",
      "to_node": "LAC",
      "layers": ["experimental"],
      "status": "incomplete",
      "is_negative_or_retracted": false,
      "equation": "AC + FADH₂ → LAC + FAD (or AC + FADH⁻ + H⁺ → LAC + FAD; enzymatic framing modeled as synthetic pulse only)",
      "what_disappears": {
        "species": "Aminochrome (AC)",
        "formula": "C8H7NO2",
        "microstate": "Enzyme-bound 2e⁻ hydride transfer (not modeled at DFT/QM-MM in this repo)"
      },
      "what_forms": {
        "primary_product": "Leukoaminochrome (LAC, C8H9NO2)",
        "co_product_left_behind": "Skips the semiquinone inside the active site — yet LAC can autoxidize or comproportionate with leftover AC outside."
      },
      "what_was_tested": {
        "summary": "This repository contains a synthetic kinetic pulse model and radical-assay design benchmark (aminochrome alone missed all 16 synthetic cases with a second radical source). No validated NQO1 protein transition state exists in this repo.",
        "engine": "Synthetic ODE / design benchmark only (no DFT/MD in repo)",
        "energy_type": "none — synthetic design benchmark",
        "metrics": [
          { "label": "Synthetic cases missed without radical measurement", "value": "16 / 16" }
        ],
        "source_files": [
          "analysis/nqo1-loss/README.md",
          "analysis/nqo1-loss/DESIGN_BENCHMARK.md",
          "analysis/redox-mechanism-notes/GAP_MAP.md"
        ],
        "source_checks": [],
        "does_not_establish": "Not a cell measurement, enzyme barrier, or NQO1 P187S rescue claim. Future OpenMM pocket pre-organization runs belong under the reserved 'md_ensemble' layer."
      },
      "external_context": [
        { "badge": "md_pilot", "title": "NQO1 P187S chaperone campaign: exact provenance, strain gate & why no ligand is validated yet", "url": "https://nqo1.wordpress.com/2026/12/14/nqo1-p187s-chaperone-campaign-exact-provenance-a-strain-gate-inside-its-own-noise-and-why-no-ligand-is-validated-yet/", "note": "External MD campaign (2026-12-14); no ligand validated." }
      ]
    },
    {
      "id": "failed_2w_neb",
      "title": "Failed 2-water post-closure NEB (H19 detached)",
      "short_label": "2-H₂O NEB (failed)",
      "group": "negative",
      "from_node": "DOQ",
      "to_node": "LAC",
      "layers": ["endpoint"],
      "status": "failed",
      "is_negative_or_retracted": true,
      "equation": "Post-closure C10–H19 → O6–H19 via 2 H₂O (unconverged band)",
      "what_disappears": {
        "species": "Post-closure intermediate + 2 H₂O",
        "formula": "C8H13NO4",
        "microstate": "Neutral singlet NEB band"
      },
      "what_forms": {
        "primary_product": "Unphysical detached proton (rejected)",
        "co_product_left_behind": "Nearest heavy atom to H19 reached 2.860, 4.555, 5.564, and 3.771 Å at images 2–5; image 1 mode 137.7i cm⁻¹ was 87.65% spectator water H21."
      },
      "what_was_tested": {
        "summary": "Plain NEB stalled at 0.231 eV/Å band force; climbing trial hit SCC failure. Kept visible so readers see why a low force or imaginary mode is NOT a valid barrier without atom-to-heavy distance tracking.",
        "engine": "GFN2-xTB/tblite 0.8.0 (ALPB water)",
        "energy_type": "rejected path candidate",
        "metrics": [
          { "label": "H19 nearest heavy atom (images 2–5)", "value": "2.860–5.564 Å (detached)" },
          { "label": "Image 1 imaginary mode (137.7i cm⁻¹)", "value": "87.65% water H21" }
        ],
        "source_files": [
          "analysis/dopamine-cyclization/pathways-and-hessians/README.md"
        ],
        "source_checks": [],
        "does_not_establish": "Do not extract any barrier, barrierless claim, or rate from this band."
      },
      "external_context": []
    },
    {
      "id": "retracted_s4_sign",
      "title": "Retracted S₄ sign (+2.21 → −0.56 / −1.08 kcal/mol)",
      "short_label": "S₄ sign (retracted)",
      "group": "negative",
      "from_node": "AUX",
      "to_node": "AUX",
      "layers": ["endpoint"],
      "status": "retracted",
      "is_negative_or_retracted": true,
      "equation": "Diallyl tetrasulfide + MeS⁻: carbon-channel minus terminal-S channel",
      "what_disappears": {
        "species": "Archived 4-seed xTB geometry claim (AA_Me1 at −131.6° torsion)",
        "formula": "Allyl disulfide/tetrasulfide panel (outside dopamine backbone)",
        "microstate": "Single archived conformer 1.39 kcal/mol above xTB min (3.22 at revDSD)"
      },
      "what_forms": {
        "primary_product": "400-seed conformer audit + 112 revDSD single points",
        "co_product_left_behind": "Sign flips from +2.21 (retracted) to −1.08 (revDSD min) / −0.56 (ensemble free energy); superseded 6-conformer band gave −0.85 / −1.12. Trend across S₂→S₄ survives; sign at S₄ does not."
      },
      "what_was_tested": {
        "summary": "Adding rungs (PBE→ωB97M-V→revDSD-PBEP86-D4/2021) agreed at +2.21 only because every method inherited the same wrong gauche torsion.",
        "engine": "GFN2-xTB (400 seeds) + revDSD-PBEP86-D4/2021 / def2-TZVPPD (112 SPs)",
        "energy_type": "electronic ΔE & restricted ensemble −RT ln Σ e^(−E/RT) at 310 K",
        "metrics": [
          { "label": "Archived 4-seed DFT / revDSD (retracted)", "value": "+1.07 to +2.31 / +2.21 kcal/mol" },
          { "label": "112-SP revDSD min / ensemble", "value": "−1.08 / −0.56 kcal/mol" }
        ],
        "source_files": [
          "analysis/sulfur-donor-panel/allyl-polysulfides/conformer-resolved-s4/README.md",
          "docs/index.html"
        ],
        "source_checks": [],
        "does_not_establish": "Do not quote the sign at S₄ in either direction."
      },
      "external_context": []
    }
  ]
}
</script>
```

---

### 3.2 Accessible SVG + Vanilla JS + Light/Dark CSS Architecture

Add these tokens/rules inside `docs/index.html`'s existing `<style>` block (reusing `--paper`, `--panel`, `--ink`, `--muted`, `--rule`, `--accent`, `--bad`, `--good`, `--warn`, `--display`, `--body`, `--mono` so light/dark mode works automatically with zero duplicated palette):

```css
/* Evidence layer toggles & branch map */
.layer-bar{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px;align-items:center}
.layer-btn{
  font-family:var(--mono);font-size:.74rem;letter-spacing:.05em;text-transform:uppercase;
  padding:7px 12px;border-radius:3px;border:1px solid var(--rule);
  background:var(--panel);color:var(--muted);cursor:pointer;display:inline-flex;align-items:center;gap:7px;
}
.layer-btn[aria-pressed="true"]{border-color:var(--ink);color:var(--ink);font-weight:600}
.layer-btn[data-layer="experimental"][aria-pressed="true"]{border-color:var(--good);color:var(--good)}
.layer-btn[data-layer="endpoint"][aria-pressed="true"]{border-color:var(--accent);color:var(--accent)}
.layer-btn[data-layer="show_negative"][aria-pressed="true"]{border-color:var(--bad);color:var(--bad)}
.layer-btn:focus-visible,.edge-hit:focus-visible,.branch-pill:focus-visible{
  outline:2px solid var(--accent);outline-offset:2px
}

.map-shell{display:grid;grid-template-columns:1fr;gap:16px}
.map-canvas{background:var(--panel);border:1px solid var(--rule);border-radius:3px;padding:14px;overflow:hidden}
.map-canvas svg{display:block;width:100%;height:auto}
.edge-group{cursor:pointer;transition:opacity .18s ease}
.edge-group.is-dim{opacity:.16}
.edge-group.is-selected .edge-line{stroke-width:3.5}
.edge-line{fill:none;stroke-width:2.2}
.edge-line.experimental{stroke:var(--good)}
.edge-line.endpoint{stroke:var(--accent);stroke-dasharray:6 4}
.edge-line.verified_path{stroke:var(--ink);stroke-width:2.6}
.edge-line.negative{stroke:var(--bad);stroke-dasharray:2 4}
.node-box{fill:var(--panel);stroke:var(--rule);stroke-width:1.4}
.node-box.lead{stroke:var(--ink);stroke-width:1.8}
.node-label{font-family:var(--mono);font-size:11px;fill:var(--ink);text-anchor:middle}

/* Mobile fallback list (<= 680px) */
.branch-list{display:none;gap:8px;flex-direction:column}
.branch-pill{
  text-align:left;background:var(--panel);border:1px solid var(--rule);border-left:3px solid var(--accent);
  border-radius:3px;padding:10px 12px;color:var(--ink);font:inherit;cursor:pointer
}
.branch-pill.is-negative{border-left-color:var(--bad)}
.branch-pill.is-experimental{border-left-color:var(--good)}
@media (max-width:680px){
  .map-canvas{display:none}
  .branch-list{display:flex}
}

/* 3-slot Inspector */
.inspector{
  background:var(--panel);border:1px solid var(--rule);border-left:3px solid var(--accent);
  border-radius:3px;padding:18px 20px
}
.inspector.is-negative{border-left-color:var(--bad)}
.inspector.is-experimental{border-left-color:var(--good)}
.ins-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px 0}
@media (max-width:680px){.ins-grid{grid-template-columns:1fr}}
.ins-slot{border:1px solid var(--rule);border-radius:3px;padding:12px 14px}
.ins-slot h4{font-family:var(--mono);font-size:.7rem;letter-spacing:.09em;text-transform:uppercase;color:var(--muted);margin:0 0 6px}
.ins-guard{border-left:3px solid var(--warn);background:var(--paper);padding:10px 12px;font-size:.86rem;margin-top:12px}
.ext-note{margin-top:12px;font-size:.84rem;color:var(--muted)}
```

#### Minimal Vanilla JS Controller (Zero Dependencies, Keyboard-Accessible)

```javascript
(function () {
  var dataEl = document.getElementById("branch-data");
  if (!dataEl) return;
  var DATA = JSON.parse(dataEl.textContent);
  var byId = {};
  DATA.branches.forEach(function (b) { byId[b.id] = b; });

  var state = {
    selected: "dhla_ac_reduction",
    layers: { experimental: true, endpoint: true, verified_path: true, md_ensemble: false },
    showNegative: true
  };

  var inspector = document.getElementById("branch-inspector");
  var mobileList = document.getElementById("branch-mobile-list");

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;" }[c];
    });
  }

  function isVisible(b) {
    if (b.is_negative_or_retracted && !state.showNegative) return false;
    return b.layers.some(function (l) { return state.layers[l]; });
  }

  function renderInspector(b) {
    if (!b || !inspector) return;
    inspector.className = "inspector" +
      (b.is_negative_or_retracted ? " is-negative" :
       b.layers.indexOf("experimental") >= 0 ? " is-experimental" : "");

    var chips = b.layers.map(function (l) {
      return '<span class="chip ' + (l === "experimental" ? "s" : l === "endpoint" ? "m" : "o") + '">' +
        esc(l.replace("_", " ")) + '</span>';
    }).join(" ");
    if (b.is_negative_or_retracted) {
      chips += ' <span class="chip o" style="color:var(--bad)">' + esc(b.status) + '</span>';
    }

    var metrics = b.what_was_tested.metrics.map(function (m) {
      return '<tr><td>' + esc(m.label) + '</td><td class="n">' + esc(m.value) + '</td></tr>';
    }).join("");

    var links = b.what_was_tested.source_files.map(function (f) {
      return '<a href="' + esc(DATA.github_base + f) + '"><code>' + esc(f) + '</code></a>';
    }).join(" · ");

    var ext = "";
    if (b.external_context && b.external_context.length) {
      ext = '<details class="ext-note"><summary>External citations &amp; notebook notes (separate from repo DFT)</summary><ul>' +
        b.external_context.map(function (x) {
          return '<li><span class="chip o">' + esc(x.badge) + '</span> <a href="' + esc(x.url) + '">' +
            esc(x.title) + '</a> — ' + esc(x.note) + '</li>';
        }).join("") + '</ul></details>';
    }

    inspector.innerHTML =
      '<div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;align-items:baseline">' +
        '<h3>' + esc(b.title) + '</h3><div>' + chips + '</div></div>' +
      '<p style="font-family:var(--mono);font-size:.8rem;color:var(--muted);margin:.4rem 0 0">' + esc(b.equation) + '</p>' +
      '<div class="ins-grid">' +
        '<div class="ins-slot"><h4>(i) What disappears</h4>' +
          '<p style="margin:0 0 .4rem"><b>' + esc(b.what_disappears.species) + '</b></p>' +
          '<p style="font-family:var(--mono);font-size:.78rem;color:var(--muted);margin:0">' +
            esc(b.what_disappears.formula) + ' · ' + esc(b.what_disappears.microstate) + '</p></div>' +
        '<div class="ins-slot"><h4>(ii) What forms (and what is left behind)</h4>' +
          '<p style="margin:0 0 .4rem"><b>' + esc(b.what_forms.primary_product) + '</b></p>' +
          '<p style="font-size:.86rem;color:var(--muted);margin:0"><b>Left behind / fate:</b> ' +
            esc(b.what_forms.co_product_left_behind) + '</p></div>' +
      '</div>' +
      '<div class="ins-slot"><h4>(iii) What was actually tested</h4>' +
        '<p style="font-size:.9rem;margin:0 0 .5rem">' + esc(b.what_was_tested.summary) + '</p>' +
        '<p style="font-family:var(--mono);font-size:.76rem;color:var(--muted);margin:0 0 .6rem">' +
          esc(b.what_was_tested.engine) + ' · ' + esc(b.what_was_tested.energy_type) + '</p>' +
        '<div class="tbl" style="margin:.4rem 0"><table><tbody>' + metrics + '</tbody></table></div>' +
        '<p style="font-size:.8rem;margin:.5rem 0 0">Source: ' + links + '</p>' +
        '<div class="ins-guard"><b>What this does NOT establish:</b> ' + esc(b.what_was_tested.does_not_establish) + '</div>' +
        ext +
      '</div>';
  }

  function sync() {
    document.querySelectorAll("[data-branch-id]").forEach(function (el) {
      var b = byId[el.getAttribute("data-branch-id")];
      if (!b) return;
      el.classList.toggle("is-dim", !isVisible(b));
      el.classList.toggle("is-selected", b.id === state.selected);
      el.setAttribute("aria-pressed", b.id === state.selected ? "true" : "false");
    });
    renderInspector(byId[state.selected]);
  }

  /* Bind SVG edges (clickable + keyboard Enter/Space + Tab focus) */
  document.querySelectorAll(".edge-group[data-branch-id]").forEach(function (g) {
    g.setAttribute("role", "button");
    g.setAttribute("tabindex", "0");
    g.addEventListener("click", function () {
      state.selected = g.getAttribute("data-branch-id");
      sync();
    });
    g.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        state.selected = g.getAttribute("data-branch-id");
        sync();
      }
    });
  });

  /* Build mobile fallback cards (visible <= 680px) */
  if (mobileList) {
    DATA.branches.forEach(function (b) {
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "branch-pill" +
        (b.is_negative_or_retracted ? " is-negative" :
         b.layers.indexOf("experimental") >= 0 ? " is-experimental" : "");
      btn.setAttribute("data-branch-id", b.id);
      btn.innerHTML = '<b>' + esc(b.short_label) + '</b><br><span style="font-size:.78rem;color:var(--muted)">' +
        esc(b.what_forms.primary_product) + '</span>';
      btn.addEventListener("click", function () { state.selected = b.id; sync(); });
      mobileList.appendChild(btn);
    });
  }

  /* Hide reserved md_ensemble toggle until >= 1 branch uses it */
  var hasMd = DATA.branches.some(function (b) { return b.layers.indexOf("md_ensemble") >= 0; });
  document.querySelectorAll(".layer-btn").forEach(function (btn) {
    var key = btn.getAttribute("data-layer");
    if (key === "md_ensemble" && !hasMd) { btn.hidden = true; return; }
    btn.addEventListener("click", function () {
      if (key === "show_negative") {
        state.showNegative = !state.showNegative;
        btn.setAttribute("aria-pressed", state.showNegative ? "true" : "false");
      } else {
        state.layers[key] = !state.layers[key];
        btn.setAttribute("aria-pressed", state.layers[key] ? "true" : "false");
      }
      sync();
    });
  });

  sync();
})();
```

---

### 3.3 Spec for `scripts/check_site_data.py`

A lightweight, stdlib-only Python verifier run before publishing `docs/` to GitHub Pages. It parses the inline `<script id="branch-data" type="application/json">` block from `docs/index.html` and enforces five invariants:

1. **Schema integrity:** Every branch has non-empty `id`, `title`, `layers`, `what_disappears`, `what_forms.co_product_left_behind`, `what_was_tested.does_not_establish`, and `source_files`.
2. **File existence & repo-relative hygiene:** Every path in `source_files` exists on disk under the repo root, and no local filesystem path, local file-URI scheme, or absolute home prefix leaks anywhere inside `docs/index.html`.
3. **Numeric verification (`source_checks`):** Follows each JSON key path (including embedded JSON blobs inside `files` or named sub-JSON keys like `controls/panel_results.json` and `gst_step_probe/step_exchange.json`) and asserts `abs(actual - expected) <= tol`.
4. **Relative HTML link check:** Verifies every local `href="..."` and `src="..."` inside `docs/index.html` resolves inside `docs/` (ignoring `http://`, `https://`, `#`, `mailto:`).
5. **External citation boundary check:** Asserts no `nqo1.wordpress.com` URL appears inside a branch whose `layers` contains `"experimental"` *without* being inside `external_context` carrying a non-experimental badge (`xtb_screen`, `md_pilot`, `casscf_check`, `literature`).

```python
#!/usr/bin/env python3
"""Verify inline branch-data JSON, numeric checks, links, and provenance in docs/index.html."""
from __future__ import annotations
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "docs" / "index.html"
VALID_LAYERS = {"experimental", "endpoint", "verified_path", "md_ensemble"}
ALLOWED_WP_BADGES = {"xtb_screen", "md_pilot", "casscf_check", "dft_endpoint", "literature"}
FORBIDDEN_PATTERNS = (
    "/" + "Users" + "/",
    "/" + "home" + "/",
    "fi" + "le" + "://",
    "." + "gem" + "ini",
    "side" + "car" + "://",
)

class AssetParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.refs.append(v)

def walk(obj, dotted: str):
    cur = obj
    for part in dotted.split("."):
        if isinstance(cur, list):
            cur = cur[int(part)]
        elif part in cur:
            cur = cur[part]
        else:
            raise KeyError(f"missing key {part!r} in {dotted!r}")
    return cur

def main() -> int:
    html = INDEX.read_text(encoding="utf-8")
    errors: list[str] = []

    for pat in FORBIDDEN_PATTERNS:
        if pat in html:
            errors.append(f"forbidden path string in docs/index.html: {pat!r}")

    m = re.search(r'<script\s+id="branch-data"\s+type="application/json">\s*(.*?)\s*</script>', html, re.S)
    if not m:
        errors.append("missing <script id=\"branch-data\" type=\"application/json\"> block")
        print("\n".join(errors), file=sys.stderr)
        return 1

    data = json.loads(m.group(1))
    seen_ids: set[str] = set()
    for b in data.get("branches", []):
        bid = b.get("id", "<missing>")
        if bid in seen_ids:
            errors.append(f"duplicate branch id: {bid}")
        seen_ids.add(bid)

        bad_layers = set(b.get("layers", [])) - VALID_LAYERS
        if bad_layers or not b.get("layers"):
            errors.append(f"{bid}: invalid or empty layers {b.get('layers')}")
        if not b.get("what_forms", {}).get("co_product_left_behind"):
            errors.append(f"{bid}: missing what_forms.co_product_left_behind")
        if not b.get("what_was_tested", {}).get("does_not_establish"):
            errors.append(f"{bid}: missing what_was_tested.does_not_establish")

        for rel in b.get("what_was_tested", {}).get("source_files", []):
            if not (ROOT / rel).exists():
                errors.append(f"{bid}: missing source_file {rel}")

        for chk in b.get("what_was_tested", {}).get("source_checks", []):
            p = ROOT / chk["file"]
            if not p.exists():
                errors.append(f"{bid}: check file missing {chk['file']}")
                continue
            payload = json.loads(p.read_text(encoding="utf-8"))
            if "embedded_json" in chk:
                payload = json.loads(payload["files"][chk["embedded_json"]])
            try:
                actual = float(walk(payload, chk["path"]))
                if abs(actual - float(chk["expected"])) > float(chk.get("tol", 0.01)):
                    errors.append(f"{bid}: {chk['path']} got {actual}, expected {chk['expected']}")
            except Exception as exc:
                errors.append(f"{bid}: failed check {chk['path']}: {exc}")

        for ext in b.get("external_context", []):
            if "nqo1.wordpress.com" in ext.get("url", ""):
                if ext.get("badge") not in ALLOWED_WP_BADGES:
                    errors.append(f"{bid}: invalid nqo1.wordpress.com badge {ext.get('badge')!r}")

    parser = AssetParser()
    parser.feed(html)
    for ref in parser.refs:
        if ref.startswith(("http://", "https://", "#", "mailto:", "data:")):
            continue
        target = ref.split("#", 1)[0].split("?", 1)[0]
        if target and not (INDEX.parent / target).exists():
            errors.append(f"broken relative asset/link in docs/index.html: {ref}")

    # Ensure WordPress links never appear outside external_context
    if html.count("nqo1.wordpress.com") > sum(
        1 for b in data.get("branches", []) for e in b.get("external_context", [])
        if "nqo1.wordpress.com" in e.get("url", "")
    ):
        errors.append("nqo1.wordpress.com URL appears outside branch-data external_context")

    if errors:
        print("check_site_data FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print(f"check_site_data OK ({len(data['branches'])} branches verified)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

*(Note: if `#record` also links to `nqo1.wordpress.com`, either relax the final count check to inspect only the `#branch-map` section or keep all WordPress citations strictly inside `external_context` — the latter guarantees consistent badging.)*

---

## 4. Quick Acceptance Checklist Before Publishing

- [ ] First screen states **both** parts of the thesis (*uphill first step / downhill net* + *clearing the starting radical leaves another reactive product behind*) with no sprawling molecule list.
- [ ] Lead Case 1 (**DHLA**) and Lead Case 2 (**GSTM2 conjugate**) appear above the fold / immediately after the hero and match every verified number in `panel_results.json` and `step_exchange.json`.
- [ ] Toggling **Verified Paths** alone dims almost the entire SVG map, visually communicating where IRC-verified saddles are still missing.
- [ ] Toggling **Show failed & retracted** controls the visibility of `oxygen_superoxide`, `failed_2w_neb`, and `retracted_s4_sign`, which default to **visible**.
- [ ] Clicking every branch fills all 3 inspector slots (`What disappears`, `What forms / left behind`, `What was actually tested + What this does NOT establish`).
- [ ] `nqo1.wordpress.com` references carry explicit non-experimental badges (`xtb_screen`, `md_pilot`, `casscf_check`) inside collapsed `<details>` strips.
- [ ] Zero local paths, zero build step, works offline when opening `docs/index.html` directly, responsive card list below `680px`, light and dark modes verified against existing `:root` tokens.
- [ ] `python3 scripts/check_site_data.py` exits `0`.
