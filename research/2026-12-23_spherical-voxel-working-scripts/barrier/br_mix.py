"""Can one and the same barrier give nine weights and the mixing angles, if three families mix at every step? Lines Q940 and Q941.

A half that is light sits on every second depth of its row, x[m+1] = -A^-1 B x[m], with A = a (1 + g X), B = b (1 + g Y) and X, Y full of chance numbers
of mean square 1/3. R = a/b is the steepness and g the strength of mixing. All voxels have the same A and B. K carries the outer amplitude of the
three families to the inner end, each half normalized over its row. The coat joins the inner ends by a matrix J of chance numbers of mean square one.
  up type  Y = K_Q^T J K_U,   down type  K_Q^T J' K_D,   charged leptons  K_L^T J" K_E,   neutrinos  K_L^T C K_L  with C = C^T.
Weights are the singular values, angles come from the turns on the left. A sort of half that treats families alike has K = 1.

Nature, at the voxel's level 5.64e12 GeV: Antusch, Hinze, Saad, arXiv:2510.01312, their columns for 1e9, 1e12 and 1e16 GeV; NuFIT 6.0, arXiv:2410.05380.
p is the share of draws at least as far from the draws' middle as nature, by the draws' own spread (their covariance).

strict F COUNT          Q940. F factors a side, all five sorts alike, over a grid of R and g.
ways F COUNT R          Q941. All 32 ways to give the mixing barrier to some of the sorts, one free strength for each type.
same F COUNT            added after: one and the same barrier for all sorts, with the same steepness, in which the families mix for some sorts and not for
                        others. Two numbers in all, as in `strict`, and a yes or no for each sort.
Writes out/mix_<task>_F.json."""
import itertools, json, math, os, sys, time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SORTS, LEVEL = "QUDLE", 5.638e12
TABLE = {"u": (3.90e-6, 3.37e-6, 2.87e-6), "c": (1.98e-3, 1.71e-3, 1.45e-3), "t": (.5838, .5138, .4454), "d": (.87e-5, .75e-5, .65e-5), "s": (1.72e-4, 1.50e-4, 1.29e-4), "b": (.844e-2, .719e-2, .606e-2),
         "e": (2.8508e-6, 2.7978e-6, 2.6935e-6), "mu": (6.0056e-4, 5.8939e-4, 5.6745e-4), "tau": (1.0201e-2, 1.0012e-2, .9639e-2), "V_us": (.22706, .22707, .22708), "V_cb": (4.560e-2, 4.650e-2, 4.743e-2), "V_ub": (4.03e-3, 4.11e-3, 4.19e-3)}
NU = {"sin2 12": .3075, "sin2 23": .47, "sin2 13": .0220, "ratio": 7.49e-5 / 2.534e-3}
NAMES = ["u", "c", "t", "d", "s", "b", "e", "mu", "tau", "V_us", "V_cb", "V_ub"]
G = (.2, .3, .4, .5, .6, .7, .85, 1., 1.3, 1.7, 2.5)


def nature():
    x = np.log([1e9, 1e12, 1e16])
    v = {k: float(np.exp(np.polyval(np.polyfit(x, np.log(y), 2), math.log(LEVEL)))) for k, y in TABLE.items()}
    s = [NU["sin2 12"], .515, NU["sin2 13"]]                 # for the middle angle the mean of the two published fits
    return v, np.array([math.log(v[k]) for k in NAMES] + [.5 * math.log(q / (1 - q)) for q in s] + [math.log(NU["ratio"])])


def chance(rng, n, f=3):
    return (rng.normal(size=(n, f, f)) + 1j * rng.normal(size=(n, f, f))) / math.sqrt(2)


def barrier(rng, n, F, g):
    """All partial products, steepness left out."""
    K = np.broadcast_to(np.eye(3, dtype=complex), (n, 3, 3))
    out = [K]
    for _ in range(F):
        A, B = [np.eye(3) + g * chance(rng, n) / math.sqrt(3) for _ in range(2)]
        out.append(np.linalg.solve(A, B @ out[-1]))
    return np.array(out)


def inner(P, r):
    """The three light halves at the inner end, each normalized over its row; a common factor of the whole matrix is kept as it is."""
    w = r ** -np.arange(len(P), dtype=float)
    W = np.einsum("m,mnij,mnik->njk", w ** 2, P.conj(), P)
    e, V = np.linalg.eigh(W)
    return w[-1] * P[-1] @ (V / np.sqrt(e)[:, None, :]) @ V.conj().swapaxes(1, 2)


def read(K, J):
    """Sixteen numbers for each draw: the logarithms of nature()."""
    T = lambda a, j, b: a.swapaxes(1, 2) @ j @ b
    (Uu, u, _), (Ud, d, _), (Ue, e, _) = [np.linalg.svd(T(K[a], j, K[b])) for a, j, b in (("Q", J[0], "U"), ("Q", J[1], "D"), ("L", J[2], "E"))]
    Un, n, _ = np.linalg.svd(T(K["L"], J[3] + J[3].swapaxes(1, 2), K["L"]))
    turn = lambda U: U[:, :, ::-1]                           # lightest first
    V, W = abs(turn(Uu).conj().swapaxes(1, 2) @ turn(Ud)), abs(turn(Ue).conj().swapaxes(1, 2) @ turn(Un))
    n = n[:, ::-1]
    return np.log(np.column_stack([u[:, ::-1], d[:, ::-1], e[:, ::-1], V[:, 0, 1], V[:, 1, 2], V[:, 0, 2],
                                   W[:, 0, 1] / W[:, 0, 0], W[:, 1, 2] / W[:, 2, 2], W[:, 0, 2] / np.sqrt(1 - W[:, 0, 2] ** 2), (n[:, 1] ** 2 - n[:, 0] ** 2) / (n[:, 2] ** 2 - n[:, 0] ** 2)]))


def far(x, at):
    """Height of the draws' own bell curve at nature's place, in nepers, and the share of draws that lie at least as far out."""
    m, C = x.mean(0), np.cov(x.T)
    L = np.linalg.cholesky(C)
    d2 = lambda y: np.sum(np.linalg.solve(L, (y - m).T) ** 2, axis=0)
    D = float(d2(at[None])[0])
    return -.5 * D - float(np.log(np.diag(L)).sum()) - .5 * len(m) * math.log(2 * math.pi), float((d2(x) >= D).mean()), D


def strict(job):
    F, n, g, seed = job
    rng, (_, at), out = np.random.default_rng([940, seed]), nature(), []
    P, J = {s: barrier(rng, n, F, g) for s in SORTS}, [chance(rng, n) for _ in range(4)]
    for r in np.exp(np.arange(.1, 1.61, .1)):
        x = read({s: inner(P[s], r) for s in SORTS}, J)
        h, p, D = far(x[:, :12], at[:12])
        q = [NU["sin2 12"], NU["sin2 23"], NU["sin2 13"]]
        big = np.all([x[:, 12 + i] >= .5 * math.log(q[i] / (1 - q[i])) for i in range(3)], axis=0)
        h16, p16, D16 = far(x, at)
        out.append({"steepness": float(r), "mixing": g, "height": h, "p": p, "distance squared": D, "three neutrino angles as large as measured": float(big.mean()), "with the neutrinos: height": h16, "with the neutrinos: p": p16,
                    "middle of the draws": x.mean(0).tolist(), "spread of the draws": x.std(0).tolist(), "strongest coupling above three": float((x[:, 2] > math.log(3)).mean())})
    return out


FREE = np.zeros((13, 16))                                    # a free strength for each type: only ratios within a type are left
for t in range(3):
    FREE[2 * t, 3 * t], FREE[2 * t, 3 * t + 1], FREE[2 * t + 1, 3 * t + 1], FREE[2 * t + 1, 3 * t + 2] = 1, -1, 1, -1
FREE[range(6, 13), range(9, 16)] = 1


def ways(job):
    F, n, g, seed, r = job
    rng, (_, at), out = np.random.default_rng([941, seed]), nature(), []
    P, J = {s: inner(barrier(rng, n, F, g), r) for s in SORTS}, [chance(rng, n) for _ in range(4)]
    one = np.broadcast_to(np.eye(3, dtype=complex), (n, 3, 3))
    for k in range(6):
        for have in itertools.combinations(SORTS, k):
            h, p, D = far(read({s: P[s] if s in have else one for s in SORTS}, J) @ FREE.T, FREE @ at)
            out.append({"with the mixing barrier": "".join(have) or "none", "mixing": g, "height": h, "p": p, "distance squared": D})
    return out


SOME = ("QUDLE", "QUDE", "QULE", "QUE", "QUL", "QUDL", "QU", "QDE")


def same(job):
    F, n, g, seed = job
    rng, (_, at), out = np.random.default_rng([942, seed]), nature(), []
    P, J = {s: barrier(rng, n, F, g) for s in SORTS}, [chance(rng, n) for _ in range(4)]
    one = barrier(rng, n, F, 0.)
    for r in np.exp(np.arange(.2, 1.41, .1)):
        K, blind = {s: inner(P[s], r) for s in SORTS}, inner(one, r)
        for have in SOME:
            x = read({s: K[s] if s in have else blind for s in SORTS}, J)
            h, p, D = far(x[:, :12], at[:12])
            h16, p16, D16 = far(x, at)
            out.append({"families mix for": have, "steepness": float(r), "mixing": g, "height": h, "p": p, "distance squared": D, "with the neutrinos: height": h16, "with the neutrinos: p": p16,
                        "middle of the draws": x.mean(0).tolist(), "spread of the draws": x.std(0).tolist()})
    return out


if __name__ == "__main__":
    task, F, n, start = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), time.time()
    v, at = nature()
    out = {"nature": v | NU, "nature, logarithms": at.tolist(), "factors a side": F, "draws": n}
    with Pool(4) as pool:
        if task == "strict":
            rows = sum(pool.map(strict, [(F, n, g, i) for i, g in enumerate(G)], chunksize=1), [])
            best = max(rows, key=lambda x: x["height"])
            out |= {"best": best, "best with the neutrinos": max(rows, key=lambda x: x["with the neutrinos: height"]), "highest p": max(rows, key=lambda x: x["p"]), "grid": rows}
            print(json.dumps({k: {a: b for a, b in out[k].items() if "draws" not in a} for k in ("best", "best with the neutrinos", "highest p")}, indent=1))
        elif task == "same":
            rows = sum(pool.map(same, [(F, n, g, i) for i, g in enumerate(G)], chunksize=1), [])
            for have in SOME:
                mine = [x for x in rows if x["families mix for"] == have]
                out[have] = {"best": max(mine, key=lambda x: x["height"]), "best with the neutrinos": max(mine, key=lambda x: x["with the neutrinos: height"]), "highest p": max(x["p"] for x in mine), "highest p with the neutrinos": max(x["with the neutrinos: p"] for x in mine)}
                b, c = out[have]["best"], out[have]["best with the neutrinos"]
                print(have, "best at", round(b["steepness"], 2), b["mixing"], round(b["height"], 2), "p", round(b["p"], 3), "| neutrinos too", round(c["steepness"], 2), c["mixing"], round(c["with the neutrinos: height"], 2), "p", round(c["with the neutrinos: p"], 3), "| highest p", round(out[have]["highest p"], 3), round(out[have]["highest p with the neutrinos"], 3))
            out["grid"] = [{k: v for k, v in x.items() if "draws" not in k} for x in rows]
        else:
            r = float(sys.argv[4])
            rows = sum(pool.map(ways, [(F, n, g, i, r) for i, g in enumerate(G)], chunksize=1), [])
            best = {}
            for x in rows:
                k = x["with the mixing barrier"]
                if k not in best or x["height"] > best[k]["height"]:
                    best[k] = x
            top = max(x["height"] for x in best.values())
            order = sorted(best.values(), key=lambda x: -x["height"])
            out |= {"steepness": r, "ways, best mixing for each": [x | {"times less likely than the best": math.exp(min(top - x["height"], 700))} for x in order], "grid": rows}
            for x in out["ways, best mixing for each"][:14]:
                print(x["with the mixing barrier"], x["mixing"], round(x["height"], 2), "p", round(x["p"], 3), "less likely by", round(x["times less likely than the best"], 1))
    out["seconds"] = round(time.time() - start, 1)
    print(out["seconds"])
    json.dump(out, open(os.path.join(HERE, "out", f"mix_{task}_{F}.json"), "w"), indent=1)
