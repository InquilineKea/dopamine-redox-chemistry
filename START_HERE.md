# Follow the radical | ScienceClaw teammate handoff

**[Open the visual guide](https://inquilinekea.github.io/dopamine-redox-chemistry/start-here.html)** · [Evidence map](https://inquilinekea.github.io/dopamine-redox-chemistry/evidence-map.html) · [Animations](https://inquilinekea.github.io/dopamine-redox-chemistry/#motion-gallery) · [Redox ladder](https://inquilinekea.github.io/dopamine-redox-chemistry/redox-ladder.html)

## The pitch

When a dopamine-derived radical disappears, has the reaction stopped a damaging chain, or moved the unpaired electron onto something else? We built an evidence map that separates **measured chemistry**, **computed endpoints**, **path evidence**, and **negative or unresolved results**. The demo is about what survives those distinctions, not the best antioxidant on a leaderboard.

- **Ring 1 — keep the enzyme working.** The [NQO1 project](https://nqo1.wordpress.com/#two-rings) studies whether P187S protein stabilization is possible without sacrificing catalysis. See the [ten-compound MOE atlas](https://nqo1.wordpress.com/2026/12/11/nqo1-iteration-10-compound-atlas-ten-new-moe-leads-chaperone-hypotheses-versus-inhibitor-risk/) for the candidate shortlist.
- **Ring 2 — intercept the chemistry.** This repository follows dopamine quinones and semiquinones. Quinone trapping, one-electron or H-atom repair, and DOPAL aldehyde clearance are distinct branches.
- **Quick vocabulary.** Dopamine-o-quinone is open-chain. Ring closure leads to the reduced cyclic leukoaminochrome after proton relocation; further oxidation gives aminochrome. Cyclization plus proton rearrangement is redox-neutral overall. From aminochrome, NQO1's two-electron return produces leukoaminochrome without releasing the cyclic semiquinone in that step; one-electron reduction enters the cyclic radical branch. The cyclic leukoaminochrome-o-semiquinone is not the open-chain dopamine semiquinone. A modeled imaginary mode illustrates a local displacement, not a measured trajectory.

## What a teammate can ship

| Track | First piece of work | Done means |
|---|---|---|
| Demo | Show one sulfur handoff branch with evidence toggled, then play the ring-closure clip. | 60-second script ending with the test that would distinguish termination from propagation. |
| Reproduce | Check the [glutathione-adduct surface-area snapshot](analysis/pathway-gap-review/gst-phenol-exposure-baseline.json). | One reproducibility row with input, atom mapping, result, and limitation. |
| Mechanism | Compare what an assay can infer from reactant loss versus product identity. | A decision table with a negative control and a falsification criterion for each claim. |

## Where the evidence lives

- [GSTM2 primary experiment](https://pubmed.ncbi.nlm.nih.gov/9038184/): chemically assigned glutathione conjugate and oxidant-specific stability in those assay conditions.
- [2×2 donor/radical audit](analysis/sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md): endpoint rankings with methods, numerical settings, and validation limits.
- [Follow-up implementation ledger](analysis/pathway-gap-review/IMPLEMENTATION_LEDGER.md): current sulfur-radical, DOPAL and shielding status. Use this before running more jobs or claiming a gap is closed.

Record model, basis, solvent, grid, threads, configured memory, observed RAM and wall time where available. Say “not recorded” if missing. Separate endpoints from barriers and free energies, and computed work from evidence in cells. Do not use personal data or present the project as treatment guidance. For a hackathon submission, distinguish existing work from work contributed during the event and disclose AI assistance according to the event rules.
