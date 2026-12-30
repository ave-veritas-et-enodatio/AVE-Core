# How does a moving hole lie on slices of one "now" that don't swell (step 6's law in print, all extra weight on swelling)? By hand:
# slices with no swelling (maximal), hole at rest: lapse N^2 = h = 1 - 2/r + C^2/r^4 (M=1), C^2 = 27/16, they end at r = 3/2.
# A small boost shifts the slice by psi = u F(r) cos(theta), with D^2 psi = (K_ij K^ij) psi, K_ijK^ij = 6 C^2/r^6.
# The rows' time is then T + u f z, f = F/(N r): 1 far away (boosted), 0 = the hole's own time.
import numpy as np
from scipy.integrate import solve_ivp
C2=27/16
h=lambda r:1-2/r+C2/r**4
hp=lambda r:2/r**2-4*C2/r**5
# (sqrt h/r^2) d/dr (r^2 sqrt h F') = (2/r^2 + 6 C2/r^6) F  ->  F'' = [ (2/r^2+6C2/r^6) F - (h'/2 + 2h/r) F' ]/h
def rhs(r,y): F,G=y; return [G,((2/r**2+6*C2/r**6)*F-(hp(r)/2+2*h(r)/r)*G)/h(r)]
e=1e-4; r0=1.5+e; p=np.sqrt(2)                 # near the end: F ~ N^p, N ~ (r-3/2)
s=solve_ivp(rhs,(r0,4000),[e**p,p*e**(p-1)],rtol=1e-10,atol=1e-30,dense_output=True)
F=lambda r:s.sol(r)[0]; norm=F(4000)/4000
print("exponent near the end, F ~ N^p: p =",round(np.log(F(1.5+4e-4)/F(1.5+2e-4))/np.log(h(1.5+4e-4)**.5/h(1.5+2e-4)**.5),3))
for r in (1.51,1.6,1.75,2,2.5,3,5,10,50): print("r/M %5.2f  rows' clock N %.3f  share of the boost f %.3f"%(r,h(r)**.5,F(r)/norm/(h(r)**.5*r)))
