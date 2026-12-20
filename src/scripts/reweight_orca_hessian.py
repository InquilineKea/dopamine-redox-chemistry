#!/usr/bin/env python3
"""Reweight Cartesian ORCA Hessians. Force constants in Eh/bohr²; $atoms coordinates in bohr."""
import argparse, hashlib, json, math, re
from pathlib import Path
import numpy as np

CM_PER_AU_AMU = 5140.48714
CM_PER_HARTREE = 219474.6313632
KELVIN_TO_HARTREE = 3.166811563e-6
KCAL_PER_HARTREE = 627.509474

def load(path):
    data = Path(path).read_bytes()
    sections = dict(re.findall(r'^\s*\$([a-zA-Z_]+)[ \t]*\r?\n([^$]*)', data.decode(), flags=re.M))
    atoms = [l.split() for l in sections['atoms'].splitlines() if l.strip()]
    n = int(atoms.pop(0)[0])
    if len(atoms) != n or any(len(a)!=5 for a in atoms):
        raise ValueError('Unexpected $atoms block')
    labels = [a[0] for a in atoms]
    masses = np.array([float(a[1]) for a in atoms])
    xyz = np.array([[float(x) for x in a[2:]] for a in atoms])
    rows = iter(l.split() for l in sections['hessian'].splitlines() if l.strip())
    dim = int(next(rows)[0])
    if dim != 3*n: raise ValueError('Hessian dimension does not match atom count')
    h = np.full((dim,dim),np.nan)
    for cols in rows:
        cols = [int(x) for x in cols]
        if not cols or min(cols)<0 or max(cols)>=dim or len(set(cols))!=len(cols):
            raise ValueError('Invalid Hessian columns')
        for _ in range(dim):
            line = next(rows)
            i = int(line[0])
            if i<0 or i>=dim or len(line)!=len(cols)+1 or np.any(np.isfinite(h[i,cols])):
                raise ValueError('Invalid or duplicate Hessian row')
            h[i,cols] = [float(x.replace('D','E').replace('d','e')) for x in line[1:]]
    if not np.all(np.isfinite(h)) or not np.all(np.isfinite(xyz)) or np.any(masses<=0):
        raise ValueError('Invalid or incomplete Hessian / geometry')
    delta = float(np.linalg.norm(h-h.T)/np.linalg.norm(h))
    if not math.isfinite(delta): raise ValueError('Zero Hessian')
    reported = sections.get('vibrational_frequencies','').split()
    reported = [float(reported[k]) for k in range(2,len(reported),2)] if reported else None
    return dict(labels=labels,masses=masses,xyz=xyz,h=(h+h.T)/2,asymmetry=delta,reported=reported,sha256=hashlib.sha256(data).hexdigest())

def frequencies(job, masses):
    xyz=job['xyz']-np.average(job['xyz'],axis=0,weights=masses)
    root=np.sqrt(masses)
    # Rows span rigid translations and rotations in mass-weighted coordinates.
    tr=np.stack([np.tile(v,(len(masses),1))*root[:,None] for v in np.eye(3)])
    rot=np.stack([np.cross(v,xyz)*root[:,None] for v in np.eye(3)])
    _,singular,vt=np.linalg.svd(np.concatenate((tr,rot)).reshape(6,-1),full_matrices=True)
    rigid_rank=int(np.sum(singular>singular[0]*1e-7))
    Q=vt[rigid_rank:].T
    ri=np.repeat(1/root,3)
    eig=np.linalg.eigvalsh(Q.T@(job['h']*ri[:,None]*ri[None,:])@Q)
    return np.sign(eig)*np.sqrt(abs(eig))*CM_PER_AU_AMU,rigid_rank

def summarize(nu,temperature):
    w=nu[nu>0]/CM_PER_HARTREE
    kT=temperature*KELVIN_TO_HARTREE
    return dict(freq_cm1=nu.tolist(),imaginary_count=int(np.sum(nu<0)),
                soft_modes_under_50_cm1=int(np.sum((nu>0)&(nu<50))),
                ZPE_kcal_mol=float(0.5*w.sum()*KCAL_PER_HARTREE),
                Fvib_kcal_mol=float((0.5*w+ kT*np.log(-np.expm1(-w/kT))).sum()*KCAL_PER_HARTREE))

def analyze(path, atom, temperature, allowed_asymmetry):
    j=load(path)
    if j['asymmetry']>allowed_asymmetry:
        raise ValueError(f'Hessian relative asymmetry {j["asymmetry"]:.3g} exceeds limit')
    if not 0<=atom<len(j['labels']) or j['labels'][atom]!='H':
        raise ValueError('Index must select a hydrogen in the original geometry (zero-based)')
    masses=j['masses'].copy()
    if abs(masses[atom]-1.008)>0.05:
        raise ValueError('Selected atom does not start with ordinary hydrogen mass')
    h,rank=frequencies(j,masses)
    masses[atom]=2.01410177812
    d,rank_d=frequencies(j,masses)
    if rank!=rank_d: raise ValueError('Rigid-mode rank changed under isotope substitution')
    out=dict(atoms=j['labels'],sha256=j['sha256'],label_atom_zero_based=atom,rigid_modes=rank,
         hessian_relative_asymmetry=j['asymmetry'],original_reported_freq_cm1=j['reported'],
         H=summarize(h,temperature),D=summarize(d,temperature))
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('reactant');p.add_argument('--reactant-index',type=int,required=True)
    p.add_argument('--saddle');p.add_argument('--saddle-index',type=int)
    p.add_argument('--temperature',type=float,default=310.15)
    p.add_argument('--max-asymmetry',type=float,default=1e-3)
    a=p.parse_args()
    if a.temperature<=0: p.error('Temperature must be positive')
    r=analyze(a.reactant,a.reactant_index,a.temperature,a.max_asymmetry)
    out=dict(temperature_K=a.temperature,reactant=r,comment='Harmonic vibrations only; no tunneling, conformer averaging, rotation, translation, or reaction-path degeneracy. Geometry and atom mapping must be independently verified.')
    if a.saddle:
        if a.saddle_index is None: p.error('Need explicit transferring hydrogen index for saddle')
        s=analyze(a.saddle,a.saddle_index,a.temperature,a.max_asymmetry)
        if sorted(r['atoms'])!=sorted(s['atoms']): raise ValueError('Reactant/saddle compositions do not match; use matched encounter complex or a separately balanced partition function')
        if any(r[x]['imaginary_count']!=0 or s[x]['imaginary_count']!=1 for x in ['H','D']):
            raise ValueError('Expected a minimum and a first-order saddle for both isotopes')
        dF={x:s[x]['Fvib_kcal_mol']-r[x]['Fvib_kcal_mol'] for x in ['H','D']}
        out.update(saddle=s,vib_barrier_kcal_mol=dF,D_minus_H_kcal_mol=dF['D']-dF['H'],
           H_over_D_vibrational_factor=math.exp((dF['D']-dF['H'])/(KCAL_PER_HARTREE*KELVIN_TO_HARTREE*a.temperature)))
    print(json.dumps(out,indent=2))

if __name__=='__main__': main()
