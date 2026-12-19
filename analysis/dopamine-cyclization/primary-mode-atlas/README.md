# Primary normal modes: dopamine and its oxidation products

[Overtone calculations and the corrected ergothioneine DFT study](overtones-and-ergothioneine/).

[Watch seven movies of vibrations, rotation, and straight-line translation](movies/).

[Compare the nine vibrational spectral gaps and the hybrid DFT curvature check](spectral-gaps/).

These 40 panels use saved molecule geometries and their GFN2-xTB / ALPB-water Hessians, not generated structures. For each state: the five largest **mass-weighted** curvatures, the two remaining modes with greatest summed squared C–O bond-length projection, and the softest mode at each minimum or the imaginary mode at the xTB saddle. Mode displacement arrows show one of the two equivalent signs and are rescaled per panel for visibility. Axes are oblique projections, not a bond-distance scale. Zero-based atom labels refer to the archived XYZ. These are calculated frequencies, not observed spectra or simulated Raman intensities.

The highest frequencies are X–H stretches: predominantly O–H for dopamine and leukoaminochrome and N–H for dopaminequinone, aminochrome, and the initial cyclization saddle. With a fixed **unweighted** Cartesian displacement norm, the maximum-curvature directions are instead dominated by ring C–C motion and, for the quinones, coupled C=O motion. At the saddle the 89.5i cm⁻¹ mode determines N–C ring closure even though its mass-weighted curvature magnitude is about 1/1,500 of the stiffest N–H mode.

[Primary modes table](primary_modes.csv) · [Original XYZ and Hessian inputs](../pathways-and-hessians/) · [Mode-gallery generator](mode_gallery.py)

## Dopamine
![Dopamine primary normal modes](DA.png)

## Dopaminequinone
![Dopaminequinone primary normal modes](DOQ.png)

## Leukoaminochrome
![Leukoaminochrome primary normal modes](LEUCO.png)

## Aminochrome
![Aminochrome primary normal modes](AC.png)

## Dopaminequinone ring-closure saddle
![Ring-closure saddle primary normal modes](Closure.png)
