"""Laws for a voxel's walls on foams that stand still, for the wl_ scripts (lines Q2520 to Q2536).

A foam is a cut of space with a middle X and a size number w for each voxel (hold/hd_lib.py: walls A, spacings l, rooms V, seams le, triangles ar).
Lengths in s (side of a cube with a voxel's mean room), energies in beats (hbar c / s) for the whole box. Nothing is stepped in time.

Soap(B, a, l, b)   so much for the room, the walls, the seams, and paid back for each voxel, in units of light's noise N on Kelvin's foam
Grip(m, n)         A (p/l^m - q/l^n) on each wall, p and q set so that Kelvin's foam rests at level nought
Room(k)            N (-1 + (v-1)/3 + k (v-1)^2/2) for each voxel's room v
Every law gives its cost and its slopes by places and sizes. light() is light's noise with its slopes."""
import copy
import itertools
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "hold"))
import hd_lib as hd                                                                                           # noqa: E402
import numpy as np                                                                                            # noqa: E402

OUT = os.path.join(HERE, "out")
HBARC = 1.054571817e-34 * 299792458.0
S = 3.5e-29                                                                  # m
BEAT = HBARC / S                                                             # J
LEVEL = 5.25e-10                                                             # J/m^3, measured
MASS = 0.91                                                                  # what light's noise makes one voxel drag along, beats/c^2 (section 9WC)
NEAR = 3 ** .5 / 2 * 2 ** (1 / 3)                                            # way to the nearest neighbor on Kelvin's foam


def images(rng=1):
    rng = (rng,) * 3 if np.isscalar(rng) else rng
    return np.array(sorted(itertools.product(*[range(-r, r + 1) for r in rng]), key=lambda t: sum(map(abs, t))))


def moved(F, dX=0., dw=0., rng=1):
    """the same foam with its middles and sizes shifted a little: who touches whom is kept, all sizes are worked anew"""
    G = copy.copy(F); G.X = F.X + dX; G.w = F.w + dw; sh = images(rng)
    G.P = np.concatenate([G.X + t @ F.L for t in sh]); W = np.tile(G.w, len(sh))
    q = G.P[F.T]; G.D = q[:, 1:] - q[:, :1]
    b = .5 * ((q[:, 1:] ** 2).sum(2) - (q[:, :1] ** 2).sum(2) - W[F.T[:, 1:]] + W[F.T[:, :1]])
    G.y = np.linalg.solve(G.D, b[..., None])[..., 0]
    G.measure()
    return G


def _raw(F, EA, El, EV, Ele, Ear):
    n, P, y = F.n, F.P, F.y; z = np.zeros(F.m); EA = z + EA; El = z + El; gP = np.zeros_like(P); gy = np.zeros_like(y); gw = np.zeros(n)
    if EV is not None:
        Ei, Ej = EV[F.i], EV[F.j]; EA = EA + (Ei * F.hi + Ej * F.hj) / 3; El = El + F.A / 3 * (Ei * F.hj + Ej * F.hi) / F.l
        q = F.A / (6 * F.l) * (Ei - Ej); gw += np.bincount(F.i, q, n) - np.bincount(F.j, q, n)
    gd = El[:, None] * F.u; np.add.at(gP, F.c, gd); np.add.at(gP, F.a, -gd)
    np.add.at(gy, F.pv, .5 * EA[F.pw][:, None] * np.cross(y[F.pn] - y[F.pl], F.u[F.pw]))
    if Ele is not None:
        v = y[F.tv[:, 0]] - y[F.tv[:, 1]]; g = (np.broadcast_to(Ele, F.nt) / np.maximum(F.le, 1e-300))[:, None] * v
        np.add.at(gy, F.tv[:, 0], g); np.add.at(gy, F.tv[:, 1], -g)
    if Ear is not None:
        c = F.cr / (2 * F.ar)[:, None]; f = (np.broadcast_to(Ear, F.nt) / 2)[:, None]
        e1, e2 = P[F.tp[:, 1]] - P[F.tp[:, 0]], P[F.tp[:, 2]] - P[F.tp[:, 0]]; g1, g2 = f * np.cross(e2, c), f * np.cross(c, e1)
        np.add.at(gP, F.tp[:, 1], g1); np.add.at(gP, F.tp[:, 2], g2); np.add.at(gP, F.tp[:, 0], -g1 - g2)
    lam = np.linalg.solve(np.swapaxes(F.D, 1, 2), gy[..., None])[..., 0]; lt = lam.sum(1)
    for b in range(3):
        np.add.at(gP, F.T[:, b + 1], lam[:, b, None] * (P[F.T[:, b + 1]] - y)); np.add.at(gw, F.T[:, b + 1] % n, -.5 * lam[:, b])
    np.add.at(gP, F.T[:, 0], -lt[:, None] * (P[F.T[:, 0]] - y)); np.add.at(gw, F.T[:, 0] % n, .5 * lt)
    return gP, gw


def slopes(F, EA=0., El=0., EV=None, Ele=None, Ear=None, box=False):
    """slopes by places and sizes of an energy that depends on walls A, spacings l, rooms V, seams' lengths le and triangles ar.
    box: also the slope by an even strain of box and places (3 x 3), the size numbers held"""
    gP, gw = _raw(F, EA, El, EV, Ele, Ear); gX = gP.reshape(-1, F.n, 3).sum(0)
    return (gX, gw, F.P.T @ gP) if box else (gX, gw)


def kelvin(k=10):
    """one voxel of Kelvin's foam: walls' area, seams' length, noise, and sums over its walls"""
    X, L = hd.bcc(1); F = hd.Foam(X, np.zeros(2), L)
    return dict(F=F, A=F.A.sum() / 2, le=F.le.sum() / 2, N=F.light(hd.grid(k, L)) / 2)


KEL = kelvin()
N0, A1, L1 = KEL['N'], KEL['A'], KEL['le']


class Soap:
    def __init__(s, B=0., a=0., l=0., b=0.): s.B, s.a, s.l, s.b = B, a, l, b
    def cost(s, F): return N0 * (s.B * F.V.sum() + s.a * F.A.sum() / A1 + s.l * F.le.sum() / L1 - s.b * F.n)
    def grad(s, F): return slopes(F, EA=N0 * s.a / A1, EV=np.full(F.n, N0 * s.B), Ele=N0 * s.l / L1)


def grip_numbers(m, n, N=None, F=None):
    """p and q so that the foam F (Kelvin's) of unit rooms rests at level nought against the noise N a voxel"""
    F = KEL['F'] if F is None else F; N = N0 if N is None else N
    Sm, Sn = (F.A * F.l ** -m).sum() / F.n, (F.A * F.l ** -n).sum() / F.n
    # p Sm - q Sn = -N and (2 - m) p Sm - (2 - n) q Sn = N
    P, Q = np.linalg.solve([[1., -1.], [2. - m, n - 2.]], [-N, N])
    return P / Sm, Q / Sn


class Grip:
    def __init__(s, m, n, N=None, F=None): s.m, s.n = m, n; s.p, s.q = grip_numbers(m, n, N, F); s.S = (m - 3) * (n - 3)
    def sig(s, l): return s.p * l ** -s.m - s.q * l ** -s.n
    def dsig(s, l): return (-s.m * s.p * l ** -s.m + s.n * s.q * l ** -s.n) / l
    def cost(s, F): return (F.A * s.sig(F.l)).sum()
    def grad(s, F): return slopes(F, EA=s.sig(F.l), El=F.A * s.dsig(F.l))


def tether_numbers(k, N=None, F=None):
    """sigma(l) = c0 + c1 l + c2 l^2 with c2 = k N / (2 A1): a wall that is a spring with one favorite length and never lets go; rest at level nought on Kelvin's foam"""
    F = KEL['F'] if F is None else F; N = N0 if N is None else N; m = [(F.A * F.l ** j).sum() / F.n for j in (0, 1, 2)]; c2 = k * N / (2 * A1)
    # c0 m0 + c1 m1 + c2 m2 = -N;  2 c0 m0 + 3 c1 m1 + 4 c2 m2 = N
    c0, c1 = np.linalg.solve([[m[0], m[1]], [2 * m[0], 3 * m[1]]], [-N - c2 * m[2], N - 4 * c2 * m[2]]); return c0, c1, c2


class Tether:
    def __init__(s, k, N=None, F=None): s.k = k; s.c = tether_numbers(k, N, F); s.S = 12 + k * (KEL['F'].A * KEL['F'].l ** 2).sum() / 2 / A1
    def sig(s, l): return s.c[0] + s.c[1] * l + s.c[2] * l * l
    def dsig(s, l): return s.c[1] + 2 * s.c[2] * l
    def cost(s, F): return (F.A * s.sig(F.l)).sum()
    def parts(s, F): return dict(EA=s.sig(F.l), El=F.A * s.dsig(F.l))
    def grad(s, F): return slopes(F, **s.parts(F))


class Room:
    def __init__(s, k): s.k = k
    def cost(s, F): v = F.V - 1; return N0 * (-1 + v / 3 + s.k * v * v / 2).sum()
    def grad(s, F): return slopes(F, EV=N0 * (1 / 3 + s.k * (F.V - 1)))


def light(F, ks, grad=False, whole=False):
    if whole: return F.lightw(ks, grad=grad)
    return F.light(ks, grad=grad)


def column(F, fun, voxel=0, h=1e-4, rng=1):
    """second slopes with voxel's four numbers (x, y, z, w): array (n, 4, 4), first the other voxel, then its number, then this voxel's number"""
    H = np.zeros((F.n, 4, 4))
    for a in range(4):
        g = []
        for t in (h, -h):
            dX = np.zeros((F.n, 3)); dw = np.zeros(F.n)
            if a < 3: dX[voxel, a] = t
            else: dw[voxel] = t
            G = moved(F, dX, dw, rng); gX, gw = fun(G); g.append(np.c_[gX, gw])
        H[:, :, a] = (g[0] - g[1]) / (2 * h)
    return H


def stray(K): return np.sqrt(1.5 / np.sqrt(K * MASS)) / NEAR


def say(out, *t):
    line = ' '.join(str(x) for x in t); out.append(line); print(line, flush=True)


def keep(out, name):
    with open(os.path.join(OUT, name), 'w') as f: f.write('\n'.join(out) + '\n')


def noise(F, ks, whole=True, tol=1e-9, it=300, z0=None):
    """light's noise with its slopes by ln C of each wall and by K of each seam. whole: lines come whole, as in hd_lib.lightw (the best Gaussian state); else springs.
    returns the noise of the box, dE/dC, dE/dK and the shaking of each ring"""
    C = np.maximum(F.A / F.l, 1e-10); q = len(ks); B = F.curls(ks) / np.sqrt(C); Bh = np.swapaxes(B.conj(), 1, 2); g = 4 * np.pi * hd.ALPHA
    z = np.zeros(F.nt) if (z0 is None or len(z0) != F.nt) else z0.copy(); E0 = None
    for n in range(it if whole else 1):
        w2, U = np.linalg.eigh(Bh @ ((F.K * np.exp(-z / 2))[None, :, None] * B)); ok = F.real(w2); w = np.sqrt(np.where(ok, np.maximum(w2, 1e-16 * w2[:, -1:]), 1.))
        kin = .25 * np.einsum('qcn,qn->c', abs(U) ** 2, ok * w) / q; Y = np.einsum('qtn,qn->t', abs(B @ U) ** 2, ok / (2 * w)) / q
        if not whole: return 2 * kin.sum(), -kin / C, .5 * Y, g * Y
        th = g * Y; E = kin.sum() + (F.K / g * (1 - np.exp(-th / 2))).sum(); z = np.minimum(th, hd.CAP) if n <= 3 else .5 * z + .5 * np.minimum(th, hd.CAP)
        if E0 is not None and abs(E - E0) < tol: break
        E0 = E
    return E, -kin / C, (1 - np.exp(-th / 2)) / g, z


# ---------------------------------------------------------------- light's noise at one stroke, for settling foams with small walls (as in holdtime/ht_lib.py)
def _one_wall(M=220):
    """n^2/2 + x (1 - cos): the lowest level less that of the plain spring, as a spline in ln x"""
    from scipy.interpolate import CubicSpline
    from scipy.linalg import eigvalsh_tridiagonal
    n = np.arange(-M, M + 1); x = np.exp(np.linspace(np.log(1e-5), np.log(1e6), 301))
    low = [eigvalsh_tridiagonal(.5 * n ** 2 + q, np.full(2 * M, -.5 * q), select='i', select_range=(0, 0))[0] for q in x]
    return CubicSpline(np.log(x), np.array(low) - .5 * np.sqrt(x))


_W = None


def noise_quick(F, k):
    """springs for all waves, and each wall's own level put right for whole lines; one wave number. returns the noise and dE/dC, dE/dK"""
    global _W
    if _W is None: _W = _one_wall()
    C = np.maximum(F.A / F.l, 1e-12); K = np.maximum(F.K, 1e-12); g = 4 * np.pi * hd.ALPHA; B = F.curls(np.atleast_2d(k))[0] / np.sqrt(C)
    w2, U = np.linalg.eigh(B.conj().T @ (K[:, None] * B)); ok = np.arange(F.m) >= F.n; w = np.sqrt(np.where(ok, np.maximum(w2, 1e-16 * w2[-1]), 1.))
    E = .5 * w[ok].sum(); dK = .25 * (abs(B @ U) ** 2 * (ok / w)).sum(1); dC = -.25 * (abs(U) ** 2 * (ok * w)).sum(1) / C
    EJ = np.zeros(F.m); np.add.at(EJ, F.tc.ravel(), np.repeat(K, 3)); EJ = EJ / g; EC = g / C; x = EJ / EC; u = np.log(np.clip(x, 1e-5, 1e6)); few = x < 1e-5
    h = np.where(few, x - x * x - .5 * np.sqrt(x), _W(u)); dh = np.where(few, x - 2 * x * x - .25 * np.sqrt(x), _W(u, 1))
    E += (EC * h).sum(); byJ = EC * dh / EJ / g; dC = dC - EC * (h - dh) / C; dK = dK + byJ[F.tc].sum(1)
    return E, dC, dK
