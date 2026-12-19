# Standard H-transfer controls: ascorbate and phenol

Aqueous endpoint screen, donor–H + semiquinone → donor radical + reduced catechol. AscH⁻ and Asc•⁻ were modeled with net charge −1; phenol and phenoxyl with charge 0. Both semiquinone/reduced target pairs use the archived neutral state; all four archived target geometry hashes matched.

| Donor | Dopamine semiquinone | Leukoaminochrome semiquinone |
|---|---:|---:|
| Ascorbate | −13.670 | −4.499 |
| Phenol | +5.638 | +14.809 |

Values are separated-species reaction electronic energies (kcal/mol), not Gibbs energies, barriers, rates, biological efficacy, or evidence that radical transfer terminates a reaction chain. Ascorbate is an experimental comparator, but the experiment does not validate our modeled pathway or energy under physiological conditions: [Sakagami et al.](https://pubmed.ncbi.nlm.nih.gov/9870554/).

**Model and load:** PySCF 2.14.0 PBE/6-31+G, DF-J/def2-universal-jfit, ddCOSMO water, XC grid 0. Donor endpoint geometries separately relaxed at GFN2-xTB/ALPB water with a connectivity gate, followed by DFT single points. Four new converged calculations, one CPU thread each, at most two concurrent, 650 MB configured and peak 446.7 MiB per job, 10,704–17,376 grid points, 19.1–74.7 s per endpoint including xTB. Archived target calculations used 420 MB configured per endpoint. Radical ⟨S²⟩: 0.7514 and 0.7612. [Inputs, code and raw results](evidence.json).
