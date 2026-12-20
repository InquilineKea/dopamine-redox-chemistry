"""Re-do the polysulfide conformer audit as an ensemble free energy.

The published audit takes min/max over the Cartesian product of retained
conformers, which is a worst-case envelope rather than an expectation.  The
same per-conformer energies support the proper quantity:

    A_species = -RT ln sum_i exp(-E_i / RT)

which captures both picking the better conformer and the entropy of having
several.  Usage: python -I boltzmann_contrast.py <geom_dir>
"""
import json, itertools, math, sys
from pathlib import Path

EV2KCAL = 23.060548
RT = 1.987204258e-3 * 310.15          # kcal/mol at 310.15 K

def energies(geom, key):
    p = Path(geom) / (key + ".json")
    if not p.is_file():
        return []
    x = json.loads(p.read_text())
    return [r["energy_ev"] * EV2KCAL for r in x.get("models", [])
            if r.get("converged") and r.get("same_connectivity") and "energy_ev" in r]

def ensemble_A(es):
    """-RT ln sum exp(-E/RT), referenced to the minimum for numerical safety."""
    m = min(es)
    return m - RT * math.log(sum(math.exp(-(e - m) / RT) for e in es))

def main(geom):
    print(f"{'case':14s} {'n conformers':>14s} {'min-energy':>11s} {'ensemble':>9s} "
          f"{'shift':>7s} {'audit range':>18s}")
    for n, x in itertools.product((2, 3, 4), ("Me", "Cys")):
        for a in ("AA", "PP"):
            keys = (f"{a}_{x}1", f"{a}_tail{n}", f"{a}_{x}2", f"{a}_tail{n-1}")
            ms = [energies(geom, k) for k in keys]
            if not all(ms):
                continue
            counts = "x".join(str(len(m)) for m in ms)
            lo_e = sum(min(ms[i]) * s for i, s in enumerate((1, 1, -1, -1)))
            ens = sum(ensemble_A(ms[i]) * s for i, s in enumerate((1, 1, -1, -1)))
            allc = [(e + f - g - h) for e, f, g, h in itertools.product(*ms)]
            tag = f"{a} S{n} {x}"
            print(f"{tag:14s} {counts:>14s} {lo_e:11.2f} {ens:9.2f} "
                  f"{ens - lo_e:+7.2f} {min(allc):8.2f} to {max(allc):6.2f}")

if __name__ == "__main__":
    main(sys.argv[1])
