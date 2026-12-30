"""S1. How far does the proof reach? Its condition (theorem 1.1 of arXiv 2503.01800, line 1.16; line 1.24 for the fluid) is
   (collisions in a unit length, a) x (time, t)  much smaller than  sqrt(log|log(width of a part / width of the box)|),
both measured in units of the box and of the parts' own pace. Constants are not given in the paper, so these are orders of size."""
from math import log, sqrt, pi, exp
def reach(width, box): L = abs(log(width/box)); return L, log(L), sqrt(log(L))
print("part, box                                    |log(e)|   log of it   reach of a x t")
for name, w, b in [("argon atom 3.4e-10 m, a room of 1 m", 3.4e-10, 1.0), ("part of 1e-31 m, a room of 1 m", 1e-31, 1.0),
                   ("part of 1e-31 m, visible universe 8.8e26 m", 1e-31, 8.8e26), ("part of 1.6e-35 m, visible universe", 1.6e-35, 8.8e26)]:
    print("%-44s %8.1f %10.2f %12.2f" % ((name,) + reach(w, b)))
# what a room of argon really has: free path l = 1/(sqrt2 n pi d^2) at 300 K, 101325 Pa
kT = 1.380649e-23*300; n = 101325/kT; d = 3.606e-10; free = 1/(sqrt(2)*n*pi*d*d)
print("argon in a room: free path %.2e m, so a = %.1e free paths across the room, for one crossing" % (free, 1/free))
for at in (3, 10): print("to allow a x t = %-4g the width over the box has to be below 10^-(%.2e)" % (at, exp(at**2)/log(10)))
print("share of space filled by the gas in the proof: (pi/6) a e, goes to nought. Argon in the room: %.1e" % (n*pi/6*d**3))
for nm, f in [("three contacts each (srs)", None), ("four contacts each (diamond)", pi*sqrt(3)/16), ("cubes", pi/6), ("body-centered", pi*sqrt(3)/8), ("closest packing", pi/(3*sqrt(2)))]:
    if f is None:
        # srs: 8 parts in a cube of side a0, contact distance a0/(2 sqrt2)
        f = 8*(pi/6)*(1/(2*sqrt(2)))**3
    print("touching round parts, %-30s %.4f of space" % (nm, f))
