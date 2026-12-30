import numpy as np, itertools, math
from scipy.stats import norm
rng=np.random.default_rng(4242)
me,mm,mt,dt=0.51099895069,105.6583755,1776.93,0.09
def K(a,b,c): return (a+b+c)/(np.sqrt(a)+np.sqrt(b)+np.sqrt(c))**2
s=abs(K(me,mm,mt+dt)-K(me,mm,mt)); d0=abs(K(me,mm,mt)-2/3)
def form(M,ps):
    # all (sum m^p)^(1/p)/(sum m^q)^(1/q), natural power versions
    for q,p in itertools.combinations(ps,2):
        R=(M**p).sum(1)**(1/p)/(M**q).sum(1)**(1/q); 
        vs={1:R}
        if p!=1: vs['p']=R**p
        if q!=1: vs['q']=R**q
        for v,x in vs.items(): yield (q,p,v),x
N=4_000_000
def fr(n,lo=0.):
    from fractions import Fraction
    return sorted({float(Fraction(a,b)) for b in range(2,n+1) for a in range(1,b) if a/b>lo})
sets={'one formula, one fraction':None}
M=np.exp(rng.uniform(math.log(.1),math.log(1e4),(N,3)))
Mt=np.stack([np.full(N,me),np.full(N,mm),np.exp(rng.uniform(math.log(200),math.log(2e4),N))],1)
for nm,MM in (('three free',M),('tau alone 200..20000',Mt)):
    k=K(*MM.T); p=np.mean(abs(k-2/3)<s); print(nm,'2/3 alone %.2e = 1 in %.0f'%(p,1/p))
    for ps in ((.5,1),(.5,1,2),(1/3,.5,1,2),(.5,1,2,3),(.25,1/3,.5,1,2,3),(.25,.5,1,2,4)):
        fs=list(form(MM,ps))
        for fn,G in (('1/3 1/2 2/3 3/4',[1/3,.5,2/3,.75]),('den<=4',fr(4)),('den<=6',fr(6)),('den<=12',fr(12))):
            h=np.zeros(N,bool)
            for n,x in fs:
                for g in G: h|=abs(x-g)<s
            p=h.mean(); print('  powers %-22s %2d formulas, %-16s %.2e = 1 in %.0f'%([round(a,2) for a in ps],len(fs),fn,p,1/max(p,1e-9)))
