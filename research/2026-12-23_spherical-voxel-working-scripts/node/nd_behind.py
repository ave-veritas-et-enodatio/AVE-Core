"""Where do the twins sit when the nodes are stronger than the stretch in which they fall in step, and how heavy are they inside it? Line Q947.

PAST THE STRETCH each node has one lowest state, and a wave added or taken away costs `one`. For a single wave the node is then a level at plus and at
minus `one`, which is what a second, idle wave does that is tied on by `one`. So the net gets a set of idle waves beside those that the nodes hold.
INSIDE THE STRETCH all pointers stand alike: the same pairing D for all waves held, with V = 2 D / (10 x the pairing that D brings about).

past N              light waves of rows of N waves at all wave numbers that are their own opposite, with the node on nothing, on the twins' own part, on the
                    whole last depth, and on the last two and three depths. For each: how many, of which hand, on which depth, how light.
rings N             the lowest levels over the whole zone for the same rows; where a level of nought is found away from rest, the ring that it lies on.
inside N            the lightest level of the twins against V, for a node that holds a whole family.
Writes out/behind_<task>_N.json."""
import itertools, json, math, os, sys, time

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "ohms"), os.path.join(HERE, "..", "barrier")]
from nd_step import STEEP, STEP, TIED, Row, zone              # noqa: E402
from nd_voxel import levels                                  # noqa: E402
from br_loads import inside                                  # noqa: E402
from oh_load import B, WAYS, parts                           # noqa: E402

KW = {a: b for a, b in inside(STEP, STEEP, TIED, "plain").items() if a != "j"}
HAND = np.array([[1, 1], [1, -1]]) / 2 ** .5
SPIN = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
WHERE = ("nothing", "own part", "whole last depth", "last two depths", "last three depths")


def held(N, T, where):
    """The columns that the nodes hold; the twins' own hand first."""
    col = lambda depth, s: np.kron(np.eye(N)[:, depth:depth + 1], np.kron(np.eye(2), np.kron(HAND[:, s:s + 1], np.eye(2))))
    e, U = np.linalg.eigh(T.sum(0))
    near = U[:, np.argsort(abs(e))[:4]]
    s = int(np.linalg.norm(col(N - 1, 1).T @ near) > np.linalg.norm(col(N - 1, 0).T @ near))
    deep = [(N - 1, s)] if where == "own part" else [(N - 1 - d, x) for d in range(WHERE.index(where) - 1) for x in (s, 1 - s)]
    return np.concatenate([col(*a) for a in deep], axis=1) if deep else np.zeros((8 * N, 0))


def tied_on(T, P, one, k):
    H, p = np.einsum("kb,bij->kij", np.exp(1j * k @ WAYS.T), T), P.shape[1]
    n = H.shape[1]
    out = np.zeros((len(k), n + p, n + p), complex)
    out[:, :n, :n], out[:, :n, n:], out[:, n:, :n] = H, one * P, one * P.T
    return out


def light(T, P, one, tol=1e-3):
    """Light waves at the wave numbers that are their own opposite."""
    n, p = T.shape[1], P.shape[1]
    N, out = n // 8, []
    for x in itertools.product((0, .5), repeat=3):
        k = np.array(x) @ B
        e, U = np.linalg.eigh(tied_on(T, P, one, k[None])[0])
        near = np.nonzero(abs(e) < tol)[0]
        # sort by depth, so that the light half at the outer end and the twin come apart
        q, W = np.linalg.eigh(U[:, near].conj().T @ (np.concatenate([np.repeat(np.arange(N), 8), np.full(p, N)])[:, None] * U[:, near]))
        for i in range(0, len(near), 2):
            pair = U[:, near] @ W[:, i:i + 2]
            V = [np.tensordot(1j * WAYS[:, j] * np.exp(1j * WAYS @ k), T, 1) for j in range(3)]
            slope = np.array([[np.trace(SPIN[a] @ (pair[:n].conj().T @ V[j] @ pair[:n])).real / 2 for a in range(3)] for j in range(3)])
            depth = (abs(pair[:n]) ** 2).reshape(N, 8, 2).sum((1, 2)) / 2
            out.append({"wave number, in halves": [int(2 * a) for a in x], "hand": int(np.sign(np.linalg.det(slope))), "speed over the electron's": float(np.linalg.norm(slope, axis=1).mean() / (4 * TIED / 3)), "at the outer end": bool(depth[:N // 2].sum() > .5),
                        "share on the node's idle waves": float((abs(pair[n:]) ** 2).sum() / 2), "shares of the last five depths": depth[-5:].tolist(), "level, hops": float(abs(e[near]).max())})
    return out


def ring(T, P, one, start, along, step=.06):
    """Follows a line of zero levels from `start` until it closes. Gives its length, its mean distance from its middle and the largest level met."""
    low = lambda k: np.sort(abs(np.linalg.eigvalsh(tied_on(T, P, one, k[None])[0])))[0]
    k, d, path, worst = start.copy(), np.array(along, float), [start.copy()], low(start)
    for i in range(400):
        across, ahead = np.linalg.svd(d[None])[2][1:], k + step * d
        r = minimize(lambda v: low(ahead + v @ across), [0, 0], method="Nelder-Mead", options={"initial_simplex": [[0, 0], [.01, 0], [0, .01]], "xatol": 1e-9, "fatol": 1e-13, "maxiter": 400})
        new = ahead + r.x @ across
        k, d, worst = new, (new - k) / np.linalg.norm(new - k), max(worst, r.fun)
        path.append(k.copy())
        if i > 10 and np.linalg.norm(k - start) < .7 * step:
            break
    path = np.array(path)
    mid = path[:-1].mean(0)
    return {"closes after steps": i + 1, "largest level on it, hops": float(worst), "middle": mid.tolist(), "distance from the middle, least and most": [float(f(np.linalg.norm(path - mid, axis=1))) for f in (np.min, np.max)]}


def lightest(T, P, D, k):
    """The lightest level that sits on the inner half of the row, with the pairing D on all waves held."""
    H = np.einsum("kb,bij->kij", np.exp(1j * k @ WAYS.T), T)
    n = H.shape[1]
    Q = np.tile(D * P @ P.T, (len(k), 1, 1))
    e, U = np.linalg.eigh(np.block([[H, Q], [Q, -H]]))
    w = (abs(U) ** 2 * np.tile(np.arange(n) >= n // 2, 2)[None, :, None]).sum(1)
    return float(np.where(w > .5, abs(e), 99.).min())


if __name__ == "__main__":
    task, N, begin, out = sys.argv[1], int(sys.argv[2]), time.time(), {}
    T = parts(N, gap=False, **KW)
    if task == "past":
        for where in WHERE:
            for one in ((0.,) if where == "nothing" else (3., 10., 40.)):
                r = light(T, held(N, T, where), one)
                name = where if where == "nothing" else f"{where}, one wave costs {one:g} hops"
                out[name] = r
                inner = [x for x in r if not x["at the outer end"]]
                print(name, "| outer", len(r) - len(inner), "| inner", len(inner), "| hands", [x["hand"] for x in inner], "| idle", [round(x["share on the node's idle waves"], 3) for x in inner],
                      "| shares", [[round(y, 3) for y in x["shares of the last five depths"]] for x in inner], "| level", [f"{x['level, hops']:.1e}" for x in inner], flush=True)
    elif task == "rings":
        k = np.array(list(itertools.product(range(12), repeat=3))) / 12 @ B
        for where in WHERE[:4]:
            P, one = held(N, T, where), 10.
            e = np.concatenate([np.sort(abs(np.linalg.eigvalsh(tied_on(T, P, one, k[i:i + 300]))), axis=1)[:, 0] for i in range(0, len(k), 300)])
            far = np.array([min(np.linalg.norm(q - np.array(g) @ B) for g in itertools.product((0, 1), repeat=3)) for q in k])
            lone = (e < .02) & (far > 1e-9)
            r = {"places of 1728 with a level under 0.02 hop away from rest": int(lone.sum()), "lowest level farther than a quarter of an edge from rest": float(e[far > np.linalg.norm(B[0]) / 4].min())}
            if lone.any():
                corner = np.array([.75, .5, .25]) @ B
                r["rings through a corner of the zone"] = [ring(T, P, one, corner, d) for d in ([1., 0, 0], [0, 0, 1.])]
            out[where] = r
            print(where, r, flush=True)
    else:
        k = np.concatenate([zone(6), [a * np.linalg.norm(B[0]) * np.array(d) / np.linalg.norm(d) for a in (0, .02, .05, .1, .15, .2, .3) for d in ((1, 0, 0), (1, 1, 1), (1, 1, 0), (-1, -1, -1))]])
        kk = zone(8)
        H, tie = np.einsum("kb,bij->kij", np.exp(1j * kk @ WAYS.T), T), levels(10, 8)["tie"]
        for where in WHERE[1:3]:
            P = held(N, T, where)
            net = Row(H, P, P.shape[1] // 4)
            r = [{"D": float(D), "V": 2 * float(D) * net.nodes / (tie * net.alike(D)), "lightest twin, hops": lightest(T, P, D, k)} for D in np.concatenate([[.02, .05], np.geomspace(.1, 60, 28)])]
            out[where] = {"start": 2 / (tie * net.start), "against V": r, "heaviest": max(x["lightest twin, hops"] for x in r)}
            print(where, round(out[where]["start"], 3), [(round(x["V"], 3), round(x["lightest twin, hops"], 3)) for x in r], round(time.time() - begin, 1), flush=True)
    out["seconds"] = round(time.time() - begin, 1)
    json.dump(out, open(os.path.join(HERE, "out", f"behind_{task}_{N}.json"), "w"), indent=1)
