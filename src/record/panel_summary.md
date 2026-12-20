# Antioxidant H-transfer panel: summary

kcal/mol. Complex = relative to the reactant encounter complex. wB97M-V uses the lower of its two TS SCF solutions.

## Reactions

| Variant | H donor | H acceptor | total charge |
|---|---|---|---|
| ascorbate__daz | ascorbate | dopamine o-semiquinone zwitterion (O-, NH3+) | -1 |
| ascorbate__laca | ascorbate | leukoaminochrome o-semiquinone radical anion | -2 |
| ascorbate__sqa | ascorbate | o-semiquinone radical anion | -2 |
| catechol | catechol | o-semiquinone (neutral) | +0 |
| catechol__lac | catechol | leukoaminochrome o-semiquinone (neutral) | +0 |
| catechol__sqa | catechol | o-semiquinone radical anion | -1 |
| catechol_coplanar | catechol | o-semiquinone (neutral) | +0 |
| catechol_stacked | catechol | o-semiquinone (neutral) | +0 |
| phenol_stacked | phenol | o-semiquinone (neutral) | +0 |
| rowan_dopamine | ascorbate | dopamine o-semiquinone zwitterion (O-, NH3+) | -1 |

## Validation

| Variant | TS imag (cm-1) | H share of mode | cos(H, O···O) | Imag modes re/ts/pr | O–O (Å) | O_d–H / H–O_a (Å) | Ring arrangement |
|---|---|---|---|---|---|---|---|
| ascorbate__daz | -880.5143737687066 | 0.97 | 1.00 | 0/1/0 | 2.397 | 1.258 / 1.145 | — (nan°, nan Å) |
| ascorbate__laca | not validated yet | | | | | | |
| ascorbate__sqa | -1042.5324528486728 | 0.98 | -1.00 | 0/1/0 | 2.395 | 1.234 / 1.170 | — (nan°, nan Å) |
| catechol | -1345.7820260921728 | 0.98 | -1.00 | 0/1/0 | 2.392 | 1.198 / 1.198 | tilted (74°, 6.7 Å) |
| catechol__lac | not validated yet | | | | | | |
| catechol__sqa | not validated yet | | | | | | |
| catechol_coplanar | -1341.7174613083666 | 0.98 | 1.00 | 0/1/0 | 2.391 | 1.197 / 1.198 | tilted (65°, 6.8 Å) |
| catechol_stacked | not validated yet | | | | | | |
| phenol_stacked | -854.0035477699149 | 0.96 | 1.00 | 0/1/0 | 2.402 | 1.291 / 1.122 | stacked (24°, 3.6 Å) |
| rowan_dopamine | not validated yet | | | | | | |

## Barriers and reaction energies (electronic, CPCM water)

| Variant | r²SCAN-3c ΔE‡ | r²SCAN-3c@ROHF ΔE‡ | r²SCAN/SVP | r²SCAN/SVP@ROHF | ωB97M-V ΔE‡ | ωB97M-V TS gap (don−acc) | ΔE_rxn r²SCAN-3c | DE (3c) | DE (SVP) |
|---|---|---|---|---|---|---|---|---|---|
| ascorbate__daz | +3.7 | +13.7 | +2.8 | +12.4 | +12.2 | +0.00 | -1.6 | -10.1 | -9.5 |
| ascorbate__sqa | +3.2 | +10.6 | +2.3 | +12.6 | +11.5 | +0.00 | -2.9 | -7.5 | -10.3 |
| catechol | +5.5 | +14.2 | +4.0 | +13.6 | +14.5 | +0.00 | +0.0 | -8.7 | -9.5 |
| catechol_coplanar | +5.5 | +14.2 | +4.1 | +13.7 | +14.5 | -0.00 | -0.0 | -8.7 | -9.5 |
| catechol_stacked | — | — | — | — | — | — | — | — | — |
| phenol_stacked | — | — | — | — | — | — | — | — | — |

## Decomposition: solvation, ZPE, thermal; complex vs separated reactants

| Variant | solv(ΔE‡) r²SCAN-3c | solv(ΔE‡) ωB97M-V | ΔZPE‡ | Δ(H−E)‡ | Δ(G−E)‡ 310 K | ΔG‡ complex (ωB97M-V) | ΔE‡ sep (ωB97M-V) | ΔE assoc (ωB97M-V) | ΔG‡ sep 1 M (ωB97M-V) |
|---|---|---|---|---|---|---|---|---|---|
| ascorbate__daz | -2.7 | -1.7 | -2.7 | -3.2 | -2.2 | +10.0 | -5.1 | -17.4 | +6.3 |
| ascorbate__sqa | -1.3 | -1.0 | -2.7 | -3.1 | -2.2 | +9.3 | -2.1 | -13.7 | +8.9 |
| catechol | +2.6 | -5.1 | -2.9 | -3.3 | -2.2 | +12.3 | +3.9 | -10.6 | +13.1 |
| catechol_coplanar | +2.8 | -4.9 | -3.0 | -3.4 | -2.7 | +11.8 | +4.0 | -10.5 | +12.5 |
| catechol_stacked | — | — | -2.8 | -3.4 | -2.0 | — | — | — | — |
| phenol_stacked | — | — | -2.8 | -3.5 | -1.8 | — | — | — | — |

## TS SCF solutions (fragment Mulliken spin / Hirshfeld charge, donor : acceptor)

| Variant | SCF | E rel. lowest (kcal/mol) | ⟨S²⟩ | stability | spin donor : acceptor | Hirshfeld q donor : acceptor |
|---|---|---|---|---|---|---|
| ascorbate__daz | r3c | — | 0.753643 | — | 0.4393 : 0.5573 | -1.0989 : 0.0345 |
| ascorbate__daz | wb_acc | +0.00 | 0.763232 | stable | 0.494 : 0.519 | -1.068 : -0.0063 |
| ascorbate__daz | wb_don | +0.00 | 0.763231 | stable | 0.4941 : 0.5189 | -1.0679 : -0.0063 |
| ascorbate__sqa | r3c | — | 0.7539 | — | 0.4182 : 0.5806 | -1.1396 : -0.9247 |
| ascorbate__sqa | wb_acc | +0.00 | 0.765086 | stable | 0.3323 : 0.6787 | -1.2284 : -0.8445 |
| ascorbate__sqa | wb_don | +0.00 | 0.765094 | stable | 0.3322 : 0.6787 | -1.2284 : -0.8444 |
| catechol | r3c | — | 0.757692 | — | 0.5054 : 0.5059 | -0.0484 : -0.048 |
| catechol | wb_acc | +0.00 | 0.770647 | stable | 0.9962 : 0.0072 | 0.3945 : -0.4967 |
| catechol | wb_don | +0.00 | 0.770644 | stable | 0.9962 : 0.0072 | 0.3945 : -0.4967 |
| catechol_coplanar | r3c | — | 0.757559 | — | 0.5058 : 0.5054 | -0.0474 : -0.0491 |
| catechol_coplanar | wb_acc | +0.00 | 0.77071 | stable | 0.0065 : 0.9968 | -0.4971 : 0.3943 |
| catechol_coplanar | wb_don | +0.00 | 0.770704 | stable | 0.0065 : 0.9968 | -0.4971 : 0.3943 |

## Catechol self-exchange: symmetry and energy consistency

Exact symmetry requires ΔE_rxn = 0, equal O–H distances at the TS, equal fragment spins at a symmetric TS, and degenerate mirror-image SCF solutions.

- catechol: ΔE_rxn r²SCAN-3c +0.01, r²SCAN/SVP +0.04; ωB97M-V TS solutions gap +0.00
- catechol_coplanar: ΔE_rxn r²SCAN-3c -0.03, r²SCAN/SVP +0.01; ωB97M-V TS solutions gap -0.00
- catechol_stacked: ΔE_rxn r²SCAN-3c —, r²SCAN/SVP —; ωB97M-V TS solutions gap —

## DLPNO-CCSD(T)/def2-TZVP TightPNO benchmark (CPCM water)

- DLPNO:catechol (geometries from catechol): ΔE‡ —, ΔE_rxn —, ΔE‡ sep —; T1 {'re': 0.018169514}; reference ⟨S²⟩ {'re': 1.566383}

## Correction models (leave-one-donor-out)

```
{
 "n": 1,
 "note": "fewer than 3 donors finished; models not fitted"
}
```
