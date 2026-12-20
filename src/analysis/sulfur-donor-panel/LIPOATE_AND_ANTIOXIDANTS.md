# Lipoate, dihydrolipoate, and antioxidant controls in the dopamine redox panel

## What was tested

**ALA here means alpha-lipoic acid.** The modeled carboxylate lipoate is the oxidized cyclic disulfide; dihydrolipoate (DHLA) is its reduced dithiol. The two-electron/two-proton stoichiometric endpoint uses DHLA as donor and lipoate as product, not oxidized ALA as a direct radical quencher. Comparisons below are fixed-microstate electronic reaction energies (kcal/mol), not free energies, rates or cellular protection.

| Reaction | PBE | GFN2-xTB (original screen) | GFN2-xTB (separately optimized follow-up) |
|---|---:|---:|---:|
| DHLA + dopamine-o-quinone → lipoate + dopamine | −29.53 | −62.76 | −64.19 |
| DHLA + aminochrome → lipoate + leukoaminochrome | −5.24 | −43.43 | −44.86 |

The sign agrees, but the magnitude does not. Especially for aminochrome, these numbers cannot establish a mechanistic reaction channel. PBE: PySCF/6-31+G, DF-J/ddCOSMO water, solvent Lebedev order 7/lmax 3, XC grid 0. xTB: GFN2-xTB/ALPB water/default numerical quadrature; follow-up xTB 6.8.0, one thread, peak RAM not recorded. See the [original settings and archive](README.md), [reaction matrix](reaction_matrix.csv), and [reoptimized follow-up](thiol-reduction-vs-trapping/README.md).

**Single-H donation to pre-existing semiquinones is a different reaction.** Original PBE distal S–H endpoints were −2.22 (dopamine) and +6.95 (cyclic). COACH/6-31+G on its own matched geometries gave −5.32/+0.93 (site 1) and −2.61/+3.64 (site 2). See the [COACH runs and exact reduced grids](../coach-metabolite-benchmark/README.md): unpruned 20×50 semilocal and 12×38 VV10, DF/def2-universal-jkfit, D4 ATM, ddCOSMO water with 20×50 solvent grid. Do not subtract across those levels or infer significance from near-zero numbers. These endpoints do not test the first step DHLA + **aminochrome** → donor radical + protonated aminochrome semiquinone.

## Other tested comparators

| Control | Result and boundary |
|---|---|
| Ascorbate | Both neutral semiquinone net H-transfer endpoints were downhill in the matched PBE/PBE0 screen. The donor order relative to CysSSH changed with the functional. [Methods, basis, grid, load, and data](semquinone-radical-termination/matched-donor-fate/REPAIR_2X2.md). |
| Trolox | H donation −9.06 to the dopamine semiquinone and +0.11 to cyclic semiquinone; the latter is effectively unresolved at this screen. |
| TEMPOL / TEMPOL-H | Reduced TEMPOL-H → TEMPOL with dopamine repair was −14.73; tested TEMPOL-radical reactions were +14.95 and +5.17, but the latter yields dopaminequinone, not repaired dopamine. Keep the species and channels separate. |
| DEPMPO | HO₂• trapping electronic endpoints −23.62/−21.29. Not a test of superoxide or dopamine-radical trapping; radicals in spin adducts persist. |
| Ergothioneine | Direct H transfer uphill at both tested donor sites toward both semiquinones in the exploratory COACH screen. Separate upstream ET tests do not establish cellular activity. |
| Glutathione | Track quinone trapping and adduct fate separately from radical handoff. The monoethyl ester is primarily a delivery control, not assumed to be the intracellular donor. |

Trolox, TEMPOL and DEPMPO share the archived [PBE/6-31+G, DF-J/ddCOSMO water grid-0 protocol](cell-delivery-chemistry/nitroxide-controls/README.md), one CPU thread and 760 MB configured (up to 682 MiB observed). Ergothioneine: [COACH reduced-grid protocol](../coach-metabolite-benchmark/README.md). GSH: [trapping versus reduction](thiol-reduction-vs-trapping/README.md).

## Focused next calculation

Match intact DHLA to two explicitly modeled monothiol controls, one at each now S-methyl-blocked site. Compare surviving S–H groups to the corresponding S–H of intact DHLA, with the same aminochrome → cyclic semiquinone target and matched solvation/charge. The resulting two doublets are separated electronic endpoints; an encounter pair would require its own spin and coupling treatment. S-methyl substitution changes local electronics as well as preventing closure, and the blocked controls cannot make lipoate. To locate the energetic contribution of closure, separately factor intact DHLA's formal two-H series into the first and second H-equivalent endpoint differences at one matched model. A favorable net endpoint alone neither proves concerted transfer nor determines whether the first step, second step, or a coupled route is accessible.

## Executed focused calculation: all four first-H endpoints uphill at xTB

**Target is aminochrome, not an existing semiquinone.** For one archived neutral cyclic semiquinone product microstate, compare donor–H + aminochrome → donor radical + cyclic semiquinone. All donors carry a −1 carboxylate charge with the relevant S–H still protonated. Controls are mono-S-methyl DHLA models at either position, with the same scaffold stereochemistry (RDKit CIP S for these open-chain SMILES as in the archival model). C6 is the secondary thiol; C8 is the terminal thiol.

| Donor model | Surviving site sampled | ΔE first H (kcal/mol) |
|---|---:|---:|
| Intact DHLA | C6 | +15.06 |
| Intact DHLA | C8 | +14.86 |
| C8 S-methyl cap | C6 | +7.83 |
| C6 S-methyl cap | C8 | +14.35 |

Model: GFN2-xTB/tblite 0.8.0, ALPB water, spin-polarized doublets, default quadrature, one thread per trajectory, no explicit memory cap, observed peak 124 MiB. Four deterministic ETKDGv3 starts per parent; each radical was initialized from a corresponding relaxed parent and relaxed with unchanged distance-based connectivity. Table uses independently selected lowest sampled parent and radical; archived aminochrome and cyclic semiquinone coordinates were held fixed and rescored at this model. C8 capping improves the sampled C6 transfer endpoint by 7.23 kcal/mol, but individual cap-C8 starts give first-H differences spanning +6.28 to +13.91 kcal/mol, so the size of that apparent improvement is conformer-sensitive. C6 capping changes the C8 comparison by only −0.51 kcal/mol. Neither cap makes the selected first-H endpoint downhill. Caps alter local electronics and cannot reach the same cyclic disulfide product.

**The net favorable endpoint masks an uphill first transfer.** For the sampled intact xTB donor the net aminochrome two-H endpoint is −41.33 kcal/mol, with formal first-H +14.86–15.06 and formal second-H −56.39 to −56.19 kcal/mol. Using the original archived distal DHLA/radical pair and exact matched archived PBE energies instead, the balanced split is **+20.95** first-H and **−26.19** formal second-H, summing to **−5.24**. This splits separated species for a chosen radical microstate; it is not evidence for sequential mechanistic feasibility, a kinetic barrier, or an isolated disulfide-ring contribution. A concerted or differently coupled route is not excluded. The new seven donor/control PBE single points are pending; the matched C6/C8 cap contrasts are not DFT results yet.

[Reproducible inputs, model settings, point data and analysis code](lipoate-thiol-controls-evidence.json).

## Next test started: intact DHLA and aminochrome do form aligned encounter geometries in this model

The archived aminochrome geometry and newly sampled intact DHLA geometry were assembled as a −1 singlet in three starts: terminal DHLA S–H pointed toward either quinone oxygen vs a side-on start at the first oxygen (file indices 6 and 8, zero based). **All three** converged without applied restraints at max force ≤0.030 eV/Å and with the initial distance-based bond graph intact, including S–H. After relaxation:

| Start | H···O (Å) | S–H···O (°) | Relative electronic energy (kcal/mol) |
|---|---:|---:|---:|
| O6-aligned | 1.913 | 164.8 | 0.00 |
| O8-aligned | 1.995 | 160.3 | +0.55 |
| O6-side-on | 3.514 | 67.1 | +8.53 |

GFN2-xTB/tblite 0.8.0, default grid, ALPB water, closed-shell singlet, one thread per relaxation, no explicit RAM cap, peak 85.1 MiB, 0.68–9.03 s per start. These are relative energies of three sampled encounter structures at one model, not binding free energies, populations, barriers or evidence of a spin transfer. The 0.55 kcal/mol difference is not a reliable oxygen-site ranking. The aligned pair gives useful starting geometries, but the data do not show that a handoff occurs.

One new matched PBE cap endpoint has passed the numerical and identity checks: **C8-capped DHLA donating at C6 is +17.70 kcal/mol** for the separated first H endpoint, vs +7.83 at xTB. Both are uphill. PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water, XC grid 0 (25,736/25,120 points), one thread and 580 MB configured per point, observed peaks 503/534 MiB, recorded wall 140/141 s. An attempted intact C6 radical score missed the final convergence check and was not substituted as a completed contrast. The intact and other cap rows require their own accepted comparisons; parent energies alone do not complete the matrix.

[Encounter geometries, raw numbers and script](dhla-aminochrome-encounters.json) · [Broader interception map and Rowan MD boundaries](../redox-mechanism-notes/INTERCEPTION_MAP.md).


## Final bounded PBE checkpoint: donor-conformer sensitivity

Keeping the aminochrome, leukoaminochrome and lipoate references fixed, changing the **intact DHLA donor geometry** moves the balanced formal net two-H electronic endpoint from **−5.24 to −1.09 kcal/mol**. Both are downhill in this particular electronic comparison, but the small newer value is not evidence of robust aqueous favorability, a concerted mechanism, or a rate.

**Model:** PySCF PBE/6-31+G, DF-J, ddCOSMO water (Lebedev 7, lmax 3), XC grid 0. The new intact donor point used **23,408 XC points**, one CPU thread, **580 MB configured**, **469 MiB measured peak RSS**, and **104 s** wall time. Resource measurements for the other archived endpoints are not recorded in the final local summary.

The bounded, zero-shift convergence gate still did not yield accepted intact C6/C8 radicals or the C6-capped C8 radical. The **C8-capped, C6 first-H endpoint remains +17.70 kcal/mol**; the other matched first-H terms and cap-minus-intact contrasts remain undefined at this level. No further restart was launched. Net two-H accounting does not require either radical point and does not establish a two-step path.
