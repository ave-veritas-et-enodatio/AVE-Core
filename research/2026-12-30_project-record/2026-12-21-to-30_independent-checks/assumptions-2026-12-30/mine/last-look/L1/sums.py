import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/home/user/audit64/src/sweep')
from math import *
a=1e-31; k=2*pi/5.3e-7; print('direction, green', (k*a)**2/36, 'in general 1/24-1/72', (1/24-1/72)*36)
hc=1.23984e-6
def mfp(eV,a=1e-31,d=.1): k=2*pi*eV/hc; return 4*pi/(k**4*a**3*d*d)
for eV in (2.34,1e9,1e12,1e15,3.7e15): print('free path',eV,'eV: %.2e m'%mfp(eV))
D=29000*9.4607e15; print('29,000 ly = %.2e m, ratio %.1e'%(D,D/mfp(3.7e15)),'spread allowed %.1e'%(.1*sqrt(mfp(3.7e15)/D)),'size for 10 percent %.1e m'%(1e-31*(mfp(3.7e15)/D)**(1/3)))
r=80.3625/91.1879; s=1-r*r; ds=2*r*r*sqrt((.0077/80.3625)**2+(.0020/91.1879)**2); print('share',s,ds,'2/9 off',(s-2/9)/ds, 'under .23122', 1-(2/9)/.23122)
print('132-106',78+54-(52+54)); print('low by %', 12.1/80.3625, 9.6/91.1879)
import thelist as L
from engine import software as S
n0={n['id']:n['value'] for n in L.N}; err={n['id']:n['err'] for n in L.N}; f0=S.follows(n0)
for kk,m,e in (('w',80.3625,.0077),('z',91.1879,.0020),('proton',.93827209,3e-10)):
    p={}
    for i in ('alpha','weak','bias','top','color','charm','bottom','higgs'):
        n=dict(n0); n[i]+=err[i]; p[i]=S.follows(n)[kk]-f0[kk]
    t=sqrt(sum(x*x for x in p.values())); miss=f0[kk]-m
    print(kk,'miss',miss,'blur',t,'errors',miss/sqrt(t*t+e*e),{i:round(x,5) for i,x in p.items()}, 'color alone %',100*p['color']/m)
    n=dict(n0); n['top']+=.5; q=S.follows(n)[kk]-f0[kk]; print('   top 0.5 instead:', miss/sqrt(t*t-p['top']**2+q*q+e*e))
print('weak err on list',err['weak'])
