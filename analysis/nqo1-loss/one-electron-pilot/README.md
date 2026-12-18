# Does a thioether make aminochrome harder to reduce by one electron?

**Not in this pilot.** Both small methylthio models accept an electron slightly more favorably than parent aminochrome in the converged PBE comparison. A compact methyl-only control shifts in the opposite direction. This is a test of **intrinsic attachment energetics**, not an electron-transfer barrier or an intervention.

| Model | Gas-phase frozen-nuclei PBE attachment energy (eV) | PBE shift vs. aminochrome (eV) | Separately relaxed xTB/implicit-water shift (eV) |
|---|---:|---:|---:|
| AC | 1.206 | 0.000 | 0.000 |
| C4_SMe | 1.262 | 0.055 | 0.149 |
| C7_SMe | 1.410 | 0.204 | 0.195 |
| C4_Me | 1.120 | -0.086 | -0.099 |

Positive attachment energy means the radical anion is below the neutral at the specified nuclear geometry at that level. Positive shift means the electron addition is more favorable than for parent aminochrome in that **same** comparison. The xTB column uses separately optimized charge-state structures and a different electronic method and environment; the sign check is exploratory, not quantitative validation. No column is a calibrated solution reduction potential.

## Identity, methods, and limits

- AC is neutral aminochrome. C4_SMe and C7_SMe are distinct **methylthio** substitutions on the **oxidized quinone**. The C4 miniature model is not authentic GSTM2 product, nor is the C7 positional comparison. C4_Me is a methyl-only electronic/structural comparison, not a matched biological treatment.
- Starts: fixed seed RDKit embed and MMFF setup, followed by GFN2-xTB/ALPB(water) geometry relaxation for charge 0 singlet and charge −1 doublet separately. Only the **neutral optimized geometry** was used for both charge states in the DFT table.
- Accepted DFT energies: PySCF 2.15.1, density-fitted RKS/UKS PBE/6-31+G, **gas phase**, grid level 0, one geometry per species, energy convergence target 2×10⁻⁷ Eh. All eight energies converged. Doublet ⟨S²⟩ = 0.75156–0.75174. This spin check does not establish electronic state accuracy.
- Diffuse-basis aqueous r²SCAN/def2-SVPD C-PCM trials and the larger gas-phase r²SCAN trial did not deliver a converged neutral/doublet pair within the time caps. PBE0 neutral aminochrome finished, but no PBE0 pair finished. No unconverged checkpoint energies entered the table. Robustness to larger basis, exchange and grid is therefore unestablished.
- The model does not quantify the protonated neutral semiquinone, explicit water, competing two-electron or thiol routes, donor coupling, reorganization or enzyme kinetics. Making electron attachment less favorable would not necessarily make a specific reaction slower.
- The pilot complements the [radical assay brief](../radical-assay/README.md). The biochemical comparator is [GSTM2 capture into 4-S-glutathionyl-5,6-dihydroxyindoline](https://pubmed.ncbi.nlm.nih.gov/9038184/), a **reduced conjugate**, not the already oxidized methylthio quinone tested here. The evidence does not favor using the small sulfur substitutes as a strategy to make a quinone harder to reduce.

**Next discriminating comparison:** benchmark pH-matched parent and authentic 4-S-glutathionyl redox couples, and measure early radical formation and authentic conjugate yield separately. For an electron-transfer rate estimate, specify a reductase/donor and microstate; include donor/acceptor reorganization and coupling, rather than treating the attachment gap as a barrier.

## Replay

`geom.py` generates the starts and optimizes geometries. The original xTB geometries are also deposited under `geometries/`. Copy or link a species subfolder to the replay working directory (e.g., `ln -s geometries/AC AC`), create `compact/`, then run `python dft_compact.py AC PBE neutral 0` and repeat with charge `-1`. The input requires PySCF, NumPy, SciPy, xTB and RDKit as applicable. `dft_ea.py` is the timed aqueous attempt; it is included for provenance, not as a successful workflow. See [converged energies and diagnostics](compact_results.json) and [summary CSV](summary.csv).
