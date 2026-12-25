"""Second ways, with nothing taken from the lane's scripts.

smooth     Q843 once more in smooth depth: each strand has a store that goes through nought at its own depth, so it holds one light half there. A
           staggered grid leaves no twin at all: the light part of a strand lives on n + 1 points and the other on n. The two halves are
           joined at every depth. Link over slope, for ripples slower and quicker than the next level.
fit        Q846 by hand: least squares near q = 0.
signs      Q848 and Q849 with the other sign of the measured amplitude, and what two flashes of light say about the twins.
widths     the electron pair from the muon pair, and two flashes of light against the published share.
Usage: gn_check.py. Writes out/check.json."""
import json, os

import numpy as np
import scipy.linalg as la

HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, "out", "paper.json")))
SM = json.load(open(os.path.join(HERE, "sm.json")))


def strand(a, z0, n=300, box=12.):
    """n x (n + 1): slope plus store a (z - z0). Its one nought is the light half exp(-a (z - z0)^2 / 2)."""
    x = np.linspace(-box, box, n + 1)
    h, mid = x[1] - x[0], (x[1:] + x[:-1]) / 2
    D = np.zeros((n, n + 1))
    i = np.arange(n)
    D[i, i], D[i, i + 1] = -1 / h, 1 / h
    s = a * (mid - z0) / 2
    D[i, i] += s
    D[i, i + 1] += s
    return D


def whole(a, d, J, k, s=1):
    """Order: strand A light part (n + 1), other (n); strand B other (n), light part (n + 1). The motion counts plus on the first and third."""
    A, B = strand(a, -d / 2), strand(a, d / 2)
    n = len(A)
    H = np.zeros((4 * n + 2, 4 * n + 2))
    p, q, r, t = slice(0, n + 1), slice(n + 1, 2 * n + 1), slice(2 * n + 1, 3 * n + 1), slice(3 * n + 1, 4 * n + 2)
    H[q, p], H[p, q] = A, A.T
    H[r, t], H[t, r] = B, B.T
    H[p, t] = H[t, p] = J * np.eye(n + 1)
    H[q, r] = H[r, q] = J * np.eye(n)
    G = np.concatenate([np.ones(n + 1), -np.ones(n), np.ones(n), -np.ones(n + 1)])
    return H + np.diag(s * k * G)


def smooth():
    out = []
    J, eps = .01, 1e-4
    for d in (2., 3.5, 5.):
        rest = lambda f, g: float(np.sort(abs(la.eigvalsh(whole(g, d, J * f, 0.))))[0])
        m = rest(1, 1)
        rows = {"distance": d, "weight": m, "nepers": float(np.log(J / m)), "next level": float(np.sort(abs(la.eigvalsh(whole(1., d, J, 0.))))[2]), "readings": {}}
        for name, on in (("joins", 0), ("and holds apart", 1)):
            g = (np.log(rest(1 + eps, 1 + on * eps)) - np.log(rest(1 - eps, 1 - on * eps))) / (2 * eps)
            D = (whole(1 + on * eps, d, J * (1 + eps), 0.) - whole(1 - on * eps, d, J * (1 - eps), 0.)) / (2 * eps)
            links = {}
            for k in (.001, .1, .5, 1., 2., 4.):
                e, u = la.eigh(whole(1., d, J, k))
                E = np.sqrt(k * k + m * m)
                lo, hi = int(np.argmin(abs(e + E))), int(np.argmin(abs(e - E)))
                links["%g" % (2 * E)] = float(abs(u[:, hi] @ D @ u[:, lo]) / (k / E * m * abs(g)))
            rows["readings"][name] = {"gain": float(g), "link over slope, by ripple": links}
        out.append(rows)
        print(json.dumps(rows), flush=True)
    return out


def fit():
    S, g, s = {k: np.log(174.1 / m) for k, m in (("tau", 1.77693), ("muon", .1056584), ("bottom", 4.183))}, {"tau": np.sqrt(.91), "muon": np.sqrt(1.31), "bottom": np.sqrt(.94)}, {"tau": .12, "muon": .25, "bottom": .12}
    w = {k: (S[k] / s[k]) ** 2 for k in S}
    best, spread = sum(w[k] * (1 - g[k]) / S[k] for k in S) / sum(w.values()), 1 / np.sqrt(sum(w.values()))
    lo, hi = best - 1.959964 * spread, best + 1.959964 * spread
    return {"share": [lo, hi], "electron's gain": [1 - np.log(174.1 / 5.1099895e-4) * hi, 1 - np.log(174.1 / 5.1099895e-4) * lo], "in the script": P["one common make"]["wide"]["windows"]}


def signs():
    A, full = P["light"]["sum"], P["light"]["1 per cent of coat changes 1/137 by, parts in a million"]
    r, s = np.sqrt(1.10), .06 / 2 / np.sqrt(1.10)
    rate = lambda up, down, lepton: float(((A + 4 / 3 * (3 * 4 / 9 * up + 3 / 9 * down + lepton)) / A) ** 2)
    # a sum of color gains of -2.0, spread in three ways
    return {"light, the other sign: another way has to give, parts in a million": [float((-r + k * 1.959964 * s - 1) * full) for k in (-1, 1)],
            "two flashes over the expected if the twins' color gains add up to -2": {"all six alike": rate(-1, -1, 0), "down kinds only": rate(0, -2, 0), "up kinds only": rate(-2, 0, 0)}, "measured": [1.10, .06],
            "all twins of three families with gain 1, two flashes, amplitude over the expected": float((A + 4 / 3 * (3 * 4 / 9 * 3 + 3 / 9 * 3 + 3)) / A)}


def widths():
    return {"electron pair from the muon pair": SM["decays to a muon pair"] * (5.1099895e-4 / .1056584) ** 2, "published": 5.22e-9, "two flashes, keV": P["light"]["width to two flashes of light, keV"], "published share of 4.1 MeV, keV": SM["decays to two flashes of light"] * 4100}


if __name__ == "__main__":
    out = {"smooth": smooth(), "fit": fit(), "signs": signs(), "widths": widths()}
    json.dump(out, open(os.path.join(HERE, "out", "check.json"), "w"), indent=1, default=float)
    print(json.dumps({k: v for k, v in out.items() if k != "smooth"}, indent=1, default=float))
