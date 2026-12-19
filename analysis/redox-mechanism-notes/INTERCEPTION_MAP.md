# Dopamine oxidation: interception and product fate

This is a branch diagram, **not** a kinetic network or a treatment map. A branch may have literature support, a computed electronic endpoint, or only a planned test. Solid arrows below show the pathway framing; dotted arrows mark an intervention or a possible competing branch, not measured flux.

```mermaid
flowchart LR
    DA["Dopamine"] --> DOQ["Dopamine-o-quinone"]
    DA -->|"MAO: side-chain deamination"| DOPAL["DOPAL aldehyde/hydrate"]
    DOPAL -->|"ALDH: aldehyde oxidation"| DOPAC["DOPAC acid/carboxylate"]
    DOPAL -. "separate catechol oxidation" .-> DPAQ["DOPAL semiquinone / quinone"]
    DOPAC -. "separate catechol oxidation" .-> DPCR["DOPAC semiquinone / quinone"]
    DA --- DSQ["Dopamine semiquinone"]
    DOQ --> AC["Aminochrome after cyclization and oxidation"]
    AC -. "two-electron reduction" .-> LAC["Leukoaminochrome"]
    AC -. "one-electron branch, protonation-dependent" .-> LSQ["Cyclic semiquinone"]
    LSQ -. "formal H transfer" .-> LAC
    DSQ -. "formal H transfer" .-> DA
    AC -. "GSTM2 + GSH: experimental reference" .-> GS["C4 glutathionyl conjugate"]
    DOQ -. "GSH, cysteine, NAC: calculated endpoint controls" .-> GA["Covalent adducts; fate unresolved"]
    AC -. "DHLA → lipoate: net electronic endpoint" .-> LAC
    DSQ -. "ascorbate / CysSSH / Trolox" .-> DR["Donor radical products"]
    LSQ -. "ascorbate / CysSSH / Trolox" .-> DR
    DR -. "CysSS radicals: electronic endpoint" .-> DIM["Tetrasulfide recombination"]
    DR -. "oxygen competition to test" .-> OX["Propagation, or other products"]
    AC -. "native water relay: pathway incomplete" .-> DHI["5,6-Dihydroxyindole"]
```

| Branch to add/test | Comparator molecules | Best next computational question | Evidence boundary |
|---|---|---|---|
| **Quinone interception before radical handoff** | GSTM2 + glutathione as reference; GSH, NAC and cysteine as non-enzymatic comparators | The original study already found C4-conjugate stability against oxygen, superoxide and peroxide under its conditions, but oxidation by a Mn(III)–pyrophosphate complex. Test what the model can explain: the matched partition into first- and second-H-equivalent exchanges. Keep oxidant identity, sulfur addition and enzyme catalysis separate. | [GSTM2 primary study](https://pubmed.ncbi.nlm.nih.gov/9038184/); [nonenzymatic calculations](../sulfur-donor-panel/thiol-reduction-vs-trapping/README.md). |
| **Two-H quinone reduction** | Intact DHLA, one-thiol S-methyl controls, lipoate product | Can the DHLA encounter adopt a reactive geometry, and can a coupled path avoid an uphill *separated* one-H endpoint? | [Matched controls and reaction bookkeeping](../sulfur-donor-panel/LIPOATE_AND_ANTIOXIDANTS.md); not a verified path. |
| **One-H semiquinone repair and radical disposal** | Ascorbate and cysteine persulfide; Trolox as a reference | Tighten the cyclic CysSSH saddle and verify spin and connected endpoints, then compare recombination with oxygen-linked propagation under matched conditions. | [Matched endpoints and xTB candidate](../sulfur-donor-panel/semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md); no kinetic winner. |
| **Reporter/shuttle controls, not direct repair leads** | TEMPOL vs TEMPOL-H; DEPMPO; ergothioneine | Ask whether the reporter changes without producing repaired catechol. Keep hydroperoxyl trapping separate from superoxide and dopamine chemistry. | [Nitroxide and Trolox controls](../sulfur-donor-panel/cell-delivery-chemistry/nitroxide-controls/README.md); [ergothioneine](../coach-metabolite-benchmark/README.md). |


## Separate side-chain interception branch

Dopamine can also follow MAO-mediated deamination to DOPAL and ALDH-mediated aldehyde oxidation to DOPAC. The catechol ring persists in those two metabolites; the new [DOPAL/DOPAC comparison](DOPAL_BRANCH.md) tests formal ring-oxidation exchanges separately from aldehyde metabolism. See [ALDH/DOPAL experiment](https://pubmed.ncbi.nlm.nih.gov/25045800/) and [primary DOPAL oxidation and hydration study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3143656/).

## Where MD fits

[Rowan Protein Molecular Dynamics](https://docs.rowansci.com/workflows/protein-md) uses explicit water and OpenMM for apo/protein–ligand/protein–protein systems; a protein receptor chain is required. A properly parameterized GST–GSH–substrate pose could use it to check stability and active-site distances, not whether a C–S bond forms. This documented workflow is not a stand-alone reactive aminochrome–DHLA solution simulation. For this two-small-molecule question, start with local matched encounter relaxations; [Rowan solvent-dependent conformer search](https://docs.rowansci.com/workflows/solvent-dependent-conformers) is a documented option for sampling a donor's conformations. A constrained electronic-structure scan is a more direct next test of handoff than fixed-topology MD. No Rowan run was submitted for this map.
