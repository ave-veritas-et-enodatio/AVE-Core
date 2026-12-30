"""How early may waves outrun light, if light, electrons and protons share the links?  Own sums, parts 1e-31 m wide.  Beat k (1 + e(k)), e = (k/L)^n / 2, L = 2.2 per part."""
import numpy as np
hc=1.973269804e-7/1e-31; L=2.2*hc; me=0.51099895e6; mp=0.93827209e9      # eV
def light_splits(E,n):                                                   # best split of light into electron and positron: gain in beat, >0 = it falls apart
    x=np.linspace(1e-3,.5,500); e=lambda k:(k/L)**n/2; return (E*e(E)-x*E*e(x*E)-(1-x)*E*e((1-x)*E)-me**2/(2*E)*(1/x+1/(1-x))).max()
def proton_shines(E,n):
    x=np.logspace(-6,-.01,900); e=lambda k:(k/L)**n/2; y=1-x; return (E*e(E)-y*E*e(y*E)-x*E*e(x*E)-mp**2/(2*E)*(1/y-1)).max()
def first(f,n,a,b):
    for _ in range(80):
        m=np.sqrt(a*b); a,b=(a,m) if f(m,n)>0 else (m,b)
    return b
print('one turn unit is %.3g eV; hardest light seen 3.7e15 eV = %.2g per part, hardest cosmic ray 3e20 eV = %.2g per part'%(hc,3.7e15/hc,3e20/hc))
for n in (2,4,5,6,8): print('ahead by the power %d of the turn: light falls apart from %.2g eV, a proton gives off light from %.2g eV on; ahead by %.1g at 3e20 eV'%(n,first(light_splits,n,1e12,1e24),first(proton_shines,n,1e12,1e24),(3e20/L)**n/2))
import sys; sys.path.insert(0,'.')
from ways import *
def whole6(k,L=2.2): S=k*bend(k); return S,k*np.sqrt(1+(k/L)**6),S
for vm in (1.5,1.2,1.05):
    for u in (0.05,0.2): m,e,p2,rho,km=inertia(links=whole6,vmax=vm,m=13,f=0,sq=0,u=u); print('space, light ahead by the sixth power, lean %.2f, pace %.2f: inertia %+.4f +- %.4f, levels per beat %.3f, largest turn per part along a row %.2f'%(vm,u,m,e,rho,km*np.pi if km<1 else km),flush=True)
m,e,p2,rho,km=inertia(links=whole6,vmax=1.5,m=13,f=1,sq=1); print('the same links, boosted all the way: %+.3f +- %.3f'%(m,e))
