# Technical note: what the ascorbate anchor and pH correction do (and do not) show

This is a documentation audit and a proposed test, **not new DFT or experimental data**. Read with the [corrected findings](FINDINGS.md), [Hessian evidence ledger](HESSIAN_LEDGER.md), and [Rowan sterics pilot](STERICS_SCREEN.md). The underlying calculation files have not been changed.

## 1. A common BDFE reference shift cancels, but the model residual does not transfer automatically

The [published PCET thermochemistry correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC10715376/pdf/nihms-1948084.pdf) gives an aqueous reference constant of **52.8 kcal/mol at 298 K**, rather than the older **57.6**. Where both bond dissociation free energies (BDFEs) use the same reference term, subtracting them removes the common constant. The shift matters for absolute numbers, not the matched H-transfer difference. It does not fix a mismatch in proton stoichiometry, redox couple, reference electrode, temperature, or standard state.

The [archived donor calculation](record/donor_ranking.md) uses proposed one-H/one-electron reference potentials of **1.062** and **0.696 V**. If these are the correct, consistently converted values for the exact species, then −23.06 × (1.062 − 0.696) = **−8.44 kcal/mol** for ascorbate repair of the specified catechol radical. The cited pH-7 formal values are **0.530** and **0.282 V**; directly subtracting those gives **−5.72 kcal/mol** for the corresponding formal comparison, not the microstate-resolved −8.44. The conversion depends on which radical is protonated, how the potentials were defined, and the associated pKa. Trace each value and species assignment through the [catechol electrochemistry source](https://doi.org/10.1021/j100215a033) and [ascorbate thermochemistry](https://pmc.ncbi.nlm.nih.gov/articles/PMC2921859/) before treating the numerical anchor as independently verified.

| Quantity | kcal/mol | What it is |
|---|---:|---|
| Ascorbate + specified catechol radical, diffuse-basis CPCM | −13.40 | Calculated reference reaction |
| Same reference reaction, from converted potentials | −8.44 | Conditional electrochemical reference |
| Calculation minus reference | −4.96 | Net residual for one reaction; not separately identified as solvation error |
| Ascorbate + **neutral leukoaminochrome radical**, diffuse-basis CPCM | −0.7 | Raw target estimate |
| Same target after subtracting the reference residual | +4.3 | Sensitivity estimate assuming full residual transfer |
| Ascorbate + **leukoaminochrome radical anion**, diffuse-basis CPCM | +1.1 | Different microstate; not the same target as the preceding rows |

The +4.2 and +4.3 routes share the same electrochemical anchor and calculated catechol-to-target difference. Their agreement is an arithmetic cross-check, **not independent validation**. A reference residual can reflect several errors, including solvation, electronic energy, conformer choice, and reference conventions. More compact or more exposed charge on the target can change the residual. Report the raw and conditional anchored estimates side by side. The sign of the true target free energy is **unresolved**.

## 2. Population correction is not a rate estimate

For the same conjugate acid/base pair at equilibrium, [radical anion]/[neutral radical] = 10^(pH − pKa). **If** the leukoaminochrome radical pKa is 10.3, at pH 7.4 and 310.15 K the anion/neutral ratio is about **1:794**, equivalent to **+4.12 kcal/mol** for accessing the minority microstate relative to the majority. The pKa is an assumption to verify, not an established measured value here. If interconversion is fast and the routes have comparable prefactors, the minority route needs an intrinsic barrier roughly **4.12 kcal/mol lower** just to compete. Slow interconversion or different prefactors require a kinetic model rather than that simple population correction.

The reported **+6.31** and **+8.92 kcal/mol** barriers are for ascorbate with **two different acceptors** (dopamine semiquinone zwitterion and o-benzosemiquinone anion, respectively), relative to separated reactants at 1 M. Their +2.61 difference is **not** a neutral-to-anion barrier difference for leukoaminochrome. Nor may a difference in reaction free energies be added as an activation penalty. No **10⁴–10⁵-fold** rate difference for the leukoaminochrome microstates follows from the current data. The dianionic re-score is still a valuable method stress test; it does not establish the physiologically dominant channel. [Barrier decomposition](record/panel_summary.md) · [Dianionic scan](record/barrierless_scans/ascorbate__laca.txt)

## 3. The ORCA checks and manuscript corrections

- **Protect the 14.88 benchmark from unrelated bookkeeping changes.** Its deposited totals are for open-shell reactant-complex and saddle UHF DLPNO-CCSD(T) jobs; changing the separated-monomer FullLMP2Guess treatment is not a correction to that energy difference. Reference UHF spin contamination makes an independent reference-orbital check valuable, not an automatic reason to discard the number. [Raw outputs](record/raw_benchmark/)
- **Do not rerun all density-swap jobs based on an unverified input keyword.** A zero-iteration shortcut does not establish that the desired energy was evaluated on the imported density. The [ORCA 6.1 SCF manual](https://www.faccts.de/docs/orca/6.1/manual/contents/essentialelements/scf.html) documents ConvForced behavior; this review did not verify the suggested IgnoreConv setting there. If changing the workflow, validate one matched reactant/saddle pair against the archived extraction, with bare versus D4/gCP-corrected energies identified, before batch reruns. See also [ORCA initial guesses and restarts](https://www.faccts.de/docs/orca/6.1/manual/contents/essentialelements/initialguess.html).
- **Phenol and spin assignments.** The [current validation record](record/requirements_status.md) already reports two unstacked phenol hybrid SCF solutions **3.734 kcal/mol apart**. Report catechol spin populations by conformer and solution; the benchmark pair does not justify a claim that every catechol saddle breaks symmetry, nor do saddle-energy comparisons alone fix relative barriers. The [scan record](record/barrierless_scans/ascorbate__laca.txt) already corrects the copied near-zero donor spin: the low-level ascorbate scan rises from roughly **0.019 to 0.662** donor spin, and the sampled hybrid re-score shows donor spin about **0.934** at point 10. These are separate traces, not a measured timing or rate of electron transfer.

## 4. What to ask Rowan for

**Primary pilot:** keep the aminochrome/GSH versus competing cysteine-capture comparison in the [steric screening plan](STERICS_SCREEN.md). It tests whether an accessible approach yields a distinct product rather than just a favorable final adduct.

**First optional extension:** validate the **neutral and anionic leukoaminochrome radical + ascorbate pathways as a matched pair**, rather than collecting more dianion single points. Independently check radical speciation/pKa; use matched solvent and standard-state conventions, consistent separated-reactant and encounter-complex references, verified reaction connectivity, and state-resolved barriers. Ask for raw Hessians and endpoint outputs. Only after that compare population-weighted pathways, with an uncertainty range for the pKa and the barriers. If identical references or defensible reaction paths cannot be established, report the comparison as unresolved instead of inferring a rate.
