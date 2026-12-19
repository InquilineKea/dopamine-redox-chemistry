"""Re-rank the conformer band on correlated energies and recompute the contrast.

xTB picks the conformer in the published protocol.  This checks whether that
choice survives at revDSD-PBEP86-D4/2021, and recomputes the S4 contrast with
the conformer chosen - and Boltzmann-weighted - on correlated energies instead.
"""
import re, io, json, math, sys
from pathlib import Path

HA = 627.509474
RT = 1.987204258e-3 * 310.15
B = Path(r"C:/Users/User/.codex/rowan_biomni_handoff_2026-12-11/orca_ammonium_sqo/hat_panel/revdsd_s4_band")
CONF = Path(r"C:/Users/User/AppData/Local/Temp/claude/s/619753110848/scratchpad/conf_full")
SPEC = ("AA_Me1", "AA_Me2", "AA_tail3", "AA_tail4")

def fspe(p):
    t = io.open(p, encoding="utf-8", errors="replace").read()
    if "ORCA TERMINATED NORMALLY" not in t:
        return None
    m = re.findall(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", t)
    return float(m[-1]) if m else None

def ens(es):
    lo = min(es)
    return lo - RT / HA * math.log(sum(math.exp(-(e - lo) * HA / RT) for e in es))

data = {}
for k in SPEC:
    xtb = json.loads((CONF / f"{k}.json").read_text())
    band = []
    for r in range(6):
        p = B / f"{k}_c{r}.out"
        if not p.is_file():
            continue
        e = fspe(p)
        if e is None:
            continue
        band.append({"rank_xtb": r + 1, "rel_xtb": xtb["conformers"][r]["rel_kcal"], "E_dft": e})
    if not band:
        print(f"{k}: no finished jobs yet"); sys.exit(1)
    lo = min(b["E_dft"] for b in band)
    for b in band:
        b["rel_dft"] = (b["E_dft"] - lo) * HA
    data[k] = {"band": band, "min_dft": lo,
               "ens_dft": ens([b["E_dft"] for b in band]),
               "archived_rel_xtb": xtb["archived_rel_kcal"],
               "archived_rank_xtb": xtb["archived_rank"]}

print("  revDSD-PBEP86-D4/2021 over the six lowest xTB conformers")
print(f"  {'species':10s} {'xTB rank':>8s} {'rel xTB':>8s} {'rel revDSD':>11s}   agree?")
for k in SPEC:
    for b in data[k]["band"]:
        flag = "" if b["rank_xtb"] != 1 else ("  <- xTB's pick" + ("" if b["rel_dft"] < 0.01 else f", {b['rel_dft']:+.2f} off at revDSD"))
        print(f"  {k if b['rank_xtb']==1 else '':10s} {b['rank_xtb']:8d} {b['rel_xtb']:+8.2f} {b['rel_dft']:+11.2f}{flag}")
    print()

def contrast(key):
    return ((data["AA_Me1"][key] + data["AA_tail4"][key])
            - (data["AA_Me2"][key] + data["AA_tail3"][key])) * HA

print("  contrast, diallyl S4 + methylthiolate (kcal/mol)")
print(f"    conformer chosen on revDSD, lowest       {contrast('min_dft'):+7.2f}")
print(f"    revDSD ensemble free energy over band    {contrast('ens_dft'):+7.2f}")
print()
print("  for comparison, same contrast on other protocols")
print(f"    published, 4 xTB seeds, five DFT methods  +1.07 to +2.31")
print(f"    revDSD on the archived geometry              +2.21")
print(f"    revDSD on xTB's new pick                     -2.41")
print(f"    GFN2-xTB, 400 seeds, its own minimum         -3.77")
json.dump({k: {kk: vv for kk, vv in v.items()} for k, v in data.items()},
          open(B / "band_analysis.json", "w"), indent=1)
