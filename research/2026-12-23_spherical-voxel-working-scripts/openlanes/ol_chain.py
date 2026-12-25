"""Does a contact with room for one line pass light's flow by its waves? Exactly, on a small chain, against the rule. Lines Q930 and Q931.

The chain has L voxels in a row and L - 1 contacts between them. A contact holds one line one way, none, or one the other way. F kinds of wave, all with
the charge one, hop from voxel to voxel with the strength 1, and each hop changes the line on the contact it crosses by one, as Kirchhoff's law asks.
Every kind fills half of the places. A store of -M and +M on every other voxel makes it hard to lift. Half of the kinds have it the other way round, so
that no contact carries a line on the mean, which is what the rule takes for granted. A flow D = -1, 0 or 1 is led in at one end and out at the other.
  cost of a line = (E(1) + E(-1)) / 2 - E(0),       the lines' own share = the mean line on the inner contacts at D = 1.
In an open chain hops give no minus signs, so the lowest state is the same for all kinds that are alike, and counting how many of them have each filling
is enough: a hop of one of n_a kinds from the filling a to the filling b weighs (n_a (n_b + 1))^(1/2).

rule L F M     the rule of the test note, contact by contact.
exact L F M    the exact cost.  With `alike` behind it all stores are the same way round (reported, not asked).
many L F       the exact cost with no store, so that all kinds are alike and more of them can be worked (added after).
check          the exact cost a second way, with every kind and every contact written out; and without room to run out the free levels' sum.
table          the rule for k lanes beside the trial's waves on four ports, Q930.
Writes out/chain_<task>.json."""
import itertools, json, math, os, sys, time

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))


def one(L, M, t):
    """Levels of one kind on the open chain."""
    H = np.diag([M * (-1) ** (i + 1) for i in range(L)]).astype(float)
    for i in range(L - 1):
        H[i, i + 1] = H[i + 1, i] = -t
    return np.linalg.eigh(H)


def rule(L, F, M):
    t, h = 1 / math.sqrt(2), L // 2                          # a half-empty lane lets a crossing through with 1 / 2^(1/2) of its strength
    e, V = one(L, M, t)
    gain = np.array([2 * t * F * V[i, :h] @ V[i + 1, :h] for i in range(L - 1)])
    beyond = [V[c + 1:, h:].T @ V[c + 1:, :h] for c in range(L - 1)]                     # what lies right of a contact, between empty and filled levels
    lean = 2 * np.einsum("aij,bij,ij->ab", beyond, beyond, 1 / (e[h:, None] - e[None, :h]))
    push = np.linalg.solve(np.diag(1 / gain) + F * lean, np.ones(L - 1))
    return {"cost for each contact": push.sum() / 2 / (L - 1), "the lines' own share": float(np.mean(push / gain)), "waves alone": .5 * np.linalg.inv(F * lean).sum() / (L - 1),
            "lines alone": float(gain.mean() / 2)}


def fillings(L, n):
    """All ways to give n like kinds one filling each, how many of them sit on each voxel, and the hops."""
    fill = [f for f in itertools.product((0, 1), repeat=L) if 2 * sum(f) == L]
    at = {f: i for i, f in enumerate(fill)}
    to = [[at[f[:i] + (f[i + 1], f[i]) + f[i + 2:]] for i in range(L - 1) if f[i] != f[i + 1]] for f in fill]
    sets = list(itertools.combinations_with_replacement(range(len(fill)), n))
    where, r, c, x = {s: i for i, s in enumerate(sets)}, [], [], []
    for i, s in enumerate(sets):
        for a in set(s):
            for b in to[a]:
                new = list(s)
                new.remove(a)
                r.append(where[tuple(sorted(new + [b]))]); c.append(i); x.append(-math.sqrt(s.count(a) * (s.count(b) + 1)))
    return np.array([np.sum([fill[a] for a in s], 0) for s in sets]), sp.csr_matrix((x, (r, c)), (len(sets),) * 2)


def exact(L, F, M, alike=False, room=1, tol=1e-9):
    N, T = fillings(L, F // 2)
    store = N @ [M * (-1) ** (i + 1) for i in range(L)]
    left = np.cumsum(N, 1)[:, :-1]
    out = {"states written": len(N) ** 2}
    for D in (0, 1, -1) if alike else (0, 1):
        ok = np.ones((len(N),) * 2, bool)
        for c in range(L - 1):
            ok &= abs(D + left[:, None, c] + left[None, :, c] - (c + 1) * F // 2) <= room
        at = np.nonzero(ok.ravel())[0]
        diag = (store[:, None] + (1 if alike else -1) * store[None]).ravel()[at]
        psi = np.zeros((len(N),) * 2)

        def times(v):
            psi.ravel()[at] = v.ravel()
            return (T @ psi + (T @ psi.T).T).ravel()[at] + diag * v.ravel()
        e, v = eigsh(LinearOperator((len(at),) * 2, times, dtype=float), 1, which="SA", tol=tol, v0=np.ones(len(at)), ncv=24)
        p = np.zeros((len(N),) * 2)
        p.ravel()[at] = v[:, 0] ** 2
        a, b = p.sum(1), p.sum(0)
        lines = [D + a @ left[:, c] + b @ left[:, c] - (c + 1) * F / 2 for c in range(L - 1)]
        full = [float(sum(p[abs(D + left[:, None, c] + left[None, :, c] - (c + 1) * F // 2) == n].sum() * n * n for n in range(1, room + 1))) for c in range(L - 1)]
        out[f"D = {D}"] = {"energy": float(e[0]), "states with room": len(at), "line on each contact": lines, "lines squared": full}
    up = out["D = 1"]["energy"]
    down = out["D = -1"]["energy"] if alike else up          # with half of the stores turned round, turning all charges round gives the same chain
    out["cost for each contact"] = ((up + down) / 2 - out["D = 0"]["energy"]) / (L - 1)
    own = np.mean(out["D = 1"]["line on each contact"])
    out["the lines' own share"] = float((own - np.mean(out["D = -1"]["line on each contact"])) / 2 if alike else own)
    return out


def many(L, F, tol=1e-10):
    """As exact(), with one group of F kinds and no store."""
    N, T = fillings(L, F)
    left, e = np.cumsum(N, 1)[:, :-1] - np.arange(1, L) * F // 2, {}
    for D in (0, 1):
        at = np.nonzero(np.all(abs(D + left) <= 1, 1))[0]
        x, v = eigsh(T[at][:, at], 1, which="SA", tol=tol, v0=np.ones(len(at)))
        e[D] = float(x[0]), (v[:, 0] ** 2) @ (D + left[at]).mean(1), len(at)
    return {"rule": rule(L, F, 0.), "states with room": e[0][2], "cost for each contact": (e[1][0] - e[0][0]) / (L - 1), "the lines' own share": float(e[1][1])}


def table(kinds=24, places=6, gain=1.17004702, v=4 / 3, volume=16 / (3 * 3 ** .5), load=(.3123, .1032, .1768), line=113.40):
    """Q930. Two nets, the voxels' and the gaps', side by side. k open lanes at each contact store e^2 E / (2 k^2), with E what all waves gain there."""
    each = 2 * 4 * math.pi * v * (4 / 3) / volume / (kinds * places * gain)
    waves = 8 * (2 * places * load[0] + load[1] - load[2])
    return {"what k lanes add to light's line": {k: each * k * k for k in range(1, 9)}, "the trial's waves": waves, "left for the lines": line - waves,
            "lanes for that at every port": math.sqrt((line - waves) / each), "of the kind of section 9FD": 2 * math.sqrt((line - waves) / each),
            "section 9FD's formula, lanes of its kind at every port": (line - waves) / 2 * 6 ** .5 / (4 * math.pi) * 2}


def written_out(L, F, M, D, alike=False):
    """Every kind and every contact by itself; F kinds one after the other, signs from the order of the places kept."""
    fill = [f for f in itertools.product((0, 1), repeat=L) if 2 * sum(f) == L]
    states = [s for s in itertools.product(range(len(fill)), repeat=F) if all(abs(D + sum(sum(fill[a][:c + 1]) for a in s) - (c + 1) * F // 2) <= 1 for c in range(L - 1))]
    at, H = {s: i for i, s in enumerate(states)}, np.zeros((len(states),) * 2)
    for i, s in enumerate(states):
        for kind, a in enumerate(s):
            f, turn = fill[a], -1 if kind >= F // 2 and not alike else 1
            H[i, i] += turn * M * sum((-1) ** (x + 1) * f[x] for x in range(L))
            for x in range(L - 1):
                if f[x] != f[x + 1]:
                    j = at.get(s[:kind] + (fill.index(f[:x] + (f[x + 1], f[x]) + f[x + 2:]),) + s[kind + 1:])
                    if j is not None:
                        H[j, i] -= 1                         # neighbors in one kind's order, so no sign
    return float(np.linalg.eigvalsh(H)[0])


def check():
    out = {}
    for L, F, M in ((4, 2, .3), (4, 4, .3), (6, 2, .1)):
        a, b = exact(L, F, M), [written_out(L, F, M, D) for D in (0, 1, -1)]
        out[f"{L} voxels, {F} kinds, store {M}"] = {"largest difference": max(abs(a["D = 0"]["energy"] - b[0]), abs(a["D = 1"]["energy"] - b[1]), abs(b[1] - b[2]))}
    free = exact(4, 4, .3, room=99)["D = 0"]["energy"]
    out["with room for any number of lines, less the free levels' sum"] = free - 4 * one(4, .3, 1.)[0][:2].sum()
    return out


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    if task == "check":
        out = check()
    elif task == "table":
        out = table()
    elif task == "many":
        out = many(int(sys.argv[2]), int(sys.argv[3]))
    else:
        L, F, M = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
        out = rule(L, F, M) if task == "rule" else {"rule": rule(L, F, M)} | exact(L, F, M, "alike" in sys.argv)
    out["seconds"] = round(time.time() - start, 1)
    print("_".join(sys.argv[1:]), json.dumps({k: v for k, v in out.items() if not k.startswith("D =")}))
    json.dump(out, open(os.path.join(HERE, "out", "chain_" + "_".join(sys.argv[1:]) + ".json"), "w"), indent=1)
