import numpy as np,json,pathlib
pairs={'DA':[(6,7),(8,9),(0,4),(0,10)],'DAH':[(6,7),(8,9),(0,4),(0,10)],'DOQ':[(5,6),(7,8),(0,4),(0,10)],'DOQH':[(5,6),(7,8),(0,4),(0,10)],'AC':[(5,6),(7,8),(2,3)],'LEUCO':[(0,1),(6,7),(10,3)]}
for k,v in pairs.items():
 o=json.loads(pathlib.Path(k+'.json').read_text());g=pathlib.Path(o['g98']);n=o['n'];xyz=[l.split() for l in (g.parent/'optimized.xyz').read_text().splitlines()[2:]];r=np.array([list(map(float,x[1:])) for x in xyz]);m=np.array([{'H':1.00794,'C':12.0107,'O':15.9994,'N':14.0067}[x[0]] for x in xyz]); mi=np.repeat(1/np.sqrt(m),3)
 raw=(g.parent/'hessian').read_text().splitlines();H=np.array([float(t) for l in raw if not l.lstrip().startswith('$') for t in l.split()]).reshape(3*n,3*n);F=(H+H.T)/2*mi[:,None]*mi[None,:]
 r0=r-np.average(r,axis=0,weights=m); tr=[np.tile(x,(n,1))*np.sqrt(m[:,None]) for x in np.eye(3)];rot=[np.cross(x,r0)*np.sqrt(m[:,None]) for x in np.eye(3)];U=np.linalg.svd(np.stack(tr+rot).reshape(6,-1).T,full_matrices=True)[0][:,6:]
 l,V=np.linalg.eigh(U.T@F@U);vv=U@V; nu=np.sign(l)*np.sqrt(abs(l))*5140.487; print(k,'maxerr',round(float(np.max(np.abs(nu-o['freqs']))),3))
 for i,j in v:
  d=r[j]-r[i]; z=np.linalg.norm(d); u=d/z;b=np.zeros((n,3));b[i]=-u;b[j]=u; mb=b.ravel()*mi;bW=mb@vv;p=abs(bW)**2;p/=p.sum(); ids=p.argsort()[-4:][::-1]
  print(f'{i+1}-{j+1}',round(z,3),sorted([(round(float(nu[h]),1),round(100*float(p[h]),1)) for h in ids],key=lambda q:-q[1]),'soft%',round(100*p[nu<300].sum(),2))
