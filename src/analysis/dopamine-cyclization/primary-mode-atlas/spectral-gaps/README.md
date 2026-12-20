# Vibrational spectral gaps and local curvature

![Spectral gaps in nine dopamine-pathway Hessians](dopamine-vibrational-spectral-gaps.png)

[Figure as SVG](dopamine-vibrational-spectral-gaps.svg) · [Gap intervals and curvature values](dopamine-vibrational-spectral-gaps.csv) · [All nine input spectra](eigenmode_spectra.csv) · [Plotting script](plot_spectral_gaps.py)

Every stick is a real harmonic wavenumber from a saved, rigid-motion-projected GFN2-xTB/ALPB-water Hessian. The purple segment is the largest interval between adjacent positive modes; the teal pair marks the gap between the first two positive modes. Imaginary modes are reported separately, not folded into a real-mode gap. The last two rows are microsolvated trial geometries, not validated minima or proton-transfer saddles. None of these gaps is an electronic HOMO–LUMO gap or a gap inferred from a measured spectrum.

- In the four neutral metabolites, the **largest adjacent gaps** are 1,197–1,347 cm⁻¹. They separate the highest skeletal modes from the mostly local X–H stretching band.
- The **first real-to-real gaps** are dopamine 28.4, dopaminequinone 12.2, leukoaminochrome 22.2, and aminochrome 40.3 cm⁻¹. Leukoaminochrome has the highest lowest frequency of the four (108.6 cm⁻¹), even though aminochrome has the larger gap between its first two real modes.
- **Low modes** commonly reflect collective bends, twists, puckering, and, for explicit-water models, soft solvent motion. In dopaminequinone’s 39.1 cm⁻¹ mode, an O and the side-chain N move appreciably with little change in their bond lengths. **Mid-band** modes include ring and C–O/C=O motion. **High modes** are mostly local C–H, O–H and N–H stretches. See the [atom-displacement panels](../).

## Wavenumber is not curvature

The eigenvalue is the second derivative of electronic energy with respect to a unit **mass-weighted** mode displacement. For these units, `lambda = sign * (abs(wavenumber) / 521.47)^2` in eV/(amu Å²). For the xTB ring-closing geometry, the 89.5i cm⁻¹ mode gives **−0.0294 eV/(amu Å²)**, while the 3468.8 cm⁻¹ N–H stretch gives **+44.25 eV/(amu Å²)**. The negative sign indicates that energy decreases to second order along either sign of the mode at a stationary point. The positive sign describes a restoring direction. At a nonstationary geometry a linear force may also be present.

## Hybrid DFT check along the ring-closing direction

![Fixed-geometry hybrid DFT vs xTB curvature along the original ring-closing mode](closure-hybrid-directional-curvature.png)

On the same three geometries at 0 and ±0.36 Å√amu along the original xTB mode, the centered energy differences give **−0.22691** at ωB97M-V/def2-SVP/C-PCM water and **−0.02518 eV/(amu Å²)** at GFN2-xTB/ALPB water. This confirms negative *directional* curvature at the archived geometry for both models, not a hybrid Hessian eigenvalue. The xTB geometry has nonzero hybrid forces, so this calculation is **not** a hybrid stationary point, reaction barrier, or a full hybrid vibrational analysis. The separate full gas-phase PBE Hessian did not finish. [Three energies](hybrid_partial.json) · [Curvature values](closure_hybrid_curv.json) · [Plotting script](render_projection.py)
