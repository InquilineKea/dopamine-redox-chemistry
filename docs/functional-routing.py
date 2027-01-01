#!/usr/bin/env python3
"""Transparent proxy routing from archived published benchmark MAEs.
This does not calculate a molecular property or estimate a molecule's DFT error.
"""
import argparse,json,pathlib
def rank(data, route, overrides=None, omit=()):
    r=next(x for x in data["routes"] if x["id"]==route)
    weights={**r["weights"],**(overrides or {})}
    weights={k:float(v) for k,v in weights.items() if k not in omit}
    if any(v<0 for v in weights.values()): raise ValueError("Weights must be nonnegative")
    if not sum(weights.values()):return []
    by_id={x["id"]:x for x in data["rows"]}
    if not set(weights)<=set(by_id):raise ValueError("Unknown benchmark subset")
    return sorted([(m, sum(w*by_id[k]["mae"][m] for k,w in weights.items())/sum(weights.values())) for m in data["methods"]], key=lambda v:v[1])
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--route",default="hat")
    p.add_argument("--data",type=pathlib.Path,default=pathlib.Path(__file__).with_name("functional-selection-data.json"))
    p.add_argument("--weight",action="append",default=[],help="SUBSET=WEIGHT (e.g. BH76=2)")
    p.add_argument("--omit",action="append",default=[],help="Omit a proxy subset to inspect sensitivity")
    p.add_argument("--unresolved",action="store_true",help="Abstain if electronic state, hydration or identity unresolved")
    a=p.parse_args();d=json.loads(a.data.read_text())
    if a.unresolved: print("ABSTAIN: resolve identity/electronic state/hydration first.");raise SystemExit
    ranking=rank(d,a.route,dict(x.split("=") for x in a.weight),a.omit)
    if not ranking: print("ABSTAIN: no proxy weights.");raise SystemExit
    print("Proxy weighted subset MAE only; not predicted molecular error.")
    for method,score in ranking: print(f"{method:12} {score:.3f}")
    if a.route=="hyp": print("LOCAL PRIOR OVERRIDES: benchmark M06/M06-2X on matched Hyp before interpreting generic peptide proxy rankings.")

