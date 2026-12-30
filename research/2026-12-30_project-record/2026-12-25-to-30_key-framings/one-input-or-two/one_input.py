# Question 157t, are an electron's half unit of turning and "never two alike" one thing to put in or two: the simple numbers worked again, my own way.
# (1) the sign of a seam's tied pair for any unit, (2) speeds of long waves, unit by unit, and with a label on the end, (3) the least weight of ends that share
# and make pairs along the seam, on Kelvin's endless foam and on foams of my own, (4) numbers by hand, (5) what one corner's flicker gives, (6) a law with a hand,
# (7) a law with a hand whose mirror image is the same law with plus and minus traded.
# Not worked here: that a long wave leaves only two forms (by hand in the README), ends that push on each other, new voxels (../new-voxels-and-flips).
# Usage: python3 -I one_input.py ../matched-handoff ../new-voxels-and-flips      (the foams come from there)
import itertools, math, sys, time
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import Delaunay
t0 = time.time(); J = 1769.0; ME = 8.1871e-14; HBC = 1.054571817e-34 * 299792458.0
def clock(): return f"[{time.time()-t0:.0f} s]"
ns = {}; exec(open(sys.argv[1] + "/handoff_numbers.py").read().split("def foam(n, rng):")[0], ns); throw = ns["throw"]
src = open(sys.argv[2] + "/swap_numbers.py").read(); ns2 = dict(np=np, itertools=itertools, Delaunay=Delaunay); exec("def cut" + src.split("def cut")[1].split("vol = lambda")[0], ns2); cut = ns2["cut"]

def unit(S):
    m = np.arange(S, -S - .5, -1); p = np.diag(np.sqrt([S * (S + 1) - x * (x + 1) for x in m[1:]]), 1).astype(complex)
    return np.array([(p + p.conj().T) / 2, (p - p.conj().T) / 2j, np.diag(m).astype(complex)])

# ------------------------------------------------------------------ (1) signs: the mean of the double turn's trace over all turns (Frobenius and Schur). -1: a tied pair looks upside down from its other end
th = (np.arange(20000) + .5) * math.pi / 20000; w = np.sin(th) ** 2; w /= w.sum()        # turn by 2 th, all axes alike
print("tied pair read from its other end: " + ", ".join(f"S={S:g}: {sum((w * np.cos(4 * m * th)).sum() for m in np.arange(-S, S + 1)):+.3f}" for S in (.5, 1, 1.5, 2)))

# ------------------------------------------------------------------ foams: corners, seams with pull (pairs), step, way
def net(room, seams, far, law):
    a = np.array([s[0] for s in seams]); b = np.array([s[1] for s in seams]); A = np.array([s[2] for s in seams]); n = np.array([s[3] for s in seams]); l = np.array([f[3] for f in far])
    g = .5 * A / np.sqrt(room[a] * room[b]); return a, b, g, n, l
g3 = np.array(list(itertools.product(range(1), repeat=3)), float); bcc = np.concatenate([g3, g3 + .5]) * 2 ** (1 / 3) + .01
room, seams, _, far, _ = cut(bcc, 2 ** (1 / 3)); a, b, g, n, l = net(room, seams, far, "")
UNIT = g.mean(); LONG = l.mean(); assert g.std() < 1e-12 and l.std() < 1e-12
print(f"Kelvin's foam: {len(room)} corners in a box of two voxels, a seam is {LONG:.4f} voxel distances long, all alike")
KELVIN = (room, a, b, g / UNIT, .75 * g / UNIT, n, l)
def own(voxels, rng, law):
    p, L = throw(voxels, rng, .85); room, seams, _, far, _ = cut(p, L); a, b, g, n, l = net(room, seams, far, law); g = g / UNIT
    return (room, a, b, g, .75 * g * (LONG / l if law == "length" else 1), n, l), L
def parts(f, kind, k, T=1.0, plain=0.0):
    """A: price less steps, with the even wave at nought; D: pulls along the seam (three matrices in kind), or plain ones (kind None)"""
    room, a, b, g, t, n, l = f; N = len(room); t = T * t; d = 1 if kind is None else kind.shape[1]; ph = np.exp(1j * (n * l[:, None]) @ np.asarray(k, float))
    pr = np.zeros(N); np.add.at(pr, a, t * np.sqrt(room[b] / room[a])); np.add.at(pr, b, t * np.sqrt(room[a] / room[b]))
    A = np.zeros((N, d, N, d), complex); D = np.zeros_like(A); I = np.eye(d)
    for x, y, G, T_, m, p in zip(a, b, g, t, n, ph):
        A[x, :, y, :] -= T_ * p * I; A[y, :, x, :] -= T_ * np.conj(p) * I
        X = G * I if kind is None else 1j * G * np.einsum("c,cst->st", m, kind) + plain * G * I
        D[x, :, y, :] += p * X; D[y, :, x, :] += np.conj(p) * X.conj().T
    A[np.arange(N), :, np.arange(N), :] += pr[:, None, None] * I
    return A.reshape(N * d, N * d), D.reshape(N * d, N * d)
def apart(A, D): return np.linalg.eigvalsh(np.block([[A, D], [D.conj().T, -A]]))          # ends that never share
def floor(A, D): return min(np.linalg.eigvalsh(A + D)[0], np.linalg.eigvalsh(A - D)[0])  # ends that share: nothing may lie below nought (D is its own mirror here)
K = {S: unit(S) / S for S in (.5, 1.0, 1.5, 2.0)}

# ------------------------------------------------------------------ (2) speeds of long waves
rng = np.random.default_rng(1573); U = np.array([(1, 0, 0), (.36, .48, .8)])
sig = unit(.5) * 2; lab = {"half unit with a second half unit as a label (0 and 1 in all)": np.array([np.kron(s, np.eye(2)) for s in sig]), "half unit with a whole one as a label (1/2 and 3/2)": np.array([np.kron(s, np.eye(3)) for s in sig])}
f1, L1 = own(16, rng, "area")
for name, kind in [(f"S={S:g}", K[S]) for S in K] + list(lab.items()):
    out = []
    for f, e in ((KELVIN, 2e-3), (f1, 1e-3)):
        for u in U:
            E = np.sort(abs(apart(*parts(f, kind, e * u))))[:2 * kind.shape[1]] / e; out.append(E[::2])
    v = np.array(out); c = 4 / 3 * LONG
    print(f"never share, pairs along the seam, {name}: speeds over the fastest " + ", ".join(f"{x:.3f}" for x in v.mean(0) / v.mean(0)[-1]) + f"; the fastest {v[:, -1].min():.4f} to {v[:, -1].max():.4f}, by hand 4/3 of a seam {c:.4f}")

# ------------------------------------------------------------------ (3) ends that share, pairs along the seam: the least weight
cell = 2 * math.pi * np.linalg.inv(2 ** (1 / 3) / 2 * np.array([(-1, 1, 1), (1, -1, 1), (1, 1, -1)])).T
def least(f, kind, T=1.0, many=8):
    fun = lambda k: floor(*parts(f, kind, k, T)); start = sorted((np.array(u) @ cell / many for u in itertools.product(range(many), repeat=3)), key=fun)[:3]
    r = min((minimize(fun, k, method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-11, maxiter=3000)) for k in start), key=lambda r: r.fun)
    k = min((r.x + np.array(q) @ cell for q in itertools.product(range(-3, 4), repeat=3)), key=np.linalg.norm); return -r.fun, 2 * math.pi / np.linalg.norm(k) / LONG
for S in (.5, 1.0, 1.5):
    x, wave = least(KELVIN, K[S]); s, _ = least(KELVIN, K[S], T=20, many=5)
    print(f"shares, pairs along the seam, S={S:g}, Kelvin: at least {x:.4f} pairs = {x*J:,.0f} J = {x*J/ME:.1e} electrons, gives way first at waves of {wave:.2f} seams; steps 20 times as strong: {s*15:.3f} of pull squared over step (by hand 2/3)  {clock()}")
res = {}
for law in ("area", "length"):
    for voxels in (16, 24, 32):
        f, L = own(voxels, rng, law)
        for S in (.5, 1.0, 1.5):
            ks = [np.zeros(3)] + [rng.random(3) * 2 * math.pi / L for _ in range(3)]; res.setdefault((law, S), []).append(max(-floor(*parts(f, K[S], k)) for k in ks))
print("the same on six foams of my own, step by the triangle / over the length: " + "; ".join(f"S={S:g}: {min(res['area', S]):.2f} to {max(res['area', S]):.2f} / {min(res['length', S]):.2f} to {max(res['length', S]):.2f}" for S in (.5, 1.0, 1.5)) + f" pairs  {clock()}")
ev = []
for voxels in (24, 24, 48, 48):
    (room, a, b, g, t, n, l), L = own(voxels, rng, "area"); ev.append(2 * (g * np.sqrt(room[a] * room[b])).sum() / room.sum())
print(f"never share, plain pairs: the even wave weighs at least {2*KELVIN[3].sum()/len(KELVIN[0]):.3f} pairs on Kelvin's foam, {min(ev):.2f} to {max(ev):.2f} on four of my own")

# ------------------------------------------------------------------ (4) by hand
D0 = 4.0; e = ME / J; W = 80.3692e9 * 1.602176634e-19
print(f"a pair by hand: 3/4 of light's beat over a seam {.75*HBC/(3.5e-29*LONG*2**(1/3)/2/(.5*2**(1/3))/((8*3**.5/2+6)/14*2**(1/3))):,.0f} J if 3.5e-29 m is the mean distance across a wall" )
print(f"an electron is {e:.2e} pairs, a W {W:.3e} J = {W/J:.1e} pairs. How far a price of 3 or 7 pairs may be off: electron {e:.1e} ({-math.log10(e/3):.0f} digits), W {(W/J)**2/2/D0:.1e} ({-math.log10((W/J)**2/2/D0/7):.0f}), a charge that shares and is as light as the electron {e*e/2/D0:.1e} ({-math.log10(e*e/2/D0/7):.0f})")
x = math.sqrt(2 * D0 * e); print(f"both prices off by one electron's weight: the kind that shares weighs {x/e:.1e} electrons = {x/e*.51099895e6/1e12:.0f} TeV")

# ------------------------------------------------------------------ (5) one corner's flicker on Kelvin's foam, one kind
many = 8; grid = [(np.array(u) + .5) @ cell / many for u in itertools.product(range(many), repeat=3)]
def flicker(kind, shares, more):
    price = pulls = 0
    for k in grid:
        A, D = parts(KELVIN, kind, k); A = A + more * np.eye(len(A)); O = np.zeros_like(A)
        if not shares:
            v, q = np.linalg.eigh(np.block([[A, D], [D.conj().T, -A]])); P = q[:, v < 0] @ q[:, v < 0].conj().T
            price += np.trace(P @ np.block([[A, O], [O, -A]])).real + np.trace(A).real; pulls += np.trace(P @ np.block([[O, D], [D.conj().T, O]])).real
        else:                                                                               # the vacuum's own sums: M = [[A, D], [D+, A]], its noise is M^(-1/2) made with the sign of the two kinds
            M = np.block([[A, D], [D.conj().T, A]]); Z = np.kron(np.diag([1, -1]), np.eye(len(A))); v, q = np.linalg.eigh(M); r = q * np.sqrt(np.maximum(v, 1e-12)) @ q.conj().T
            vv, qq = np.linalg.eigh(r @ Z @ r); C = np.linalg.solve(r, (qq * abs(vv)) @ qq.conj().T) @ np.linalg.inv(r)   # <x x+> symmetrised, times two
            price += np.trace(C @ np.block([[A, O], [O, A]])).real / 2 - np.trace(A).real; pulls += np.trace(C @ np.block([[O, D], [D.conj().T, O]])).real / 2
    m = len(grid) * len(KELVIN[0]); return price / m, pulls / m
for name, kind, shares, more in (("never shares, half a unit, pairs along the seam", K[.5], False, 0.0), ("shares, no unit, plain pairs", None, True, 4.0), ("never shares, half a unit, plain pairs", "plain", False, 0.0)):
    if isinstance(kind, str):
        p, q = flicker(None, False, more); p, q = 2 * p, 2 * q
    else: p, q = flicker(kind, shares, more)
    print(f"{name}: the price takes {p:.3f} pairs, the pulls give {-q:.3f}, net {-(p+q):.3f} = {p*J:,.0f}, {-q*J:,.0f}, {-(p+q)*J:,.0f} J a corner, {-6*(p+q)*J:,.0f} J a voxel  {clock()}")

# ------------------------------------------------------------------ (6) a law with a hand: plain and along-the-seam pulls a quarter of a cycle apart, never share, half a unit
c = 4 / 3 * LONG
for p in (.1, .3):
    by = 2 * math.pi / (4 * p / c) / LONG; best = []
    for u in U:
        fun = lambda y: abs(apart(*[M + (y[1] * np.eye(len(M)) if i == 0 else 0) for i, M in enumerate(parts(KELVIN, K[.5], y[0] * u, plain=p))])).min()
        r = min((minimize(fun, [s * 4 * p / c, -z], method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-12, maxiter=2000)) for s in (1, -1) for z in (.05, .3)), key=lambda r: r.fun); best.append((r.fun, 2 * math.pi / abs(r.x[0]) / LONG, r.x[1]))
    print(f"a law with a hand, plain part {p}: light at waves of " + ", ".join(f"{x[1]:.1f}" for x in best) + f" seams, by hand {by:.1f} (levels there {max(x[0] for x in best):.0e} pairs, each way with its own price)  {clock()}")

# ------------------------------------------------------------------ (7) a hand in the steps, 1 + i h n.S/S on each seam, read the same from both ends. Never share, pairs along the seam
def twisted(f, kind, k, h):
    room, a, b, g, t, n, l = f; N = len(room); d = kind.shape[1]; ph = np.exp(1j * (n * l[:, None]) @ np.asarray(k, float)); T_ = np.zeros((N, d, N, d), complex)
    for x, y, s, m, p in zip(a, b, t, n, ph):
        X = 1j * h * s * p * np.einsum("c,cst->st", m, kind); T_[x, :, y, :] -= X; T_[y, :, x, :] -= X.conj().T
    return T_.reshape(N * d, N * d)
def levels(kind, k, h, traded, weight=0.0):                     # traded: positrons step with the other hand, so a mirror plus a swap of plus and minus changes nothing
    A, D = parts(KELVIN, kind, k); X = twisted(KELVIN, kind, k, h); A = A + weight * np.eye(len(A)); return np.linalg.eigvalsh(np.block([[A + X, D], [D.conj().T, -(A - X if traded else A + X)]]))
for S in (.5, 1.0, 1.5):
    d = int(2 * S + 1); e = 2e-3; row = []
    for h in (0, .2):
        E = levels(K[S], e * U[1], h, True); E = E[E > 0][:d] / e / c if S == .5 or S == 1.5 else np.sort(abs(E))[:2 * d][::2] / e / c; row.append("/".join(f"{x:.3f}" for x in E))
    print(f"a hand in the steps that a swap of plus and minus undoes, S={S:g}: speeds over 4/3 of a seam without it {row[0]}, with a hand of 0.2 {row[1]} (by hand each |m|/S times 1 + or - 0.150)")
for traded in (True, False):
    w = .02; q = np.linspace(0, .06, 121); E = np.array([(lambda x: x[x > 0][:2])(levels(K[.5], y * U[0], .8, traded, w)) for y in q]); i = E[:, 0].argmin()
    print(f"  half a unit, a hand of 0.8 in the steps, {'positrons with the other hand' if traded else 'positrons with the same hand'}, a weight of {w} pairs: lowest level {E[i, 0]/w:.4f} of the weight at a wave of {'no end' if i == 0 else f'{2*math.pi/q[i]/LONG:.0f} seams'}, so {'at rest' if i == 0 else 'not at rest'}")
print("  plain pulls beside pulls along the seam: seen through a mirror their relative sign turns over, with or without a swap of plus and minus, so both kinds of law allow one of them only (by hand). " + clock())
