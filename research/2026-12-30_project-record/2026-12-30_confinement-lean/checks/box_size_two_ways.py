"""How big is the box that passes the leak test?  Two routes to the same number.

boxDefect(L) = 1 - Z(2L,(2L)^3) / Z(L,(2L)^3)^2 = 1 - Tr r^2, r the state of a box 2L wide at temperature 1/L.

Route A  measured pressure of hot glue: arXiv 1204.6184, table 1, T/Tc = 0.70, 0.74, 0.78.
         -log(1-D) = 16 p(T) - p(T/2) with p = pressure / T^4, for a box so big that only volume counts.
Route B  no pressure at all: a gas of the measured glueballs (arXiv 2007.06422, table 17, masses in units of
         sqrt(sigma)), with the box's own allowed momenta 2 pi n / 2L, plus color lines that wind once
         round the box (Nambu-Goto string energies, no more than the first two sounds of the string).
Both are evidence from simulations.  Neither is a proof.
Units: 1/sqrt(sigma).  sqrt(sigma) = 440 to 485 MeV, that is 0.448 to 0.407 fm.
"""
import math
from itertools import product

# --- route A
T = [0.70, 0.74, 0.78]; P = [0.0015, 0.0023, 0.0033]
n = 3; x = [1/t for t in T]; y = [math.log(p) for p in P]
xm = sum(x)/n; ym = sum(y)/n
b = sum((u-xm)*(v-ym) for u, v in zip(x, y))/sum((u-xm)**2 for u in x); a = ym - b*xm
phat = lambda t: math.exp(a + b/t)
D_A = lambda t: 1 - math.exp(-(16*phat(t) - phat(t/2)))
def solve(f, target, lo, hi):          # f decreasing on [lo,hi]
    for _ in range(80):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if f(mid) > target else (lo, mid)
    return (lo+hi)/2
TC = 0.6462                             # Tc / sqrt(sigma) for SU(3), hep-lat/0502003 (from memory, a lead)
LA = {d: 1/(TC*solve(lambda u: D_A(1/u), d, 1.0, 3.0)**-1) for d in (0.02, 0.01)}
print("table row 0.70 Tc itself, no fit: D = %.4f" % (1-math.exp(-16*0.0015)))
for d in LA: print("route A  D = %.0f%%  T/Tc = %.3f  L sqrt(sigma) = %.2f" % (100*d, 1/(LA[d]*TC), LA[d]))

# --- route B
GLUE = [(3.405,1),(5.855,1),(4.894,5),(6.788,5),(5.276,1),(7.29,1),(6.32,5),(8.18,5),(6.065,3),(7.82,3),
        (7.71,7),(7.60,9),(7.27,7),(8.48,3),(8.08,5),(8.31,3),(8.74,5),(9.02,9)]
def shells(kmax):
    c = {}
    for k in product(range(-kmax, kmax+1), repeat=3):
        s = sum(i*i for i in k); c[s] = c.get(s, 0)+1
    return sorted(c.items())
S3 = [s for s in shells(14) if s[0] <= 14*14]
def shells2(kmax):
    c = {}
    for k in product(range(-kmax, kmax+1), repeat=2):
        s = sum(i*i for i in k); c[s] = c.get(s, 0)+1
    return sorted(c.items())
S2 = [s for s in shells2(14) if s[0] <= 14*14]
def logZ(beta, box, winding=True):
    q = (2*math.pi/box)**2; tot = 0.0
    for m, g in GLUE:
        for s, c in S3:
            e = math.sqrt(m*m + q*s); w = math.exp(-beta*e)
            if w < 1e-14: break
            tot -= g*c*math.log1p(-w)
    if winding:                          # 3 directions, two senses (color line and its return)
        for N, deg in ((0, 1), (2, 4)):  # ground state; lowest zero-momentum sound pair, 2 x 2 ways
            e2 = box**2 + 8*math.pi*(N/2 - 1/12.0)
            if e2 <= 0: continue
            for s, c in S2:
                w = math.exp(-beta*math.sqrt(e2 + q*s))
                if w < 1e-14: break
                tot -= 6*deg*c*math.log1p(-w)
    return tot
def D_B(L, winding=True):
    return 1 - math.exp(logZ(2*L, 2*L, winding) - 2*logZ(L, 2*L, winding))
for w in (False, True):
    for d in (0.02, 0.01):
        L = solve(lambda u: D_B(u, w), d, 1.5, 5.0)
        print("route B  D = %.0f%%  winding lines %-3s  T/Tc = %.3f  L sqrt(sigma) = %.2f" % (100*d, "in" if w else "out", 1/(L*TC), L))
print()
for name, LL in (("A 2%", LA[0.02]), ("A 1%", LA[0.01]), ("B 2%", solve(D_B, .02, 1.5, 5)), ("B 1%", solve(D_B, .01, 1.5, 5))):
    print("%s  box width 2L = %.2f to %.2f fm" % (name, 2*LL*0.407, 2*LL*0.448), end="   ")
    print("floor on the pull, log 12/(64 L)^2 / sigma = %.2e, against sigma at 440 MeV (157,000 N): %.0f N" %
          (math.log(12)/(64*LL)**2, 157000*math.log(12)/(64*LL)**2))
