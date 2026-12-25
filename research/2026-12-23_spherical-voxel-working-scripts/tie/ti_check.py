"""Second checks, by other ways than ti_film.py and ti_depth.py.

turning     the argument behind the noughts: on the exact film the step from voxel to gap, with half a turn about the outward direction,
            leaves the strand's rates and every grip that is alike for both sides as they are; done twice it is minus one; and it takes the
            two light halves by +i and by -i, so nothing it leaves alone can join them.
whole <outermost store>   two depths, once more from the coat's whole equations (eight numbers a sheet, both strands, coat and twins'
            partners in one matrix): how many levels stay low, the weight, and the light halves' top speeds at a small phase.
byhand      two depths by a bell curve, by hand.

Usage: ti_check.py <task> [outermost store]. Writes check_<arguments>.json in the current folder."""
import json, sys

import numpy as np
import scipy.linalg as la
from scipy.spatial import cKDTree

from ti_lib import E2, Boundary, surface
import ti_depth as td
from coat_tests import TZ, coat


def turning():
    s = surface("exact", 10)
    b = Boundary(s)
    inv = np.linalg.inv(s["A"])
    step = s["A"].sum(0) / 2                                        # half the repeat's long diagonal is half the cube's edge or its like; tried below
    ways = [np.array(q) @ s["A"] / 2 for q in np.ndindex(2, 2, 2) if any(q)]
    wrap = lambda x: (x @ inv) % 1
    box = lambda x: np.where(wrap(x) > 1 - 1e-7, 0, wrap(x))
    tree = cKDTree(box(s["X"]), boxsize=1)
    for step in ways:
        d, j = tree.query(box(s["X"] - step))
        if d.max() < 1e-6 and abs(s["N"][j] + s["N"]).max() < 1e-6:
            break
    else:
        raise SystemExit("no step from voxel to gap found")
    S = b.put(b.nS, b.B[j])                                         # (S f)(x) = n(x).sigma f(x - step)
    one = np.eye(2 * b.K)
    r = b.right()[0]
    L, Q = b.still(-r), b.still(r)
    size = lambda M: float(abs(M).max())
    hold = lambda M: size(S @ M @ S.conj().T - M)
    return {"step": step.tolist(), "keeps sizes to": size(S.conj().T @ S - one), "twice is minus one to": size(S @ S + one), "leaves the rates to": hold(b.D), "leaves a grip on the spot to": hold(b.grip("on the spot")),
            "leaves a grip along with the motion to": hold(b.grip("along")), "turns the sign of a grip from one side to": size(S @ b.grip("one side") @ S.conj().T + b.grip("one side")),
            "light halves take": [[complex(x).imag for x in la.eigvals(h.conj().T @ S @ h)] for h in (L, Q)], "and stay in themselves to": [size(S @ h - h @ (h.conj().T @ S @ h)) for h in (L, Q)]}


def whole(last):
    n = td.N
    M = td.stores(float(last))
    r = json.load(open("depth_%s.json" % last))["found"]["B smaller"]["stores of B over A"]

    def one(stores, way, q=np.zeros(3)):
        """One strand's whole matrix with two partners tied to the twin's form on the outermost sheet."""
        e, u = la.eigh(coat(n, stores, td.C, way * td.W, np.zeros(3))[0])
        low = u[:, np.argsort(abs(e))[:4]]
        amount = (abs(low.reshape(n, 8, 4)) ** 2).sum((1,))
        # the twin among the four low waves: the two that weigh most on the last five sheets
        g = low.reshape(n, 8, 4)[-5:].reshape(-1, 4)
        v = la.eigh(g.conj().T @ g)[1][:, -2:]
        form = la.svd((low @ v).reshape(n, 8, 2)[-1], full_matrices=False)[0]
        H = np.zeros((8 * n + 2, 8 * n + 2), complex)
        H[:8 * n, :8 * n] = coat(n, stores, td.C, way * td.W, q)[0]
        H[8 * n - 8:8 * n, 8 * n:] = form
        H[8 * n:, 8 * n - 8:8 * n] = form.conj().T
        return H

    out = {"stores of B over A": r, "rows": {}}
    m = 8 * n + 2
    for name, ratio in (("alike", 1.), ("electron", r)):
        A, B = one(M, 1), one(ratio * M, -1)
        G = np.zeros((m, m), complex)
        G[:8 * n, :8 * n] = np.kron(np.eye(n), TZ)
        level = 1e-3
        e = np.sort(abs(la.eigvalsh(np.block([[A, level * G], [level * G.conj().T, B]]))))
        out["rows"][name] = {"lowest levels over the coat's level": (e[:4] / level).tolist(), "next level": float(e[4]), "by ti_depth.py": td.weight(M, ratio)}
    q = .02 * np.array([1, 1, 1]) / np.sqrt(3)
    top = {name: float(np.sort(abs(la.eigvalsh(one(S, way, q))))[0] / .02 / (4 / 3)) for name, S, way in (("A", M, 1), ("B", r * M, -1))}
    out["top speeds over a single sheet's, twins out"] = top
    out["they differ by"] = top["B"] / top["A"] - 1
    return out


def byhand():
    """A half falls off from its middle as exp(-a x^2 / 2), a being the slope of the store at 4.8 (c = 0.1, w = 0.5)."""
    a = td.STEP * 4.8 ** 2
    f = lambda r: float(np.sqrt(2 * np.sqrt(1 / r) / (1 + 1 / r)) * np.exp(-((1 - r) / 4.8 / td.STEP) ** 2 * a / (1 + r) / 2))
    M = td.stores(4.45)
    return {"slope a sheet": a, "rows": [[r, f(r), td.weight(M, r)] for r in (.95, .9, .85, .8, .7504)]}


if __name__ == "__main__":
    a = sys.argv[1:]
    out = globals()[a[0]](*a[1:])
    json.dump(out, open("check_" + "_".join(a) + ".json", "w"), indent=1)
    print(json.dumps(out, indent=0))
