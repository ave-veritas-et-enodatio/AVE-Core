# How much may a vacuum bend light by itself, on top of the electron's part? The limit that step 6 of the particle plan settled
# at 22:58 UTC on December 30, 2026 (ee-map/step6/magnet_room.py), worked again by hand with fades of two shapes, and held
# against our own voxels. Paper only. Run: python3 -I own_bend.py   (a second)
import numpy as np
from scipy import constants as k, integrate, special

al = k.fine_structure; mkeV = 510.99895; lam = k.hbar/(k.m_e*k.c)
aM = 1.0e-12          # room in the electron's magnet: the two readings of 1/137 (cesium, rubidium) differ by about that much

# The bend law of 1936: L = a[(E^2-B^2)^2 + 7(E.B)^2], a = 2 al^2/45 per electron weight^4.
# An electron at rest has E = e/(4 pi r^2) and a little magnet. In an outside field B the second part gives it a bit more magnet:
#   extra/own = 14 a * (2/3) * (al/4pi) * integral of dr/r^5 * fade(r)^3,   the first part averages to nought over directions
# (each of the three fields fades close in, below the length 1/stop).
pre = 14*(2*al**2/45)*(2/3)*(al/(4*np.pi))
sharp = 0.25                                                          # integral from 1/stop on, in units of stop^4
g = lambda x: -special.expm1(-x) - x*np.exp(-x)                       # a soft fade: light above the stop gives up as one heavy partner would
soft = integrate.quad(lambda x: g(x)**3/x**5, 0, 60, limit=400)[0]
assert abs(pre*sharp/(14/135*al**3/(4*np.pi)) - 1) < 1e-12
rng = np.random.default_rng(3); n = rng.normal(size=(500000, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
print(f"over all directions: first part {np.mean(-4*(3*n[:,2]**2-1)):+.3f} (nought), second {np.mean(28*n[:,2]**2):.3f} (28/3 = {28/3:.3f})")
for name, I in (("sharp stop", sharp), ("soft fade", soft)):
    c = pre*I; s = (aM/c)**0.25
    print(f"{name:10s}: extra magnet {c:.3g} x (stop/electron's rest rate)^4; room {aM:.0e} -> a share like the electron's has to fade below {s*mkeV:.0f} keV, a length of {lam/s:.1e} m")
    print(f"            if it lasted to 1 MeV: {c*(1000/mkeV)**4/aM:.1e} times the room")

# A road beside it: a loop of some other charge q (in electron charges) and weight M (in electron weights) that bends light of low rate as much
# as the electron does: q^4/M^4 = 1. It adds (al/pi)^3 q^4 f(1/M) to the electron's magnet. f(1) = 0.371 in print, and for light loops
# f = (2/3)pi^2 ln(1/M) + (59/270)pi^4 - 3 zeta(3) - (10/3)pi^2 + 2/3, with (4/3)pi^2... left out, so it's rough at 1/M = 14.
f = lambda M: 2/3*np.pi**2*np.log(1/M) + 59/270*np.pi**4 - 3*special.zeta(3) - 10/3*np.pi**2 + 2/3
print(f"check of that form at the muon: {f(1/206.768):.2f} (the full number in print is 20.95)")
for M in np.arange(0.04, 0.11, 0.0005):
    if (al/np.pi)**3*M**4*max(f(M), 0.37) > aM: break
print(f"such a loop has to be lighter than {M*mkeV:.0f} keV, so it makes pairs from {2*M*mkeV:.0f} keV on")

# Our own voxels: a seam's energy repeats with every whole unit of flux, 1 - cos(e flux/hbar). Its first bend is (4 pi al/24) w^4 B^4
ratio = lambda w: (4*np.pi*al/24)/(2*al**2/45)*(w/lam)**4
for w in (1e-31, 3.7e-31, 3.5e-29): print(f"voxels {w:.1e} m wide bend light {ratio(w):.1e} times as much as the electron's part does")
for lim, who in ((1e-20, "LHC, alike at all rates up to 1 TeV"),): print(f"limit {lim:.0e} ({who}): seams finer than {lam*(lim/ratio(lam))**0.25:.1e} m pass")
print("Energy: a bend takes nothing. The light comes later or leaves its way, with all it had. Whoever raises the field pays for the field.")
