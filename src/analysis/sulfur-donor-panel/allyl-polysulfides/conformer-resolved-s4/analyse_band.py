"""Re-rank the conformer band on correlated energies and recompute the contrast.

xTB picks the conformer in the published protocol.  This checks whether that
choice survives at revDSD-PBEP86-D4/2021, and recomputes the S4 contrast with
the conformer chosen - and Boltzmann-weighted - on correlated energies instead.

The band is every conformer within 2.0 kcal/mol of the xTB minimum, per
species.  An earlier version of this script used the six lowest xTB conformers;
that was too narrow.  For AA_tail3 the five best xTB structures span 0.01
kcal/mol but all sit ~1.55 kcal/mol above the one xTB ranked sixth once
revDSD is applied, so the winner was sitting at the edge of the old window and
the contrast it produced was not converged.  Widening to 2.0 kcal/mol costs
112 single points instead of 24.

Jobs are looked up in the band root and in the two stream directories the
parallel runner used.
"""
import os, re, io, json, math, sys
from pathlib import Path

HA = 627.509474
RT = 1.987204258e-3 * 310.15
HERE = Path(__file__).resolve().parent
ORCA_BIN = os.environ.get("ORCA_BIN", "orca")  # unused here; retained for companion run metadata
B = Path(os.environ.get("S4_BAND_DIR", HERE / "band"))
CONF = Path(os.environ.get("S4_CONF_DIR", HERE / "conf"))
SPEC = ("AA_Me1", "AA_Me2", "AA_tail3", "AA_tail4")
WINDOW = 2.0  # kcal/mol at GFN2-xTB/ALPB(water)
SEARCH = (B, B / "stream0", B / "stream1")


def find_out(name):
    for d in SEARCH:
        p = d / name
        if p.is_file():
            return p
    return None


def fspe(p):
    t = io.open(p, encoding="utf-8", errors="replace").read()
    if "ORCA TERMINATED NORMALLY" not in t:
        return None
    m = re.findall(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", t)
    return float(m[-1]) if m else None


def ens(es):
    """Ensemble free energy, A = -RT ln sum exp(-E/RT), in hartree."""
    lo = min(es)
    return lo - RT / HA * math.log(sum(math.exp(-(e - lo) * HA / RT) for e in es))


data = {}
for k in SPEC:
    xtb = json.loads((CONF / f"{k}.json").read_text())
    confs = xtb["conformers"]
    want = [r for r in range(len(confs)) if confs[r]["rel_kcal"] <= WINDOW]
    band, missing = [], []
    for r in want:
        p = find_out(f"{k}_c{r}.out")
        e = fspe(p) if p else None
        if e is None:
            missing.append(r)
            continue
        band.append({"rank_xtb": r + 1, "rel_xtb": confs[r]["rel_kcal"], "E_dft": e})
    if not band:
        print(f"{k}: no finished jobs"); sys.exit(1)
    lo = min(b["E_dft"] for b in band)
    for b in band:
        b["rel_dft"] = (b["E_dft"] - lo) * HA
    best = min(band, key=lambda b: b["E_dft"])
    data[k] = {"band": band, "min_dft": lo, "ens_dft": ens([b["E_dft"] for b in band]),
               "n_band": len(band), "n_window": len(want), "missing": missing,
               "dft_winner_xtb_rank": best["rank_xtb"],
               "xtb_pick_penalty": next(b["rel_dft"] for b in band if b["rank_xtb"] == 1)
                                   if any(b["rank_xtb"] == 1 for b in band) else None,
               "archived_rel_xtb": xtb["archived_rel_kcal"],
               "archived_rank_xtb": xtb["archived_rank"]}

print(f"  revDSD-PBEP86-D4/2021 over every conformer within {WINDOW:.1f} kcal/mol at xTB")
print(f"  {'species':10s} {'in band':>7s} {'xTB rank of':>12s} {'xTB pick is':>13s}")
print(f"  {'':10s} {'':>7s} {'revDSD best':>12s} {'off by':>13s}")
for k in SPEC:
    d = data[k]
    pen = "-" if d["xtb_pick_penalty"] is None else f"{d['xtb_pick_penalty']:+.2f}"
    miss = "" if not d["missing"] else f"  (missing {len(d['missing'])})"
    print(f"  {k:10s} {d['n_band']:7d} {d['dft_winner_xtb_rank']:12d} {pen:>13s}{miss}")
print()


def contrast(key):
    return ((data["AA_Me1"][key] + data["AA_tail4"][key])
            - (data["AA_Me2"][key] + data["AA_tail3"][key])) * HA


print("  contrast, diallyl S4 + methylthiolate (kcal/mol)")
print(f"    conformer chosen on revDSD, lowest       {contrast('min_dft'):+7.2f}")
print(f"    revDSD ensemble free energy over band    {contrast('ens_dft'):+7.2f}")
print()
print("  for comparison, same contrast on other protocols")
print("    published, 4 xTB seeds, five DFT methods  +1.07 to +2.31")
print("    revDSD on the archived geometry              +2.21")
print("    revDSD on xTB's new pick                     -2.41")
print("    GFN2-xTB, 400 seeds, its own minimum         -3.77")
print("    revDSD over the 6-conformer band (narrow)    -0.85 min / -1.12 ensemble")
json.dump(data, open(B / "band_analysis.json", "w"), indent=1)
print()
print(f"  wrote {B / 'band_analysis.json'}")
