# Dopamine oxidation: map the routes, not an antioxidant leaderboard

Use separate nodes for the actual molecular state: atom order, charge, H count, spin, conformer, and solvent. Use an arrow only when its equation balances atoms and charge. Labels distinguish a proposed route, a calculated endpoint, a connected saddle, and an observed product. A computed endpoint is not a mechanistic arrow proven in solution.

```mermaid
flowchart LR
  DA["Dopamine"]
  DQ["Dopamine-o-quinone"]
  LAC["Leukoaminochrome"]
  AC["Aminochrome"]
  SQ["Ring-closed semiquinone"]
  SSR["Sulfur-centered donor radical"]
  AD["Glutathione or cysteine conjugate"]
  ADOX["Oxidized conjugate"]
  DATS["Diallyl trisulfide"]
  APP["Allyl perthiol"]
  DMSO["DMS → DMSO → MSM"]
  DA -->|oxidation| DQ
  DQ -->|ring closure / proton transfer| LAC
  LAC -->|oxidation| AC
  AC -->|one electron / proton bookkeeping| SQ
  SQ -->|H donation| LAC
  SQ -->|donor spin handoff| SSR
  AC -.->|formal two-H reduction| LAC
  DQ -->|covalent thiol trapping| AD
  AC -->|covalent thiol trapping| AD
  AD -.->|secondary oxidation| ADOX
  DATS -->|reaction with GSH| APP
  APP -->|further reaction with GSH| HS["H2S and sulfur exchange products"]
  APP -.->|candidate radical handoff| SQ
  DMSO -.->|possible oxidant competition; kinetic evidence needed| DQ
  SSR -.->|recombination or repair| TERM["Chain termination"]
  SSR -.->|oxygen-driven reactions| PROP["Chain propagation"]
```

The graph separates pathways for teaching. For calculations use the balanced equations and exact states in the ledgers; arrows involving multiple molecular partners are not unary reactions.

| Question | How to distinguish the routes | Current evidence |
|---|---|---|
| Prevent oxidation upstream, or repair an existing radical? | Compare oxygen-dependent dopamine oxidation with preformed semiquinone decay. Track quinone products, not just fluorescence or radical disappearance. | A separated vertical ET model for ergothioneine/O2 and dopamine/O2 is exploratory. Thermodynamic competition with peroxide is a separate test for DMS/DMSO. |
| Two-H net reduction or a radical intermediate? | Compare formal reduction, one-electron transfer, proton transfer, and H-atom transfer on separate balanced edges. For ET, verify electronic state and estimate solvent reorganization; for bond transfer, verify mode and both endpoints. | DMS/DMSO oxidation plus aminochrome reduction is a proposed **net endpoint**, not a claim of concerted transfer. Prior ascorbate saddle searches are summarized [here](../semquinone-radical-termination/matched-donor-fate/OUTCOMES.md). |
| Trap the quinone, or just move it into a different oxidizable product? | Identify the actual sulfur conjugate, then track its further oxidation or disappearance. Compare the reduced and oxidized adducts separately. | The current GSH 5-S dopaminequinone endpoint and prior GSH aminochrome endpoint are both modeled. Product identity, regioselectivity and rates require independent evidence. |
| Did DATS provide a sulfur intermediate, or just consume glutathione? | Follow GSH, allyl perthiol, mixed disulfide, persulfide and H2S; compare H2S release against sulfur handoff and semiquinone reaction. | The [DATS + GSH study](https://pubmed.ncbi.nlm.nih.gov/26301500/) gives a reference branch. Our own balanced endpoints are in the [reaction CSV](contrasts.csv). |
| Is a sulfur radical safer than the radical it replaced? | Track both the donor-derived product and the quinone/catechol outcome under matched oxygen conditions. Compare chain termination against secondary oxidation. | Still unresolved. Less semiquinone signal alone cannot decide it. |

Prioritize arrows that discriminate between explanations. First, compute same-method directional checks on the plausible branches and flag near-zero signs or model disagreement. Then pay for barriers only where the branch is still viable. Report no rate without state checks, a successful reaction-coordinate test where applicable, consistent free-energy references, and a suitable kinetic model.
