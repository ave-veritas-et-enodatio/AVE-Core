"""How heavy a voxel is when it shrinks: the inertia that the filled waves have for a slow change of the foam (second order, each state paid by the cube of its energy),
and the time to get through the hump by chance, e^(2 S) beats with S the sum of sqrt(2 M (E - E0)) along the road. Check: a middle that is moved.
Corrected 2026-12-26: this sum stops where the road stops, not where the energy is back at nought. The check has whole roads, at most e^80 to e^107 beats (challenge-fall/CHALLENGE.md there)."""
from hd_shrink import *
import glob
def pair(D, A, w):
    r = np.sqrt(np.outer(w, w)); return .25 * (abs(D / r - A * r) ** 2 / np.add.outer(w, w) ** 3).sum()
def inertia(X, w, dX, dw, ks=KS, L=L0, eps=1e-4, kinds=(('A', .5),), whole=True):
    """per unit of the step (dX, dw): light-like, plain, electron-like for each kind of tie"""
    F = Foam(X, w, L); P, Q = Foam(X + eps * dX, w + eps * dw, L), Foam(X - eps * dX, w - eps * dw, L)
    def wal(G): return {frozenset(((int(i), int(j), tuple(t)), (int(j), int(i), tuple(-t)))): c for i, j, t, c in zip(G.i, G.j, G.t, G.A / G.l)}
    p, q = wal(P), wal(Q); ky = [frozenset(((int(i), int(j), tuple(t)), (int(j), int(i), tuple(-t)))) for i, j, t in zip(F.i, F.j, F.t)]
    if set(p) != set(ky) or set(q) != set(ky): return None
    dC = np.array([p[k] - q[k] for k in ky]) / (2 * eps); a, b = dict(zip(P.bk, P.K)), dict(zip(Q.bk, Q.K)); dK = np.array([a[k] - b[k] for k in F.bk]) / (2 * eps); dV = (P.V - Q.V) / (2 * eps)
    C = F.A / F.l; K = F.K.copy()
    if whole: E, th, n = F.lightw(ks, tol=1e-7, it=100, full=True); f = np.exp(-th / 2); K = K * f; dK = dK * f
    ml = mp = 0; ms = np.zeros(len(kinds)); q = len(ks)
    for k in ks:
        B = F.curl(k) / np.sqrt(C); o2, U = np.linalg.eigh(B.conj().T @ (K[:, None] * B)); ok = F.real(o2); U = U[:, ok]; Y = B @ U
        ml += pair(Y.conj().T @ (dK[:, None] * Y), -U.conj().T @ ((dC / C)[:, None] * U), np.sqrt(o2[ok])) / q
        def S(c):
            W = np.zeros((F.n, F.n), complex); g = -c * F.ph(k); np.add.at(W, (F.i, F.j), g); np.add.at(W, (F.j, F.i), g.conj()); np.add.at(W, (F.i, F.i), c); np.add.at(W, (F.j, F.j), c); return W
        r = 1 / np.sqrt(F.V); o2, U = np.linalg.eigh(r[:, None] * S(C) * r); Z = r[:, None] * U
        mp += pair(Z.conj().T @ S(dC) @ Z, -U.conj().T @ ((dV / F.V)[:, None] * U), np.sqrt(np.maximum(o2, 1e-12))) / q
        for c, (kd, t) in enumerate(kinds):
            M = F.mat(k, kd, t); dM = (P.mat(k, kd, t) - Q.mat(k, kd, t)) / (2 * eps); u, sv, vh = np.linalg.svd(M); v = vh.conj().T
            x = .5 * (u.conj().T @ dM @ v - v.conj().T @ dM.conj().T @ u); ms[c] += 2 * (abs(x) ** 2 / np.add.outer(sv, sv) ** 3).sum() / q
    return ml, mp, ms
if __name__ == '__main__':
    d = np.zeros((16, 3)); d[0] = (0.6, .64, .48); d /= np.linalg.norm(d[0])
    a = inertia(X0, np.zeros(16), d, np.zeros(16), kinds=(('A', 1.), ('A', .3), ('A', .812), ('G', .703)), whole=False); print('one middle moved: light-like %.3f (known 0.91), plain %.3f, seas at tie 1 %.3f (0.060), .3 %.3f (0.79), .81 %.3f, by gap .70 %.3f' % (a[0], a[1], *a[2]))
    for tag, kd in (('A5', ('A', .5)), ('A3', ('A', .3)), ('G3', ('G', .3))):
        fs = sorted(glob.glob('out/path_%s_24_*.npz' % tag)); c = [(X0, np.zeros(16), 0.)] + [(z['X'], z['w'], float(z['e'])) for z in map(np.load, fs)]; S = 0; om = 0
        print('\n%s %.1f, along the road of hd_shrink: width, energy, inertia for a change of the width (light-like, plain, sea; all together), the sum S so far' % kd)
        wd = [Foam(x, w, L0).V[0] ** (1 / 3) for x, w, e in c]
        for i in range(1, len(c)):
            if wd[i] < .2: break
            h = wd[i] - wd[i - 1]; m = .5 * (c[i][0] + c[i - 1][0]), .5 * (c[i][1] + c[i - 1][1]); r = inertia(*m, (c[i][0] - c[i - 1][0]) / h, (c[i][1] - c[i - 1][1]) / h, kinds=(kd,), eps=2e-4)
            if r is None: print('  %.3f to %.3f walls change' % (wd[i - 1], wd[i])); continue
            M = 12 * r[0] + 4 * r[1] + 24 * r[2][0]; e = max(.5 * (c[i][2] + c[i - 1][2]), 0); S += np.sqrt(2 * M * e) * abs(h); print('  %.3f to %.3f  %7.1f  %6.2f %5.2f %6.2f  %7.1f   %.1f' % (wd[i - 1], wd[i], e, r[0], r[1], r[2][0], M, S), flush=True)
