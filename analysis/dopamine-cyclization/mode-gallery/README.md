# Two imaginary modes, two different atomic motions

**[Follow-up visual record: locate autooxidation, see the hybrid forces, and compare one vs. two waters](follow-up-visuals/README.md).**

These figures were regenerated from the **Cartesian Hessian matrices and their own saddle geometries**, not hand-drawn arrows. The center panels show the direction of the positive mode displacement; the flanking panels and looping GIFs show the same mode along both signs.

## Dopaminequinone: 89.5i cm⁻¹

![Three matched views of the ring-closure mode: negative phase, saddle with atom arrows, and positive phase](gallery/ring-closure-arrows.svg)

![Animation of the dopaminequinone ring-closure mode, in a fixed camera](gallery/ring-closure-mode.gif)

**The imaginary mode primarily changes the C–N closing distance, not the tracked X–H bond lengths.** This is a local displacement about the saddle. It does not establish when proton transfer occurs. In the illustrated positive phase, the N0···C10 closing distance shortens by **0.365 Å per displayed phase unit** to first order. The tracked N0–H11 and C10–H19 bonds change by only **+0.004** and **+0.006 Å** in that same normalization. N0 and C10 together carry **47.1%** of the squared mass-weighted eigenvector. A hydrogen can move on the page without its bond breaking, because the attached atom is moving too.

This is the **GFN2-xTB/ALPB water** Hessian of the neutral first-step saddle, not an ωB97M-V Hessian. The saddle had one substantial imaginary mode. Short mass-weighted downhill integrations followed by endpoint optimizations found open dopaminequinone and a closed-ring intermediate that retained the N–H and C–H bonds. The matched ωB97M-V single-point energy rise is **13.07 kcal/mol** (xTB: **2.11 kcal/mol**). Those hybrid energies re-score the archived structures; they do not trace a hybrid reaction path. Neither value is a solution free-energy barrier. The complete proton-transfer/rearomatization route to leukoaminochrome was not validated.

[Per-atom participation](gallery/ring-closure-participation.svg) · [Displacement CSV](gallery/ring-closure-vectors.csv) · [Multi-frame XYZ](gallery/ring-closure-mode.xyz) · [First-step energy diagram](gallery/closure_mechanism.svg) · [Underlying calculation record](closure_validation.json)

## CGA + dopamine semiquinone: 1391.5i cm⁻¹

![Three matched views of H38 moving between the donor and acceptor oxygens](gallery/cga-hat-arrows.svg)

![Animation of the H-atom-transfer imaginary mode, with reaction center and full complex](gallery/cga-hat-mode.gif)

**Here it really is hydrogen motion.** H38 carries **76.7%** of the mass-weighted mode. For the displayed positive phase, donor O21···H38 lengthens by **0.377 Å** as H38···O51 shortens by **0.371 Å**, while the O···O separation changes by only **+0.007 Å** to first order. This is the archived **r²SCAN-3c/C-PCM water** electronic saddle; its coordinate is not the much softer ring-closure coordinate.

[Per-atom participation](gallery/cga-hat-participation.svg) · [Displacement CSV](gallery/cga-hat-vectors.csv) · [Multi-frame XYZ](gallery/cga-hat-mode.xyz) · [Archived CGA calculation](https://github.com/InquilineKea/cga-dopamine-semiquinone-hat/tree/a8898fb019d16f168f7512422622244997860ef9)

## How to read the diagrams

- Purple arrows are Cartesian displacements for the positive eigenvector phase; dotted teal lines are tracked contacts, not bonds inferred to form or break at these frames. The images use a fixed camera, and the GIFs show the whole molecule or complex for context.
- The atom indices start at **0** and match the source geometry and CSV. Vectors are scaled so the largest Cartesian move is **0.36 Å** in either mode; smaller projected arrows are omitted visually, not from the data. The sign of a mode is arbitrary. Here it is chosen so the tracked forming contact shortens.
- First-order changes are projections of the **relative displacement of the two atoms** onto their connecting line at the saddle. They are not measured bond-length changes, amplitudes at a specified temperature, or distances between IRC endpoints. The metadata gives both the derivative and the exact distances in each exaggerated display frame.
- The participation plot separates the squared coefficients of the normalized **mass-weighted** eigenvector from the **Cartesian** atomic shifts. A looping GIF is a visualization convention, not a stable oscillation, real time, or a molecular dynamics trajectory.

## Reproduce

Run from this folder with Python, NumPy, Matplotlib, and Pillow:

    curl -fL https://raw.githubusercontent.com/InquilineKea/cga-dopamine-semiquinone-hat/a8898fb019d16f168f7512422622244997860ef9/data/dft_saddle_final_freq.hess -o raw/cga_saddle.hess
    python mode_gallery.py

The ring-closure geometry and Hessian are included. [Input checksums, frequencies, and coordinate changes](gallery/mode_metadata.json) are saved with the outputs. Both modes were reconstructed by mass weighting, projecting out rigid translations and rotations, and diagonalizing the internal-mode Hessian. The CGA ORCA Hessian is in hartree/bohr² and its coordinates are in bohr; the ring-closure NumPy Hessian is in eV/Å² with XYZ coordinates in Å. No electronic calculation or IRC was rerun to make the figures.
