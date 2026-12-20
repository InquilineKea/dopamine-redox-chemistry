# Where the ring-closure saddle fits

These figures separate the upstream oxidation, ring closure, proton rearrangement, and later oxidation. Neither the upstream O₂ autooxidation saddle nor a validated full proton-transfer route was calculated here.

![Reaction map for dopamine autooxidation, ring closure, and the later redox step](dopamine-pathway-map.svg)

## The visual saddle record

![Three atom-mapped structures: open, xTB saddle, and closed intermediate](three-structures.svg)

The **89.5i cm⁻¹** local mode is from the neutral xTB/ALPB-water first-step saddle. Its positive and negative phases point toward ring closure and opening, respectively. The sign is a convention. It is not a Raman band.

## Calculated local energy surface

![Direct GFN2-xTB energy grid and the three atom-mapped models along ring closure](dopaminequinone-real-saddle.png)

The contours come from **961 direct GFN2-xTB / ALPB-water single-point energies**, not a schematic or a quadratic fit. This fixed two-mode slice through the xTB saddle uses the 89.5i cm⁻¹ ring-closing mode and an orthogonal 86.5 cm⁻¹ real mode from the same Hessian. Other mode coordinates were held fixed. This is local electronic energy, not a free-energy surface or a hybrid-DFT saddle.

## Hybrid DFT does not leave the original geometry stationary

![Analytic hybrid-DFT forces at the xTB saddle and two bounded refinement steps](hybrid-forces.svg)

The ωB97M-V/def2-SVP C-PCM water analytic gradients gave a maximum atomic force of **1.508 eV/Å** at the xTB saddle, reduced to **0.619 eV/Å** after two bounded updates. The original open and closed xTB input geometries had maximum hybrid forces of **1.229** and **1.790 eV/Å**, respectively. These are force checks, not a confirmed hybrid saddle, minimum, or IRC.

## Water geometry, not a validated transfer path

![One water contacts N but not O8; two waters can retain a hydrogen-bond chain](water-network.svg)

The one-water trial relaxed to N···Owater = **2.71 Å** and Owater···O8 = **5.16 Å**. In the lowest-energy tested two-water placement, the three donor–acceptor distances were **2.69, 2.83 and 2.67 Å**, with donor–H···acceptor angles near **173°, 175°, and 170°**. The climbing-band searches did not validate a proton-transfer saddle. The low-force image checked in the two-water relay had **no imaginary mode**.

## Closed-ring diol versus closed-ring quinone

![Net oxidation of leukoaminochrome to aminochrome, as separate endpoints](leuko-to-aminochrome.svg)

[Back to the atom-displacement animations and Hessian provenance](../README.md).

[Full pathway, Hessian and eigenmode analysis with reproducibility bundle](../../pathways-and-hessians/).
