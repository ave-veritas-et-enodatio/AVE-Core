"""S2. The counter-case to "light as the sound of parts is out": could the parts just be small enough?
Sound in a gas or liquid of hard round parts fades. Textbook (Stokes, Kirchhoff): the height falls as exp(-x/X) with
   1/X = w^2/(2 rho c^3) [ (4/3) shear + heat share ],  heat share = heat conduction x (1/cv - 1/cp).
Thin gas: shear from Chapman and Enskog, heat share worked out from the same free path. Dense: shear from Enskog's theory, pace of sound from
Carnahan and Starling's formula. Leaving the heat share and the second viscosity out in the dense case makes the fade SMALLER than it is, so it favors light."""
from math import pi, sqrt
import numpy as np
ly = 9.4607e15
def thin(free, lam):
    nu_over_c = (5*sqrt(2*pi)/16)*1.016034/sqrt(5/3)*free      # shear/rho over the pace of sound, in units of length
    return lam**2/((7/6)*(2*pi)**2*nu_over_c)
# check on argon at 300 K, 101325 Pa: known classical value of 1/X over f^2 is about 1.9e-11 s^2/m
eta, k, rho, c = 22.83e-6, 17.83e-3, 101325*39.948e-3/(8.314462618*300), sqrt(5/3*8.314462618*300/39.948e-3)
cp = 2.5*8.314462618/39.948e-3; cv = cp*3/5
print("check, argon: 1/X over f^2 = %.2e s^2/m, pace of sound %.1f m/s" % ((2*pi)**2/(2*rho*c**3)*(4/3*eta + k*(1/cv-1/cp)), c))
print("same from the free path alone: %.2e" % (1/thin(eta/rho/((5*sqrt(2*pi)/16)*1.016034/sqrt(5/3)*c), c/1.0)/1.0))
print("\nTHIN GAS: free path that lets a wave fall to 1/2.7 only after the distance")
cases = [("green light, 5e-7 m, from 1.3e26 m (13.5 billion light years)", 5e-7, 1.28e26),
         ("radio, 0.21 m, across 1e25 m", 0.21, 1e25),
         ("gamma rays of 12 TeV, from z = 0.151, 1.8e25 m on the way", 1.23984e-6/12.2e12, 1.8e25)]
for nm, lam, D in cases: print("  %-66s below %.1e m" % (nm, thin(1.0, lam)/D))
# dense: smallest shear/(rho c d) over all shares of space where the parts still flow
f = np.linspace(0.001, 0.494, 4000)
chi = (1 - f/2)/(1 - f)**3; b = 4*f                             # b rho
nu0 = (5/16)*1.016034/sqrt(pi)/( (6*f/pi) )                     # thin-gas shear/(rho) in units of d sqrt(kT/m)
nu = nu0*(1/chi + 0.8*b + 0.7614*b*b*chi)
Z = (1 + f + f**2 - f**3)/(1 - f)**3; dZ = np.gradient(Z*f, f)
cs = np.sqrt(dZ + 2/3*Z**2)                                     # pace of sound in units of sqrt(kT/m)
r = nu/cs; i = int(np.argmin(r)); print("\nTOUCHING PARTS: least shear/(rho c d) = %.3f, at %.2f of space filled" % (r[i], f[i]))
def dense(d, lam): return lam**2/((2/3)*(2*pi)**2*r[i]*d)
for d in (1e-31, 1.6e-35):
    for nm, lam, D in cases: print("  parts of %.1e m, %-66s fades within %.1e m = %.1e light years" % (d, nm, dense(d, lam), dense(d, lam)/ly))
for nm, lam, D in cases: print("  largest part that lets it through: %-66s %.1e m" % (nm, dense(1.0, lam)/D))
print("\nSIDEWAYS WAVES in a liquid run only if shorter than 4 pi c x (time a part keeps its neighbors) (arXiv 1904.01419, eq. 18: k = 1/(2 c t)).")
T = 13.8e9*3.156e7; print("  a sideways wave falls by exp(-time/(2 t)). To last 13.8 billion years: t above %.1e s = %.1f billion years" % (T/2, T/2/3.156e16))
