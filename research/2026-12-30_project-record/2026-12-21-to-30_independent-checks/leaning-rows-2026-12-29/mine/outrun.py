# mine: "waves as short as a part outrun light", h = k sqrt(1+(k/2.2)^2) (k = turn per part), the same law for every kind plus its own weight m: E^2 = h(k)^2 + m^2. Units K = hbar c/s in eV.
import numpy as np
from scipy.optimize import brentq
s=1e-31; Kc=1.973269804e-7/s  # eV m / m
h=lambda k:k*np.sqrt(1+(k/2.2)**2)
E=lambda k,m:np.sqrt(h(k)**2+(m/Kc)**2)
me,mp,mpi=5.10999e5,9.3827e8,1.349768e8
# (1) light -> electron + positron, both pieces along the way, share x
def gap(k): x=np.linspace(.02,.98,97); return (E(k,0)-E(x*k,me)-E((1-x)*k,me)).max()
f=lambda lk: gap(10**lk)
from mpmath import mp as M, mpf, sqrt as S
M.dps=60
def g2(kv,m1,m2,x,m0=0):
    k=mpf(kv)/mpf(Kc); H=lambda q:q*S(1+(q/mpf('2.2'))**2); e=lambda q,m:S(H(q)**2+(mpf(m)/Kc)**2); return e(k,m0)-e(k*x,m1)-e(k*(1-x),m2)
def first(m0,m1,m2,xs):
    lo,hi=1e13,1e19
    for _ in range(60):
        mid=(lo*hi)**.5; ok=any(g2(mid,m1,m2,mpf(x),m0)>0 for x in xs)
        lo,hi=(lo,mid) if ok else (mid,hi)
    return hi
xs=[i/50 for i in range(1,50)]
print('light falls apart into electron and positron from %.2g eV on'%first(0,me,me,xs))
xs2=[1-10**(-j/4) for j in range(1,41)]
print('a proton gives off light from %.2g eV on, an electron from %.2g eV on'%(first(mp,mp,0,xs2),first(me,me,0,xs2)))
k=3.73e15/Kc; print('light of 3.73e15 eV: turn per part %.2g, runs ahead by %.2g'%(k,3*k*k/9.68))
print('widest parts for which 3.73e15 eV light holds together: %.2g m'%(s*(first(0,me,me,xs)/3.73e15)**2))
kk=3e20/Kc; print('3e20 eV: turn per part %.2g ; a proton there may outrun light by at most %.2g'%(kk,(mp/3e20)**2/2))
for n in (2,4,6,8): print('  first bent power k^%d with 0.1 in front: runs ahead by %.2g'%(n,.1*(n+1)*kk**n))
