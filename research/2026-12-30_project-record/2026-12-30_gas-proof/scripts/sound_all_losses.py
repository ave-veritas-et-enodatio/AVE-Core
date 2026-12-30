"""S2b, written 2026-12-30 17:15 UTC, after the independent check asked for it: the fade of sound in flowing hard balls with ALL three losses.
sound_as_light.py left out squeezing (second viscosity) and heat, so its 36 light years favored light.
Last line added 18:10 UTC, after the second reading: how fast the balls go at the best filling, and how light they may be there.
  1/X = w^2/(2 rho c^3) [ (4/3) shear + squeezing + heat conduction x (1/cv - 1/cp) ]
Dense hard balls, borrowed: Enskog's theory for the three losses, Carnahan and Starling's formula for the push (both textbook).
Units inside: ball weight m, width d, warmth kT all 1. The pace of sound is then set to light's, a pick."""
from math import pi, sqrt
import numpy as np
ly, c, hbar = 9.4607e15, 299792458.0, 1.054571817e-34
f = np.linspace(0.002, 0.494, 20000)                          # share of space filled. Above 0.494 hard balls freeze
n = 6*f/pi; chi = (1 - f/2)/(1 - f)**3; b = 4*f               # b = 2 pi n/3, chi = how crowded two balls in touch are
eta0 = 1.016034*5/(16*sqrt(pi)); kap0 = 1.025134*75/(64*sqrt(pi))
eta = eta0*(1/chi + 0.8*b + 0.7614*b*b*chi)
zeta = 1.002*eta0*b*b*chi
kap = kap0*(1/chi + 1.2*b + 0.7574*b*b*chi)
Z = (1 + f + f**2 - f**3)/(1 - f)**3; dp = np.gradient(Z*f, f, edge_order=2)      # dp/dn over kT
cv = 1.5; cp = cv + Z**2/dp; cs = np.sqrt(dp*cp/cv)
assert np.allclose(cs, np.sqrt(dp + Z**2/cv))
shear, squeeze, heat = 4/3*eta/n, zeta/n, kap*(1/cv - 1/cp)/n
G = (shear + squeeze + heat)/(2*cs)                           # 1/X = w^2 d G / c^2
def report(nm, g):
    i = int(np.argmin(g)); return i, g[i], f[i]
print("check, thin gas: losses (4/3 shear : squeezing : heat) = %.3f : %.4f : %.3f, pace^2 = %.4f (5/3 = %.4f)" % (shear[0]/eta0*n[0], squeeze[0]/eta0*n[0], heat[0]/eta0*n[0], cs[0]**2, 5/3))
cases = [("green light, 5.0e-7 m", 5e-7, 1.28e26), ("12.2 TeV ray", 1.23984e-6/12.2e12, 1.8e25), ("radio, 0.21 m", 0.21, 1e25)]
for nm, g in (("friction only (the old number)", shear/(2*cs)), ("all three losses", G)):
    i, gm, fm = report(nm, g); print("\n%s: least at %.0f percent filling" % (nm, 100*fm))
    for cn, lam, D in cases:
        w = 2*pi*c/lam; X = c**2/(w**2*gm)                    # for a ball of 1 m
        print("  %-22s ball of 1e-31 m: fades to 1/2.7 within %.2e m = %.2e light years. Largest ball that brings it over %.1e m: %.1e m" % (cn, X/1e-31, X/1e-31/ly, D, X/D))
i = report('', G)[0]
print("\nshares of the loss at the best filling: friction %.0f, squeezing %.0f, heat %.0f percent" % tuple(100*x[i]/(shear + squeeze + heat)[i] for x in (shear, squeeze, heat)))
print("in a thin gas the balls' usual pace (root mean square) over the pace of sound: %.3f" % sqrt(3/(5/3)))
print("a ball smears wider than itself (h over m c wider than d = 1e-31 m) if lighter than %.1e kg" % (2*pi*hbar/(c*1e-31)))
v = sqrt(3)/cs[i]; m = 2*pi*hbar/(v*c*1e-31)
print("at the best filling: the same ratio %.3f, and a ball smears wider than itself if lighter than %.2e kg" % (v, m))
assert abs(v - 0.44) < 0.005 and abs(m/5e-11 - 1) < 0.02     # the two numbers on the page (by hand I had 5.1e-11, at a filling a touch lower)
