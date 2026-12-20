# Dopamine motion atlas: seven short movies

[New close-ups: side-chain hinge, ring puckering, breathing, and coupled water motion](../hinge-modes/).

[Watch all seven in one 28-second reel](watch-all.mp4)

![Frames from the seven animations](movie-contact-sheet.jpg)

These are animations of calculated geometries, not footage or molecular dynamics. The first five use the saved **GFN2-xTB / ALPB-water Hessians**. Real vibrations are displaced in both directions of the normal mode with playback and amplitude scaled for visibility. The 89.5i cm⁻¹ saddle mode is shown as **two separate one-way departures from the same geometry**, not an oscillating vibration or a completed reaction trajectory.

| Movie | What to watch |
|---|---|
| [01 · Dopamine soft side-chain motion](01-soft-side-chain.mp4) | **39.9 cm⁻¹.** A coordinated bend and twist changes the relative positions of the tail and ring without much bond stretching. |
| [02 · Dopaminequinone carbonyl stretch](02-carbonyl-stretch.mp4) | **1,646.2 cm⁻¹.** Oxygen displacements change the C=O distances. The readout tracks the C=O bond with the largest projection. |
| [03 · Leukoaminochrome O–H stretch](03-oh-stretch.mp4) | **3,498.1 cm⁻¹.** Watch the highlighted hydrogen move relative to oxygen. |
| [04 · Saddle N–H stretch](04-nh-stretch.mp4) | **3,468.8 cm⁻¹.** This is the stiffest real vibration at the ring-closing geometry, not the reaction coordinate. |
| [05 · Ring opening versus closing](05-ring-closing.mp4) | **89.5i cm⁻¹.** The same unstable direction sends the N···C distance up or down; arrows of time and reaction rates are not implied. |
| [06 · Rigid rotation](06-rigid-rotation.mp4) | Turn the same dopamine structure about three axes through its center of mass. The faint image is the starting pose. No internal distance changes. |
| [07 · Straight-line translation](07-linear-translation.mp4) | Move the whole dopamine structure along three axes. Every atom moves by the same vector, so no internal distance changes. |

The six rigid motions are analytical reference animations, not internal vibrations. They were projected out before diagonalizing the mass-weighted Hessians. They have zero internal potential-energy curvature for an isolated molecule in a uniform environment. This differs from **internal torsion**, such as the bend/twist in the first movie, which moves parts of the molecule relative to each other.

See the [mode-frequencies and plotting data](../spectral-gaps/), [static displacement panels](../), and [underlying Hessians and geometries](../../pathways-and-hessians/). The [animation generator](render_movies.py) runs from the unpacked pathway input archive with Python, NumPy, Pillow, DejaVu Sans and FFmpeg; put the script in a `movies/` folder and run `python movies/render_movies.py`. [Mode and input provenance](mode-provenance.json).
