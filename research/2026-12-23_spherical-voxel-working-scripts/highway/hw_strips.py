"""Q1212: two flat strips over a ground plane. Even pattern: both at +1 volt. Odd pattern: +1 and -1.

Capacitance a meter from the field's energy: div(eps grad V) = 0 on half the cross-section (x >= 0), strips infinitely thin, far walls grounded. For a line whose field lies all in the cross-section
the magnetic field obeys the same equation with mu, so L = 1 / (c^2 C_air). Hence speed = c sqrt(C_air / C) and ohms = 1 / (c sqrt(C C_air)), the usual way for circuit boards (quasi-static).
Lengths in units of the board's thickness.
"""
import json, os
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
Z0 = 376.730313


def spread(marks, fine, grow, far):                                                               # grid lines, close together at the marks, ever wider away from them
    pts = [np.array(marks, float)]
    for a, b in zip(marks[:-1], marks[1:]):
        n = np.arange(400); t = fine * (grow ** n - 1) / (grow - 1); t = t[t < (b - a) / 2]; pts += [a + t, b - t]
    n = np.arange(400); t = marks[-1] + fine * (grow ** n - 1) / (grow - 1); pts.append(t[t < far]); x = np.unique(np.round(np.concatenate(pts + [[far]]), 9)); keep = np.concatenate([[True], np.diff(x) > fine * .3]); return x[keep]


def cap(W, S, er_low, er_up, odd, fine, far=40.):
    x = spread([0., S / 2, S / 2 + W], fine, 1.18, far); y = spread([0., 1.], fine, 1.18, far); nx, ny = len(x), len(y)
    eps = np.where((y[1:] + y[:-1]) / 2 < 1, er_low, er_up); hx, hy = np.diff(x), np.diff(y); ID = lambda i, j: i * ny + j
    dual = lambda h: np.concatenate([[h[0] / 2], (h[1:] + h[:-1]) / 2, [h[-1] / 2]])
    I, J = np.meshgrid(np.arange(nx), np.arange(ny), indexing="ij"); jy = int(np.argmin(abs(y - 1)))
    ex = np.concatenate([[eps[0] * hy[0] / 2], (eps[:-1] * hy[:-1] + eps[1:] * hy[1:]) / 2, [eps[-1] * hy[-1] / 2]])
    a1, b1 = ID(I[:-1], J[:-1]).ravel(), ID(I[1:], J[1:]).ravel(); g1 = (ex[None] / hx[:, None]).ravel()          # conductances along x
    a2, b2 = ID(I[:, :-1], J[:, :-1]).ravel(), ID(I[:, 1:], J[:, 1:]).ravel(); g2 = (dual(hx)[:, None] * eps[None] / hy[None]).ravel()
    a, b, g = np.concatenate([a1, a2]), np.concatenate([b1, b2]), np.concatenate([g1, g2]); N = nx * ny
    A = sp.coo_matrix((np.concatenate([g, g, -g, -g]), (np.concatenate([a, b, a, b]), np.concatenate([a, b, b, a]))), shape=(N, N)).tocsr()
    V = np.zeros(N); fix = np.zeros((nx, ny), bool); val = np.zeros((nx, ny)); on = (x >= S / 2 - 1e-9) & (x <= S / 2 + W + 1e-9)
    fix[on, jy] = True; val[on, jy] = 1; fix[:, 0] = True; fix[:, -1] = True; fix[-1] = True
    if odd:
        fix[0] = True                                                                             # on the middle line the odd pattern has no voltage; the even one lets no field through
    f = fix.ravel(); V[f] = val.ravel()[f]; V[~f] = spsolve(A[~f][:, ~f].tocsc(), -A[~f][:, f] @ V[f]); return float(V @ A @ V)      # C of one strip over eps0


if __name__ == "__main__":
    out = {"check: one wide strip against the plate formula": None, "rows": []}
    w = 200.; out["check: one wide strip against the plate formula"] = cap(w, 400., 1., 1., False, .02, 800.) / w
    for fine in (.02, .01):
        for S in (.25, .5, 1.):
            W = 2.; r = {"strip width": W, "gap": S, "grid": fine}
            for name, lo, up in (("one filling, 4.3 all round", 4.3, 4.3), ("board 4.3 below, air above", 4.3, 1.)):
                q = {}
                for odd in (False, True):
                    C, Ca = cap(W, S, lo, up, odd, fine), cap(W, S, 1., 1., odd, fine); q["odd" if odd else "even"] = {"speed over c": float(np.sqrt(Ca / C)), "ohm of one strip": float(Z0 / np.sqrt(C * Ca))}
                q["speeds part by"] = q["odd"]["speed over c"] / q["even"]["speed over c"] - 1; q["ohms, even over odd"] = q["even"]["ohm of one strip"] / q["odd"]["ohm of one strip"]; r[name] = q
            out["rows"].append(r); print(fine, S, {k: (round(v["speeds part by"], 9), round(v["ohms, even over odd"], 4), {p: (round(v[p]["speed over c"], 4), round(v[p]["ohm of one strip"], 2)) for p in ("even", "odd")}) for k, v in r.items() if isinstance(v, dict)}, flush=True)
    json.dump(out, open(os.path.join(OUT, "strips.json"), "w"), indent=1); print(out["check: one wide strip against the plate formula"])
