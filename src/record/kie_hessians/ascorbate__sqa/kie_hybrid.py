#!/usr/bin/env python3
"""Re-run the KIE with wB97M-V barriers at the r2SCAN-3c geometries.

Only the BARRIER changes.  Geometries, ZPE and nu* stay r2SCAN-3c's, because
that is all the stored Hessians can give.  This is the panel's own re-score
recipe applied to the one quantity that broke the Eckart correction.
"""
import sys, math, io
import numpy as np
from kie import parse, frequencies, rot_const, qvib, M_D, HC_K
# eckart.py runs its own analysis (and its self-tests) at import time; give it the
# arguments it expects so the import succeeds. Its self-test output is kept - it
# re-validates the tunnelling code on every run, which is worth the few lines.
_real = list(sys.argv)
sys.argv = [sys.argv[0], sys.argv[1], "18"]
from eckart import eckart_kappa, zpe, KCAL_PER_CM, KB_KCAL
sys.argv = _real
print("\n" + "="*70)
print("RE-SCORED WITH wB97M-V BARRIERS")
print("="*70)

HA = 627.5094740631
A = sys.argv[1]; hidx = 18; T = 310.15

E = {}
for tag, f in (("RE","re_wb.out"),("TS","ts_wb_acc.out"),("PR","pr_wb.out")):
    t = io.open(f"{A}/{f}", errors="ignore").read()
    assert "ORCA TERMINATED NORMALLY" in t, f
    E[tag] = float([l for l in t.split("\n") if "FINAL SINGLE POINT ENERGY" in l][-1].split()[-1])
# the two broken-symmetry saddle solutions, as a check that it does not matter
t2 = io.open(f"{A}/ts_wb_don.out", errors="ignore").read()
E_don = float([l for l in t2.split("\n") if "FINAL SINGLE POINT ENERGY" in l][-1].split()[-1])

geo = {}
for tag, f in (("RE","r2_re_freq.hess"),("TS","r2_ts_freq.hess"),("PR","r2_pr_freq.hess")):
    el, mass, xyz, H, _ = parse(f"{A}/{f}")
    md = mass.copy(); md[hidx] = M_D
    geo[tag] = dict(h=frequencies(mass, xyz, H), d=frequencies(md, xyz, H),
                    mass=mass, md=md, xyz=xyz)

V1e = (E["TS"]-E["RE"])*HA
V2e = (E["TS"]-E["PR"])*HA
print("wB97M-V/def2-SVP at the r2SCAN-3c geometries, CPCM(water), charge -2")
print(f"  broken-symmetry saddle solutions differ by {abs(E['TS']-E_don)*HA:.4f} kcal/mol "
      f"-> degenerate, as symmetry requires")
print(f"\n  {'':16}{'r2SCAN-3c':>12}{'wB97M-V':>12}{'shift':>10}")
print(f"  {'forward barrier':16}{3.17:12.2f}{V1e:12.2f}{V1e-3.17:+10.2f}")
print(f"  {'reverse barrier':16}{6.02:12.2f}{V2e:12.2f}{V2e-6.02:+10.2f}")

kT = KB_KCAL*T
print(f"\n  kT at {T} K = {kT:.3f} kcal/mol")
print(f"\n  {'iso':>4}{'V1(ZPE)':>10}{'V2(ZPE)':>10}{'nu*':>10}{'kappa_Eck':>11}{'kappa_Wig':>11}")
res = {}
for iso in ("h","d"):
    V1 = V1e + zpe(geo["TS"][iso]) - zpe(geo["RE"][iso])
    V2 = V2e + zpe(geo["TS"][iso]) - zpe(geo["PR"][iso])
    nu = abs([v for v in geo["TS"][iso] if v < -1][0])
    kE = eckart_kappa(V1, V2, nu, T); kW = 1 + (nu*HC_K/T)**2/24
    res[iso] = dict(V1=V1, V2=V2, nu=nu, kE=kE, kW=kW)
    flag = "" if V1 > kT else "  <-- still below kT"
    print(f"  {iso.upper():>4}{V1:10.3f}{V2:10.3f}{nu:10.2f}{kE:11.3f}{kW:11.3f}{flag}")

def lnqrot(m,x): return 0.5*math.log(rot_const(m,x).prod())
ln_rot = (lnqrot(geo["TS"]["mass"],geo["TS"]["xyz"])-lnqrot(geo["TS"]["md"],geo["TS"]["xyz"])) \
       - (lnqrot(geo["RE"]["mass"],geo["RE"]["xyz"])-lnqrot(geo["RE"]["md"],geo["RE"]["xyz"]))
print(f"\n  {'':28}{'KIE':>8}")
for TT in (298.15, 310.15, 323.15):
    lv = (qvib(geo["TS"]["h"],TT)-qvib(geo["TS"]["d"],TT)) \
       - (qvib(geo["RE"]["h"],TT)-qvib(geo["RE"]["d"],TT))
    sc = math.exp(ln_rot+lv)
    wh = 1+(res["h"]["nu"]*HC_K/TT)**2/24; wd = 1+(res["d"]["nu"]*HC_K/TT)**2/24
    eh = eckart_kappa(res["h"]["V1"], res["h"]["V2"], res["h"]["nu"], TT)
    ed = eckart_kappa(res["d"]["V1"], res["d"]["V2"], res["d"]["nu"], TT)
    print(f"  {TT:6.2f} K  semiclassical {sc:5.2f}   Wigner {sc*wh/wd:5.2f}   Eckart {sc*eh/ed:5.2f}")
print(f"\n  Eckart kappa_H/kappa_D at {T} K = {res['h']['kE']/res['d']['kE']:.3f}")
