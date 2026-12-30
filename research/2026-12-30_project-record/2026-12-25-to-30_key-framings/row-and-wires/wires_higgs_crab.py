"""Short sums of my own on three results of December 25, evening (Pacific):
1. loose wires with a gyrator at each corner (section 9CQ), on the cubic net, where the price has a closed form
2. a partner electron that gets its weight from the 174 GeV bias, and the Higgs particle's decay into two lights (audit, T3)
3. how far a 2.3 PeV electron gets on a foam that stands still (audit, B1)
Plus the sizes behind "1.8e-16 beats" (T1), and what 1 percent more pull does."""
import numpy as np
from scipy import integrate, special
hbarc = 1.973269804e-7                          # eV m
# ---- 1
G0 = integrate.quad(lambda x: np.exp(-6 * x) * special.iv(0, 2 * x)**3, 0, 60, limit=400)[0]
G0 += integrate.quad(lambda x: special.ive(0, 2 * x)**3, 60, np.inf)[0]
line = lambda p: 2 * 4 * np.pi * p * G0 / 2     # one plain line's end, in hops (half a beat); p is the push, light's is 1/137
part = lambda p: line(1 / (4 * p))              # one partner line's end
print("lattice sum at a voxel %.6f; a line's end costs %.3f x push hops, a partner's end %.3f / push" % (G0, line(1), part(1)))
for p in (1 / 40, 0.5, 1 / np.sqrt(2), 0.8):
    plain = min(line(p), part(p)); four = 2 * (line(p) + part(p)); g = 2 * part(p)
    print("push %.4f (%.0f times the strands'): cheapest plain end %.2f hops; foursome without a gyrator %.2f (%.2f times); with one %.2f, plain line's end %.2f" % (p, p * 40, plain, four, four / plain, g, line(p)))
print("with a gyrator the foursome is the cheapest from a push of %.4f on, %.0f times the strands' 1/40" % (1 / np.sqrt(2), 40 / np.sqrt(2)))
HOP = 451.6
for name, price, bal, v in (("Kelvin's foam", 1.70, 6.47, 0.20), ("uneven foams", 1.67, 6.05, 0.13)):
    print("%s: an end of %.2f hops is %.0f J, weightless with moves of %.2f hop, so %.1f percent of light's speed where moves of one hop give %.0f" % (name, price, price * HOP, price / bal, 100 * v * price / bal, 100 * v))
print("0.511 MeV against 1.70 hops: 1 part in %.1e" % (1.70 * HOP / 8.187e-14))
# ---- 2
def f(t): return np.arcsin(np.sqrt(t))**2 if t <= 1 else -0.25 * (np.log((1 + np.sqrt(1 - 1 / t)) / (1 - np.sqrt(1 - 1 / t))) - 1j * np.pi)**2
def half(t): return 2 * (t + (t - 1) * f(t)) / t**2
def one(t): return -(2 * t**2 + 3 * t + 3 * (2 * t - 1) * f(t)) / t**2
mh = 125.2; tau = lambda m: mh**2 / (4 * m**2)
sm = one(tau(80.37)) + 3 * (4 / 9) * half(tau(172.6)) + 3 * (1 / 9) * half(tau(2.8)) + half(tau(1.777)) + 3 * (4 / 9) * half(tau(0.65))
for m in (100, 145, 174, 1000):
    print("a partner electron of %d GeV, weight from the bias: two-light rate %.2f of the standard one; two of them %.2f" % (m, abs(sm + half(tau(m)))**2 / abs(sm)**2, abs(sm + 2 * half(tau(m)))**2 / abs(sm)**2))
# ---- 3
E = 2.3e15; k = E / hbarc; B = 112e-6 * 1e-4; r = E / (2.998e8 * B); way = 2 * np.pi * r
print("2.3 PeV: wave number %.3e per m, one round in 112 microgauss %.2e m" % (k, way))
lP = 1.616e-35
for lost in (1.0, 7.0):
    d = (lost * 2 * np.pi / (0.0085 * k**4 * way))**(1 / 3)
    print("share lost over one round exp(-%g): voxels of %.1e m, %.0f Planck lengths" % (lost, d, d / lP))
beat = hbarc / 3.5e-29
print("beat at 3.5e-29 m: %.3e eV; twice 0.511 MeV is %.2e beats" % (beat, 2 * 0.51099895e6 / beat))
print("4.0e-32 m against 2 to 4e-34 m: %.0f to %.0f times" % (4.0e-32 / 4e-34, 4.0e-32 / 2.1e-34))
mu = 105.658e6 / beat; print("a muon against an electron: light's speed off by 0.32 x weight x size = %.1e at 3.5e-29 m, %.1e at 4.0e-32 m" % (0.32 * mu, 0.37 * mu * 4.0e-32 / 3.5e-29))
