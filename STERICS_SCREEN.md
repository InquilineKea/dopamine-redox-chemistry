# Rowan pilot: does a favorable thiol trap have a usable approach?

**Proposed; not run.** A stable adduct does not tell us whether sulfur can approach the right ring carbon from an accessible face, displace solvent, and reach a low-barrier reaction geometry. Conversely, the smallest thiol is not automatically the best trap: GSH or GSTM2 may orient the reacting group or provide favorable interactions. Regiochemistry is not a proxy for sterics alone. Protonation, the electronic state, and solvent-assisted proton transfer can also change the preferred product. See [experimental/computational o-quinone regiochemistry](https://pmc.ncbi.nlm.nih.gov/articles/PMC8981336/) and the [original GSTM2 product study](https://pubmed.ncbi.nlm.nih.gov/9038184/).

## Screen A: who gets there first, and at which site?

| Substrate | Matched thiols | Decision |
|---|---|---|
| Dopamine-o-quinone | GSH; capped cysteine side-chain model | Is capture before cyclization a plausible competitor? Evaluate cyclization as a separate path rather than assuming that an adduct energy outruns it. |
| Aminochrome | GSH; capped cysteine side-chain model | Can known 4-S conjugation compete with alternative attack sites or protein-like thiol capture? Use the experimentally assigned GSH adduct as a product control, not as a constraint on the ranking. |
| Indole-5,6-quinone | GSH; capped cysteine side-chain model | Is the downstream quinone a better target in the matched models? Prior work offers an experimental rationale for including it, not proof that it dominates in every system. |

For each relevant microstate, record the attack carbon and face, reactant pose/conformer, short nonbonded contacts, approach angle, accessibility, and any deformation needed to reach a plausible near-attack pose. Sample multiple independent starts, not just the best-looking initial pose. Treat near-attack counts as rankings or geometry diagnostics, not rates. Compare **matched thiolate models first** to probe sterics, then handle protonation and speciation separately. Matched thiol charge does not imply equal thiolate fraction at fixed pH. Preserve the small capped-cysteine model as an intrinsic-chemistry comparator; add an exposed and a crowded peptide context as a follow-up, not as a claim about all proteins. Free GSH is not the same as GSTM2-bound GSH. Do not rank GSTM2 catalysis using solution-phase barriers alone.

## Screen B: is the product a relatively safe sink?

Compare the **authentic GSTM2 GSH conjugate**, one plausible alternative attachment-site product, and the existing methylthio stand-in. Rank matched microstates by oxidation thermodynamics and susceptibility to a second addition where relevant. A small set of alternative solvent/proton-relay arrangements tests whether any ordering survives that choice. Report if the methylthio model swaps the ranking rather than carrying its result over to the full conjugate. Do not interpret product thermodynamics as a capture rate or label a product safe in cells from calculations. [Why include the downstream quinone?](https://www.sciencedirect.com/science/article/pii/S0021925820874353)

## Screen C: an orthogonal comparator, not a reductase rescue screen

Use NQO2 as a **literature comparison** for reduction versus net reactive-oxygen production. Prior cell experiments found that reduction of ortho-quinones could increase ROS, especially with QR2. Do not spend the pilot on docking or equate substrate binding with detoxification. [Primary NQO1/NQO2 study](https://pubmed.ncbi.nlm.nih.gov/26386287/)

## Credit ask and stopping rule

**First optional extension, separate from this capture pilot:** compare the neutral and anionic leukoaminochrome radical + ascorbate pathways with matched references and a checked radical pKa. Do not substitute barriers from distinct acceptors for that comparison. See the [ascorbate technical note](ASCORBATE_TECHNICAL_NOTE.md).

Request a capped Rowan pilot covering a common low-cost pose screen plus **two** higher-level pathways: the known aminochrome/GSH product channel and a matched competing thiol channel, preferably differing in approach geometry. For each finalist, obtain reaction energies, a validated saddle and both connected endpoints where possible, and comparable barriers relative to both encounter complex and separated reactants with an explicit convention. If feasible report an activation-strain diagnostic on consistent fragments to distinguish deformation from interaction; use it as a diagnostic, not a unique energy decomposition. Ask whether raw Hessians, modes, input and trajectory files are exportable. Quote any correlated single-point benchmark separately.

Stop if no defensible reaction path or common proton inventory can be established. A steric result worth reporting would be a **stable product with a consistently higher approach barrier**, or a rank reversal between the capped and crowded models that survives conformer/protonation checks. A missing saddle is not evidence for a blocked reaction. If no ordering survives method and microstate changes, report that uncertainty and use product/adduct measurements rather than extending the compound list.

[Rowan transition states](https://docs.rowansci.com/workflows/transition-state-optimization) · [Rowan downhill reaction paths](https://docs.rowansci.com/science/workflows/irc) · [NQO1-knockout validation plan](FOLLOW_UP_PLAN.md) · [Hessian evidence ledger](HESSIAN_LEDGER.md)
