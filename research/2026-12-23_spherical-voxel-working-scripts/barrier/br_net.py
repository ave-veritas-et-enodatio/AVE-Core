"""Top speeds of the light halves of rows with steps through the ports or inside the voxel, and steps that are drawn at every voxel anew. Lines Q936, Q939.

One side of a row of N waves on the four-port net, families written out. For the one hand a step from depth to depth is a matrix A[n] from n + 1 to n and
B[n] from n to n + 1, for the other hand the reverse with the matrices turned over, so that all levels are real. In the terms of ../ohms/oh_load.py:
A = plain + wound, B = plain - wound for a row with all steps inside.

speeds [DELTA]      Q936. Rows for the electron, the muon and the tau, off balance by DELTA hops: the slope of a light half's level at rest, from the
                    slopes of the net's matrices between the light half's two spin states. Then rows whose steps turn three families into one another.
weaker Z ...        added after: the same rows with every crossing weakened to Z of itself, as jitter weakens it in the mean, and rows that turn three
                    families into one another by steps through the ports.
alike N G COUNT [MORE]     Q939. The same steps at every voxel: the three losses of COUNT draws, from the waves at rest alone. Steepness 2.1; with
                    MORE = plain the other hand's step has the favored one's sign, with wound (the usual one) the other.
anew L N G SEED [MORE]     Q939. One draw with new steps at every one of 2 L^3 voxels.
Writes out/<task>.json."""
import json, math, os, sys, time

import numpy as np
from scipy.linalg import lu_factor, lu_solve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms"), os.path.join(HERE, "..", "wound")]
from br_loads import inside                                  # noqa: E402
from oh_load import E4, UP, WAYS, hop, parts, scaled         # noqa: E402
from wo_strand import I2, X, Z                               # noqa: E402

TO = [(0, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]         # the cell of the voxel behind each port, as in ../openlanes/ol_draws.py
LOSSES = {"electron": 12.739, "muon": 7.39, "tau": 4.60}     # nepers over both sides
WAVES, TIED, MOST = 17.76, 1.232, .9                         # from br_loads.py: waves a side, `tied`; and the strong step, in hops
TURN = np.kron(Z, I2) @ (np.eye(4) + np.kron(X, I2)) / 2      # from the one hand to the other


def steps(rng, N, g, r, sign=-1, f=3, a=MOST):
    """The steps of one voxel: strong ones A, weak ones B, each with a chance part of strength g that turns the families into one another."""
    draw = lambda: (rng.normal(size=(N - 1, f, f)) + 1j * rng.normal(size=(N - 1, f, f))) / math.sqrt(2 * f)
    return a * (np.eye(f) + g * draw()), sign * a / r * (np.eye(f) + g * draw())


def ladder(A, B, store=0.):
    """A voxel's inner part: depth, then the four waves of a depth, then family."""
    N, f = len(A) + 1, A.shape[-1]
    M = np.zeros((N, N, f, f), complex)
    M[range(N - 1), range(1, N)], M[range(1, N), range(N - 1)] = -A, -B
    M[range(N), range(N)] = store * np.eye(f)
    H = np.einsum("nmab,ij->niamjb", M, TURN).reshape(4 * N * f, -1)
    return H + H.conj().T


def still(N, inner, f, tied=TIED, store=4.):
    """Nine matrices of the net with the same inner part at every voxel, every crossing alike at all depths and for all families."""
    T = np.zeros((9, 8 * N * f, 8 * N * f), complex)
    same = np.kron(np.eye(N), np.kron(np.kron(Z, I2), np.eye(f)))
    T[0] = np.kron(I2, inner + store * same)
    for i in range(4):
        h = np.kron(np.eye(N), np.kron(hop(E4[i], tied), np.eye(f)))
        T[1 + i], T[5 + i] = np.kron(UP, h), np.kron(UP.T, h.conj().T)
    return T


def slopes(T, N, count, u=(.3, -.5, .81)):
    """The slopes of the `count` levels at the outer end that lie nearest nought at rest."""
    u = np.array(u) / np.linalg.norm(u)
    e, V = np.linalg.eigh(T.sum(0))
    near = V[:, np.argsort(abs(e))[:2 * count]]
    place = np.repeat(np.arange(N), T.shape[1] // (2 * N))
    place = np.tile(place, 2)
    p, U = np.linalg.eigh(near.conj().T @ (place[:, None] * near))
    outer = near @ U[:, :count]
    D = sum(1j * (WAYS[b] @ u) * T[b] for b in range(9))
    s = np.linalg.eigvalsh(outer.conj().T @ D @ outer)
    return s, np.sort(abs(e))[:2 * count], p


def order(T, N):
    """oh_load's order is voxel or neighbor within a depth last to first: side, depth, sublattice, waves. Here: sublattice, depth, waves."""
    n = np.arange(8 * N).reshape(N, 2, 4).transpose(1, 0, 2).ravel()
    return T[:, n][:, :, n]


def joint(H, P, f):
    """What is left between the outer and the inner waves at rest when all others are worked in, as three losses."""
    lu = lu_factor(H, overwrite_a=True)
    M = np.linalg.inv(P.conj().T @ lu_solve(lu, P))
    s = np.linalg.svd(M[:2 * f, 2 * f:], compute_uv=False)
    return (-np.log(s.reshape(f, 2)).mean(1)).tolist()


def at_rest(N, r, f, voxels, sign=-1):
    """The waves at rest of the still row without families, outer pair first, laid evenly over all voxels."""
    A, B = MOST * np.ones((N - 1, 1, 1)), sign * MOST / r * np.ones((N - 1, 1, 1))
    e, V = np.linalg.eigh(ladder(A, B))
    four = V[:, np.argsort(abs(e))[:4]]
    p, U = np.linalg.eigh(four.conj().T @ (np.repeat(np.arange(N), 4)[:, None] * four))
    return np.tile(np.kron(four @ U, np.eye(f)), (voxels, 1)) / math.sqrt(voxels)


def net(L, inner, f, tied=TIED):
    """The whole net, 2 L^3 voxels, closed on itself; `inner` holds the inner part of each voxel."""
    n = inner.shape[-1]
    H = np.zeros((2 * L ** 3 * n,) * 2, complex)
    at = lambda c, s: n * (2 * np.ravel_multi_index(tuple(np.array(c) % L), (L,) * 3) + s)
    N = n // (4 * f)
    same = 4 * np.kron(np.eye(N), np.kron(np.kron(Z, I2), np.eye(f)))
    hops = [np.kron(np.eye(N), np.kron(hop(E4[i], tied), np.eye(f))) for i in range(4)]
    for v, c in enumerate(np.ndindex(L, L, L)):
        for s in (0, 1):
            a = at(c, s)
            H[a:a + n, a:a + n] += inner[2 * v + s] + same
        for i in range(4):
            a, b = at(c, 0), at(np.array(c) + TO[i], 1)
            H[a:a + n, b:b + n] += hops[i]
            H[b:b + n, a:a + n] += hops[i].conj().T
    return H


def speeds(delta):
    out, N = {"off balance by, hops": delta}, 60
    for sort in ("wound", "ports", "inside"):
        row = {}
        for name, loss in LOSSES.items():
            r = math.exp(loss / WAVES)
            kw = {k: x for k, x in (inside(1., r, TIED) if sort == "inside" else scaled(1., r, sort, TIED)).items() if k != "j"}
            s, e, p = slopes(order(parts(N, gap=False, store=4 + delta, **kw), N), N, 2)
            row[name] = {"steepness": r, "top speed": float(abs(s).mean()), "its two slopes": s.tolist(), "levels at rest": e.tolist()}
        v = [x["top speed"] for x in row.values()]
        out[sort] = row | {"largest difference over the electron's speed": (max(v) - min(v)) / v[0]}
    # my own row against oh_load's, and families that mix
    r = math.exp(LOSSES["electron"] / WAVES)
    one = still(7, ladder(MOST * np.ones((6, 1, 1)), -MOST / r * np.ones((6, 1, 1)), 0.), 1)
    ref = order(parts(7, gap=False, store=4., **{k: x for k, x in inside(1., r, TIED).items() if k != "j"}), 7)
    out["my row against that of oh_load.py"] = float(np.max(abs(one - ref)))
    rng, mix = np.random.default_rng(936), []
    for d in (0., delta):
        for g in (.25, .5, 1., 2.):
            for _ in range(5):
                N = 17
                A, B = steps(rng, N, g, r)
                s, e, p = slopes(still(N, ladder(A, B, d), 3), N, 6)
                mix.append({"off balance": d, "mixing": g, "slopes over the electron's top speed": (s / (4 * TIED / 3)).tolist(), "levels at rest": e.tolist(), "places of the twelve": p.tolist()})
    out["families that mix"] = mix
    out["largest departure from one speed, families that mix"] = max(max(abs(abs(x) - 1) for x in m["slopes over the electron's top speed"]) for m in mix)
    return out


def weaker(zs):
    """Top speeds over 4 `tied` / 3. The two sorts of ../ohms/oh_load.py with steps through the ports, and the two with all steps inside."""
    out, N, f = {}, 60, 3
    for sort, make in (("ports", scaled), ("wound", scaled), ("inside, plain", inside), ("inside, wound", inside)):
        for z in zs:
            row = {}
            for name, loss in LOSSES.items():
                r, more = math.exp(loss / WAVES), sort.split()[-1]
                kw = {k: x for k, x in (make(1., r, more, TIED) if make is scaled else make(1., r, TIED, more)).items() if k != "j"}
                T = order(parts(N, gap=False, **kw), N)
                T[1:] *= z
                s, e, _ = slopes(T, N, 2)
                row[name] = {"top speed": float(abs(s).mean() / (4 * TIED / 3)), "level at rest": float(e.max())}
            out[f"{sort}, crossings {z:g}"] = row
    rng, N, worst = np.random.default_rng(937), 25, 0.
    for _ in range(10):                                      # M = 4 - z P - W with P = 4 + the steps through the ports, W wound steps inside
        c, w = [x * (np.eye(f) + .5 * (rng.normal(size=(N - 1, f, f)) + 1j * rng.normal(size=(N - 1, f, f))) / math.sqrt(2 * f)) for x in (.17, .2)]
        P, W = np.zeros((2, N, N, f, f), complex)
        P[range(N), range(N)] = np.eye(f)
        P[range(N - 1), range(1, N)], P[range(1, N), range(N - 1)] = c, c.conj().swapaxes(1, 2)
        W[range(N - 1), range(1, N)], W[range(1, N), range(N - 1)] = w, -w.conj().swapaxes(1, 2)
        flat = lambda x: x.swapaxes(1, 2).reshape(N * f, N * f)
        z = .9
        _, s, V = np.linalg.svd(4 * np.eye(N * f) - 4 * z * flat(P) - flat(W))
        light = V[-f:].conj().T
        v = np.linalg.eigvalsh(light.conj().T @ (z * flat(P)) @ light)
        worst = max(worst, float(np.max(abs(v - 1))))
        out.setdefault("families that mix through the ports, crossings 0.9", []).append({"least three": s[-f:].tolist(), "next": float(s[-f - 1]), "top speeds": v.tolist()})
    return out | {"largest departure, families that mix through the ports": worst}


STEEP = 2.1                                                  # fixed for Q939


def alike(N, g, count, sign):
    f = 3
    P, out = at_rest(N, STEEP, f, 1, sign), []
    for seed in range(1, count + 1):
        out.append(joint(ladder(*steps(np.random.default_rng([939, seed]), N, g, STEEP, sign)), P, f))
    x = np.array(out)
    return {"losses": out, "spread": (x.max(1) - x.min(1)).tolist(), "mean spread": float((x.max(1) - x.min(1)).mean()), "mean loss": float(x.mean())}


def anew(L, N, g, seed, sign):
    f, V = 3, 2 * L ** 3
    rng = np.random.default_rng([939, seed])
    inner = np.array([ladder(*steps(rng, N, g, STEEP, sign)) for _ in range(V)])
    x = joint(net(L, inner, f), at_rest(N, STEEP, f, V, sign), f)
    return {"losses": x, "spread": max(x) - min(x)}


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    if task == "speeds":
        out = speeds(float(sys.argv[2]) if len(sys.argv) > 2 else .22)
    elif task == "weaker":
        out = weaker([float(x) for x in sys.argv[2:]])
    else:
        sign = 1 if sys.argv[-1] == "plain" else -1
        out = alike(int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sign) if task == "alike" else anew(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sign)
    out["seconds"] = round(time.time() - start, 1)
    print(json.dumps({k: v for k, v in out.items() if k != "families that mix"}, default=float)[:2500])
    json.dump(out, open(os.path.join(HERE, "out", "_".join(sys.argv[1:]) + ".json"), "w"), indent=1, default=float)
