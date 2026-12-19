import csv
from pathlib import Path
r={(x['microstate'],float(x['t'])):x for x in csv.DictReader(open('matched_results.csv')) if x['accepted']=='True'}
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 390" role="img" aria-labelledby="title descr"><title id="title">Same frozen geometry, different response to moving H</title><desc id="descr">Two-point electronic-energy and donor-spin comparisons for neutral and anionic radical acceptors at 2.395 angstrom oxygen separation.</desc><rect width="850" height="390" fill="#f8fafc"/><g font-family="system-ui,sans-serif" fill="#172d40">']
def line(x,y,x2,y2,c='#93a6b6',w=1):s.append(f'<path d="M{x:g} {y:g}L{x2:g} {y2:g}" stroke="{c}" stroke-width="{w}" fill="none"/>')
def txt(x,y,t,z=14,c='#172d40'):s.append(f'<text x="{x:g}" y="{y:g}" font-size="{z}" fill="{c}">{t}</text>')
txt(30,39,'Moving H toward the radical changes energy and spin',26)
txt(30,65,'PBE0/3-21G  ·  Frozen O···O = 2.395 Å  ·  Two points, not a barrier',15)
for j,(key,ttl,lo,hi,gr) in enumerate([('relative_kcalmol','Electronic energy change (kcal/mol)',-1,4,range(-1,5)),('spin_donor','Ascorbate fragment spin',0,.8,[0,.2,.4,.6,.8])]):
 x0=57+j*420
 def y(v):return 290-(v-lo)/(hi-lo)*175
 txt(x0-17,98,ttl,16)
 x=[x0+44,x0+245]
 for tick in gr:
  line(x0,y(tick),x0+315,y(tick));txt(x0-25,y(tick)+4,str(tick),12)
 for k, lab in enumerate(('Donor side','Midpoint')):txt(x[k]-32,313,lab,13)
 for state,color in (('neutral','#8250c7'),('anion','#00786c')):
  vals=[float(r[state,t][key]) for t in (.41,.5)]
  line(x[0],y(vals[0]),x[1],y(vals[1]),color,3)
  for i,v in enumerate(vals):s.append(f'<circle cx="{x[i]:g}" cy="{y(v):g}" r="5" fill="{color}"/>')
  txt(x[1]+10,y(vals[1])+4,f'{vals[1]:+.2f}' if j==0 else f'{vals[1]:.2f}',14,color)
line(33,355,62,355,'#8250c7',3);txt(70,360,'O-protonated radical (complex −1)',14)
line(380,355,409,355,'#00786c',3);txt(418,360,'Radical anion (complex −2)',14)
Path('matched-cut.svg').write_text(''.join(s)+'</g></svg>\n')
