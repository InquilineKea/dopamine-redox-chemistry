# Interactive Verification Site & Submission Hub (`docs/`)

Everything judges evaluate in the offline `.zip` lives here under `docs/`. Open **`index.html`** directly in a browser—no build step, server, or external CDN required. The video reel plays locally from `assets/watch-all.mp4` (`poster="assets/movie-contact-sheet.jpg"`).

## Submission artifacts

- **[`slides.pptx`](slides.pptx)** — presentation deck, 9 slides; slides 1 and 5 to 8 carry corrections dated December 29
- **[`slides-original-2026-12-19.pptx`](slides-original-2026-12-19.pptx)** — the deck as first added, unchanged
- **`pitch.mp4` / `pitch-link.txt`** — 3-minute video pitch: not in this repository, never added
- **[`write-up.html`](write-up.html)** — formatted non-technical judge summary; [Markdown source](write-up.md) stays in the bundle
- **[`judges.html`](judges.html)** — 20-second interactive product-fate decision demo (`#decision-demo`)
- **[`index.html`](index.html)** — main research hub with embedded evidence map and offline mode-atlas reel

## Project pages

### For newcomers
- [`explainer.html`](explainer.html) — Dopamine Quantum Chemistry, explained (plain-language guide)

### Core hub & judge guide
1. [`index.html`](index.html) — Dopamine Quantum Chemistry: what happens to a trapped dopamine quinone (main hub, `NAC vs. NACET`, `GSTM2`, `DHLA`, embedded map, offline motion reel, and optional research notes)
2. [`judges.html`](judges.html) — Keep the signal. Follow the byproduct. (interactive `#decision-demo`, broader relevance, partner pilot)
3. [`start-here.html`](start-here.html) — Follow the radical (ScienceClaw teammate onboarding guide)
4. [`evidence-map.html`](evidence-map.html) — Interactive dopamine redox evidence map (15 branch records including separate `bare_superoxide_rejected`, 9 clickable SVG arrows, evidence-layer toggles)
5. [`what-changed-our-minds.html`](what-changed-our-minds.html) — What changed our minds? (`S₄` conformer sensitivity and `NAC vs. NACET` PBE comparison)

### Mechanism, benchmarks & provenance
6. [`hat-benchmark.html`](hat-benchmark.html) — H-transfer barrier benchmark: two matched donor pairs (`catechol` TightPNO vs `phenol` NormalPNO `DLPNO-CCSD(T0)`)
7. [`redox-ladder.html`](redox-ladder.html) — Dopamine redox ladder: potentials and endpoints
8. [`radical-walkthrough.html`](radical-walkthrough.html) — Did we stop the radical, or just move it?
9. [`saddle-mode-scrubber.html`](saddle-mode-scrubber.html) — Split-screen saddle motion scrubber (imaginary mode ≠ trajectory)
10. [`neuromelanin.html`](neuromelanin.html) — From aminochrome to neuromelanin
11. [`nqo1-pocket-mapping.html`](nqo1-pocket-mapping.html) — Separate prior project: NQO1 P187S pocket mapping (Schrödinger Bunsen/SiteMap)
12. [`methods-and-runs.html`](methods-and-runs.html) — What the models can establish (run ledger & exact settings)

### Reactive-metabolite screening sub-site (`reactive-metabolite-screen/`)
13. [`reactive-metabolite-screen/index.html`](reactive-metabolite-screen/index.html) — A disappearing quinone is not a result (overview)
14. [`reactive-metabolite-screen/prevention.html`](reactive-metabolite-screen/prevention.html) — Preventing quinones and clearing them are different jobs (`NQO1 P187S` context)
15. [`reactive-metabolite-screen/benchmark.html`](reactive-metabolite-screen/benchmark.html) — Can DFT resolve two similar quinones? (ortho/para benzoquinone spectroscopy benchmark)
16. [`reactive-metabolite-screen/product-fate.html`](reactive-metabolite-screen/product-fate.html) — Same loss. Different decisions. (interactive product-fate pilot)
17. [`reactive-metabolite-screen/adduct-case.html`](reactive-metabolite-screen/adduct-case.html) — A favorable trap can leave a vulnerable product (`NAC` adduct case)
18. [`reactive-metabolite-screen/drug-precedents.html`](reactive-metabolite-screen/drug-precedents.html) — Which drugs actually change metabolite fate?

## Live URL & verification

- **Live GitHub Pages mirror:** https://inquilinekea.github.io/dopamine-redox-chemistry/
- **Offline checks (from repository root):**
  - `PYTHONDONTWRITEBYTECODE=1 python3 src/scripts/check_site_data.py`
  - `node src/tests/evidence-map-behavior.cjs`
