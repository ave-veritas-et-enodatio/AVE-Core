"""S4. As many lanes out as in, for any lean and any reach of the links. S6. How long things stay in, and how much a hole could glow at most. Counting only."""
import numpy as np
from scipy.special import gamma, zeta
from scipy.optimize import brentq
rng=np.random.default_rng(3)
print('S4. Lanes at one beat, in against out (roots of beat(k) = w round the ring of counts)')
bad=0; tot=0; most=0
for t in range(400):
    a=rng.normal(size=4)*[1,.4,.2,.1]; b=rng.normal(size=4)*[1.5,.6,.3,.2]     # links that reach up to 4 parts; stiffness and lean at random
    k=np.linspace(-np.pi,np.pi,200001); f=sum(4*abs(a[j])*np.sin((j+1)*k/2)**2 for j in range(4)); g=sum(b[j]*np.sin((j+1)*k) for j in range(4))
    for sgn in (1,-1):
        w=sgn*np.sqrt(f)+g
        for w0 in rng.uniform(w.min(),w.max(),5):
            s=np.sign(w-w0); d=np.diff(s); up=(d>0).sum(); dn=(d<0).sum(); tot+=1; bad+=(up!=dn); most=max(most,up)
print('  %d random cases, links reaching up to 4 parts: unequal in %d of them (most lanes one way: %d)'%(tot,bad,most))
n=200; k=(np.arange(n)+.5)*2*np.pi/n-np.pi; K=np.stack(np.meshgrid(k,k,k,indexing='ij'))
for v in (0.5,1.0,1.5,3.0):
    w=2*np.sqrt((np.sin(K/2)**2).sum(0))-v*np.sin(K[0]); vg=np.sin(K[0])/np.maximum(2*np.sqrt((np.sin(K/2)**2).sum(0)),1e-12)-v*np.cos(K[0])
    for w0 in (0.05,0.5):
        m=abs(w-w0)<0.05; out=vg[m&(vg>0)].sum(); inn=-vg[m&(vg<0)].sum(); print('  cubes, lean %.1f, beat %.2f: flow of lanes out %.5f, in %.5f'%(v,w0,out/n**3/0.1,inn/n**3/0.1))
print()
G=6.67430e-11;c=2.99792458e8;hb=1.054571817e-34;kB=1.380649e-23;eV=1.602176634e-19;Ms=1.98847e30;yr=3.15576e7;T0=4.35e17;sig=5.670374e-8
print('S6. Hold = 2 pi x (levels for each unit of beat inside) / (lanes that lead outside, 27/4 (w r/c)^2 for each kind of wave)')
# levels per part and unit beat at low beat, for a lean v (cubes, lean along x), by counting
def dens(v,w0,n=2_000_000,m=20):
    tot=0
    for i in range(m):
        k=rng.uniform(-np.pi,np.pi,(3,n)); w=2*np.sqrt((np.sin(k/2)**2).sum(0))-v*np.sin(k[0]); tot+=((w>0)&(w<w0)).sum()
    return tot/(n*m)/w0
D={v:dens(v,0.02) for v in (1.05,1.1,1.5,3.0)}
print('  levels per part and unit beat near beat 0 (one kind, one sign):',{v:float('%.3g'%D[v]) for v in D})
for M in (67.9,4.3e6,6.5e9):
    r=2*G*M*Ms/c**2; s=1e-31; wp=938.272e6*eV/hb
    print('  %g suns, edge %.3g m, r/c = %.3g s, parts 1e-31 m'%(M,r,r/c))
    rho1=0.0304*(5/3)*(wp*s/c)**(2/3); 
    def hold(rho): return 2*np.pi*rho*(4*np.pi/3)*(r/s)**3*(s/c)/(27/4*(wp*r/c)**2)
    print('     proton, lean just one:           %.1e s = %.1e years'%(hold(rho1),hold(rho1)/yr))
    for v in (1.05,1.5): print('     proton, lean %.2f:               %.1e s = %.1e years'%(v,hold(D[v]),hold(D[v])/yr))
    print('     proton, lean 1.001 (levels d/pi^2):  %.1e s = %.1e years'%(hold(0.001/np.pi**2),hold(0.001/np.pi**2)/yr))
    d=np.sqrt(4/81*(r/c)/T0); print('     lean one minus d, straight rows: hold = (4/81)(r/c)/d^2, for the age of the sky d = %.1e; on one row or rings d = %.1e'%(d,(r/c)/T0))
print()
print('  Most a hole can glow: all its weight as heat in light (2 kinds), lean just one, parts 1e-31 m')
for M in (10,67.9,4.3e6,6.5e9):
    r=2*G*M*Ms/c**2; s=1e-31; N=4*np.pi/3*(r/s)**3; E=M*Ms*c**2/(hb*c/s)
    # u per part = 2 * int w * 0.0304*(5/3) w^(2/3)/(exp(w/T)-1) dw = 2*0.0304*5/3*Gamma(8/3) zeta(8/3) T^(8/3)
    A=2*0.0304*5/3*gamma(8/3)*zeta(8/3); T=(E/(N*A))**(3/8); TK=T*hb*c/s/kB; L=27*np.pi*r**2*sig*TK**4
    print('     %8.3g suns: %.3g K, %.2e W = %.1e of the Sun, gone in %.1e years'%(M,TK,L,L/3.828e26,M*Ms*c**2/L/yr))
