"""Can a voxel's own half unit of spin hold one kind of end? One grain worked exactly (Q745), and a cubic net on which a pattern of the spins is set against one kind held alone (Q746).
Usage: ga_voxel.py     Energies in units of hbar v/a.
The net: H = sin k . sigma for each of K kinds, half full, and J S . sum_k s_k on every grain.
Pattern: S = 1/2 along ((-1)^x, (-1)^y, (-1)^z)/sqrt 3. It anticommutes with the hopping, so every wave has the energy +- sqrt(s^2 + (J/4)^2). A state of this kind can be written down, so the true lowest energy is not above it.
One kind held alone: the usual mean field, max over V of <sqrt(s^2 + 4 V^2)> - V^2/(3J/4); at a strong pull it gives -3J/4 - <s^2>/(3J), which is exact to that order."""
import itertools, json, math
import numpy as np
from scipy.optimize import brentq, minimize_scalar

SPIN = [np.array([[0, .5], [.5, 0]], complex), np.array([[0, -.5j], [.5j, 0]]), np.diag([.5, -.5]).astype(complex)]


def one_grain(K):
    """Exact levels of S and K spins on one grain at J = 1."""
    n = K + 1
    def on(i, m): return np.kron(np.kron(np.eye(2 ** i), m), np.eye(2 ** (n - 1 - i)))
    S = [[on(i, m) for m in SPIN] for i in range(n)]
    pulls = [sum(S[0][a] @ S[k][a] for a in range(3)) for k in range(1, n)]
    e, u = np.linalg.eigh(sum(pulls))
    low = u[:, abs(e - e[0]) < 1e-9]
    total = sum(sum(S[i][a] for i in range(n)) @ sum(S[i][a] for i in range(n)) for a in range(3))
    j2 = np.trace(low.conj().T @ total @ low).real / low.shape[1]
    return {"lowest": float(e[0]), "by hand": -(K + 2) / 4, "states": low.shape[1], "spin left over": (math.sqrt(1 + 4 * j2) - 1) / 2, "share of each kind": [float(np.trace(low.conj().T @ p @ low).real / low.shape[1] / e[0]) for p in pulls]}


def waves(points):
    """The values of s^2 on a net of points^3 waves, each once, with its share."""
    s = np.sin(2 * math.pi * (np.arange(points) + .5) / points) ** 2
    v, c = np.unique(np.add.outer(np.add.outer(s, s), s).ravel().round(12), return_counts=True)
    return v, c / c.sum()


def pattern(J, net):
    """<sqrt(s^2 + (J/4)^2)>: what each kind gains from the pattern."""
    return float(net[1] @ np.sqrt(net[0] + J * J / 16))


def alone(J, net):
    """What the one kind gains that is held by singlets, and the V that gives it."""
    f = lambda V: V * V / (.75 * J) - float(net[1] @ np.sqrt(net[0] + 4 * V * V))
    q = minimize_scalar(f, bounds=(0, 2 * J + 1), method="bounded", options={"xatol": 1e-12})
    return (-q.fun, q.x) if -q.fun > -f(0) else (-f(0), 0.)


if __name__ == "__main__":
    out = {"one grain": {K: one_grain(K) for K in range(1, 9)}}
    net = waves(64)
    rest = pattern(0, net)
    rows = {}
    for J in [.1, .3, .5, .7, 1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 8, 10, 15, 20]:
        a, V = alone(J, net)
        p = pattern(J, net)
        rows[J] = {"all eight in a pattern": -8 * p, "one of eight held alone": -7 * rest - a, "V": V, "kinds at which both cost the same": (a - rest) / (p - rest)}
    out["a net, energy a grain"] = rows
    out["pattern lower with eight kinds at every pull"] = all(r["all eight in a pattern"] < r["one of eight held alone"] for r in rows.values())
    grid = np.linspace(.1, 20, 400)
    equal = [(alone(J, net)[0] - rest) / (pattern(J, net) - rest) for J in grid]
    q = minimize_scalar(lambda J: -(alone(J, net)[0] - rest) / (pattern(J, net) - rest), bounds=(1, 6), method="bounded")
    out["most kinds for which one alone can come first"] = {"value": -q.fun, "at a pull of": q.x, "highest on the grid": float(max(equal))}
    out["gain of a wave at rest, <s>"] = {str(n): pattern(0, waves(n)) for n in (32, 64, 96)}
    out["pull at which one kind alone first gains"] = float(2 / 3 / (net[1] @ (1 / np.sqrt(net[0]))))
    json.dump(out, open("voxel.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
