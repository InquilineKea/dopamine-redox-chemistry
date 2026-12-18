#!/usr/bin/env python3
"""Comproportionation of the aminochrome / leukoaminochrome couple.

    Q + QH2 -> 2 QH.          (quinone + hydroquinone -> 2 semiquinone)

If this is downhill, the semiquinone forms spontaneously wherever both
oxidation states coexist, with no oxidant involved at all - which would mean the
futile cycle needs no superoxide to ignite it.  Reads only finished ORCA outputs;
computes nothing itself.  Run from the panel root.
"""
import math
import os, re, sys

HA = 627.5094740631

def slurp(path):
    """ORCA output as text.  Some outputs in this panel were captured through a
    PowerShell redirect that re-encoded them as UTF-16LE; decode those too, or the
    termination line is silently missed and a finished job looks like a failed one."""
    b = open(path, "rb").read()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff") or (len(b) > 1 and b[1] == 0):
        return b.decode("utf-16", errors="ignore")
    return b.decode("utf-8", errors="ignore")
LEVELS = {"m_r3c": "r2SCAN-3c",
          "m_wb": "wB97M-V/def2-SVP",
          "m_wb_tzd": "wB97M-V/def2-TZVPPD"}

def energy(species, level):
    """Final single point energy, only from an output that terminated normally."""
    f = os.path.join("monomers", species, level + ".out")
    if not os.path.isfile(f):
        return None, "no output"
    t = slurp(f)
    if "ORCA TERMINATED NORMALLY" not in t:
        return None, "did not terminate"
    m = re.findall(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", t)
    return (float(m[-1]), "ok") if m else (None, "no energy printed")

def thermal(species):
    """G - E_el at 310.15 K from the r2SCAN-3c frequency job, and the imaginary count."""
    f = os.path.join("monomers", species, "r2_m_freq.out")
    if not os.path.isfile(f):
        return None, None
    t = slurp(f)
    if "ORCA TERMINATED NORMALLY" not in t:
        return None, None
    g = re.findall(r"Final Gibbs free energy\s+\.\.\.\s+(-?\d+\.\d+)", t)
    e = re.findall(r"Electronic energy\s+\.\.\.\s+(-?\d+\.\d+)", t)
    # imaginary modes: ORCA lists them as negative frequencies in the vib spectrum
    freqs = [float(x) for x in re.findall(r"^\s*\d+:\s+(-?\d+\.\d+)\s+cm\*\*-1", t, re.M)]
    nimag = sum(1 for v in freqs if v < -1.0)
    if g and e:
        return float(g[-1]) - float(e[-1]), nimag
    return None, nimag

# reaction: coefficient per species, products positive
# lac_sq_puck, NOT lac_sq: lac_sq carries one imaginary mode at -56.5 cm-1 (a soft
# ring pucker), so it is a saddle point, not a minimum.  lac_sq_puck is the relaxed
# conformer, 0.08 kcal/mol lower and clean.  oxidation_report.md already uses it for
# this couple; the difference is immaterial to any conclusion but a referee would
# notice an imaginary mode in a reported minimum before anything else.
REACTIONS = [
    ("neutral      Q + QH2 -> 2 QH.",
     {"aminochrome": -1, "leukoaminochrome": -1, "lac_sq_puck": +2}),
    ("pH 7.4       Q + QH- -> QH. + Q.-",
     {"aminochrome": -1, "leukoaminochrome_anion": -1, "lac_sq_puck": +1, "lac_sqa": +1}),
    ("thioether    Q + QH2 -> 2 QH.",
     {"ms_aminochrome": -1, "ms_lac": -1, "ms_lac_sq": +2}),
]

def pool_fraction(stoich, dG_kcal, T=310.15):
    """Semiquinone as a fraction of the whole pool at equilibrium, equimolar
    reactants, closed pool, no other sink.

    The stoichiometric factor is DERIVED from `stoich` rather than written in by
    hand, because it is not the same for every channel and getting it wrong is
    silent.  With both reactants starting at C and reaction extent xi,

        K = prod_products (n_i . xi)^n_i / (C - xi)^2

    so the neutral and thioether channels, which make TWO of the SAME radical,
    carry (2.xi)^2, while the pH 7.4 channel, which makes ONE OF EACH
    (QH. and Q.-), carries xi^1 . xi^1 = xi^2.  Those differ by a factor of 4 in
    K, which is about a factor of 2 in the reported population.  An earlier
    version of this analysis applied the (2.xi)^2 form to all three and
    understated the pH 7.4 channel; the exponents now come from the reaction.

    Total radicals is sum(n_i).xi = 2.xi in every channel here, over a pool of
    2C, so the returned fraction is xi/C.
    """
    R = 1.987204258640832e-3                      # kcal/mol/K
    K = math.exp(-dG_kcal / (R * T))
    prods = [(sp, n) for sp, n in stoich.items() if n > 0]

    def f(xi):                                   # >0 past equilibrium
        num = 1.0
        for _sp, n in prods:
            num *= (n * xi) ** n
        return num - K * (1.0 - xi) ** 2          # C = 1

    lo, hi = 0.0, 1.0 - 1e-15
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0.0:
            hi = mid
        else:
            lo = mid
    return K, 0.5 * (lo + hi)


def main():
    print("Comproportionation of the aminochrome / leukoaminochrome couple")
    print("negative = spontaneous = the semiquinone forms with no oxidant\n")

    # thermal corrections and sanity check on the new structures
    print("Frequency check (r2SCAN-3c, 310.15 K):")
    corr = {}
    for sp in ("aminochrome", "ms_aminochrome", "leukoaminochrome",
               "leukoaminochrome_anion", "lac_sq", "lac_sq_puck", "lac_sqa",
               "ms_lac", "ms_lac_sq"):
        gme, nimag = thermal(sp)
        corr[sp] = gme
        if gme is None:
            print(f"  {sp:<26} no frequency job yet")
        else:
            flag = "ok" if nimag == 0 else f"*** {nimag} IMAGINARY MODES - not a minimum ***"
            print(f"  {sp:<26} G-E = {gme:+.6f} Eh   imag = {nimag}  {flag}")

    for name, stoich in REACTIONS:
        print(f"\n{name}")
        missing = []
        for level, label in LEVELS.items():
            tot_e, ok = 0.0, True
            for sp, n in stoich.items():
                e, why = energy(sp, level)
                if e is None:
                    ok = False
                    missing.append(f"{sp}/{level} ({why})")
                    continue
                tot_e += n * e
            if not ok:
                print(f"  {label:<22} waiting")
                continue
            line = f"  {label:<22} dE = {tot_e*HA:+8.2f} kcal/mol"
            # free energy, using the one set of r2SCAN-3c thermal corrections throughout
            if all(corr.get(sp) is not None for sp in stoich):
                tot_g = tot_e + sum(n * corr[sp] for sp, n in stoich.items())
                line += f"   dG(310 K) = {tot_g*HA:+8.2f}"
                K, xi = pool_fraction(stoich, tot_g * HA)
                line += f"   K = {K:9.4g}   pool = {100*xi:5.1f}%"
            print(line)
        if missing:
            for m in sorted(set(missing)):
                print(f"      missing: {m}")

    print("\nPool = semiquinone as a percent of the whole pool at equilibrium,")
    print("equimolar reactants, closed pool, no other sink.  The stoichiometric")
    print("factor is derived from each reaction, not shared between them: the two")
    print("Q + QH2 channels make two of the SAME radical, the pH 7.4 channel makes")
    print("one of each, and those carry different powers of xi in K.")
    print("\nNote: thermal corrections are r2SCAN-3c throughout, applied to every")
    print("electronic level, which is the same recipe oxidation_report.md uses.")

if __name__ == "__main__":
    main()
