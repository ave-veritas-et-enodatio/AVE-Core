# A trapped turn on a line of junctions: its weight against its cut-off, by the line's ohms.
# L = (hbar/q)^2 [c' th_t^2/2 - th_x^2/(2 l')] + E cos(th);  beta^2 = q^2 Z / hbar;  exact masses of the sine-Gordon line:
# lightest wobble m1 = 2 M sin(pi xi/2), xi = beta^2/(8 pi - beta^2)
from math import pi, sin, asin
hbar=1.054571817e-34; h=2*pi*hbar; e=1.602176634e-19; Z0=376.730313668; alpha=7.2973525693e-3
def ratio(Z,q):
    b=q*q*Z/hbar; xi=b/(8*pi-b)
    return b, xi, (1/(2*sin(pi*xi/2)) if xi<=1 else float('nan'))
for q,n in ((e,'single charges'),(2*e,'pairs')):
    b,xi,r=ratio(Z0,q); Zf=4*pi*hbar/q**2
    print(n,'377 ohm: beta^2',b,' turn over cut-off',r,' (stiff limit 8/beta^2)',8/b,' | free point Z',Zf,' = times light',Zf/Z0,' ratio there',ratio(Zf*0.999999,q)[2])
lc=3.8615926796e-13
print('if the turn weighs an electron at 377 ohm, single charges: cut-off keV',510.99895/ratio(Z0,e)[2],' width',lc*ratio(Z0,e)[2])
# check of the exponent with the known rule for one junction on a line (P(E)): two arms in parallel
Z=1000.; RQ=h/(4*e*e); print('exponent of cos: beta^2/4pi',(4*e*e*Z/hbar)/(4*pi),' Z/(2 RQ)',Z/(2*RQ))
print('average rule: (electron/beat)^2 at the widest',(8.187105776e-14/903.293363)**2)
# classical chain: energy and width of one turn, by relaxation
import numpy as np
N=4001; K=0.0004; x=np.arange(N)-N//2; th=4*np.arctan(np.exp(np.sqrt(K)*x))
E=0.5*np.sum(np.diff(th)**2)+K*np.sum(1-np.cos(th)); print('one turn, shaft 1, cogging K=4e-4: energy',E,' 8 sqrt(K)',8*K**.5,' largest step deg',np.degrees(np.max(np.diff(th))),' width 1/sqrt K',K**-.5)
for K2 in (0.0004,0.0001): print('K',K2,'energy',8*K2**.5,'width',K2**-.5)
# ring held open by half a unit of spin: E = 2 J c / R
c=2.99792458e8; print('ring radius for J=hbar/2, E=511 keV',2*(hbar/2)*c/8.187105776e-14)
