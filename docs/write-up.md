# Did We Stop the Damage, or Just Move It?

**Dopamine Redox Chemistry & Reactive-Metabolite Product-Fate Verification**  
*Theme: AI for Science · Offline interactive hub: [`index.html`](index.html) · 20-second demo: [`judges.html#decision-demo`](judges.html#decision-demo)*

**Why this matters.** Dopamine slowly damages the neurons that make it. Normal aging costs [about 4.7% of pigmented nigral neurons per decade](https://doi.org/10.1093/brain/114.5.2283) and [3.7–14% of dopamine receptors and transporters per decade](https://doi.org/10.1016/j.neurobiolaging.2017.05.006), and many older people say it is harder to get started on things than it used to be. **Our goal is to make dopamine less neurotoxic, for everyone and not only NQO1 variant carriers, so the dopamine system and people's drive, motivation and energy hold up better with age.** DFT ranks which molecules can intercept dopamine's reactive byproducts without the danger coming back, so lab tests start with the strongest leads. Whether this preserves motivation with age is the hypothesis to test, not a result.

---

## 1. The Problem: A Disappearing Signal Is Not a Solution

In dopamine-neuron protection research (Parkinson’s disease is its sharpest test case) and early drug discovery, screening for molecules that “remove” a reactive dopamine byproduct often stops at one readout: **did the starting quinone peak disappear?** That single measurement cannot tell three very different outcomes apart:

1. **Durable conversion** — the byproduct became an identified, stable molecule that resists reoxidation.
2. **Reversible trapping** — the reactive molecule is merely stuck and can come back unchanged on rechallenge.
3. **Shifted liability** — the candidate stopped one reactive species only to produce another oxidant-sensitive adduct or redirect flux into a parallel harmful branch (such as DOPAL).

We built an **interactive, provenance-locked verification suite** ([`evidence-map.html`](evidence-map.html)) and ran targeted quantum-chemistry checks to separate *what disappeared*, *what actually formed*, and *what stayed unproven*. Try the synthetic 20-second comparison directly in [`judges.html#decision-demo`](judges.html#decision-demo) or the sub-site overview in [`reactive-metabolite-screen/index.html`](reactive-metabolite-screen/index.html).

---

## 2. Why Enzyme Context Matters (`NQO1 P187S` as a stress test)

Cells normally clear dopamine quinones through two-electron enzymes such as **NQO1**. However, the common `NQO1 P187S` (`rs1800566`, `NQO1*2`) variant reduces FAD binding, stability, and enzyme activity in biochemical studies. In gnomAD v2.1.1, it appears at a **46.7% allele frequency** in the category labeled “Other East Asian” (corresponding to an estimated **~22%** Hardy–Weinberg two-copy proportion—a population-genetics calculation, *not* observed disease prevalence or a clinical risk claim).

Low NQO1 is a **stress test, not the target population**: every dopamine neuron needs these defenses, and a compound that still protects when NQO1 is weak is doing real work. That motivates testing **both** prevention and preformed-quinone clearance under normal versus low NQO1 activity rather than assuming a single route handles every cellular background. Our separate prior structural work mapping candidate NQO1 dimer pockets is clearly quarantined in [`nqo1-pocket-mapping.html`](nqo1-pocket-mapping.html).

---

## 3. Core Controls & What Actually Changed Our Minds

Every claim in our site stays paired with a substrate-matched control and a negative-result check. Full model settings and resource logs live in [`methods-and-runs.html`](methods-and-runs.html):

- **GSTM2 + aminochrome (experimental anchor):** Published NMR work showed GSTM2 produces a C4 glutathione conjugate that resisted O₂, O₂•⁻, and H₂O₂ under the reported conditions, yet Mn(III)–pyrophosphate oxidized it. Our separate enzyme-free GFN2-xTB formal exchange against aminochrome (`−7.30 kcal/mol` electronic ΔE) is explicitly labeled as a different reaction, not a replication of those oxidant assays.
- **NAC vs. NACET (matched PBE comparison):** On *dopamine-o-quinone* (a distinct substrate), published NAC adducts oxidized more readily than dopamine electrochemically. In our matched aminochrome PBE/6-31+G (`ddCOSMO` water) comparison, **NACET trapped aminochrome less favorably** than NAC (`−2.36` vs. `−8.85 kcal/mol`, `+6.49` shift), while formal reoxidation by a second aminochrome flipped sign across methods (`−0.71` vs. `+3.64 kcal/mol` at PBE, `−4.35` shift). Trapping energy alone does not establish product durability.
- **DHLA (net downhill hides an uphill first step):** Dihydrolipoate looks favorable over the full two-H reduction of aminochrome (`−5.24 kcal/mol` archived PBE; `−1.09 kcal/mol` using the updated intact donor geometry), yet every tested first-H transfer is strongly uphill (`+14.86` to `+15.06 kcal/mol` xTB; `+17.70 kcal/mol` matched PBE on the C8 S-methyl cap).
- **PBE quinone spectroscopy gap:** Gas-phase `PBE/def2-SVPD` reproduced the measured ortho–para benzoquinone electron-affinity gap (`+0.047` vs. `+0.05 eV`) while shifting both absolute values `+0.36 eV` high—a reminder that pairwise accuracy can hide systematic offsets.
- **Correlated `DLPNO-CCSD(T0)` barrier check:** Against `DLPNO-CCSD(T0)/def2-TZVP`, fast `r²SCAN-3c` underestimated H-transfer barriers by **`9.41 kcal/mol`** on catechol (`TightPNO`: `14.88` vs. `5.47`) and **`12.03 kcal/mol`** on stacked phenol (`NormalPNO`, completed 2026-12-19: `20.14` vs. `8.11`). Because PNO cutoffs differ and UHF references are spin-contaminated (`⟨S²⟩ ≈ 1.24–1.58`), both are flagged as provisional diagnostics rather than replicates. Since December 21 the phenol reference itself is in doubt: two other methods, `ωB97M-V` and `r²SCAN` on ROHF orbitals, put that barrier at `15.65` and `14.98`, agreeing with each other and not with `20.14`. The direction holds, but the size of the phenol gap is unsettled until the reference is rerun. See [`hat-benchmark.html`](hat-benchmark.html) and the split-screen normal-mode animation in [`saddle-mode-scrubber.html`](saddle-mode-scrubber.html).

---

## 4. Built Before vs. During the Event (Transparency)

- **Built before the event (prior work, Dec 17–19 pre-9:00 AM ET):** 194 earlier commits, pre-event ORCA 6.1.1 workstation runs (some large `.gbw`/logs remain workstation-local), the separate NQO1 P187S pocket-mapping study ([`nqo1-pocket-mapping.html`](nqo1-pocket-mapping.html)), external research notebook posts (`nqo1.wordpress.com`, flagged non-experimental), and the external `cga-dopamine-semiquinone-hat` reference repo.
- **Built during the event (Sat, Dec 19, ≥9:00 AM ET):** 235+ sprint commits adding the 18-page offline interactive verification site, matched `NAC vs. NACET` PBE calculations, `DOPAL`/`DOPAC`/covalent-hydrate PBE endpoints, `DHLA` step-split and encounter probes, `GSTM2` step-exchange and exposure checks, the stability-cleared hydrated `[O₂·(H₂O)₃]•⁻` 4-point pilot (with bare `O₂•⁻` quarantined separately), `AC → 5,6-DHI` endpoint audits, automated provenance/DOM tests, and the reorganized `src/` + offline `docs/` submission bundle.

---

## 5. AI-for-Science Safeguards & Next Steps

LLMs and coding agents accelerated exploration, scripting, and presentation, **never** final arithmetic or truth labels:
- **Hard tier separation:** [`evidence-map.html`](evidence-map.html) enforces distinct layers (`Experimental Evidence`, `Computed Endpoints`, `Verified Paths`, reserved `MD Ensembles`) plus an optional **Research checks and revisions** toggle for failed, incomplete, and superseded results. Direct links open those records. The hydrated oxygen pilot remains in the main evidence layers.
- **Deterministic checks:** Automated stdlib Python and Node regression checks validate HTML IDs, local links, JSON provenance, numeric parity against committed result JSONs, and mobile/keyboard behavior—catching contradictions (including our own stale `hat-benchmark.html` prose and the `S₄` conformer artifact).
- **Clear non-claims & next steps:** This project ran **no wet-lab, cell, animal, or clinical experiments**. Electronic ΔE values are not reaction rates or therapeutic efficacy. The concrete next milestone is an experimental blinded advance/hold pilot that separates prevention from preformed-quinone interception, identifies soluble *and* bound products on rechallenge, tracks DOPAL separately, and compares normal versus low NQO1 activity in human dopamine-producing neurons.

### Research notes

The expanded conformer comparison does not support a robust S₄ channel preference. See [the S₄ figures and revision history](what-changed-our-minds.html#s4) for the frozen-geometry result, the rescored minima, and the restricted electronic-energy ensemble.
