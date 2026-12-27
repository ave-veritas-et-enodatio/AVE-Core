"""Does the first pair come at the same push when the walls are free to move? The loads of section 9DU on the foam as each wall law has let it swell. Line Q2546.

The foams come from out/walls_<law>.npz (54 voxels, one pushed). On each the loads' voltages are worked anew: push on voxel 0, its counter charge spread evenly, every voxel
neutral with what it holds. A closed box takes the far voltage as nought on the average; an endless foam does not, so the known shift 2.837 / (4 pi eps L) is put back.
The row's own two steps go as one over a voxel's width ("own"), or are the same in every voxel ("same", as in hd_lib.sea).
usage: kn_loads.py LAW [LAW ..]     Writes out/loads_<law>.json"""
import json
import sys
import time
from multiprocessing import Pool

from kn_walls import ONE, OUT, hd, np
from scipy.optimize import brentq

MIX = ((1, 1.), (3, 2 / 3), (3, 1 / 3)); SQUARES = 8 / 3; BULK = .0368; STEPS = (.6327, .2582); TIE = .812
SHARES = ONE / (4 * np.pi * BULK * SQUARES)                                                                    # shares of the known mix that load light to 1/ONE
X0, BOX = hd.bcc(3); SIG = hd.SIG


def levels(F, k, x, rule):
    """the loads' matrix at rest: 4 numbers a voxel, first the upper two of all voxels, then the lower two"""
    n, i, j = F.n, F.i, F.j; p = 1 / np.sqrt(F.V[i] * F.V[j]); ph = np.exp(1j * (F.t @ F.L) @ k); g = .5 * TIE * F.A; us = np.einsum("ca,ast->cst", F.u, SIG); M = np.zeros((n, 2, n, 2), complex); one = np.eye(2)
    h = (-.5j * F.A * p * ph)[:, None, None] * us; np.add.at(M, (i, slice(None), j), h + (-1j * g * p * ph)[:, None, None] * one); np.add.at(M, (j, slice(None), i), h.conj().swapaxes(1, 2) + (-1j * g * p * ph.conj())[:, None, None] * one)
    size = F.V ** (-1 / 3) if rule == "own" else np.ones(n); on = np.bincount(i, g / F.V[i], n) + np.bincount(j, g / F.V[j], n) - sum(STEPS) * np.cos(x) * size
    for a in range(2): M[np.arange(n), a, np.arange(n), a] += 1j * on
    M = M.reshape(2 * n, 2 * n); s = np.diag(np.repeat((STEPS[0] - STEPS[1]) * np.sin(x) * size, 2)); return np.block([[s, M], [M.conj().T, -s]])


def _answer(job):
    """charge given off by each voxel, its change with each voltage, and the uppermost filled level"""
    H, v, n = job; e, U = np.linalg.eigh(H + np.diag(np.tile(np.repeat(v, 2), 2))); h = 2 * n; W = U.reshape(2, n, 2, 4 * n).transpose(1, 0, 2, 3).reshape(n, 4, 4 * n); f, c = W[:, :, :h], W[:, :, h:]
    m = (f.conj().transpose(0, 2, 1) @ c).reshape(n, -1); w = np.sqrt(2 / (e[None, h:] - e[:h, None])).ravel(); m = m * w; return 2 - (abs(f) ** 2).sum((1, 2)), (m @ m.conj().T).real, e[h - 1]


def rest(F, Q, pool, rule, V=None, nx=4):
    """voltages of all voxels for a push Q on voxel 0, and how far the first level of a wave of charge one lies above nought in the endless foam"""
    n = F.n; ks = hd.grid(2, F.L); xs = (np.arange(nx) + .5) * np.pi / nx; Hs = [levels(F, k, x, rule) for x in xs for k in ks]; want = np.full(n, -Q / SHARES / n); want[0] += Q / SHARES; V = np.zeros(n) if V is None else V
    for turn in range(40):
        got = pool.map(_answer, [(H, b * V, n) for _, b in MIX for H in Hs], chunksize=2); q, J, i = 0., 0., 0
        for a, b in MIX:
            for _ in Hs: q = q + a * b * got[i][0] / len(Hs); J = J + a * b * b * got[i][1] / len(Hs); i += 1
        miss = q - want
        if abs(miss).max() < 1e-9: break
        d = np.linalg.solve(J + J.max(), miss); V = V - d * min(1., .5 / max(abs(d).max(), 1e-12)); V -= V.mean()
    else: raise RuntimeError("no rest, %.1e" % abs(miss).max())
    back = Q / SHARES * 2.837297 / (4 * np.pi * BULK * SQUARES * F.L[0, 0]); top = max(_answer((levels(F, k, 1e-9, rule), V, n))[2] for k in ks); return V, back, top + back


def first(name, pool, rule="own", hold=False):
    """the push at which the first pair forms: the foam taken as it stands at that push (between two worked pushes on a straight line), or held as at rest"""
    P = np.load(OUT + "/walls_%s.npz" % name)["p"]; R = json.load(open(OUT + "/walls_%s.json" % name)); q = [r["Q"] for r in R]; up = q.index(max(q)) + 1; seen = {}; last = [None]

    def foam(Q): p = np.array([np.interp(Q, q[:up], P[:up, a]) for a in range(P.shape[1])]) * (0 if hold else 1); n = len(X0); return hd.Foam(X0 + p[:3 * n].reshape(n, 3), p[3 * n:], BOX)

    def f(Q): F = foam(Q); V, back, top = rest(F, Q, pool, rule, last[0]); last[0] = V; seen[Q] = (top, V[0] + back, F.V[0]); return top
    a, b = 40., 55.; fa, fb = f(a), f(b)
    while fb < 0 and b < 110: a, fa, b = b, fb, b * 1.15; fb = f(b)
    Q = brentq(f, a, b, xtol=.02) if fa * fb < 0 else np.nan; x = min(seen, key=lambda z: abs(z - Q)) if Q == Q else b; return dict(law=name, rule=rule, hold=hold, charges=Q, ceiling=seen[x][1], room=seen[x][2], tried={"%.2f" % z: seen[z] for z in sorted(seen)})


if __name__ == "__main__":
    t0 = time.time()
    with Pool(4) as pool:
        for name in sys.argv[1:]:
            r = [first(name, pool), first(name, pool, "same")] if name != "held" else [first("room10", pool, hold=True), first("room10", pool, "same", hold=True)]
            json.dump(r, open(OUT + "/loads_%s.json" % name, "w"), indent=1, default=float)
            for z in r: print("%-10s row's steps %-5s first pair at %.2f charges, %.4f beats, the voxel's room then %.3f; %.0f s" % (name, z["rule"], z["charges"], z["ceiling"], z["room"], time.time() - t0), flush=True)
