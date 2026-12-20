"""Animate computed xTB normal modes and analytic rigid motions. Requires numpy, Pillow, ffmpeg."""
from pathlib import Path
import json, math, subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont

I=Path('.'); O=Path('movies'); O.mkdir(exist_ok=True)
WIDTH,HEIGHT,FPS,FRAMES=912,512,24,96
bg='#0d172b'; ink='#f0f5ff'; dull='#98aac5'; edge='#2e405e'; green='#77d8ba'; rose='#ffae91'; purple='#c3a5fa'; blue='#90b6ff'
colors={'C':'#8a9fb8','N':'#6aa9ff','O':'#ff8479','H':'#e0e7f2'}
mass={'C':12.011,'N':14.007,'O':15.999,'H':1.008}; rad={'C':.76,'N':.71,'O':.66,'H':.31}
SZ={'C':11,'N':12,'O':12,'H':6}
def font(s,b=False):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',s)
def load(label):
 stem='data_branches/'+label
 xp,hp=(stem+'.xyz',stem+'_raw_hessian.npy') if label!='TS' else ('cyclization/closure_ts.xyz','cyclization/closure_ts_Hessian_eV_A2.npy')
 lines=Path(xp).read_text().splitlines();n=int(lines[0]);a=[l.split() for l in lines[2:2+n]]
 e=[l[0] for l in a]; x=np.array([l[1:4] for l in a],float); H=np.load(hp)
 m=np.array([mass[s] for s in e]); sm=np.sqrt(m); x-=np.average(x,weights=m,axis=0)
 ext=[(sm[:,None]*np.tile(b,(n,1))).ravel() for b in np.eye(3)]
 ext += [(sm[:,None]*np.cross(b,x)).ravel() for b in np.eye(3)]
 Q=np.linalg.qr(np.transpose(ext),mode='complete')[0][:,6:]
 d=np.repeat(sm,3);lam,U=np.linalg.eigh(Q.T@(H/np.outer(d,d))@Q)
 modes=(Q@U).reshape(n,3,-1)/sm[:,None,None]
 f=np.sign(lam)*np.sqrt(abs(lam))*521.4709
 _,_,V=np.linalg.svd(x[[i for i,s in enumerate(e) if s=='C']]);frame=V.T
 if np.linalg.det(frame)<0:frame[:,-1]*=-1
 bonds=[]; types={};X=x@frame; modes=np.einsum('adk,de->aek',modes,frame)
 for a in range(n):
  for b in range(a+1,n):
   dij=np.linalg.norm(X[b]-X[a])
   if dij<1.2*(rad[e[a]]+rad[e[b]]):
    bonds.append((a,b));types[a,b]=e[a]+e[b]
    if types[a,b]=='CO' and dij<1.30:types[a,b]='C=O'
 return dict(x=X,sy=e,mode=modes,f=f,b=bonds,bt=types,xsrc=xp,hsrc=hp)
def rot(axis,t):
 u=np.eye(3)[axis];X=np.array([[0.,-u[2],u[1]],[u[2],0.,-u[0]],[-u[1],u[0],0.]])
 return np.cos(t)*np.eye(3)+(1-np.cos(t))*np.outer(u,u)+np.sin(t)*X
view=rot(0,.39)@rot(1,-.34)@rot(2,-.08)
DATA={k:load(k) for k in ['DA','DOQ','LEUCO','TS']}
def dproj(a,k,i,j):
 b=a['x'][j]-a['x'][i];v=a['mode'][:,:,k]
 return (v[j]-v[i])@b/np.linalg.norm(b)
def major(a,k,wanted):
 return max([b for b in a['b'] if wanted in (a['bt'][b],a['bt'][b][::-1])],key=lambda b:abs(dproj(a,k,*b)))
doq=DATA['DOQ']; cob=[b for b in doq['b'] if doq['bt'][b]=='C=O']
ic=max(range(len(doq['f'])),key=lambda k:sum(dproj(doq,k,*b)**2 for b in cob))
CASES=[
 dict(slug='01-soft-side-chain',title='Soft side-chain motion',subtitle='Dopamine  /  lowest real mode',kind='vibration',k='DA',i=0,pair=(0,9),metric='N to O distance',text='A coordinated bend and twist; covalent bonds barely stretch.',col=green),
 dict(slug='02-carbonyl-stretch',title='Carbonyl stretch',subtitle='Dopaminequinone  /  strongest C=O projection',kind='vibration',k='DOQ',i=ic,pair=max(cob,key=lambda b:abs(dproj(doq,ic,*b))),metric='Selected C=O length',text='Both oxygens move, with a strong change in C=O bond length.',col=green),
 dict(slug='03-oh-stretch',title='O–H stretch',subtitle='Leukoaminochrome  /  highest real mode',kind='vibration',k='LEUCO',i=-1,pair=major(DATA['LEUCO'],-1,'OH'),metric='Selected O–H length',text='A light hydrogen moves against a much heavier oxygen.',col=green),
 dict(slug='04-nh-stretch',title='N–H stretch',subtitle='Dopaminequinone saddle  /  highest real mode',kind='vibration',k='TS',i=-1,pair=major(DATA['TS'],-1,'NH'),metric='Selected N–H length',text='The stiffest vibration is not the direction of the reaction.',col=green),
 dict(slug='05-ring-closing',title='Open or close the ring',subtitle='Dopaminequinone saddle  /  unstable mode',kind='saddle',k='TS',i=0,pair=(0,10),metric='Forming N···C distance',text='The two signs of one unstable mode, not two frequencies or an oscillation.',col=rose),
 dict(slug='06-rigid-rotation',title='Whole-molecule rotation',subtitle='Dopamine  /  analytic rigid-motion reference',kind='rotation',k='DA',pair=(0,9),metric='N to O distance',text='Rotation around the center of mass; every internal distance stays fixed.',col=purple),
 dict(slug='07-linear-translation',title='Straight-line translation',subtitle='Dopamine  /  analytic rigid-motion reference',kind='translation',k='DA',pair=(0,9),metric='N to O distance',text='Every atom gets the same displacement; every internal distance stays fixed.',col=blue),
]
def draw_atoms(D,x,a,center,scale,highlight=(),ghost=False):
 u=(x@view);Sy=a['sy']
 p=np.column_stack([center[0]+scale*u[:,0],center[1]-scale*u[:,1]])
 for i,j in sorted(a['b'],key=lambda b:(u[b[0],2]+u[b[1],2])):
  D.line([tuple(p[i]),tuple(p[j])],fill='#293955' if ghost else ('#71859e' if 'H' not in (Sy[i],Sy[j]) else '#465b78'),width=2 if ghost or 'H' in (Sy[i],Sy[j]) else 4)
 if tuple(sorted(highlight)) not in a['b'] and len(highlight)==2 and not ghost:
  i,j=highlight
  for t in np.linspace(.08,.86,8):
   s=p[i]+t*(p[j]-p[i]);e=p[i]+(t+.045)*(p[j]-p[i]);D.line([tuple(s),tuple(e)],fill='#d58273',width=2)
 for i in np.argsort(u[:,2]):
  xx,yy=p[i]; rr=SZ[Sy[i]]*(1 if scale>38 else .70)
  fill='#1c2a43' if ghost else colors[Sy[i]]
  D.ellipse((xx-rr,yy-rr,xx+rr,yy+rr),fill=fill,outline=('#293955' if ghost else '#243654'),width=2)
  if i in highlight and not ghost:
   D.ellipse((xx-rr-3,yy-rr-3,xx+rr+3,yy+rr+3),outline='#fff0c5',width=1)
   D.text((xx+rr+3,yy-rr-11),f'{Sy[i]}{i}',font=font(10,True),fill='#fff0c5')
 return p
def fx(c,a,t):
 x=a['x']; k=c['kind']; q=np.sin(2*np.pi*2*t)
 if k in ['vibration','saddle']:
  i=c['i'];v=a['mode'][:,:,i].copy();v/=np.max(np.linalg.norm(v,axis=1))
  if k=='vibration':
   # Normalize the actual displacement for visualization; no physical speed or RMS amplitude.
   return [x+v*(.38 if i==0 else .115)*q],{}
  m,n=c['pair']; vec=x[n]-x[m]
  if (v[n]-v[m])@vec>0:v=-v
  # Start both sides at the saddle. Move outward once, then hold.
  q=.5-.5*np.cos(np.pi*min(t/.76,1))
  return [x-.42*q*v,x+.42*q*v],{}
 if k=='rotation':
  v=.53*np.sin(2*np.pi*t)
  return [x@rot(j,v).T for j in range(3)],dict(amount=abs(v)*180/np.pi)
 v=.88*np.sin(2*np.pi*t)
 return [x+v*np.eye(3)[j] for j in range(3)],dict(amount=abs(v))
def vlen(x,ij):
 i,j=ij;return np.linalg.norm(x[i]-x[j])
def render(c,ix,t):
 a=DATA[c['k']];x=a['x']; pix=Image.new('RGB',(WIDTH,HEIGHT),bg);d=ImageDraw.Draw(pix); col=c['col'];xs,extra=fx(c,a,t)
 d.text((38,25),'DOPAMINE  /  MOLECULAR MOTION ATLAS',font=font(14,True),fill=dull)
 d.text((WIDTH-106,24),f'{ix+1:02} / 07',font=font(14,True),fill=col)
 d.text((36,48),c['title'],font=font(38,True),fill=ink)
 d.text((38,102),c['subtitle'],font=font(16),fill=dull)
 mode=c['kind'];i=c.get('i');f=a['f'][i] if i is not None else None
 badge=f'{abs(f):,.1f}'+('i' if f<0 else '')+' cm⁻¹' if f is not None else 'RIGID  /  ZERO INTERNAL CURVATURE'
 d.text((38,138),badge,font=font(15,True),fill=col)
 d.line((38,173,874,173),fill=edge)
 if mode=='vibration':
  draw_atoms(d,xs[0],a,(277,299),46,c['pair'])
  d.line((552,193,552,418),fill=edge)
  d.text((580,220),c['metric'],font=font(18,True),fill=dull)
  d.text((578,254),f'{vlen(xs[0],c["pair"]):.3f} Å',font=font(40,True),fill=ink)
  d.text((581,319),f'Reference: {vlen(x,c["pair"]):.3f} Å',font=font(16),fill=col)
  if abs(f)>1000:
   ref=vlen(x,c['pair']); cur=vlen(xs[0],c['pair'])
   if ref>0:
    x1,x2=584,584+134*cur/ref
    d.line((x1,380,718,380),fill='#314561',width=3)
    d.line((x1,367,x2,367),fill=col,width=3)
    for p in [x1,x2]:d.ellipse((p-4,363,p+4,371),fill=col)
    d.text((581,396),'Magnified length vs. reference',font=font(12),fill=dull)
  else:d.text((581,373),'Motion slowed and amplified',font=font(14),fill=dull)
 elif mode=='saddle':
  for j,(nm,pos) in enumerate(zip(['Toward opening','Toward closure'],xs)):
   C=[(234,302),(685,302)][j]
   draw_atoms(d,pos,a,C,38,c['pair'])
   d.text((C[0],196),nm,font=font(17,True),fill=col,anchor='mm')
   d.text((C[0],402),f'N···C  {vlen(pos,c["pair"]):.3f} Å',font=font(20,True),fill=ink,anchor='mm')
  d.line((456,190,456,419),fill=edge)
 else:
  for j,pos in enumerate(xs):
   cx=[168,456,744][j]
   draw_atoms(d,x,a,(cx,306),32,ghost=True)
   draw_atoms(d,pos,a,(cx,306),32)
   nm=('Rotate about ' if mode=='rotation' else 'Translate along ')+'XYZ'[j]
   d.text((cx,197),nm,font=font(17,True),fill=col,anchor='mm')
   amount=f'{extra["amount"]:.0f}°' if mode=='rotation' else f'{extra["amount"]:.2f} Å'
   d.text((cx,397),amount,font=font(18,True),fill=ink,anchor='mm')
  for xx in [313,600]:d.line((xx,192,xx,416),fill=edge)
 d.line((38,426,874,426),fill=edge)
 d.text((38,444),c['text'],font=font(17),fill=ink)
 d.text((38,476),('Reference only, not a vibration' if i is None else 'GFN2-xTB / ALPB water  •  fixed normal-mode displacement; not a trajectory'),font=font(12),fill=dull)
 d.line((38,499,874,499),fill=edge,width=2);d.line((38,499,38+(874-38)*t,499),fill=col,width=2)
 return pix
def main():
 metrics=[]
 for ix,c in enumerate(CASES):
  a=DATA[c['k']]; out=O/(c['slug']+'.mp4'); m=dict(name=c['slug'],type=c['kind'],source_xyz=a['xsrc'],source_hessian=a['hsrc'],mode_index_1based_lowest_first=None,freq_cm=None)
  if c['kind'] in ['vibration','saddle']:
   i=c['i']%len(a['f']);m['mode_index_1based_lowest_first']=i+1;m['freq_cm']=float(a['f'][i])
  fixed=a['x'];m['example_distances_A']=[]
  for t in [0,.13,.38,.75,1]:
   xx,extra=fx(c,a,t);m['example_distances_A'].append([float(vlen(x,c['pair'])) for x in xx])
   if c['kind'] in ['translation','rotation']:
    for x in xx:
     err=np.max(abs(np.linalg.norm(x[:,None]-x[None,:],axis=2)-np.linalg.norm(fixed[:,None]-fixed[None,:],axis=2)))
     assert err<1e-12
  assert c['kind'] in ['translation','rotation'] or np.ptp(m['example_distances_A'])>1e-3
  cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{WIDTH}x{HEIGHT}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','22','-preset','fast','-threads','2','-movflags','+faststart',str(out)]
  p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for j in range(FRAMES):
   frame=render(c,ix,j/(FRAMES-1));p.stdin.write(frame.tobytes())
  p.stdin.close()
  if p.wait():raise RuntimeError(out)
  metrics.append(m); print(out,out.stat().st_size,m['freq_cm'],flush=True)
 (O/'mode-provenance.json').write_text(json.dumps(metrics,indent=2)+'\n')
 L=O/'concat.txt';L.write_text(''.join(f"file '{c['slug']}.mp4'\n" for c in CASES))
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(L),'-c','copy','-movflags','+faststart',str(O/'dopamine-motion-atlas.mp4')],check=True);L.unlink()
 # Seven readable thumbnails are available for contact-sheet validation.
 canvas=Image.new('RGB',(1200,675),bg)
 for j,c in enumerate(CASES):
  f=render(c,j,.55 if j==4 else .15);f.thumbnail((400,225));canvas.paste(f,(400*(j%3),225*(j//3)))
 canvas=canvas.crop((0,0,1200,675));canvas.save(O/'movie-contact-sheet.jpg',quality=85,optimize=True)
if __name__=='__main__':main()
