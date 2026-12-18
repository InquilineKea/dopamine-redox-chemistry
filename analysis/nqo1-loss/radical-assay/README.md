# Assay development brief
## Leukoaminochrome-o-semiquinone: detect the spin, then verify which molecule carries it

**Status:** An analytical design and a synthetic software test. No lab spectra, reference standards, detection limits, or biological samples were measured. This is not a clinical assay.

[Download the development kit](Radical_Assay_Development_Kit.zip) · [Synthetic test log](test-log.txt)

### Target and main failure mode

The target is the **ring-closed leukoaminochrome-o-semiquinone radical**, not the earlier open-chain dopamine-o-semiquinone, closed-shell aminochrome, reduced leukoaminochrome, or a secondary oxygen radical. Record the protonation state or report it unresolved; do not collapse neutral and anionic assignments into one number without validating the fitted species.

**Exact mass alone is not radical identity.** For the singly charged positive ion, ionizing neutral C₈H₈NO₂• and protonating aminochrome (neutral C₈H₇NO₂) both produce composition **C₈H₈NO₂⁺**, calculated **m/z 150.05495**. A narrower mass window cannot separate ions with the same formula. Likewise, finding a generic organic-radical EPR signal near g ≈ 2 does not identify the molecule. The cell study often cited for the pathway used ESR spin trapping for **hydroxyl radical**; that readout is not this molecular radical.

### Recommended method

**Primary signal: direct EPR of a time-resolved, matched reference.** Start in an analytical reference system, before cells or extracts. Use rapid-mix/freeze-quench EPR if the signal decays faster than conventional acquisition can capture. Measure an independently assigned target reference and the open-chain dopamine-semiquinone reference, plus matrix blanks and plausible interferents. Compare the full spectrum: center, line shape, and resolved hyperfine pattern where available, not one field point. Do not substitute a calculated spectrum for the measured reference. If spectra are insufficiently separable, investigate isotope-edited EPR or higher-field EPR before making a target call. A position-specific label is helpful only if it produces a demonstrably distinguishing effect; labeling dopamine alone can mark both branches.

**Identity confirmation: orthogonal, structurally informed MS in the reference phase.** Prefer an instrument that can implement electrochemistry–neutral-reionization MS (EC–NR–MS), for which a published dopamine oxidation study reports detection of the neutral ring-closed and open-chain radicals. Challenge source-generated ions with no-generation and closed-shell aminochrome controls under the same analytical handling; use experimentally discriminating MS/MS or validated separation if available. Neutral separation or a tracer does not waive the closed-shell control. If this instrument is unavailable, a rapid spin-adduct MS/MS method is a possible fallback, but first distinguish the target-derived adduct from dopamine-radical adducts, trap background, source artifacts and closed-shell addition/oxidation chemistry. An adduct yield is a method-dependent trapping signal, not the native radical concentration.

**Parallel LC–MS is context, not a radical surrogate.** In time-matched aliquots, monitor stable or suitably validated closed-shell analytes such as aminochrome, leukoaminochrome, and the two distinct glutathione conjugates. Compare rise and decay across aliquots; agreement supports the reaction picture, but cannot by itself identify the unpaired-electron intermediate.

### Qualification sequence and decision rule

| Stage | What must be demonstrated | Fail or abstain when |
|---|---|---|
| 1. Reference identity | Target and dopamine-semiquinone measured independently on the same field grid and in comparable conditions. Orthogonal identity evidence and closed-shell/source controls. | One convenient g-value or precursor m/z is the only match; isotope enrichment merely follows dopamine carbon. |
| 2. Blind selectivity | Code-label target-present mixtures, target-absent interferent mixtures, closed-shell controls, trap-only (if applicable), and matrix blanks. Include multiple independent preparations and hold out at least one preparation and concentration tier from fitting or calibration. | Target template fits a target-absent mixture, backgrounds vary unpredictably, or files can only be separated using labels/metadata. |
| 3. Capture and quantitation | Measure effective capture dead time, decay and recovery versus the intended matrix; check dilution behavior, repeatability, power saturation and instrument-day drift. Establish blank-derived detection and quantitation limits empirically. Use a calibrated spin standard and matrix/packing controls before converting EPR area to spins. | Radical may disappear before capture; low capture efficiency or overlap is not distinguishable from absence. Report “not quantifiable” until recovery and specificity are demonstrated. |
| 4. Mechanism study | After blind qualification, compare matched reference, low-NQO1 and rescue conditions with time-matched acquisition. Hold out the aminochrome-start challenge from development. Predefine the first qualified time window. | Only total ROS, GSH depletion, or closed-shell products are available. Those do not establish which radical route operated. |

**Recommended first milestone:** show that one blind, target-containing reference mixture is distinguishable from a mixture containing dopamine semiquinone and closed-shell aminochrome. Then expand to independent preparations, noise/matrix variation and concentration tiers before making an assay-performance claim. Report three outcomes: **target supported**, **not detected above the validated limit**, or **unresolved**. If a measured target template is nearly spanned by interferent templates, abstain or obtain a better discriminating measurement. A small fitting residual does not cure non-identifiability.

### Software delivered with this brief

`spectrum_fit.py` accepts a uniformly spaced calibrated field grid and measured, consistently phased spectra. It fits a polynomial baseline plus nonnegative reference components, makes a no-target fit for comparison and reports how much of the target shape lies outside the span of the interferents. It issues no biological identity call or spin concentration. The six included tests use made-up line shapes, including target-free and exactly indistinguishable mixtures. No made-up hyperfine constants or reference EPR spectra are supplied.

```sh
python -m pip install numpy scipy
python test_spectrum_fit.py
python spectrum_fit.py measured_templates.csv measured_sample.csv
```

The template CSV must include `field_mT,target,interferent_1,...` and the sample CSV must include `field_mT,signal`. Store the matched acquisition metadata separately. Do not normalize, widen or align sample spectra against the target using unconstrained per-sample edits.

### Sources

- [Jiang et al., 2022: EC–NR–MS observations during dopamine oxidation](https://pubmed.ncbi.nlm.nih.gov/35058005/)
- [Costa et al., 1992: dopamine oxidation intermediates and isobaric-species separation](https://pubmed.ncbi.nlm.nih.gov/1409449/)
- [Arriagada et al., 2004: downstream hydroxyl-radical spin-trapping readout](https://pubmed.ncbi.nlm.nih.gov/15193303/)
- [Rapid freeze-quench and multi-frequency EPR](https://pubmed.ncbi.nlm.nih.gov/24323853/)
- [Rapid-quench packing and timing calibration](https://pmc.ncbi.nlm.nih.gov/articles/PMC10072867/)
- [X-band free-radical spin calibration](https://pmc.ncbi.nlm.nih.gov/articles/PMC9130060/)
- [NIST isotope masses](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl)

