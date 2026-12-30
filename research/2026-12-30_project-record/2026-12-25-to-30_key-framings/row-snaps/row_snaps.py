"""Can the electron's row of waves snap into strong and weak steps, and what would stop it? My own short check of the
simulation thread's numbers of December 25, 18:25 Pacific (section 9ZF on the branch). Endless row, my own grid, energies
differenced straight from the filled levels (no formulas for slopes taken over). Energies in beats.

Levels: +-sqrt(sin^2 k + |T(k) - a e^{iq} - b e^{-iq}|^2), two spins, a = c e^x and b = c e^-x, x the lean.
Put in: the wall tie 0.703, the even step c, levels filled to the half, light's top speed."""
import numpy as np
from scipy.optimize import brentq
t = 0.75 * (2 / np.sqrt(3)) / 1.232
A, B = 0.6327, 0.2582
C, LEAN = np.sqrt(A * B), 0.5 * np.log(A / B)
BEAT_J, C0 = 903.3, 299792458.0

def grid(L):
    k = 2 * np.pi * (np.arange(L) + 0.5) / L
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    S = np.sin(kx)**2 + np.sin(ky)**2 + np.sin(kz)**2
    T = t * (3 - np.cos(kx) - np.cos(ky) - np.cos(kz))
    u, n = np.unique(np.round(np.stack([S.ravel(), T.ravel()], 1), 12), axis=0, return_counts=True)
    return u[:, 0], u[:, 1], n / n.sum()
S, T, W = grid(20)
Q = 2 * np.pi * (np.arange(120) + 0.5) / 120

def E(x, c=C, f=1.0, a=None, b=None):
    a = c * np.exp(x) if a is None else a; b = c * np.exp(-x) if b is None else b
    m = f * T[:, None] - a * np.exp(1j * Q) - b * np.exp(-1j * Q)
    return -2 * float(W @ np.sqrt(S[:, None] + abs(m)**2).mean(1))

def E2(x):                                                        # the lean turns over from gap to gap: two places a cell
    a, b = np.array([C * np.exp(x), C * np.exp(-x)]), np.array([C * np.exp(-x), C * np.exp(x)])
    tot = 0.0
    q = 2 * np.pi * (np.arange(60) + 0.5) / 60
    for qq in q:
        # places 0, 1; gap 0 between 0 and 1, gap 1 between 1 and 0 of the next cell
        M = np.zeros((len(T), 2, 2), complex); M[:, 0, 0] = M[:, 1, 1] = T
        M[:, 0, 1] = -a[0] - b[1] * np.exp(-1j * qq)              # left of 0 to right of 1 (gap 0 strong side), and back over gap 1
        M[:, 1, 0] = -b[0] - a[1] * np.exp(1j * qq)
        s = np.linalg.svd(M, compute_uv=False)
        tot += -2 * float(W @ np.sqrt(S[:, None] + s**2).sum(1))
    return tot / len(q) / 2

h = 0.02
def bend(f): return (f(h) - 2 * f(0.0) + f(-h)) / h**2
print("even step %.4f, lean of the steps put in %.4f" % (C, LEAN))
g = -bend(E) / 2; print("filled levels gain %.4f x^2 a gap when all gaps lean alike, %.4f x^2 when the lean turns over from gap to gap" % (g, -bend(E2) / 2))
own = -(E(0, f=1.01) - E(0, f=0.99)) / 0.02 ; own = abs(own); print("they lose %.3f for each unit of ln(own ties)" % own)
# coils that slide: for a bell-shaped tie, contact x exp(-L z^2) with z the shift and L = ln(contact / c), the lean is x = 2 L z.
# Own ties and both steps then fall by the factor exp(-x^2 / 4L), so the hold is (own + 2 c P) / 4L against the gain g
P = -(E(0, c=C * 1.01) - E(0, c=C * 0.99)) / 0.02 / C / 2         # traffic of one step in the even row
print("traffic of one step %.4f; the strongest tie in the net is %.3f" % (P, 3 * t))
print("bell-shaped ties: with that as the tie of two coils face to face the hold is %.2f times the push; it needs %.0f beats, or %.0f if only the arrow counts against the hold"
      % ((1 / (4 * np.log(3 * t / C))) / (g / (own + 2 * P * C)), C * np.exp((own + 2 * P * C) / (4 * g)), C * np.exp(own / (4 * g))))
# a push along the steps, beta times as steep as the tie, that balances the even row
def slope(x, beta, p=1.0, c=C, F=None):
    F = C * P if F is None else F
    d = 1e-4; return -(E(x + d, c) - E(x - d, c)) / (2 * d) - 2 * p * F * np.sinh(beta * x)
crit = brentq(lambda b: slope(1e-2, b), 2.5, 4.5); fit = brentq(lambda b: slope(LEAN, b), 1.5, 4)
mark = np.arccosh(2 * t / (2 * C)); copies = brentq(lambda b: slope(mark, b), 1.5, 4)
print("push balances the levels: the even row gives way under beta %.3f, the steps put in are a rest at %.3f, a second light electron from %.3f down (reach %.3f, %.1f to one)" % (crit, fit, copies, 2 * t, np.exp(2 * mark)))
for b in (3.2, 2.0, 1.8):
    x = brentq(lambda y: slope(y, b), 0.15, 6); print("  beta %.1f: lean %.3f, steps %.3f and %.4f, %.3g to one" % (b, x, C * np.exp(x), C * np.exp(-x), np.exp(2 * x)))
def weight(x, side=15): return 174.1e3 * np.exp(-2 * (side - 1) * x) * (1 - np.exp(-4 * x)) / (1 - np.exp(-2 * (side + 1) * x))
print("electron on 15 a side %.3f MeV; one percent on a hard stop's place: x %.3f and %.3f" % (weight(LEAN), weight(1.01 * LEAN) / weight(LEAN), weight(0.99 * LEAN) / weight(LEAN)))
for nm, kw in (("push's rate", "b"), ("push's strength", "p"), ("even step", "c")):
    r = []
    for s in (1.01, 0.99):
        a = dict(beta=fit); 
        if kw == "b": a["beta"] = fit * s
        if kw == "p": a["p"] = s
        if kw == "c": a["c"] = C * s; a["F"] = C * P
        r.append(weight(brentq(lambda y: slope(y, **a), 0.1, 1.2)) / weight(LEAN))
    print("  one percent on the %s: x %.2f and %.2f" % (nm, r[0], r[1]))
# a core that trembles: one core on a line of points between hard stops, all others in the mean
n = 201; xs = np.linspace(-LEAN, LEAN, n + 2)[1:-1]; dx = xs[1] - xs[0]
def limit():
    d = 0.002
    # what the levels give back for a mean lean: E(a, b) around the even state
    def loop(I):
        c = C
        for _ in range(60):
            gs = -(E(0, c=c * 1.005) - E(0, c=c * 0.995)) / (0.01 * c) / 2                # gain for each unit of a (= of b)
            H = np.diag(1 / (I * dx**2) * np.ones(n)) - np.diag(np.ones(n - 1) / (2 * I * dx**2), 1) - np.diag(np.ones(n - 1) / (2 * I * dx**2), -1) - np.diag(2 * gs * C * np.cosh(xs))
            e, V = np.linalg.eigh(H); lo = V[:, 0]; c2 = C * (lo**2 @ np.cosh(xs))
            if abs(c2 - c) < 1e-9: break
            c = c2
        m = V.T @ (np.sinh(xs) * lo); ans = 2 * float((m[1:]**2 / (e[1:] - e[0])).sum())   # <sinh x> for a push of one on sinh x
        y = d * c; k = -(E(0, a=c + y, b=c - y) - 2 * E(0, a=c, b=c) + E(0, a=c - y, b=c + y)) / y**2   # E = -k y^2 / 2
        return k * C**2 * ans                                                               # push on sinh x is k C * (C <sinh x>)
    return brentq(lambda u: loop(np.exp(u)) - 1, np.log(50), np.log(2e4), xtol=1e-4)
I = np.exp(limit()); print("a core takes a side from an inertia of %.0f hbar^2 over a beat on" % I)
kg = BEAT_J / C0**2
print("as a weight, if a step falls to 1/e over one voxel: %.3g beats, %.3g J, %.2g kg; if 28 places lie along one side: %.3g beats, %.2g kg" % (I, I * BEAT_J, I * kg, I * 56**2, I * 56**2 * kg))
print("a core gives off %.4f beats, %.0f J; a slide costs own ties %.0f J and pays %.0f J" % (E(0) - E(LEAN), (E(0) - E(LEAN)) * BEAT_J, 0.106 * BEAT_J, 0.038 * BEAT_J))
print("a flip's energy, 4.4 J, is %.4f beats; the coat's preference 3.5e-24 beats is %.1e J, heat of %.0f K" % (4.4 / BEAT_J, 3.5e-24 * BEAT_J, 3.5e-24 * BEAT_J / 1.380649e-23))
