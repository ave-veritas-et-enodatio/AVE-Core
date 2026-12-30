"""Step 1, light: two alike lossless lines, matched at every point. 2026-12-30.
Distributed, lossless, small signal; bulk. Known physics in circuit words, nothing fitted.
Energy: in = h f for each count, carried whole to the load; stored = h f while it runs; out = h f where it lands."""
import numpy as np
from math import *
ok=[0,0]
def check(n,g,w,t):
    good=abs(g-w)<=t; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+n+': %.10g (wanted %.10g)'%(g,w))
h,e,c=6.62607015e-34,1.602176634e-19,299792458.; hb=h/2/pi; a=1/137.035999177; eps0=e**2/(2*a*h*c); mu0=1/eps0/c**2; me=.51099895069e6
print('1. THE LINE'); check('  ohms from 1/137 alone, 2 alpha h/e^2',2*a*h/e**2,376.730313412,1e-6); print('  per meter: coil %.6e H, capacitor %.6e F ; power factor 1, standing-wave ratio 1'%(mu0,eps0))
print('2. NO REST BEAT'); m=1e-18; f=m*e/h; w=2*pi*f; print('  weight under 1e-18 eV: beat under %.2e Hz, slower than once in %.0f minutes; a coil to ground of at least %.1e henry meters; range over %.2e m = %.2f of the way to the sun'%(f,1/f/60,1/eps0/w**2,c/w,c/w/1.496e11))
print('3. WHY NO COIL TO GROUND: four lines hang on the bias through one node')
def M(g,gp,nodes):                                                 # mass matrix of W1 W2 W3 B from bias vectors (complex pairs): |(g W.sigma + g' B) phi / 2|^2
    s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]; m=np.zeros((4,4))
    for phi in nodes:
        T=[g*x@phi/2 for x in s]+[gp*phi/2]; m+=np.array([[2*np.real(np.vdot(x,y)) for y in T] for x in T])
    return m
rng=np.random.default_rng(3); worst=0; rest=[]
for _ in range(300):
    g,gp=rng.uniform(.1,2,2); phi=rng.normal(size=2)+1j*rng.normal(size=2); w_=np.linalg.eigvalsh(M(g,gp,[phi])); worst=max(worst,abs(w_[0])/w_[-1]); rest.append(w_[1]/w_[-1]*(g*g+gp*gp)/g/g)
check('  300 pairs of strengths picked at random, one node: smallest of the four weights',worst,0,1e-14); check('  and the W over the Z always sits at g/sqrt(g^2+g\'^2)',max(abs(np.array(rest)-1)),0,1e-9)
two=[np.linalg.eigvalsh(M(*rng.uniform(.1,2,2),[rng.normal(size=2)+1j*rng.normal(size=2) for _ in range(2)])) for _ in range(300)]
q=[sqrt(max(x[0],0)/x[-1]) for x in two]; print('  the opposite, tried: two nodes that point different ways, lightest weight over heaviest: median %.3f, never nought (least %.4f). So the free line needs ONE node, or all nodes lined up'%(np.median(q),min(q)))
print('  first 60 of them, for the figure:',sorted(round(float(x),3) for x in q[:60]))
print('  the photon under 1e-18 eV against the Z: a second node may be out of line by %.1e at most'%(1e-18/91.1879e9))
phi=np.array([0,174.1036]); g=2*80.3625/(sqrt(2)*174.1036); gp=sqrt((91.1879*2/(sqrt(2)*174.1036))**2-g*g); w_,v=np.linalg.eigh(M(g,gp,[phi])); print('  measured strengths: weights %s GeV ; light is %.3f of line B and %.3f of line W3 in power'%(np.round(np.sqrt(abs(w_)),3),v[3,0]**2,v[2,0]**2))
print('4. TWO WAYS TO SWAY, NOT THREE'); s0=2*pi**5*1.380649e-23**4/(15*h**3*c**2); r=5.66967e-8/s0; d=.00076/5.66967
check('  glow of a black body, calculated',s0*1e8,5.670374419,1e-8); print('  measured 5.66967(76)e-8 (Quinn and Martin 1985): number of waves %.5f +- %.5f'%(2*r,2*d))
print('5. HIGH LEVEL: the line bends'); Ec=(me*e/c/c)**2*c**3/e/hb; Ae=2/(45*mu0)*a**2*hb**3/((me*e/c/c)**4*c**5)
print('  critical field %.4e V/m, %.4e T'%(Ec,Ec/c)); check('  a magnet of 2.5 T splits the two waves by 3 A B^2',3*Ae*2.5**2*1e23,2.5,.05); print('  measured (12 +- 17)e-23 (arXiv 2005.12913): the needle is 7 times too coarse. The 3 is 7 - 4, the two waves\' shares')
st=hypot(17,hypot(13,4)); print('  light off light at the collider: 120 +- %.0f nb against 78 +- 8 and 80 +- 8 (arXiv 2008.05355): %.1f uncertainties'%(st,(120-79)/hypot(st,8)))
x=e*1e-10*1e0; print('  a laser at 1e22 W/cm^2 reaches %.1e V/m, %.4f of critical'%(sqrt(2*1e26*376.73),sqrt(2*1e26*376.73)/Ec))
print('6. ONE PACE'); Epl=1.220890e19; print('  turned by direction: (9.2 +- 10.7)e-19 (arXiv 1412.6954) ; by color: 7 TeV light within %.0e of slow light (E over 10 Planck energies, arXiv 2402.06009)'%(7e3/(10*Epl)))
print('7. TWO ALIKE at a half-and-half coupler: both through plus both turned'); t=1/sqrt(2); r_=1j/sqrt(2); check('  amplitude to leave by different doors',abs(t*t+r_*r_),0,1e-15); check('  chance to leave together',2*abs(sqrt(2)*t*r_)**2,1,1e-12)
print('8. LINKED PAIRS'); S=2*sqrt(2); print('  circuit of four joint lines %.6f ; measured 2.82759 +- 0.00051 (arXiv 1506.01865), %.1f uncertainties below the limit'%(S,(S-2.82759)/.00051))
print('9. ENERGY'); k=pi/1e-31; rho=hb*c*k**4/8/pi**2; print('  noise of half a count a tone, summed to a voxel of 1e-31 m: %.0e J/m^3, against 5.3e-10 seen: %.0f powers of ten too much. Nobody has paid this bill'%(rho,log10(rho/5.3e-10)))
for lam,n in ((500e-9,'green'),(.21,'hydrogen\'s 21 cm')): print('  one count of %s light: %.3e J'%(n,h*c/lam))
print('\n%d of %d checks pass'%tuple(ok))
