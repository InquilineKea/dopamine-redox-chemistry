"""Two-angle visualizations of four selected computed xTB modes; not MD."""
from pathlib import Path
import sys,json,math,subprocess
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'movies'))
from render_movies import font,rot,mass,rad,colors,bg,ink,dull,edge,blue,green,purple,rose
O=Path('hinge-modes')
W,H,FPS,N=912,512,24,108
DA=('data_branches/DA.xyz','data_branches/DA_raw_hessian.npy',0,[3,4,5,6,8,10])
DQ=('data_branches/DOQ.xyz','data_branches/DOQ_raw_hessian.npy',0,[3,4,5,7,9,10])
p='hybrid_relay/proton/two_water/mapped/'
CL=(p+'two_water_relay.band.xyz',p+'relay_candidate_Hessian_eV_A2.npy',1,[3,4,5,7,9,10])
def load(spec):
 xp,hp,i,ring=spec;ln=Path(xp).read_text().splitlines();n=int(ln[0]);a=[l.split() for l in ln[i*(n+2)+2:i*(n+2)+2+n]]
 sy=[l[0] for l in a];X=np.array([l[1:4] for l in a],float);m=np.array([mass[k] for k in sy]);sm=np.sqrt(m)
 x=X-np.average(X,weights=m,axis=0)
 S=[(sm[:,None]*np.tile(k,(n,1))).ravel() for k in np.eye(3)]+[(sm[:,None]*np.cross(k,x)).ravel() for k in np.eye(3)]
 Q=np.linalg.qr(np.transpose(S),mode='complete')[0][:,6:]
 d=np.repeat(sm,3);HH=np.load(hp);assert HH.shape==(3*n,3*n)
 lame,B=np.linalg.eigh(Q.T@(HH/np.outer(d,d))@Q)
 V=(Q@B).reshape(n,3,-1);u=V/sm[:,None,None]
 Y=x[ring];cent=Y.mean(0);_,_,vv=np.linalg.svd(Y-cent);F=vv.T
 if np.linalg.det(F)<0:F[:,0]*=-1
 x=(x-cent)@F;u=np.einsum('ack,cd->adk',u,F)
 f=np.sign(lame)*abs(lame)**.5*521.4709
 b=[(i,j) for i in range(n) for j in range(i+1,n) if np.linalg.norm(x[i]-x[j])<1.2*(rad[sy[i]]+rad[sy[j]])]
 return dict(x=x,u=u,f=f,V=V,bs=b,sy=sy,ring=ring,spec=list(spec))
def ang(x,i=3,j=2,k=1):
 u=x[i]-x[j];v=x[k]-x[j];return np.degrees(np.arccos(np.clip(u@v/np.linalg.norm(u)/np.linalg.norm(v),-1,1)))
def plane(x,ring):
 rr=x[ring];_,_,Q=np.linalg.svd(rr-rr.mean(0));return np.sqrt(np.mean(((rr-rr.mean(0))@Q[-1])**2))
def radius(x,ring):
 rr=x[ring,:2];return np.mean(np.linalg.norm(rr-rr.mean(0),axis=1))
def normz(a):
 r=a['ring'];x=a['x'][r];K=np.c_[np.ones(len(r)),x[:,:2]];return np.eye(len(r))-K@np.linalg.pinv(K)
def pick():
 a=load(DA); b=load(DQ); c=load(CL)
 eps=.005
 h=[abs(ang(a['x']+eps*v)-ang(a['x']-eps*v))/(2*eps) for v in np.moveaxis(a['u'],2,0)]
 low=np.flatnonzero((a['f']>30)&(a['f']<750));i=int(low[np.argmax(np.array(h)[low]/a['f'][low])])
 r=b['ring'];P=normz(b);zz=P@b['u'][r,2,:];pen=np.linalg.norm(zz,axis=0); j=int(np.argmax(pen))
 R=b['x'][r,:2];R=R-R.mean(0);R=R/np.linalg.norm(R,axis=1)[:,None]
 k=int(np.argmax(abs(np.einsum('ac,ack->k',R,b['u'][r,:2,:])))); assert j!=k
 share=np.stack([(c['V'][rng,:,:]**2).sum(axis=(0,1)) for rng in [slice(0,20),slice(20,23),slice(23,26)]])
 low=np.flatnonzero((c['f']>20)&(c['f']<250));l=int(low[np.argmax(share[:,low].min(axis=0))])
 return [
  dict(a=a,i=i,slug='08-side-chain-hinge',title='The side chain hinges',col=green,amp=.47,metric='Hinge bend (C3–C2–C1)',tag='Dopamine  /  low mode with large hinge-angle motion',desc='The tail swings relative to the ring. This is not whole-molecule rotation.', kind='hinge',score=float(h[i])),
  dict(a=b,i=j,slug='09-ring-out-of-plane',title='The ring puckers out of plane',col=purple,amp=.34,metric='Ring puckering RMS height',tag='Dopaminequinone  /  strongest ring-normal distortion',desc='Seen edge-on, some ring carbons rise while others fall.',kind='pucker',score=float(pen[j])),
  dict(a=b,i=k,slug='10-ring-breathing',title='The ring breathes in and out',col=blue,amp=.14,metric='Mean in-plane ring radius',tag='Dopaminequinone  /  strongest radial ring projection',desc='The ring expands and contracts within the plane. It is not perfectly symmetric.',kind='breathe'),
  dict(a=c,i=l,slug='11-coupled-water-motion',title='Three molecules move together',col=rose,amp=.33,metric='Mass-weighted mode share',tag='Dopamine-derived intermediate + two explicit waters  /  trial cluster',desc='One mode moves the solute and two waters; this is not a validated transfer saddle.',kind='water',share=share[:,l].tolist())]
def draw(D,a,x,C,scale,M,kind,span):
 u=x@M; r=a['x']@M
 uv=np.concatenate([(a['x']+span)@M,(a['x']-span)@M],axis=0)
 mm=uv[:,:2].min(0);mx=uv[:,:2].max(0);mid=(mm+mx)/2
 scale=min(scale,325/max(mx[0]-mm[0],.01),158/max(mx[1]-mm[1],.01))
 px=lambda U:np.column_stack((C[0]+(U[:,0]-mid[0])*scale,C[1]-(U[:,1]-mid[1])*scale))
 X=px(u);R=px(r)
 ring=set(a['ring']);sy=a['sy']
 if kind!='water':
  y0=C[1]+mid[1]*scale
  D.line([(49,y0),(416,y0)] if C[0]<450 else [(493,y0),(865,y0)],fill='#293d56',width=1)
 for i,j in a['bs']:
  D.line([tuple(R[i]),tuple(R[j])],fill='#253951',width=1)
 for i,j in sorted(a['bs'],key=lambda z:u[z[0],2]+u[z[1],2]):
  heavy='H' not in [sy[i],sy[j]]
  D.line([tuple(X[i]),tuple(X[j])],fill='#92adca' if {i,j}<=ring else ('#7187a8' if heavy else '#4b607e'),width=3 if heavy else 2)
 for i in np.argsort(u[:,2]):
  xx,yy=X[i];rr=5 if sy[i]=='H' else 8
  col=colors[sy[i]]
  if kind=='water' and i>=20:col=('#9ae0ff' if i<23 else '#e1bbfe') if sy[i]=='O' else '#d6def1'
  D.ellipse((xx-rr,yy-rr,xx+rr,yy+rr),fill=col,outline='#1d3553',width=1)
 n={'hinge':(3,2,1),'pucker':tuple(a['ring']),'breathe':tuple(a['ring']),'water':(20,23)}[kind]
 for i in n:
  xx,yy=X[i]
  if kind in ['hinge','water']:D.text((xx+8,yy-15),f'{sy[i]}{i}',font=font(10,True),fill=ink)
  dx,dy=X[i]-R[i]
  if math.hypot(dx,dy)>5:
   D.line([tuple(R[i]),(xx,yy)],fill='#ffd39e',width=2)
   t=math.atan2(dy,dx)
   D.polygon([(xx,yy),(xx-8*math.cos(t-.43),yy-8*math.sin(t-.43)),(xx-8*math.cos(t+.43),yy-8*math.sin(t+.43))],fill='#ffd39e')
def frame(c,t,number):
 a=c['a'];x0=a['x'];ind=c['i'];vec=a['u'][:,:,ind];amp=c['amp']/np.max(np.linalg.norm(vec,axis=1))
 x=x0+amp*np.sin(4*np.pi*t)*vec;k=c['kind']; col=c['col']
 pix=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(pix)
 d.text((34,22),'DOPAMINE  /  MOTION ATLAS CLOSE-UPS',font=font(14,True),fill=dull)
 d.text((802,23),f'{number}/04',font=font(15,True),fill=col)
 d.text((33,51),c['title'],font=font(36,True),fill=ink)
 d.text((34,103),c['tag'],font=font(15),fill=dull)
 d.text((34,134),f'{a["f"][ind]:,.1f} cm⁻¹',font=font(19,True),fill=col)
 d.line((34,166,878,166),fill=edge);d.line((456,181,456,397),fill=edge)
 for j,(view,M) in enumerate([('Looking down on the ring',np.eye(3)),('Looking across the ring plane',rot(0,np.pi*.47))]):
  cen=(232+445*j,302);d.text((cen[0],186),view,font=font(14,True),fill=dull,anchor='mm')
  draw(d,a,x,cen,48 if k!='water' else 39,M,k,amp*vec)
 if k=='hinge':metric=f'{ang(x):.1f}°'
 elif k=='pucker':metric=f'{plane(x,a["ring"]):.3f} Å'
 elif k=='breathe':metric=f'{radius(x,a["ring"]):.3f} Å'
 else:metric=' / '.join(f'{100*s:.1f}%' for s in c['share'])+'  solute / W1 / W2'
 d.text((34,415),f'{c["metric"]}:  {metric}',font=font(16,True),fill=col)
 d.text((34,444),c['desc'],font=font(16),fill=ink)
 d.text((34,478),'GFN2-xTB / ALPB water  •  slowed, amplified displacements  •  ghost = reference',font=font(12),fill=dull)
 return pix
def main():
 C=pick();out=[]
 for num,c in enumerate(C,1):
  a=c['a'];i=c['i'];f=a['f'][i]
  z={k:v for k,v in c.items() if k!='a'}; z.update(freq_cm=float(f),source_xyz=a['spec'][0],source_hessian=a['spec'][1],frame_index=a['spec'][2],ring_indices=a['ring'],mode_index_one_based_increasing=i+1)
  out.append(z);print(c['slug'],f,z.get('share'),flush=True)
  mp4=O/(c['slug']+'.mp4')
  cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','24','-preset','fast','-threads','2','-movflags','+faststart',str(mp4)]
  p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for t in np.linspace(0,1,N):p.stdin.write(frame(c,t,num).tobytes())
  p.stdin.close();assert p.wait()==0
 (O/'selection.json').write_text(json.dumps(out,indent=2)+'\n')
 L=O/'concat.txt';L.write_text(''.join(f"file '{c['slug']}.mp4'\n" for c in C));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(L),'-c','copy','-movflags','+faststart',str(O/'hinge-and-in-out-modes.mp4')],check=True);L.unlink()
 imgs=Image.new('RGB',(912,512),bg)
 for j,c in enumerate(C):
  f=frame(c,.125,j+1);f.thumbnail((456,256));imgs.paste(f,((j%2)*456,(j//2)*256))
 imgs.save(O/'motion-preview.jpg',quality=88)
if __name__=='__main__':main()
