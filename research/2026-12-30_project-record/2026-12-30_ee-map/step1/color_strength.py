"""Color's strength at the beat of a voxel, and how hard the proton's size hangs on it. 2026-12-30. Put right here: an earlier line in proton.py said 1/47 and 34 %, from memory.
Borrowed: color's law of 1973 in one and two loops, 0.1180 at the Z (PDG), quark weights 172.6, 4.18 (b), 1.27 GeV (c) held still, heavy quarks dropped below their own weight.
Large signal: the line loads itself. No energy moves in this sum."""
from math import *
ok=[0,0]
def check(n,g,w,t):
    good=abs(g-w)<=t; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+n+': %.5g (wanted %.5g)'%(g,w))
def beta(a,nf,loops): return -2*((33-2*nf)/(12*pi)*a*a+((153-19*nf)/(24*pi**2)*a**3 if loops>1 else 0))
def run(a,lo,hi,nf,loops,n=4000):
    h=log(hi/lo)/n
    for _ in range(n): k1=beta(a,nf,loops); k2=beta(a+h*k1/2,nf,loops); k3=beta(a+h*k2/2,nf,loops); k4=beta(a+h*k3,nf,loops); a+=h*(k1+2*k2+2*k3+k4)/6
    return a
MZ,MT,MB,MC=91.1876,172.6,4.18,1.27; hc=.1973269804e-15
def up(q,loops): return run(run(.1180,MZ,MT,5,loops),MT,q,6,loops)
def scale(aq,q,loops,stop=.5):                                       # come down from a voxel's beat to where the line's own load gets large (strength one half), three light quarks left
    a=run(run(run(aq,q,MT,6,loops),MT,MB,5,loops),MB,MC,4,loops); mu=MC; h=-1e-4
    while a<stop: a+=h*beta(a,3,loops); mu*=exp(h)
    return mu
print('1. STRENGTH AT A VOXEL\'S BEAT')
for size in (1e-31,3.3e-31,1e-32): print('  %.1e m, %.2e GeV: one loop 1/%.1f, two loops 1/%.1f'%(size,hc/size,1/up(hc/size,1),1/up(hc/size,2)))
print('2. ONE PERCENT MORE STRENGTH AT 1e-31 m'); q=hc/1e-31
for l in (1,2):
    a=up(q,l); s0,s1=scale(a,q,l),scale(1.01*a,q,l); print('  %d loop(s): the beat where the line loads itself moves from %.3f to %.3f GeV, so the size shrinks by %.0f %%'%(l,s0,s1,100*(1-s0/s1)))
    if l==1: check('   by hand: exp(2 pi/9 x change of 1/strength)',s1/s0,exp(2*pi/9*(1/a)*(1-1/1.01)),2e-3)
check('   one loop up and down again gives back the start',run(up(q,1),q,MT,6,1),run(.1180,MZ,MT,5,1),1e-9)
print('3. SO: a voxel of 1e-31 m sits %.0f powers of ten below the proton\'s size, and a strength of 1/43 there does it, through e^(%.0f)'%(log10(.84075e-15/1e-31),log(.84075e-15/1e-31)))
print('\n%d of %d checks pass'%tuple(ok))
