import sys; sys.path.insert(0,'/home/user/audit63/sk/S4/src3')
import itertools, numpy as np
from math import log,exp,pi,sqrt
from engine import software as S
import thelist as L
n0={n['id']:n['value'] for n in L.N}
f0=S.follows(n0)
print('Lambda3 (MeV) from code', 1e3*S.color_scale(n0['color'],n0['charm'],n0['bottom']))
lam=S.color_scale(n0['color'],n0['charm'],n0['bottom'])
print('proton/lam', 0.93827208943/lam, 'proton/338', .93827208943/.338,  '.332:', .93827/.332, 'x2.78=',2.78*lam)
for f in L.FOLLOWS:
    i,name,u,mv,err,good=f[:6]; v=f0[i]; 
    if i in('rydberg',): pass
    off=v/mv-1
    print('%-12s calc %.12g meas %.12g off %+.3g rel, abs %+.4g, sig %s, good %g'%(i,v,mv,off,v-mv, ('%.2f'%((v-mv)/err) if err else '-'),good))
# doubling sensitivities, exact doubling and log slope
print('\nresponse of each follow to each input: slope, x ln2, and true doubling')
sens={}
for f in L.FOLLOWS:
    i=f[0]; r=[]
    for k in n0:
        up=dict(n0); up[k]*=1+1e-5; dn=dict(n0); dn[k]*=1-1e-5
        s=(log(S.follows(up)[i])-log(S.follows(dn)[i]))/2e-5
        dbl=dict(n0); dbl[k]*=2 
        try: d=S.follows(dbl)[i]/f0[i]-1
        except Exception as e: d=float('nan')
        hf=dict(n0); hf[k]*=.5
        try: h=S.follows(hf)[i]/f0[i]-1
        except Exception as e: h=float('nan')
        if abs(s)>1e-9 or abs(d)>1e-9: r.append((k,round(s,6),round(s*log(2),6),round(d,5),round(h,5)))
        sens[i,k]=s
    print(i,r)
# table
ids=list(n0); 
def need(i,room,): return frozenset(k for k in ids if abs(sens[i,k])*log(2)>room)
from collections import defaultdict
for room in (0.01,0.0005,1e-9):
    d=defaultdict(list)
    for f in L.FOLLOWS: d[need(f[0],room)].append(f[0])
    print('\nroom',room); tot=0
    for k,v in sorted(d.items(),key=lambda t:(len(t[0]),sorted(t[0]))): print(len(k),sorted(k),v,len(v)); tot+=len(v)
    print('sum',tot)
# with the leftover rule: S gives f if the L1 (or whatever) of remaining moves<= room
