"""What R1 does to today's marks: add one allowed part, set to nought, and grade again."""
import sys,json; sys.path.insert(0,sys.argv[1])
from engine import judge as J
from materials.common import *
import materials.smooth as sm, materials.ours as ou, materials.rows as ro, materials.flashes as fl
crit=json.load(open(sys.argv[1]+'/criterion.json'))
def marks_of(m): return {k:(o['final']) for k,o in J.judge(m,crit)['boxes'].items()}
def test(m,label,sets,wrap):
    a=marks_of(m); law=m['law']; m2=dict(m,id=m['id']+'_'+label,settings=m['settings']+sets,law=lambda d: wrap(d,law({k:v for k,v in d.items() if k not in [s.id for s in sets]})))
    b=marks_of(m2); print(label,{k:(a[k],b[k]) for k in a if a[k]!=b[k]})
mag=Set('pauli','an extra magnet of the electron',0.0,'','strength','allowed by every likeness',add=True)
def w(d,r): r=dict(r); r['f_magnet']+=d['pauli']; return r
test(sm.MATERIAL,'smooth + extra magnet',[mag],w)
wz=Set('rho','an extra term between the W and the Z',0.0,'','strength','allowed',add=True)
def w2(d,r): r=dict(r); r['f_w']*=1+d['rho']; return r
test(sm.MATERIAL,'smooth + extra W term',[wz],w2)
hand=Set('hand','share of a full hand in each part',0.0,'','shape','no mirror in the drawing',add=True)
def w3(d,r): r=dict(r); r['x_hands']=1+d['hand']; return r
test(ou.MATERIAL,'ours + a hand',[hand],w3)
test(ro.MATERIAL,'rows + a hand',[hand],w3)
fall=Set('fall','how unlike two metals are pulled',0.0,'','strength','x',add=True)
def w4(d,r): r=dict(r); r['x_fall']=1+d['fall']; return r
test(ou.MATERIAL,'ours + unlike pulls',[fall],w4)
# flashes: own numbers by the rule as written, and with the throw taken off the list
import engine.sweep as W, numpy as np
for drop in ([],['throw'],['throw','middle']):
    g,base=J.computed(dict(fl.MATERIAL,id='fl'+'_'.join(drop)),crit); S=[s.id for s in g['settings']]; keep=[i for i,s in enumerate(S) if s in('flash','throw','middle') and s not in drop]
    row=g['J'][g['ids'].index('dark')][keep]; print('flashes, settings',[S[i] for i in keep],'readings that bind them',int(np.any(row!=0)),'blind directions',len(keep)-int(np.any(row!=0)),'+1 for how far back it listens')
print('dark on flashes:',J.judge(fl.MATERIAL,crit)['boxes']['dark'])
print('W and Z share',1-(80.3625/91.1879)**2)

import golden as G
from engine import grade as Gr
for m in (G.SALT,G.MGO,G.COPPER):
    a={k:v['verdict'] for k,v in Gr.grade(m,crit)['verdicts'].items()}
    t={'copper':'ratio'}.get(m['id'],'c44'); law=m['law']
    ex=Set('extra','a part left out',0.0,'','strength','allowed by the likenesses',add=True)
    m2=dict(m,settings=m['settings']+[ex],law=lambda d,law=law,t=t:(lambda r:{**r,t:r[t]*(1+d['extra'])})(law(d)))
    b={k:v['verdict'] for k,v in Gr.grade(m2,crit)['verdicts'].items()}; print(m['id'],{k:(a[k],b[k]) for k in a if a[k]!=b[k]})
from thelist import N
print('blue lightest neutrino boxes:',[k for k in ('smooth','links_on','rows','ours','readings','flashes','links','strings') if J.judge(__import__('materials.'+k,fromlist=['x']).MATERIAL,crit)['boxes']['nu1']['final']=='calibrate'])
