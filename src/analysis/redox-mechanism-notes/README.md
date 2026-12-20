# Dopamine redox chemistry: overtones, vibrational gating, and sulfur/selenium alternatives

Research notebook, 2026-12-18 (US Eastern time). This note consolidates discussion and documents hypotheses for subsequent calculations. **It does not establish cellular efficacy, therapeutic benefit, lifespan extension, or new reaction rates.** Existing calculations and published evidence are explicitly separated from proposed mechanisms.

## 1. What is a vibrational overtone?

A normal mode is a collective pattern of nuclear displacement, an eigenvector of the mass-weighted Hessian near a stationary structure. Its eigenvalue is proportional to the square of the harmonic frequency. A vibration can be a localized bond stretch, a ring deformation, or collective motion of many atoms. An overtone is not necessarily a different displacement pattern: it is a transition to a higher vibrational quantum state of the same mode.

- Fundamental: transition from vibrational state v=0 to v=1.
- First overtone: v=0 to v=2.
- Second overtone: v=0 to v=3.
- Combination band: excitation of more than one mode.
- A hot band starts from an already excited vibrational state.

For a harmonic oscillator, energy increments are identical, so the first overtone energy is twice the fundamental. In the linear electric-dipole approximation, only Δv=±1 transitions have nonzero intensity for a perfectly harmonic oscillator. Real potential-energy surfaces and dipole moment functions are anharmonic, allowing overtones and combination bands to appear. These bands are frequently weaker, but this is not a universal intensity rule. Frequencies alone cannot predict intensities: transition dipole matrix elements are required.

For a one-dimensional normal coordinate q,

$$
V(q) = V_0 + \frac{k}{2}q^2+\frac{a}{6}q^3+\frac{b}{24}q^4+\cdots .
$$

The Hessian provides the harmonic curvature k. The cubic and quartic terms are not determined by it. Higher vibrational states generally sample more of the potential and have different probability distributions and nodes. They should not be visualized as a classical bond oscillating exactly twice as fast.

### Existing local one-dimensional overtone estimates

Values below are transcribed from the existing `all_overtone_levels.csv` numerical table (selected highest-stretch rows and soft-mode controls). DA = dopamine; DOQ = dopamine-o-quinone; LEUCO = leukoaminochrome; AC = aminochrome. These are **calculated local 1D levels**, not measured IR spectra or full coupled anharmonic DFT spectra. The table's modes are labeled as in the source; the assignment of specific X–H bonds requires inspection of the eigenvectors. The source marks these rows valid for the local 1D model; that flag does not validate spectroscopy or transfer rates.

| Species / mode | Harmonic (cm⁻¹) | 1D fundamental (cm⁻¹) | First overtone (cm⁻¹) | Overtone − 2 × 1D fundamental (cm⁻¹) |
|---|---:|---:|---:|---:|
| DA highest stretch, 60 | 3480.33 | 3281.24 | 6384.84 | −177.64 |
| DOQ highest stretch, 54 | 3453.85 | 3445.17 | 6894.07 | +3.74 |
| LEUCO highest stretch, 54 | 3498.15 | 3302.09 | 6426.14 | −178.05 |
| AC highest stretch, 48 | 3459.45 | 3272.77 | 6369.50 | −176.05 |
| DOQ lowest real mode, 1 | 39.14 | 64.92 | 145.68 | +15.84 |
| LEUCO lowest real mode, 1 | 108.65 | 149.41 | 325.15 | +26.32 |

The LEUCO stretch provides a useful worked example: 0→1 is 3302.09 cm⁻¹; 0→2 is 6426.14 cm⁻¹; consequently 1→2 is 3124.04 cm⁻¹. It is 178.05 cm⁻¹ smaller than the first spacing. Relative to **twice the harmonic Hessian frequency**, the first overtone shifts by −570.16 cm⁻¹. These are two different comparisons and must not be confused.

A two-parameter Morse-like fit to just these two transition energies would predict 0→3 ≈ 9372 cm⁻¹. That is an illustrative extrapolation, **not** an independently calculated third level. Positive shifts in some soft modes demonstrate that not all anharmonicity takes the form of Morse-like softening. The original 1D model's potential, domain and mode assignment should be audited before using those shifts as physical spectroscopy. No overtone intensities have been inferred from these energies.

At 310 K, a 3302 cm⁻¹ quantum corresponds to about 15.3 kBT; the Boltzmann ratio of the first excited state to the ground state is about 2.2 × 10⁻⁷ if in thermal equilibrium. Hence directly thermal excitation of high O–H overtones is not the natural explanation for physiological HAT. Lower-frequency intermolecular, hinge, ring-deformation and solvent coordinates are more plausible thermal gating candidates. Coupled modes, zero-point motion and multidimensional tunneling are separate effects.

See the existing [monomer curvature atlas](../dopamine-curvature/README.md) and [ring-closure / HAT mode gallery](../dopamine-cyclization/mode-gallery/README.md). A saddle's imaginary frequency describes local unstable curvature, not a stable periodic vibration or an IR overtone.

## 2. What is electronic softness, and why it is distinct from vibrational softness?

For conceptual DFT, under the convention η=(I−A)/2, a finite-difference approximation to global softness is S=1/(2η)=1/(I−A), with I and A the vertical ionization energy and electron affinity at fixed geometry. The convention for the factor of two varies. This finite-difference index is distinct from a literal curvature of exact piecewise-linear energy versus electron number, and a Kohn–Sham orbital gap is not automatically the fundamental I−A gap. Local softness is S times a Fukui function (density response to adding or removing an electron); atom-condensed values depend on population partitioning. Open-shell charge/spin states and stability must be verified.

Three concepts should not be conflated:

- Global chemical softness: response to a change in electron population/chemical potential.
- Electronic response softness: ease of reorganizing an electronic state, including orbital relaxation and accessible excited configurations.
- Vibrational softness: small restoring curvature for nuclear displacement at a stable structure.

When a stable electronic response coordinate x couples to a nuclear coordinate q, the local toy energy E=½kq²+½ax²+gqx gives relaxed curvature k−g²/a. A small positive a can amplify electronic relaxation, but this result assumes a locally stable differentiable electronic branch and does not establish that electronic softness causes fast transfer. Strong electronic softness can also favor unwanted electron transfer, charge delocalization error, protein adduction or redox cycling.

The nuclear Hessian includes the response of electron–electron interaction, exchange and correlation to nuclear displacement through the chosen electronic energy model. Derivatives of fixed-density r²SCAN exchange/correlation terms are not a complete HF-to-DFT or CCSD curvature difference. See the project's [projected-curvature and spin checks](../nqo1-loss/vibrational-gating/README.md). A matched-basis, same-geometry/same-solvent, same-electronic-state benchmark is essential.

## 3. Vibrational gating: can a rare configuration dominate radical repair?

A shorter donor–acceptor distance may simultaneously alter electronic coupling, barrier height and barrier width for H transfer. It can greatly enhance tunneling even when thermal occupation of the compact geometry is small. This is a mechanistic hypothesis; a genuine rate requires the population, dynamics, transmission probability, and competing reactions. Depending on timescales, a static average of conditional rates may be insufficient.

Existing [gating pilot](../nqo1-loss/vibrational-gating/README.md) gives the following results for associated complexes at 310.15 K:

| System | Reactant O···O | Saddle O···O | Quantum harmonic σ (Å) | Gaussian fraction ≤ saddle distance |
|---|---:|---:|---:|---:|
| CGA + dopamine semiquinone | 2.749 Å | 2.398 Å | 0.167 | 1.75% |
| Ascorbate + o-benzosemiquinone reference | 2.659 Å | 2.395 Å | 0.145 | 3.40% |

The second system is **not** the leukoaminochrome target. Its distance map has already been corrected in the gating archive. These are harmonic population proxies, not experimental populations or reaction fractions. The 98 cm⁻¹ mode contributes about 23% of the CGA classical projected distance variance; that is not a claim that one mode alone is responsible for gating.

CGA's local semilocal Hessian model gives a conditional electronic barrier of 11.70 → 9.24 kcal/mol on compression from 2.60 to 2.55 Å. The same-distance distorted reactant is the reference. It is not a new constrained optimized TS or a free energy. The shared reliable window excludes the rare compression tail. If a free-energy barrier really fell by 2.46 kcal/mol at 310.15 K with identical prefactors/transmission, a simple Eyring rate would increase ≈54-fold, but this is only an illustration.

In a simple equilibrium two-population model with rare fraction f and its relative rate r, rare configurations contribute f r/(1−f+f r) of flux. For f=0.0175, dominance requires r>(1−f)/f≈56.1 (about 2.48 kcal/mol in an equivalent free-energy-barrier difference at 310 K). The local slope and Gaussian rare fraction cannot be joined to claim actual dominance because the compressed region has not been sampled at a reliable electronic level.

The archived CGA saddle has a 1391i cm⁻¹ imaginary frequency (1068i cm⁻¹ on H→D mass reweighting), yielding nominal local crossover temperatures of 319 and 245 K. This motivates multidimensional tunneling checks, not a quantitative isotope effect or rate based on a single mode. Isotopic substitution does not change the Born–Oppenheimer electronic potential merely by changing the mass.

Candidate gates to test, beyond the quantified CGA distance coordinate:

| Candidate geometry | Possible mechanism |
|---|---|
| Compressed O···O or S···O/Se···O encounter | H transfer barrier narrowing or lowering |
| Aligned S–H···O or Se–H···O arrangement | Directional HAT/PCET or proton relay |
| Accessible nucleophilic sulfur/selenium over an electrophilic quinone carbon | Conjugation competing with redox cycling |
| One or more bridging waters and protonation microstates | Alternative proton-relay paths and different charge stabilization |
| Ring π-contact and productive orbital alignment | Electronic coupling and spin redistribution |
| S–S torsion and side-chain hinges | Persulfide accessibility and electronic response |

Cellular microenvironments may alter the mean geometry, distribution, protonation, dielectric response, solvent friction, local fields, orientations, reaction competition and encounter probability. Confinement can assist reaction by preorganizing a productive geometry or hinder it by suppressing the relevant motions. These are proposed effects, not established cellular rates.

Reference: [Hammes-Schiffer and Stuchebrukhov, theory of coupled electron and proton transfer](https://doi.org/10.1021/cr1001436).

## 4. Existing reaction-mechanism evidence and the next search

The [CGA archived DFT reaction path](https://github.com/inquilinekea/cga-dopamine-semiquinone-hat) is validated by a single H-transfer imaginary mode, IRC in both directions and independently optimized endpoints at r²SCAN-3c. Hybrid single points improve barrier estimates but do not validate a hybrid IRC. In this repository's separate catechol benchmark, r²SCAN-3c gives 5.47, ωB97M-V/def2-TZVP gives 14.33, r²SCAN on ROHF orbitals gives 14.15, and DLPNO-CCSD(T) gives 14.88 kcal/mol relative to its associated reactant complex. These are matched-geometry electronic estimates, not a universal correction or a rate.

The [dopaminequinone cyclization record](../dopamine-cyclization/mode-gallery/README.md) has a first-step neutral ring-closure saddle and endpoints at GFN2-xTB/ALPB water, an 89.5i cm⁻¹ mode and an ωB97M-V matched single-point barrier of 13.07 kcal/mol (xTB 2.11). It describes N–C closure before the later proton transfers. The complete pathway to leukoaminochrome has not yet been validated. The ascorbate/LEUCO radical target also lacks a validated saddle in the gating archive. Verify additional/latest calculations before rerunning these jobs.

Automated TS search should generate competing atom-balanced reactant and product structures, preserve atom ordering, account for protonation and water/proton relays, reoptimize promising saddles, compute Hessians, and verify both endpoints by IRC or equivalent downhill integrations. Fukui indices are useful for screening likely reactive sites, but cannot establish barriers or product fate. Nonadiabatic electron transfer requires a separate electronic-state/coupling and reorganization-energy treatment; a single-surface IRC cannot establish an ET mechanism.

## 5. Sulfur-based alternatives to NQO1

Aminochrome (quinone) is distinct from its one-electron-reduced semiquinone. Intercepting the **quinone** by addition, reducing it by two electrons, and repairing a **radical** via HAT/PCET are different reaction channels. Single-electron donation to the quinone can instead generate semiquinone and potentially increase redox cycling with O₂. A viable antioxidant must also have a relatively benign product fate and sufficient availability.

### Literature-backed evidence

- GSTM2 catalyzes reductive conjugation of aminochrome with GSH to 4-S-glutathionyl-5,6-dihydroxyindoline. The product was reported to resist oxidation by O₂, superoxide and H₂O₂ under tested conditions. This is an established distinct detoxification route, not evidence that every quinone–thiol adduct is harmless. [Primary study, PMID 9038184](https://pubmed.ncbi.nlm.nih.gov/9038184/).
- Hydropersulfides (RSSH) can trap radicals in experimental lipid-peroxidation systems. Representative simple RSH/RSSH S–H bond dissociation energies of ~92/~70 kcal/mol illustrate stabilization of the perthiyl radical, not transferable BDEs for every biological microstate or reaction barriers. [Persulfide radical scavenging](https://pmc.ncbi.nlm.nih.gov/articles/PMC7613997/); [chemical biology review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833115/).
- GSSH has reported pKa 5.45 versus 8.94 for GSH. Henderson–Hasselbalch gives about 98.9% GSS⁻ versus 2.8% GS⁻ at pH 7.4 under that aqueous model. Intrinsic nucleophilicity is substrate-dependent. Neutral RSSH, its anion, and radical products require different chemical descriptions; neutral BDEs cannot be applied to the anion as if it had an S–H bond. [Benchoam et al., PMID 32873707](https://pubmed.ncbi.nlm.nih.gov/32873707/).
- Persulfide/polysulfide species can intercept some other quinone-like electrophiles, but hydroper/polysulfides can also reduce quinones by one electron. Neither observation establishes aminochrome detoxification. [Electrophile adducts](https://pubmed.ncbi.nlm.nih.gov/27981839/); [quinone and RSS redox chemistry](https://pmc.ncbi.nlm.nih.gov/articles/PMC9885552/).
- Ergothioneine is predominantly a thione at physiological pH, not an ordinary free thiol. [Chemical context](https://pmc.ncbi.nlm.nih.gov/articles/PMC9221166/).

### Proposed sulfur panel (not results)

| Candidate | Mechanisms to compare |
|---|---|
| GSH / GS⁻ | Established GSTM2 conjugation control; nonenzymatic addition, HAT/PCET, ET, adduct reoxidation |
| GSSH / GSS⁻ | Terminal sulfur addition, HAT/PCET on appropriate microstates, one-electron transfer, perthiyl radical fate |
| CysSSH / CysSS⁻ | Smaller matched persulfide benchmark, explicit microsolvation |
| Cysteine / thiolate | Matched sulfur control |
| Ergothioneine | Thione/thiol tautomer energetics, ET/PCET and covalent addition |
| H₂S / HS⁻ | Sulfur addition vs redox cycling; explicit microstate |
| Hydrogen polysulfides | Sulfur adducts, radical generation, sulfur-chain speciation |
| Dihydrolipoic acid | Dithiol oxidation and competing one- vs two-electron reduction pathways |

### Garlic-derived compounds

Allicin is a thiosulfinate, not simply a hydrogen-donating thiol. It can modify protein thiols and react with GSH to produce S-allylmercaptoglutathione. Allylsulfenic acid may account for part of its measured radical trapping. Diallyl trisulfide (DATS) reacts with GSH via allyl persulfide intermediates en route to H₂S. DADS is a distinct slower H₂S donor in the cited study. Ajoene and allyl persulfide are distinct structures and should not be represented as allicin.

Priority: test allyl persulfide and allylsulfenic acid as direct radical-interception candidates, with allicin/DATS as sulfur-transfer mechanisms. Measure competing depletion of GSH and covalent protein modification; RSS formation is not automatically protection. No direct aminochrome efficacy established here.

Sources: [Allicin + GSH, PMID 11118647](https://pubmed.ncbi.nlm.nih.gov/11118647/), [allylsulfenic acid, PMID 29660783](https://pubmed.ncbi.nlm.nih.gov/29660783/), [DATS vs DADS, PMID 26301500](https://pubmed.ncbi.nlm.nih.gov/26301500/).

## 6. Selenium: matched substitutions, not generic supplementation

Selenoneine is the selenium analogue of ergothioneine, with a distinct tautomer/redox/dimer landscape. Selenocysteine's selenol pKa is approximately 5.2 versus 8.3 for cysteine; for isolated reference microstates at pH 7.4 this corresponds to roughly 99.4% vs 11.2% deprotonation. Selenium is more polarizable and the selenolate can be a strong nucleophile. A direct protective selenium–aminochrome adduct is **not** established. Indeed p-benzoquinone inhibits thioredoxin reductase 1, consistent with modification of catalytic Cys/Sec residues; increased electrophile reactivity can damage antioxidant enzymes. [Shu et al., Redox Biology 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC6812298/).

Priority matched pairs: cysteine/selenocysteine, ergothioneine/selenoneine, and RSH/RSSH. Include selenocystine and oxidized selenoneine dimer for product stability, selenomethionine/selenoxide for regeneration, ebselen for thiol-linked peroxide chemistry rather than a presumptive direct quinone scavenger. [Ebselen GPx mimic, PMID 8458589](https://pubmed.ncbi.nlm.nih.gov/8458589/).

### What DPPH actually measures

DPPH (2,2-diphenyl-1-picrylhydrazyl) is a persistent nitrogen-centered synthetic radical. Reduction decreases its purple absorbance near 515–517 nm. Both electron donation and hydrogen transfer can contribute, with solvent, reaction time, steric accessibility and stoichiometry influencing the outcome. [Re-evaluation of DPPH, PMID 24738928](https://pubmed.ncbi.nlm.nih.gov/24738928/).

The 2010 selenoneine discovery paper reported 50% DPPH scavenging concentrations:

| Compound | RS50 (µM) |
|---|---:|
| Ergothioneine | 1700 |
| Trolox | 880 |
| Reduced selenoneine | 1.9 |

The ≈895-fold concentration ratio versus ergothioneine is assay-specific, **not a 895-fold rate constant, physiological antioxidant potency, HAT rate, or lifetime extension**. It motivates explicit dopamine quinone and semiquinone comparisons rather than assuming transferability. [Primary paper, Yamashita & Yamashita, JBC 2010, DOI 10.1074/jbc.C110.106377](https://pmc.ncbi.nlm.nih.gov/articles/PMC2881734/).

Selenium calculations should audit redox states, charge, protonation, selenol/selone microstates, dimer formation, product reactivity and same-state solvation. Benchmark suitable basis sets and scalar relativistic treatments (e.g. compatible ZORA/DKH or appropriate validated relativistic ECP); assess whether spin–orbit effects matter for particular open-shell paths. Do not assume S→Se substitution alone predicts biological outcome.

## 7. From chemical scavenging to lifespan: a possible ITP proposal

DPPH is not evidence of longevity and selenium is not one uniform chemical intervention. In the Denmark PRECISE trial, the highest selenium-enriched yeast arm had an all-cause mortality HR of 1.59 (95% CI 1.02–2.46) over full follow-up; this was a limited trial, not initially designed for mortality endpoints. [Rayman et al., PMID 29454039](https://pubmed.ncbi.nlm.nih.gov/29454039/). In a 2019 mouse study, sodium-selenite-defined dietary conditions including deficiency did not significantly change lifespan, despite altered selenoprotein expression. [Cell Reports](https://pmc.ncbi.nlm.nih.gov/articles/PMC6689410/). A separate mouse study reported methionine-restriction-like healthspan changes and reduced IGF-1 signalling with selenium supplementation, not proof of mammalian lifespan extension. [eLife](https://pmc.ncbi.nlm.nih.gov/articles/PMC8009673/). SELECT found no significant all-cause mortality effect for its specific L-selenomethionine intervention ([EFSA evidence table](https://pmc.ncbi.nlm.nih.gov/articles/pmid/36698500/)). Differences in dose, baseline status, chemical form, species, and design prevent a clean compound-specific causal comparison from these trials.

A controlled mouse experiment could compare matched selenium/sulfur analogues, particularly selenoneine/ergothioneine, while holding baseline selenium status and diet constant. Prior work would need formulation stability, speciation/exposure, safety, dose-ranging, and evidence of target/pathway engagement before selecting arms. Outcomes: lifespan by sex and site; pathology, selenoprotein activity, oxidative/lipid damage, glutathione depletion, electrophile adducts, mitochondrial function, and IGF-1 signalling. The NIH ITP supports externally proposed compounds and multisite testing; see [program](https://www.nia.nih.gov/research/dab/interventions-testing-program-itp/) and [application instructions](https://www.nia.nih.gov/research/dab/interventions-testing-program-itp/application-instructions). The stated next deadline at the time of this note is 2027-02-26. No compound-specific ITP trial comparing selenium forms or testing selenoneine was verified in this discussion, and no application has been submitted. This is a possible research design, not a recommendation for human supplementation.

## 8. Practical next computational experiment

1. Reuse validated existing structures, data and logs; audit precise target identities, electron counts, charge, spin multiplicities, protomers, tautomer and atom mapping. Don't recompute archived work needlessly.
2. Establish a low-cost conformer/minimum screen for each donor–target encounter; quantify local softness and finite-difference Fukui descriptors for specific states, not only a HOMO–LUMO gap.
3. First calculate atom- and proton-balanced reaction energies for credible radical repair, quinone addition, and one-electron transfer channels; explicitly characterize product/adduct oxidation susceptibility and antioxidant-derived radical fate.
4. For selected promising pathways use automated constrained/path TS search followed by actual stationary saddle refinement (one significant imaginary mode of correct character) and two-direction connectivity validation. Include pH-relevant water/proton relays and compare free energies at consistent standards; use ET diabatic-state methods when appropriate.
5. Benchmark selected fixed-geometry and relaxed calculations with ωB97M-V and an adequate basis, compare electronic-state localization and stability, and use DLPNO-CCSD(T) only if reference diagnostics and memory permit. Do not transfer a universal r²SCAN / xTB correction to unrelated chemistry.
6. Quantify gating by scanning donor–acceptor distance *and* transfer coordinate with the same method and common reference; include rare geometries rather than extrapolating a local slope. Compare protonation, orientation, solvent and spin branch.
7. Extend single-mode anharmonic predictions to 2D slices/cross-derivatives for low-frequency gating modes coupled to high-frequency stretches; compute transition moments if overtone intensities are desired. Use a controlled quantum-nuclear rate approach only after the electronic surface is validated.
8. Report failed jobs, exact inputs, uncertainty, and raw numerics separately from proposals. Use existing scheduler, bounded sequential runs, and available RAM/disk rather than uncontrolled calculations.

**Central question:** can electronic responsiveness combined with particular thermally accessible molecular geometries redirect dopamine oxidation chemistry toward durable radical termination or covalent detoxification rather than redox cycling? This is a falsifiable mechanistic hypothesis, not a conclusion from DPPH, softness, isolated overtones, or a single energy barrier.
