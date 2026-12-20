# Project cleanup: what changed

The six linked reports remain as dated provenance. The cleanup changes navigation, evidence labeling and work selection; it does **not** delete archived runs, rewrite history, stop active jobs, or award scientific validation to a plan.

| Checklist source | Implemented in the repo |
|---|---|
| [Follow-up plan](../../FOLLOW_UP_PLAN.md) and [review index](README.md) | Direct paths to current execution, queue dispositions and results. |
| [06: Site presentation](06_site_presentation_pipeline.md) | [Project homepage](../../../docs/index.html) now leads with DHLA and GSTM2 and surfaces rejected evidence. [Evidence map](../../../docs/evidence-map.html) keeps its own branch data and [redox ladder](../../../docs/redox-ladder.html) stays separate. Preserved the teammate guide, motion gallery and old benchmark detail. |
| [07: Prune and freeze decisions](07_pathway_diversion_and_persulfide_fate.md) | [Queue policy](QUEUE_POLICY.json) sets default keep/bounded/freeze/prune status and reopening gates. The archive remains browsable. Corrected model status and linked to the newer spin tests rather than implying product fate is settled. |
| [08: WordPress provenance and MD](08_small_scale_md_and_nqo1_pipeline.md) | [Nine curated notebook records](../../data/external_nqo1_wp_manifest.json) checked against their published canonical URLs. Zero notebook entries are eligible for the experimental toggle. MD order stays MD-3 → MD-1 → MD-2; no MD was launched in this cleanup. |
| [09: Verification](09_followup_pipeline_verification.md) | [Runnable site validator](../../scripts/check_site_data.py) checks evidence layers, local sources/links, numerical spot checks, notebook exclusions and queue references against current files rather than the draft embedded in the review. |

## Checks run

Run `PYTHONDONTWRITEBYTECODE=1 python3 src/scripts/check_site_data.py` from the repository root (Python 3.9+; standard library only). The current validator scans all 18 HTML pages under `docs/` and checks **15 branches, 37 branch-source links, 9 notebook records, 14 notebook-to-repo links, 160 local page links, 8 displayed numbers, and 9 queue entries**. The original cleanup pass checked 12 branches and 33 branch-source links, and correctly failed three temporary mutations: an external notebook incorrectly promoted to experimental evidence, a false DHLA energy, and a broken ladder link. External URL publication checks and local source validation are separate from GitHub Pages deployment. No extra trials, paid resources, clinical conclusions or personal records were added.

For what remains scientifically unfinished, use the [swarm execution tracker](SWARM_EXECUTION_TRACKER.md).
