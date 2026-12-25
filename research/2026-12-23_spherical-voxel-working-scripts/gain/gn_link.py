"""The ripple's link against the slope of the weight, on the two depths of section 9DH with all eight numbers a sheet. Line Q843.

Both strands, the joint and the twins' partners are one matrix, built as in `whole` of ../tie/ti_check.py. The coat joins the strands on every
sheet at `level`. Three readings of what else is the coat's work, besides the joint:
    joins      nothing
    parts      the difference between the two stores, 1 - r
    steps      the step from sheet to sheet that crosses the two numbers (w)
The change of the matrix for a change of the coat's level, taken between the two light levels under the middle and the two over it, is the link
to a pair. It should be (share of motion in the energy) x weight x d ln(weight / top speed) / d ln(level).

Usage: gn_link.py. Writes out/link.json. Levels in hops of a sheet."""
import json, os, sys

import numpy as np
import scipy.linalg as la

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tie")]
import ti_depth as td                                        # noqa: E402
from coat_tests import HAND, TZ, coat                        # noqa: E402

N, C, W = td.N, td.C, td.W
M = td.stores(4.45)
WAY = np.array([1, 1, 1]) / np.sqrt(3)


def twin_form(stores, way):
    """The two forms that the twin has on the outermost sheet, as in ti_check.py. Taken once and then kept."""
    e, u = la.eigh(coat(N, stores, C, way * W, np.zeros(3))[0])
    low = u[:, np.argsort(abs(e))[:4]].reshape(N, 8, 4)
    g = low[-5:].reshape(-1, 4)
    v = la.eigh(g.conj().T @ g)[1][:, -2:]
    return la.svd(low[-1] @ v, full_matrices=False)[0]


def matrix(r, level, q, forms, w=W):
    n = 8 * N + 2
    H = np.zeros((2 * n, 2 * n), complex)
    for i, (stores, way) in enumerate(((M, 1), (r * M, -1))):
        o = i * n
        H[o:o + 8 * N, o:o + 8 * N] = coat(N, stores, C, way * w, q * WAY)[0]
        H[o + 8 * N - 8:o + 8 * N, o + 8 * N:o + n] = forms[i]
        H[o + 8 * N:o + n, o + 8 * N - 8:o + 8 * N] = forms[i].conj().T
    J = level * np.kron(np.eye(N), TZ)
    H[:8 * N, n:n + 8 * N], H[n:n + 8 * N, :8 * N] = J, J.conj().T
    return H


def changes(r, level):
    """The change of the matrix for the coat's level times (1 + d), over d, for the three readings."""
    n = 8 * N + 2
    J, S, X = (np.zeros((2 * n, 2 * n), complex) for _ in range(3))
    j = level * np.kron(np.eye(N), TZ)
    J[:8 * N, n:n + 8 * N], J[n:n + 8 * N, :8 * N] = j, j.conj().T
    S[n:n + 8 * N, n:n + 8 * N] = np.kron(np.diag(-(1 - r) * M), TZ)
    up = np.kron(np.eye(N, k=1), W * TZ @ HAND)
    X[:8 * N, :8 * N], X[n:n + 8 * N, n:n + 8 * N] = up + up.conj().T, -up - up.conj().T
    return {"joins": J, "parts": J + S, "steps": J + X}


def light(H, vectors=True):
    """The two light levels on either side of the middle."""
    n = len(H)
    r = la.eigh(H, subset_by_index=[n // 2 - 2, n // 2 + 1], eigvals_only=not vectors)
    return r


def moved(r, level, d, reading):
    """Settings after the coat's level has changed by d."""
    return {"joins": (r, level * (1 + d), W), "parts": (1 - (1 - r) * (1 + d), level * (1 + d), W), "steps": (r, level * (1 + d), W * (1 + d))}[reading]


if __name__ == "__main__":
    out = {"rows": []}
    for r, level in ((.95, .1), (.85, .01), (.75, .01)):
        forms = [twin_form(M, 1), twin_form(r * M, -1)]
        rest = light(matrix(r, level, 0., forms), False)
        m = float(np.mean(abs(rest)))
        d, q0 = 1e-4, .01
        slopes, base = {}, changes(r, level)
        H0 = matrix(r, level, 0., forms)
        for name, D in base.items():                         # the readings' matrices are linear in the level, checked here
            a, b, w = moved(r, level, d, name)
            assert abs(matrix(a, b, 0., forms, w) - H0 - d * D).max() < 1e-12, name
            v = []
            for s in (1, -1):
                a, b, w = moved(r, level, s * d, name)
                mm = float(np.mean(abs(light(matrix(a, b, 0., forms, w), False))))
                e = float(np.mean(abs(light(matrix(a, b, q0, forms, w), False))))
                v.append((np.log(mm), .5 * np.log(e * e - mm * mm)))
            slopes[name] = ((v[0][0] - v[1][0]) / (2 * d), (v[0][1] - v[1][1]) / (2 * d))
        for q in (.002, .005, .01, .02, .05, .1, .15, .2, .3):
            e, u = light(matrix(r, level, q, forms))
            E = float(np.mean(abs(e)))
            for name, D in base.items():
                gm, gc = slopes[name]
                pull = la.svdvals(u[:, 2:].conj().T @ D @ u[:, :2])
                want = np.sqrt(max(E * E - m * m, 0)) / E * m * abs(gm - gc)
                out["rows"].append({"r": r, "level": level, "weight": m, "share": m / level, "q": q, "ripple": 2 * E, "reading": name, "gain of the weight": gm, "gain of the top speed": gc,
                                    "link over slope": [float(x / want) for x in pull], "levels": e.tolist()})
                x = out["rows"][-1]
                print(r, level, "%.3e" % m, q, "%.4f" % (2 * E), name, "%.4f %.5f" % (gm, gc), ["%.5f" % y for y in x["link over slope"]], flush=True)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, "out", "link.json"), "w"), indent=1)
