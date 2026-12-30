import numpy as np, itertools, math
from fractions import Fraction
from scipy.optimize import brentq
rng=np.random.default_rng(777)
me,mm,mt,dt=0.51099895069,105.6583755,1776.93,0.09
tau0=brentq(lambda t:(me+mm+t)/(math.sqrt(me)+math.sqrt(mm)+math.sqrt(t))**2-2/3,1500,2100)
K=lambda t:(me+mm+t)/(math.sqrt(me)+math.sqrt(mm)+math.sqrt(t))**2
s=abs(K(mt+dt)-K(mt)); print('window',s, 'dist',2/3-K(mt))
pw=[.25,1/3,.5,2/3,.75,1.,1.5,2.,3.,4.]
sg=[(1,1,1),(-1,1,1),(1,-1,1),(1,1,-1)]
F=np.array(sorted({Fraction(a,b) for b in range(1,13) for a in range(1,b+1)}),float); print(len(F),'fractions')
F1=F[:-1]
def fam(M,signs):
    # q<p ; value with exponent 1, p, q
    lm=np.log(M)
    for i,q in enumerate(pw):
        for p in pw[i+1:]:
            num=np.exp(p*lm).sum(1)
            for si in signs:
                den=np.abs((np.exp(q*lm)*np.array(si)).sum(1))
                R=num**(1/p)*den**(-1/q)
                yield (p,q,si,1),R
                if p!=1: yield (p,q,si,'p'),R**p
                if q!=1: yield (p,q,si,'q'),R**q
def dist(x,G):
    i=np.clip(np.searchsorted(G,x),1,len(G)-1); return np.minimum(np.abs(x-G[i-1]),np.abs(x-G[i]))
print('formulas',sum(1 for _ in fam(np.array([[me,mm,mt]]),sg)))
N=400000
def thrown(M,G,signs):
    best=np.full(len(M),9.)
    for n,x in fam(M,signs): best=np.minimum(best,dist(x,G))
    return best
def rep(name,b):
    print(name,' '.join('%gx: %.4f'%(f,np.mean(b<s/f)) for f in (1,2,4.5,5,7.5,8,9,10,12,15,20,30,100,1e3,1e4)))
M=np.exp(rng.uniform(math.log(.1),math.log(1e4),(N,3)))
Mt=np.stack([np.full(N,me),np.full(N,mm),np.exp(rng.uniform(math.log(200),math.log(2e4),N))],1)
Mo=np.sort(M,1)
for nm,MM in (('free3',M),('tau alone 0.2-20 GeV',Mt)):
    for gn,G in (('with 1',F),('no 1',F1)):
        for sn,S in (('all signs',sg),('plus only',sg[:1])):
            rep('%-22s %-7s %-9s'%(nm,gn,sn),thrown(MM,G,S))
