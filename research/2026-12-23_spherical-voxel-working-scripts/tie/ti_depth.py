"""Depth: the two light halves in the coat of sheets, each at the depth where its own store is in balance. Lines Q567 and Q568.

The coat's equations are those of section 9AM at the middle of the repeat (`core` of ../coat/coat_tests.py): two numbers a sheet, a store M
less four hops on a sheet, a hop of c to the next sheet with the same numbers and one of w that crosses them. Two strands: B steps the
other way from sheet to sheet (w to -w) and has stores r times those of A. The coat that joins the strands grips every sheet alike with
the only form that joins A's light half to B's.

The twins sit at the outer face. They are taken out by hand: each is tied to a partner of its own on the outermost sheet by one hop.

depth <outermost store>   Q567, for 86 sheets that end at that store on strand A. The first run was with 4.0, as in section 9AM. A half
        sits where its store passes 4.8, its twin where the store passes 3.2, or at the outer face if the stores end between the two. So
        4.45 was added after: with it both strands end between 3.2 and 4.8 as long as they differ by less than a third.
        Reported: where the halves sit, how sharply the weight answers, the two halves' top speeds.
leak    Q568: one strand with 6 to 48 sheets, the twins in place and taken out.

Levels in hops of a sheet. Usage: ti_depth.py <task> [outermost store]. Writes <arguments>.json in the current folder."""
import json, os, sys

import numpy as np
import scipy.linalg as la
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "coat"), os.path.join(HERE, "..", "partner")]
from coat_tests import core                                 # noqa: E402
import pa_paper                                             # noqa: E402

C, W = .1, .5
STEP = .35 / 47 / 5.4                                       # one sheet of section 9AM, as a step of one over the store
N = 86
Z = np.diag([1., -1.])
UP, DOWN = np.array([1., 1.]) / np.sqrt(2), np.array([1., -1.]) / np.sqrt(2)
LEVEL, REST = 174.1, {"electron": 5.1099895e-4}


def strand(M, way, hide=1.):
    """One strand with its twin's partner as the last entry. way is +1 for A, -1 for B; its light half has the form (1, -way)."""
    n = len(M)
    H = np.zeros((2 * n + 1, 2 * n + 1))
    H[:2 * n, :2 * n] = core(n, M, C, way * W)
    H[2 * n - 2:2 * n, -1] = H[-1, 2 * n - 2:2 * n] = hide * (UP if way > 0 else DOWN)
    return H


def light(M, way, hide=1.):
    """The light half as amounts on the sheets, its level, the next level, and how much of it reaches the partner that hides its twin."""
    e, u = la.eigh(strand(M, way, hide))
    j = np.argsort(abs(e))
    v = u[:, j[0]]
    f = v[:-1].reshape(-1, 2) @ (DOWN if way > 0 else UP)
    f *= np.sign(f[np.argmax(abs(f))])
    return f, float(abs(e[j[0]])), float(abs(e[j[1]])), float(v[-1] ** 2)


def stores(last):
    """86 sheets of the thickness of section 9AM, stores falling outward as one over the radius to the given one."""
    return 1 / (1 / last - STEP * np.arange(N)[::-1])


def twin(M, way):
    """The twin with nothing hidden, as amounts on the sheets."""
    e, u = la.eigh(core(len(M), M, C, way * W))
    v = u[:, np.argsort(abs(e))[:2]].reshape(len(M), 2, 2)
    f = np.einsum("lab,a->lb", v, UP if way > 0 else DOWN)
    return la.svd(f)[0][:, 0]


def weight(M, r, level=1e-3):
    """What the coat leaves between the light halves, over its level, once everything else is worked out of the way."""
    a, b = strand(M, 1), strand(r * M, -1)
    n = 2 * N + 1
    H = np.zeros((2 * n, 2 * n))
    H[:n, :n], H[n:, n:] = a, b
    J = np.zeros((n, n))
    J[:-1, :-1] = level * np.kron(np.eye(N), Z)
    H[:n, n:], H[n:, :n] = J, J.T
    P = np.zeros((2 * n, 2))
    P[:2 * N, 0], P[n:n + 2 * N, 1] = np.outer(light(M, 1)[0], DOWN).ravel(), np.outer(light(r * M, -1)[0], UP).ravel()
    P /= np.linalg.norm(P, axis=0)
    HP = H @ P
    HPP = P.T @ HP
    w = HP - P @ HPP
    K = H - P @ HP.T - HP @ P.T + P @ (HPP + np.eye(2)) @ P.T
    S = la.solve(K, w, assume_a="sym")
    q = la.inv(la.sqrtm(np.eye(2) + S.T @ S))
    return float(abs((q @ (HPP - w.T @ S) @ q)[0, 1]) / level)


def speed(f):
    """The top speed of a light half along the boundary, over that of a single sheet."""
    return float((f @ f + 2 * C * (f[1:] @ f[:-1])) / (f @ f))


def nine():
    """The nine weights of electrons and quarks over the coat's level: as measured at rest for the electron, and all nine carried up to the
    voxel's scale (table 2 of arXiv 2510.01312, read in ../partner/pa_paper.py)."""
    E = pa_paper.HBARC / pa_paper.D * 1e-9
    s = np.log(E / 1e9) / np.log(1e3)
    out = {k: float(np.exp((1 - s) * np.log(a) + s * np.log(b))) for k, (a, b) in pa_paper.HEAVY.items()}
    u, d, e = pa_paper.couplings(E)
    return dict(sorted((out | {"up": float(u), "down": float(d), "electron": float(e)}).items(), key=lambda x: -x[1]))


def place(f):
    """Middle and spread of a half, in sheets from the inner face."""
    x, p = np.arange(1, N + 1), f ** 2 / (f @ f)
    return [float(p @ x), float(np.sqrt(p @ x ** 2 - (p @ x) ** 2))]


def depth(last):
    M = stores(float(last))
    fa, zero, nxt, lost = light(M, 1)
    out = {"sheets": N, "stores of A": [float(M[0]), float(M[-1])], "A": {"level of the light half": zero, "next level": nxt, "light half, middle and spread": place(fa), "of it where the twin is hidden": lost, "twin, middle and spread": place(twin(M, 1))},
           "A passes 4.8 at sheet": float(np.interp(-4.8, -M, np.arange(1, N + 1))), "rows": []}
    for r in (1., .99, .98, .95, .9, .85, .8, .78, .75, .72, 1.01, 1.02, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.35):
        fb, zero, nxt, lost = light(r * M, -1)
        out["rows"].append({"stores of B over A": r, "B ends at": float(r * M[-1]), "weight over level": weight(M, r), "overlap": float(abs(fa @ fb)), "level of B's light half": zero, "next level on B": nxt,
                            "light half of B, middle and spread": place(fb), "twin of B, middle and spread": place(twin(r * M, -1)), "top speed of B's half over A's, less one": speed(fb) / speed(fa) - 1})
    out["alike stores, for a coat as strong as"] = {str(l): weight(M, 1., l) for l in (1e-3, .01, .1)}
    share, out["found"] = REST["electron"] / LEVEL, {}
    for way, end in (("B smaller", .70), ("B larger", 1.37)):
        # the weight falls all the way, so one place answers each of the nine
        find = lambda y: float(brentq(lambda r: np.log(weight(M, r) / y), .9995 if end < 1 else 1.0005, end, xtol=1e-8))
        try:
            r = find(share)
        except ValueError:
            continue
        fb, _, _, lost = light(r * M, -1)
        slope = float(abs(np.log(weight(M, r * 1.0005) / weight(M, r * .9995))) / .001)
        out["found"][way] = {"electron's weight over the level": share, "stores of B over A": r, "smaller below larger by": 1 - min(r, 1 / r), "larger above smaller by": max(r, 1 / r) - 1,
                             "light half of B, middle and spread": place(fb), "of it where its twin is hidden": lost, "twin of B, middle and spread": place(twin(r * M, -1)), "sheets apart": abs(place(fb)[0] - place(fa)[0]),
                             "a change of the stores of B changes the weight this many times as much": slope, "1 per cent of store changes the weight by a factor": float(np.exp(slope * .01)),
                             "top speed of B's half over A's, less one": speed(fb) / speed(fa) - 1,
                             "the nine: weight over level at the voxel's scale, smaller store below larger by": {k: [y, 1 - min(q, 1 / q)] for k, y in nine().items() for q in (find(y),)}}
    return out


def leak():
    out = {}
    for name, make in (("stores falling from 5.4 to 4.0", lambda n: 1 / np.linspace(1 / 5.4, 1 / 4., n)), ("stores all 4.2", lambda n: np.full(n, 4.2))):
        for n in (6, 12, 24, 48):
            M = make(n)
            e = np.sort(abs(la.eigvalsh(core(n, M, C, W))))
            g = np.sort(abs(la.eigvalsh(strand(M, 1))))
            out.setdefault(name, {})[str(n)] = {"twin in place": float(e[0]), "twin taken out": float(g[0]), "next level then": float(g[1])}
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    r = globals()[a[0]](*a[1:])
    json.dump(r, open("_".join(a) + ".json", "w"), indent=1)
    print(json.dumps(r)[:1500])
