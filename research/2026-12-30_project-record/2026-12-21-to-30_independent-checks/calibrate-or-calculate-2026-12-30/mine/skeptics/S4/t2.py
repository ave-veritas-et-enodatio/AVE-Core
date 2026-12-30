import sys; sys.path.insert(0,'/home/user/audit63/sk/S4/src3')
import itertools, json, numpy as np
from math import log,exp,pi,sqrt
from engine import software as S, vacuum as V, sweep as W
import thelist as L
from collections import defaultdict
st=V.smooth_settings(); d={s.id:s.value for s in st}; base=V.smooth_law(d)
ids26=[n['id'] for n in L.N]; fids=['f_'+f[0] for f in L.FOLLOWS]
free=[s for s in st if s.id not in('h','e','G')]
b,J=W.table(st,V.smooth_law,['c','h','e','G']+ids26+fids)
w=np.array([1.0 if s.add else log(2) for s in st]); idx={k:i for i,k in enumerate(['c','h','e','G']+ids26+fids)}
U=[J[idx[k]] for k in 'cheG']
# table by the sweep's own FOLLOWS rule, all sets of 0..3
found={f:[] for f in fids}
for r in range(0,4):
    for Sx in itertools.combinations(ids26,r):
        rows=U+[J[idx[k]] for k in Sx]; 
        A=(np.array(rows)*w).T; n=np.linalg.norm(A,axis=0); A=A/n
        T=(np.array([J[idx[f]] for f in fids])*w).T
        x,*_=np.linalg.lstsq(A,T,rcond=1e-11); lo=np.abs(A@x-T).max(0)
        for f,l in zip(fids,lo):
            if l<=0.01 and not any(set(q)<=set(Sx) for q in found[f]): found[f].append(Sx)
cnt=defaultdict(list)
for f in fids:
    for q in found[f]: cnt[q].append(f[2:])
for q,v in sorted(cnt.items(),key=lambda t:(len(t[0]),t[0])): print(len(q),q,v)
print('total',sum(len(v) for v in cnt.values()), 'more than one route:',[f for f in fids if len(found[f])>1],'none up to 3:',[f for f in fids if not found[f]])
# TRUE doubling, number to number on follows(), turning the 26 one at a time
n0={n['id']:n['value'] for n in L.N}; f0=S.follows(n0)
print('\nTRUE doubling vs line, near or over 1 percent')
for f in f0:
    for k in n0:
        dd=dict(n0); dd[k]*=2
        try: t=S.follows(dd)[f]/f0[f]-1
        except Exception: t=None
        up=dict(n0); up[k]*=1.0001; s=(S.follows(up)[f]/f0[f]-1)/1e-4*log(2)
        if t is not None and (abs(t)>.01)!=(abs(s)>.01): print('DIFF',f,k,'true',t,'line',s)
# same through the settings of smooth space
for nm in ['tie_top','colorloop','tie_bottom','tie_charm','weakloop']:
    dd=dict(d); dd[nm]*=2
    try: r=V.smooth_law(dd); print(nm,'doubled: Z',r['f_z']/base['f_z']-1,'W',r['f_w']/base['f_w']-1,'proton',r['f_proton']/base['f_proton']-1, 'top',r['top']/base['top']-1)
    except Exception as e: print(nm,'fails',e)
for nm,f in [('coil',1.01),('cap',1.01),('colorloop',1.01)]:
    dd=dict(d); dd[nm]*=f; r=V.smooth_law(dd); print(nm,'+1%: 1/137',r['alpha']/base['alpha']-1,'c',r['c']/base['c']-1,'proton',r['f_proton']/base['f_proton']-1)
dd=dict(d); dd['coil']*=1.01; dd['cap']/=1.01; r=V.smooth_law(dd); print('both: 1/137',r['alpha']/base['alpha']-1,'c',r['c']/base['c']-1)
for nm in ['tie_up','tie_down','tie_strange']:
    dd=dict(d); dd[nm]*=2; r=V.smooth_law(dd); print(nm,'proton',r['f_proton']/base['f_proton']-1)
# hadron constant
for v in (.3372*2,):
    o=S.LIGHT_HADRONS; S.LIGHT_HADRONS=v; g=S.follows(n0); print('LIGHT_HADRONS doubled: W',g['w']/f0['w']-1,'Z',g['z']/f0['z']-1); S.LIGHT_HADRONS=o
print('1/alpha at Z', 1/n0['alpha']-S.flicker(n0,n0['color']))
me,mm=n0['me'],n0['mu']; a=sqrt(me)+sqrt(mm); b=me+mm; x=2*a+sqrt(4*a*a-(3*b/2*2/1-2*a*a)*0+0) 
from scipy.optimize import brentq
print('Koide tau', 1e3*brentq(lambda t:(me+mm+t)/(sqrt(me)+sqrt(mm)+sqrt(t))**2-2/3,1,3))
# circularity: eps0, mu0, Z0 from alpha and exact h,e,c
print('needed 2.78 for a hit with its own color size', .93827208943/S.color_scale(n0['color'],n0['charm'],n0['bottom']))
