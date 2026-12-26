"""Foams whose cells may have unlike rooms, their filled waves, and the slopes of the energies by formula.

Lengths in s (side of a cube with a voxel's mean room), energies in beats (hbar c / s). Nets that stand still; nothing is stepped in time.
A cell is the room that is nearest to its middle by (distance squared - w); w is a free number for each voxel that sets its room.
Energies are for ONE kind of wave and for the whole box:
  light    a light-like wave: capacitor A/l on each wall, coil (area of the triangle)/(length of the seam) round each seam; springs
  lightw   the same with whole lines on each wall (compact phases), in the best Gaussian state
  plain    a plain wave: capacitor on each voxel by its room, A/l between
  sea      an electron-like wave, two halves with a hop by area and a tie (kind 'A' by area, 'G' by area over gap); row=(a, b) for one place of a row

Mended 2026-12-26, after the independent check of section 9DU: light used to leave out every wave slower than a cut-off, to be rid of the ones that shake nothing
(one for each voxel). In a voxel with very small walls the cut-off also threw out real waves of loops that shake very hard, with their energy, so that 33 of the 97
states of hd_shrink.py came out too low. Now just the lowest n of the m waves are left out, n the count of voxels, and a loop is softened by e^-20 at the most.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import itertools
import numpy as np
from scipy.spatial import ConvexHull

SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
ROW = (.6327, .2582)            # the trial's two steps (section 9UC)
TIE = {'A': .812, 'G': .703}    # the trial's ties by area and by area over gap
ALPHA = 1 / 137.036
CAP = 40.                       # a loop's shaking counts up to here where it softens its coil


def bcc(m, f=1.):
    """Kelvin's foam: m^3 cubes with two voxels each, one unit of room a voxel; f presses (f<1) or draws (f>1) it along z at a fixed room."""
    a = 2 ** (1 / 3)
    m = (m, m, m) if np.isscalar(m) else m
    g = [np.array(x, float) for x in itertools.product(*map(range, m))]
    D = np.array([a / np.sqrt(f), a / np.sqrt(f), a * f])
    return np.array([p + o for p in g for o in (np.zeros(3), np.full(3, .5))]) * D, np.diag(np.array(m) * D)


def abc(f=1.):
    """Kelvin's lattice standing on a corner of its cube (threefold axis along z), one voxel to a box, pressed or drawn along that axis at a fixed room"""
    b0 = 2 ** (1 / 3) * np.sqrt(2); d0 = 1 / (np.sqrt(3) / 2 * b0 ** 2); b, d = b0 / np.sqrt(f), d0 * f
    return np.zeros((1, 3)), np.array([[b, 0, 0], [b / 2, b * np.sqrt(3) / 2, 0], [b / 2, b / (2 * np.sqrt(3)), d]])


def dart(n, dmin, seed):
    """voxels as they fell: thrown at random, no two nearer than dmin"""
    r = np.random.default_rng(seed); L = n ** (1 / 3); P = np.empty((0, 3))
    while len(P) < n:
        x = r.random(3) * L; d = P - x; d -= L * np.round(d / L)
        if len(P) == 0 or np.linalg.norm(d, axis=1).min() > dmin:
            P = np.vstack([P, x])
    return P, np.eye(3) * L


class Foam:
    def __init__(s, X, w, L, rng=1):
        n = len(X); s.n = n; s.X = np.asarray(X, float); s.w = np.asarray(w, float); s.L = np.asarray(L, float)
        rng = (rng,) * 3 if np.isscalar(rng) else rng
        sh = np.array(sorted(itertools.product(*[range(-r, r + 1) for r in rng]), key=lambda t: sum(map(abs, t))))
        P = np.concatenate([s.X + t @ s.L for t in sh]); W = np.tile(s.w, len(sh)); s.P = P
        o = s.X.mean(0)
        H = ConvexHull(np.c_[P - o, ((P - o) ** 2).sum(1) - W], qhull_options='Qt')
        T = np.sort(H.simplices[H.equations[:, 3] < -1e-12], 1); T = T[(T < n).any(1)]
        q = P[T]; D = q[:, 1:] - q[:, :1]
        b = .5 * ((q[:, 1:] ** 2).sum(2) - (q[:, :1] ** 2).sum(2) - W[T[:, 1:]] + W[T[:, :1]])
        y = np.linalg.solve(D, b[..., None])[..., 0]
        s.T, s.D, s.y = T, D, y
        ed, tri = {}, {}
        for k, v in enumerate(T.tolist()):
            for e in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)):
                if v[e[0]] < n:
                    ed.setdefault((v[e[0]], v[e[1]]), []).append(k)
            for f in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
                if v[f[0]] < n:
                    tri.setdefault((v[f[0]], v[f[1]], v[f[2]]), []).append(k)
        key = {}; wa = []; loops = []
        for (a, c), ts in ed.items():
            i, j = a % n, c % n; t = tuple((sh[c // n] - sh[a // n]).tolist())
            if (i, j, t) in key or (j, i, (-t[0], -t[1], -t[2])) in key or len(ts) < 3:
                continue
            u = P[c] - P[a]; l = np.sqrt(u @ u); u = u / l; r = y[ts] - y[ts].mean(0)
            e1 = np.cross(u, (.3, .5, .81)); e1 /= np.sqrt(e1 @ e1); e2 = np.cross(u, e1)
            ts = np.array(ts)[np.argsort(np.arctan2(r @ e2, r @ e1))]
            key[(i, j, t)] = len(wa); wa.append((i, j, a, c, t)); loops.append(ts)
        s.m = len(wa)
        s.i, s.j, s.a, s.c = (np.array([x[k] for x in wa]) for k in range(4)); s.t = np.array([x[4] for x in wa])
        # polygons as flat lists: vertex, next, last, wall
        s.pv = np.concatenate(loops); s.pn = np.concatenate([np.roll(q, -1) for q in loops]); s.pl = np.concatenate([np.roll(q, 1) for q in loops])
        s.pw = np.repeat(np.arange(s.m), [len(q) for q in loops])
        s.sides = np.array([len(q) for q in loops])
        seen = set(); B = []; bk = []
        for f, ts in tri.items():
            if len(ts) != 2:
                continue
            b3 = [(p % n, sh[p // n]) for p in f]
            best = min(tuple(sorted((i, tuple((t - t0).tolist())) for i, t in b3)) for _, t0 in b3)
            if best in seen:
                continue
            seen.add(best); bk.append(best); loop = []
            for a in range(3):
                (i, ti), (j, tj) = b3[a], b3[(a + 1) % 3]; t = tuple((tj - ti).tolist())
                if (i, j, t) in key: loop.append((key[(i, j, t)], 1, ti))
                else: loop.append((key[(j, i, (-t[0], -t[1], -t[2]))], -1, tj))
            B.append((loop, f, ts))
        s.nt = len(B); s.bk = bk
        s.tc = np.array([[a[0] for a in b[0]] for b in B]); s.tg = np.array([[a[1] for a in b[0]] for b in B]); s.tt = np.array([[a[2] for a in b[0]] for b in B])
        s.tp = np.array([b[1] for b in B]); s.tv = np.array([b[2] for b in B])
        s.measure()

    def measure(s):
        d = s.P[s.c] - s.P[s.a]; s.l = np.linalg.norm(d, axis=1); s.u = d / s.l[:, None]
        y = s.y; cr = np.cross(y[s.pv], y[s.pn]); s.A = .5 * np.bincount(s.pw, (cr * s.u[s.pw]).sum(1), s.m)
        s.hi = (s.l ** 2 + s.w[s.i] - s.w[s.j]) / (2 * s.l); s.hj = s.l - s.hi
        s.V = (np.bincount(s.i, s.A * s.hi, s.n) + np.bincount(s.j, s.A * s.hj, s.n)) / 3
        s.le = np.linalg.norm(y[s.tv[:, 0]] - y[s.tv[:, 1]], axis=1)
        e1, e2 = s.P[s.tp[:, 1]] - s.P[s.tp[:, 0]], s.P[s.tp[:, 2]] - s.P[s.tp[:, 0]]
        s.cr = np.cross(e1, e2); s.ar = .5 * np.linalg.norm(s.cr, axis=1); s.K = s.le / s.ar
        assert abs(s.V.sum() - abs(np.linalg.det(s.L))) < 1e-7 * s.n, (s.V.sum(), abs(np.linalg.det(s.L)))
        assert s.nt == 2 * (s.m - (s.V > 0).sum()), (s.nt, s.m, s.n)

    # ---- slopes of any energy that depends on wall area A, distance l, direction u, room V and coil K
    def pull(s, EA=0, El=0, Eu=None, EV=None, EK=None):
        n, P, y = s.n, s.P, s.y; z = np.zeros(s.m)
        EA = z + EA; El = z + El; gP = np.zeros_like(P); gy = np.zeros_like(y); gw = np.zeros(n)
        if EV is not None:
            Ei, Ej = EV[s.i], EV[s.j]
            EA = EA + (Ei * s.hi + Ej * s.hj) / 3; El = El + s.A / 3 * (Ei * s.hj + Ej * s.hi) / s.l
            q = s.A / (6 * s.l) * (Ei - Ej); gw += np.bincount(s.i, q, n) - np.bincount(s.j, q, n)
        gd = El[:, None] * s.u
        if Eu is not None:
            gd = gd + (Eu - (Eu * s.u).sum(1)[:, None] * s.u) / s.l[:, None]
        np.add.at(gP, s.c, gd); np.add.at(gP, s.a, -gd)
        np.add.at(gy, s.pv, .5 * EA[s.pw][:, None] * np.cross(y[s.pn] - y[s.pl], s.u[s.pw]))
        if EK is not None:
            v = y[s.tv[:, 0]] - y[s.tv[:, 1]]; g = (EK / s.ar / np.maximum(s.le, 1e-300))[:, None] * v
            np.add.at(gy, s.tv[:, 0], g); np.add.at(gy, s.tv[:, 1], -g)
            c = s.cr / (2 * s.ar)[:, None]; f = (-EK * s.le / s.ar ** 2 / 2)[:, None]
            e1, e2 = P[s.tp[:, 1]] - P[s.tp[:, 0]], P[s.tp[:, 2]] - P[s.tp[:, 0]]
            g1, g2 = f * np.cross(e2, c), f * np.cross(c, e1)
            np.add.at(gP, s.tp[:, 1], g1); np.add.at(gP, s.tp[:, 2], g2); np.add.at(gP, s.tp[:, 0], -g1 - g2)
        lam = np.linalg.solve(np.swapaxes(s.D, 1, 2), gy[..., None])[..., 0]; lt = lam.sum(1)
        for b in range(3):
            np.add.at(gP, s.T[:, b + 1], lam[:, b, None] * (P[s.T[:, b + 1]] - y))
            np.add.at(gw, s.T[:, b + 1] % n, -.5 * lam[:, b])
        np.add.at(gP, s.T[:, 0], -lt[:, None] * (P[s.T[:, 0]] - y)); np.add.at(gw, s.T[:, 0] % n, .5 * lt)
        gX = gP.reshape(-1, n, 3).sum(0)
        return gX, gw

    def ph(s, k): return np.exp(1j * (s.t @ s.L) @ k)

    def curl(s, k):
        B = np.zeros((s.nt, s.m), complex)
        np.add.at(B, (np.arange(s.nt)[:, None], s.tc), s.tg * np.exp(1j * (s.tt @ s.L) @ k))
        return B

    def curls(s, ks):
        ph = np.exp(1j * np.einsum('tax,qx->qta', s.tt @ s.L, ks)); q = len(ks)
        B = np.zeros((q, s.nt, s.m), complex)
        np.add.at(B, (np.arange(q)[:, None, None], np.arange(s.nt)[None, :, None], s.tc[None]), s.tg[None] * ph)
        return B

    def real(s, w2):
        """which waves shake something: all but the lowest n, for they come in rising order and each voxel has one that shakes nothing (wave numbers off the center)"""
        return np.broadcast_to(np.arange(s.m) >= (s.V > 0).sum(), w2.shape)

    def light(s, ks, m0=0., grad=False, full=False):
        C = s.A / s.l; B = s.curls(ks) / np.sqrt(C); q = len(ks)
        w2, U = np.linalg.eigh(np.swapaxes(B.conj(), 1, 2) @ (s.K[None, :, None] * B)); ok = s.real(w2); w2 = np.where(ok, np.maximum(w2, 1e-15 * w2[:, -1:]), 0.)
        O = np.sqrt(w2 + m0 ** 2); E = .5 * O[ok].sum() / q
        if full: return E, np.sqrt(w2)
        if not grad: return E
        f = np.where(ok, 1 / (4 * np.where(ok, O, 1)), 0.); Y = B @ U
        EK = np.einsum('qtn,qn->t', abs(Y) ** 2, f) / q; EC = -np.einsum('qcn,qn->c', abs(U) ** 2, w2 * f) / C / q
        return E, s.pull(EC / s.l, -EC * s.A / s.l ** 2, EK=EK)

    def lightw(s, ks, al=ALPHA, it=400, tol=1e-10, grad=False, full=False, z0=None):
        """whole lines: E = 1/4 sum w + sum K/g (1 - exp(-<th^2>/2)), the coil's stiffness lowered by exp(-<th^2>/2), solved to itself"""
        g = 4 * np.pi * al; C = s.A / s.l; q = len(ks); B = s.curls(ks) / np.sqrt(C); Bh = np.swapaxes(B.conj(), 1, 2)
        z = np.zeros(s.nt) if z0 is None else z0.copy(); E0 = None
        for n in range(it):
            Ke = s.K * np.exp(-z / 2); w2, U = np.linalg.eigh(Bh @ (Ke[None, :, None] * B)); ok = s.real(w2)
            w = np.sqrt(np.where(ok, np.maximum(w2, 1e-16 * w2[:, -1:]), 1.)); Y = abs(B @ U) ** 2
            th = g * np.einsum('qtn,qn->t', Y, ok / (2 * w)) / q; kin = .25 * np.einsum('qcn,qn->c', abs(U) ** 2, ok * w) / q
            E = kin.sum() + (s.K / g * (1 - np.exp(-th / 2))).sum()
            z = np.minimum(th, CAP) if n <= 3 else .5 * z + .5 * np.minimum(th, CAP)
            if E0 is not None and abs(E - E0) < tol: break
            E0 = E
        if full: return E, th, n
        if not grad: return E
        EC = -kin / C
        return E, s.pull(EC / s.l, -EC * s.A / s.l ** 2, EK=(1 - np.exp(-th / 2)) / g)

    def lightbest(s, ks, al=ALPHA, tol=1e-7, it=150, starts=(0., 1., 4.), grad=False):
        """whole lines from several starts (every loop quiet, or loops shaking by a multiple of what springs would give); the lowest is kept"""
        g = 4 * np.pi * al; C = s.A / s.l; B = s.curls(ks) / np.sqrt(C); w2, U = np.linalg.eigh(np.swapaxes(B.conj(), 1, 2) @ (s.K[None, :, None] * B))
        ok = s.real(w2); w = np.sqrt(np.where(ok, np.maximum(w2, 1e-15 * w2[:, -1:]), 1.)); th = g * np.einsum('qtn,qn->t', abs(B @ U) ** 2, ok / (2 * w)) / len(ks)
        r = [s.lightw(ks, al=al, tol=tol, it=it, full=True, z0=np.minimum(f * th, CAP)) for f in starts]
        b = min(r, key=lambda x: x[0])
        return s.lightw(ks, al=al, tol=tol, it=it, grad=True, z0=np.minimum(b[1], CAP)) if grad else b[0]

    def plain(s, ks, m0=0., grad=False):
        C = s.A / s.l; V = s.V; i, j = s.i, s.j; p = 1 / np.sqrt(V[i] * V[j]); E = 0; EC = np.zeros(s.m); EV = np.zeros(s.n)
        for k in ks:
            ph = s.ph(k); W = np.zeros((s.n, s.n), complex); f = -C * p * ph
            np.add.at(W, (i, j), f); np.add.at(W, (j, i), f.conj()); np.add.at(W, (i, i), C / V[i]); np.add.at(W, (j, j), C / V[j])
            w2, U = np.linalg.eigh(W); O = np.sqrt(np.maximum(w2, 0) + m0 ** 2); E += .5 * O.sum()
            if grad:
                R = (U / (4 * np.maximum(O, 1e-9))) @ U.conj().T; dg = R.diagonal().real; x = -2 * p * (R[j, i] * ph).real
                EC += x + dg[i] / V[i] + dg[j] / V[j]
                EV -= np.bincount(i, C * (x / (2 * V[i]) + dg[i] / V[i] ** 2), s.n) + np.bincount(j, C * (x / (2 * V[j]) + dg[j] / V[j] ** 2), s.n)
        q = len(ks)
        if not grad: return E / q
        return E / q, s.pull(EC / q / s.l, -EC / q * s.A / s.l ** 2, EV=EV / q)

    def mat(s, k, kind, r):
        """the electron-like wave: M = hop + i tie, levels are +- its singular values"""
        i, j = s.i, s.j; p = 1 / np.sqrt(s.V[i] * s.V[j]); ph = s.ph(k); g = .5 * r * s.A * (1 / s.l if kind == 'G' else 1.)
        M = np.zeros((s.n, 2, s.n, 2), complex); us = np.einsum('ca,ast->cst', s.u, SIG); o = np.eye(2)
        x = (-.5j * s.A * p * ph)[:, None, None] * us; y = (-1j * g * p * ph)[:, None, None] * o
        np.add.at(M, (i, slice(None), j), x + y)
        np.add.at(M, (j, slice(None), i), np.conj(np.swapaxes(x, 1, 2)) + (-1j * g * p * ph.conj())[:, None, None] * o)
        on = np.bincount(i, g / s.V[i], s.n) + np.bincount(j, g / s.V[j], s.n)
        for a in range(2): M[np.arange(s.n), a, np.arange(s.n), a] += 1j * on
        return M.reshape(2 * s.n, 2 * s.n)

    def sea(s, ks, kind='A', r=None, row=None, nq=6, grad=False):
        r = TIE[kind] if r is None else r; n = s.n; i, j = s.i, s.j; V = s.V; E = 0
        EA = np.zeros(s.m); Eg = np.zeros(s.m); Eu = np.zeros((s.m, 3)); EV = np.zeros(n)
        g = .5 * r * s.A * (1 / s.l if kind == 'G' else 1.); p = 1 / np.sqrt(V[i] * V[j]); q = len(ks)
        if not grad:
            M = np.array([s.mat(k, kind, r) for k in ks])
            if row is None: return -np.linalg.svd(M, compute_uv=False).sum() / q
            a, b = row; o = 1j * (a + b) * np.eye(2 * n)
            return sum(-np.sqrt(np.linalg.svd(M - np.cos(x) * o, compute_uv=False) ** 2 + ((a - b) * np.sin(x)) ** 2).sum() for x in (np.arange(nq) + .5) * np.pi / nq) / nq / q
        for k in ks:
            M = s.mat(k, kind, r); W = 0
            if row is None:
                u, sv, vh = np.linalg.svd(M); E -= sv.sum(); W = -(u @ vh)
            else:
                a, b = row
                for x in (np.arange(nq) + .5) * np.pi / nq:
                    u, sv, vh = np.linalg.svd(M - 1j * (a + b) * np.cos(x) * np.eye(2 * n)); e = np.sqrt(sv ** 2 + ((a - b) * np.sin(x)) ** 2)
                    E -= e.sum() / nq; W = W - (u * (sv / e / nq)) @ vh
            if grad:
                W = W.reshape(n, 2, n, 2).conj(); ph = s.ph(k); Wij = W[i, :, j, :]; Wji = W[j, :, i, :]
                h = (np.einsum('cst,ast->ca', Wij, SIG) * (-.5j * ph)[:, None] + np.einsum('cst,ast->ca', Wji, SIG) * (.5j * ph.conj())[:, None]).real
                b1 = ((Wij[:, 0, 0] + Wij[:, 1, 1]) * (-1j * ph) + (Wji[:, 0, 0] + Wji[:, 1, 1]) * (-1j * ph.conj())).real * p
                d = (1j * (W[np.arange(n), 0, np.arange(n), 0] + W[np.arange(n), 1, np.arange(n), 1])).real
                hu = p * (h * s.u).sum(1); EA += hu; Eu += (p * s.A)[:, None] * h; Eg += b1 + d[i] / V[i] + d[j] / V[j]
                x = s.A * hu + g * b1
                EV -= np.bincount(i, x / (2 * V[i]) + g * d[i] / V[i] ** 2, n) + np.bincount(j, x / (2 * V[j]) + g * d[j] / V[j] ** 2, n)
        if not grad: return E / q
        c = .5 * r / (s.l if kind == 'G' else 1.); EA = EA + Eg * c; El = -Eg * g / s.l if kind == 'G' else 0 * EA
        return E / q, s.pull(EA / q, El / q, Eu / q, EV / q)

    def dV(s):
        """slopes of the rooms: (n, n, 3) by middles and (n, n) by w"""
        a = np.zeros((s.n, s.n, 3)); b = np.zeros((s.n, s.n))
        for i in range(s.n):
            a[i], b[i] = s.pull(EV=np.eye(s.n)[i])
        return a, b

    def dV_one(s, i):
        e = np.zeros(s.n); e[i] = 1.
        return s.pull(EV=e)


def grid(m, L):
    """half of an m x m x m grid of wave numbers off the center; the other half is alike by reversal"""
    m = (m,) * 3 if np.isscalar(m) else m
    G = 2 * np.pi * np.linalg.inv(L).T
    q = np.array(list(itertools.product(*[(np.arange(x) + .5) / x - .5 for x in m])))
    keep = [k for k in q if tuple(np.round(k, 9)) > tuple(np.round(-k, 9))]
    return np.array(keep if len(keep) else q) @ G


def rooms(X, w, L, v, rng=1, tol=1e-10, it=60):
    """the w that give each voxel the room v (sum v = whole room); Newton with a brake"""
    v = np.asarray(v, float); F = Foam(X, w, L, rng)
    for _ in range(it):
        r = v - F.V; e = abs(r).max()
        if e < tol: return F
        J = np.zeros((F.n, F.n)); q = F.A / (2 * F.l)
        np.add.at(J, (F.i, F.j), -q); np.add.at(J, (F.j, F.i), -q); np.add.at(J, (F.i, F.i), q); np.add.at(J, (F.j, F.j), q)
        d = np.linalg.lstsq(J, r, rcond=1e-12)[0]; f = 1.
        while True:
            try:
                N = Foam(X, F.w + f * d, L, rng)
                if (N.V > .2 * min(F.V.min(), v.min())).all() and abs(v - N.V).max() < (1 - .3 * f) * e: break
            except (AssertionError, KeyError, np.linalg.LinAlgError):
                pass
            f *= .5
            if f < 1e-4: raise RuntimeError('rooms: no step, miss %.1e' % e)
        F = N
    raise RuntimeError('rooms: miss %.1e' % e)
