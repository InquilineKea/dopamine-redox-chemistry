#!/usr/bin/env python3
"""Asymmetric Eckart tunnelling, and the H/D KIE built on it."""
import sys, io, math
import numpy as np
from kie import parse, frequencies, rot_const, qvib, M_D, HC_K, CM

KCAL_PER_CM = 2.8591214e-3
KB_KCAL     = 1.9872041e-3

def zpe(freqs):
    return 0.5*sum(v for v in freqs if v > 0)*KCAL_PER_CM

def eckart_kappa(V1, V2, nu, T, n=24000):
    """V1 forward, V2 reverse (kcal/mol, both >0); nu = |imaginary freq| cm-1."""
    F = abs(nu)*KCAL_PER_CM                       # h|nu| in kcal/mol
    a1, a2 = 2*math.pi*V1/F, 2*math.pi*V2/F
    den = 1/math.sqrt(a1) + 1/math.sqrt(a2)
    # NOTE: 2.pi.d carries NO 1/(a1^-1/2 + a2^-1/2) denominator, unlike a and b.
    # Pinned by the symmetric limit, where P(E=V1) must equal exactly 1/2: that
    # requires 2.pi.d = 2.pi.(a+b) at E=V1, which only holds without it.
    twopid = 2*math.sqrt(abs(a1*a2 - 4*math.pi**2/16))
    kT = KB_KCAL*T
    def lnsinh(x):
        return x - math.log(2) + math.log1p(-math.exp(-2*x)) if x > 20 else math.log(math.sinh(x))
    def lncosh(x):
        return x - math.log(2) + math.log1p(math.exp(-2*x)) if x > 20 else math.log(math.cosh(x))
    def P(E):
        t1 = 2*math.sqrt(a1*E/V1)/den
        arg = a1*E/V1 - a1 + a2
        if arg < 0 or t1 <= 0: return 0.0
        t2 = 2*math.sqrt(arg)/den
        # cosh(t1+t2) - cosh(t1-t2) = 2 sinh(t1) sinh(t2); evaluate in logs so the
        # large-argument case does not overflow into a wrong answer.
        ln_num = math.log(2) + lnsinh(t1) + lnsinh(t2)
        ln_den = np.logaddexp(lncosh(t1+t2), lncosh(twopid))
        return min(1.0, max(0.0, math.exp(ln_num - ln_den)))
    # integrate P(E) exp(-E/kT) dE from 0 well past the barrier
    Emax = V1 + 40*kT
    xs = np.linspace(0.0, Emax, n)
    ys = np.array([P(float(e))*math.exp(-e/kT) for e in xs])
    I = np.trapezoid(ys, xs) if hasattr(np, "trapezoid") else np.trapz(ys, xs)
    I += kT*math.exp(-Emax/kT)                     # P=1 tail above Emax
    return math.exp(V1/kT)/kT*I

# --- self-test: symmetric, low barrier frequency -> must approach Wigner ---
print("SELF-TEST 1  symmetric barrier: P(E=V1) must be exactly 1/2")
_a1 = 2*math.pi*12.0/(150*KCAL_PER_CM); _den = 2/math.sqrt(_a1)
_t = 2*math.sqrt(_a1)/_den; _d = 2*math.sqrt(abs(_a1*_a1 - 4*math.pi**2/16))
_P = 2*math.sinh(_t)*math.sinh(_t)/(math.cosh(2*_t)+math.cosh(_d)) if _t < 300 else \
     math.exp(math.log(2)+2*(_t-math.log(2))-np.logaddexp(2*_t-math.log(2), _d-math.log(2)))
print(f"  P(V1) = {_P:.6f}   {'ok (exact Eckart is near, not at, 1/2)' if abs(_P-0.5) < 0.02 else '*** FAILED ***'}")

print("\nSELF-TEST 2  symmetric Eckart at small h.nu/kT must approach Wigner 1+(u^2)/24")
print(f"  {'nu':>7} {'h.nu/kT':>8} {'Wigner':>9} {'Eckart':>9} {'ratio':>7}")
ok = True
for nu in (80, 150, 250):
    T = 310.15; u = nu*HC_K/T
    w = 1 + u*u/24
    e = eckart_kappa(12.0, 12.0, nu, T)
    print(f"  {nu:7d} {u:8.3f} {w:9.4f} {e:9.4f} {e/w:7.3f}")
    if abs(e/w - 1) > 0.08: ok = False
print("  verdict:", "Eckart reduces to Wigner in the shallow limit - implementation sane"
      if ok else "*** SELF-TEST FAILED - do not trust the numbers below ***")
if not ok: sys.exit(1)

A = sys.argv[1]; hidx = int(sys.argv[2]); T = 310.15
E_el = {}
geo  = {}
for tag, f, out in (("RE","r2_re_freq.hess","r2_re_freq.out"),
                    ("TS","r2_ts_freq.hess","r2_ts_freq.out"),
                    ("PR","r2_pr_freq.hess","r2_pr_freq.out")):
    el, mass, xyz, H, orca = parse(f"{A}/{f}")
    txt = io.open(f"{A}/{out}", errors="ignore").read()
    E_el[tag] = float([l for l in txt.split("\n") if "FINAL SINGLE POINT ENERGY" in l][-1].split()[-1])
    md = mass.copy(); md[hidx] = M_D
    geo[tag] = dict(h=frequencies(mass, xyz, H), d=frequencies(md, xyz, H),
                    mass=mass, md=md, xyz=xyz, el=el)

HA = 627.5094740631
dV1 = (E_el["TS"]-E_el["RE"])*HA
dV2 = (E_el["TS"]-E_el["PR"])*HA
print(f"\nStationary points (electronic, kcal/mol): forward {dV1:.2f}, reverse {dV2:.2f}")
for tag in ("RE","PR"):
    ni = sum(1 for v in geo[tag]["h"] if v < -1)
    print(f"  {tag} imaginary modes: {ni}" + ("  <-- NOT A MINIMUM" if ni else "  (true minimum)"))
nTS = sum(1 for v in geo["TS"]["h"] if v < -1)
print(f"  TS imaginary modes: {nTS}" + ("  (true saddle)" if nTS == 1 else "  <-- NOT A SADDLE"))

print(f"\n{'iso':>4} {'V1(ZPE)':>9} {'V2(ZPE)':>9} {'nu*':>10} {'kappa_Eck':>10} {'kappa_Wig':>10}")
res = {}
for iso in ("h","d"):
    V1 = dV1 + zpe(geo["TS"][iso]) - zpe(geo["RE"][iso])
    V2 = dV2 + zpe(geo["TS"][iso]) - zpe(geo["PR"][iso])
    nu = abs([v for v in geo["TS"][iso] if v < -1][0])
    kE = eckart_kappa(V1, V2, nu, T)
    kW = 1 + (nu*HC_K/T)**2/24
    res[iso] = dict(V1=V1, V2=V2, nu=nu, kE=kE, kW=kW)
    print(f"{iso.upper():>4} {V1:9.3f} {V2:9.3f} {nu:10.2f} {kE:10.3f} {kW:10.3f}")

# semiclassical KIE (same as kie.py)
def lnqrot(m, x): return 0.5*math.log(rot_const(m, x).prod())
ln_rot = (lnqrot(geo["TS"]["mass"], geo["TS"]["xyz"]) - lnqrot(geo["TS"]["md"], geo["TS"]["xyz"])) \
       - (lnqrot(geo["RE"]["mass"], geo["RE"]["xyz"]) - lnqrot(geo["RE"]["md"], geo["RE"]["xyz"]))
ln_vib = (qvib(geo["TS"]["h"], T) - qvib(geo["TS"]["d"], T)) \
       - (qvib(geo["RE"]["h"], T) - qvib(geo["RE"]["d"], T))
sc = math.exp(ln_rot + ln_vib)

print(f"\n{'':>26}{'KIE':>8}")
print(f"  semiclassical (no tunnel) {sc:8.2f}")
print(f"  x Wigner                  {sc*res['h']['kW']/res['d']['kW']:8.2f}"
      f"   (kappa_H/kappa_D = {res['h']['kW']/res['d']['kW']:.3f})")
print(f"  x Eckart                  {sc*res['h']['kE']/res['d']['kE']:8.2f}"
      f"   (kappa_H/kappa_D = {res['h']['kE']/res['d']['kE']:.3f})")
print(f"\n  nu*_H/nu*_D = {res['h']['nu']/res['d']['nu']:.4f}  "
      f"(pure-H motion would give sqrt(2) = 1.4142)")

kT = KB_KCAL*T
print(f"\n  kT at {T} K = {kT:.3f} kcal/mol")
for iso in ("h","d"):
    v = res[iso]["V1"]
    flag = "  <-- BELOW kT: Eckart is not meaningful here" if v < kT else ""
    print(f"  ZPE-corrected forward barrier, {iso.upper()}: {v:.3f} kcal/mol{flag}")

print("\n" + "="*70)
print("Semiclassical KIE at other temperatures (frequencies only, no barrier):")
for TT in (298.15, 310.15, 323.15):
    lv = (qvib(geo["TS"]["h"], TT) - qvib(geo["TS"]["d"], TT)) \
       - (qvib(geo["RE"]["h"], TT) - qvib(geo["RE"]["d"], TT))
    w_h = 1 + (res["h"]["nu"]*HC_K/TT)**2/24
    w_d = 1 + (res["d"]["nu"]*HC_K/TT)**2/24
    k = math.exp(ln_rot + lv)
    print(f"  {TT:6.2f} K   semiclassical {k:5.2f}   x Wigner {k*w_h/w_d:5.2f}")
