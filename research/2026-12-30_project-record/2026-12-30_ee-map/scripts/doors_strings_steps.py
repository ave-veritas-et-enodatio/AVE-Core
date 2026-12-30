"""More candidates for an identity that scales, on the PDG 2026 table. Energy: none moved."""
import math, numpy as np
from particle import Particle
hbar=6.582119569e-22
def get(n): 
    r=Particle.findall(lambda p:p.name==n); return r[0] if r else None
print('--- which door is open sets Q')
sets={'color door open':['rho(770)0','Delta(1232)++','K*(892)0','f(2)(1270)','Sigma(1385)+','psi(3770)','phi(1020)','f(0)(500)','N(1520)+'],
 'color door nearly shut (three steps)':['J/psi(1S)','Upsilon(1S)','psi(2S)'],
 'light door':['pi0','eta','Sigma0','D*(2010)+'],
 'weak door only':['n','mu-','tau-','pi+','K+','K(S)0','K(L)0','Lambda','Sigma+','Xi-','Omega-','D0','D+','D(s)+','Lambda(c)+','B0','B+','B(s)0','Lambda(b)0','B(c)+']}
for k,v in sets.items():
    q=[]
    for n in v:
        p=get(n)
        if p is None or not p.width: print('   ?',n); continue
        q.append((p.mass/p.width,n))
    q.sort(); print(f"  {k:38s} Q {q[0][0]:.3g} ({q[0][1]}) to {q[-1][0]:.3g} ({q[-1][1]})")
print('--- spinning string: weight squared against turning')
for fam in (['rho(770)0','a(2)(1320)0','rho(3)(1690)0','a(4)(1970)0'],['K*(892)0','K(2)*(1430)0','K(3)*(1780)0','K(4)*(2045)0'],['Delta(1232)++','Delta(1950)++','Delta(2420)++'],['Lambda','Lambda(1520)','Lambda(1820)','Lambda(2100)']):
    x=[];y=[]
    for n in fam:
        p=get(n)
        if p is None: print('   ?',n); continue
        x.append(float(p.J)); y.append((p.mass/1e3)**2)
    a,b=np.polyfit(x,y,1); r=[yy-(a*xx+b) for xx,yy in zip(x,y)]
    print('  ',fam[0],'step per unit of turning %.3f GeV^2, pull %.2f GeV/fm, worst miss %.3f GeV^2'%(a,a/(2*math.pi)/0.1973269804,max(map(abs,r))))
print('--- series steps: each strange quark adds the same weight')
m=[get(n).mass for n in('Delta(1232)++','Sigma(1385)+','Xi(1530)0','Omega-')]; print('  ',m,np.diff(m))
print('--- size times weight (in units hbar c)')
for n,r,mm in(('proton',0.8409,938.272),('pion',0.659,139.570),('kaon',0.560,493.677)): print('  ',n,'%.2f'%(r*mm/197.327))
print('--- lifetimes in steps of 137? (Mac Gregor) Rayleigh test on slow decays')
al=1/137.036
names=[n for k in('light door','weak door only','color door nearly shut (three steps)') for n in sets[k]]
t=np.array([math.log(hbar/get(n).width)/math.log(1/al) for n in names if get(n) and get(n).width])
def R(per): return abs(np.exp(2j*np.pi*t/per).mean())
n=len(t); print('  n=%d resultant %.3f chance %.2f'%(n,R(1),math.exp(-n*R(1)**2)))
