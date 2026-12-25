"""What the left-over halves of 16 voxels settle into, once a grip holds the rings and a grip and a drift join neighbors (Q491, Q492).

Usage: lo_order.py <command> [arguments] <folder for the output>
  signs                       for every ring of six of a closed piece with 16 voxels: the product of left-over halves that a grip gives an energy to, and its sign
  joined <a> <b>              the join alone, for a grip of either sign: energies, and the order at each of the eight waves
  leak <a> <b> <c> <sign>     hold and join: the mean sign of the rings for a drift h of 0 to 0.5 of the grip, and where it falls through one half
  plain <a> <b>               the endless net with the halves as plain arrows: the lowest wave, against no wave and against the layers (added)
The strengths are those of lo_strength.py: a g h^2 along a contact, b g h^2 across it, c g^3 for a ring. Every half is written as a half unit with three directions."""
import itertools, json, os, sys, time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import brentq, minimize
from scipy.sparse.linalg import LinearOperator, eigsh
from lo_medium import CORNERS
from lo_rings import at_home, net, rings
from lo_strength import strings, third, vacuum
from lo_sizes import events

V, CONTACTS = net(2)
D = 1 << V
SCALE = 1.                                                                                           # pushes a state far above the lowest level; all strengths here are well below it
AXES = CORNERS / np.sqrt(3)
WAVES = {"no wave": (0, 0, 0), "X1": (0, 1, 1), "X2": (1, 0, 1), "X3": (1, 1, 0), "L1": (1, 0, 0), "L2": (0, 1, 0), "L3": (0, 0, 1), "L4": (1, 1, 1)}
EVERY = np.arange(D)


def turn(letters):
    """A product of sigma_x, sigma_y, sigma_z on some voxels, {voxel: 0, 1 or 2}: which bits it changes and the numbers it gives."""
    mask, value = 0, np.ones(D, complex)
    for v, x in letters.items():
        up = 1 - 2 * (EVERY >> v & 1)
        if x == 2:
            value = value * up
        else:
            mask |= 1 << v
            if x == 1:
                value = value * 1j * up                                                             # sigma_y takes up to i down and down to - i up
    return mask, value


class Halves:
    """A sum of such products as a sparse matrix."""

    def __init__(self, terms):
        by = {}
        for number, letters in terms:
            mask, value = turn(letters)
            by[mask] = by.get(mask, 0) + number * value
        self.H = sum(sp.csr_matrix((x, (EVERY ^ m, EVERY)), shape=(D, D)) for m, x in by.items())

    def lowest(self, miss=1e-9, most=20):
        """The lowest level with all states that share it, and the next level. Lanczos can overlook states that share a level, so they are looked for one after another, each time with
        those already found pushed up. Two states share a level if they differ by less than miss."""
        found, levels, rng = np.zeros((D, 0), complex), [], np.random.default_rng(5)
        while len(levels) < most:
            start = rng.normal(size=D) + 1j * rng.normal(size=D)
            e, x = eigsh(LinearOperator((D, D), matvec=lambda z: self.H @ z + 4 * SCALE * (found @ (found.conj().T @ z)), dtype=complex), k=1, which="SA", tol=1e-12, v0=start, ncv=60)
            if levels and e[0] > levels[0] + miss:
                return levels[0], found, float(e[0] - levels[0])
            y = x[:, 0] - found @ (found.conj().T @ x[:, 0])
            found, levels = np.column_stack([found, y / np.linalg.norm(y)]), levels + [float(e[0])]
        raise RuntimeError("more than %d states share the lowest level" % most)


def join(a, b):
    out = []
    for A, B, k in CONTACTS:
        J = a * np.outer(AXES[k], AXES[k]) + b * (np.eye(3) - np.outer(AXES[k], AXES[k]))
        out += [(J[i, j], {A: i, B: j}) for i in range(3) for j in range(3) if abs(J[i, j]) > 1e-15]
    return out


def ring_terms():
    """The 32 rings of six as (sign for a positive grip, letters). The sign comes from the determinants of 16 voxels."""
    out = []
    vac = vacuum(2, "---")
    for ring in rings(V, CONTACTS, 6):
        if not at_home(V, CONTACTS, ring):
            continue
        on = [v for v, _ in ring]
        around = [next(j for j, (x, y, k) in enumerate(CONTACTS) if {x, y} == {on[i], on[(i + 1) % 6]} and k in ring[i][1] and k in ring[(i + 1) % 6][1]) for i in range(6)]
        total = {}
        for first in (0, 1):
            terms, _ = third(vac, [events(vac, 1, 0, contacts=[around[first + 2 * j]]) for j in range(3)], 3)
            for s, z in strings(terms, on).items():
                total[s] = total.get(s, 0) + z
        assert len(total) == 1
        (s, z), = total.items()
        out.append((float(np.sign(z.real)), {v: ".xyz".index(x) - 1 for v, x in zip(on, s)}, abs(z)))
    return out


def alike(x):
    """All means of products of two directions: a matrix over (voxel, axis), for one or several states of the same level."""
    x = x.reshape(D, -1)
    out = 0
    for y in x.T:
        many = np.stack([np.empty(D, complex)] * (3 * V))
        for v in range(V):
            for i in range(3):
                mask, value = turn({v: i})
                many[3 * v + i][EVERY ^ mask] = value * y
        out = out + (many.conj() @ many.T).real
    return out / x.shape[1]


def order(C):
    """The order at each wave: the mean square of the sum of all halves along the best axis for each kind of voxel, over the square of the number of voxels; and those axes."""
    cells, rng, out = list(itertools.product(range(2), repeat=3)), np.random.default_rng(3), {}
    for name, m in WAVES.items():
        s = np.array([(-1) ** np.dot(m, c) for c in cells] * 2)
        P = np.zeros((3 * V, 6))
        for v in range(V):
            P[3 * v:3 * v + 3, 3 * (v >= V // 2):3 * (v >= V // 2) + 3] = s[v] * np.eye(3)
        Q, best = P.T @ C @ P / V ** 2, (-1, None)
        for _ in range(60):
            n = rng.normal(size=(2, 3))
            n /= np.linalg.norm(n, axis=1)[:, None]
            for _ in range(400):                                                                    # climb: each of the two axes along what pulls it
                g = (Q @ n.ravel()).reshape(2, 3) + 1e-3 * n
                n = g / np.linalg.norm(g, axis=1)[:, None]
            v = n.ravel() @ Q @ n.ravel()
            if v > best[0] + 1e-12:
                best = (v, n.round(3).tolist())
        out[name] = [float(best[0]), best[1]]
    return out


def how_many(strings):
    """How many states share the level at which all these rings are right: 2 to the number of voxels less the number of rings that are independent of each other."""
    rows = [sum(((x != 2) | (x != 0) << 1) << 2 * v for v, x in l.items()) for l in strings]
    rank = 0
    while any(rows):
        top = max(rows)
        rows, rank = [min(r, r ^ top) for r in rows if r != top], rank + 1
    return 2 ** (V - rank)


def run_signs(args):
    r = ring_terms()
    mats = [Halves([(s, l)]).H for s, l, _ in r]
    worst = max(abs(a @ b - b @ a).max() for i, a in enumerate(mats) for b in mats[:i])
    e, f = (Halves([(way * s, l) for s, l, _ in r]).lowest(1e-6)[0] for way in (-1, 1))
    return {"rings": [[s, {str(v): "xyz"[i] for v, i in l.items()}, z] for s, l, z in r], "largest commutator of two rings": float(worst),
            "lowest level if all rings want plus, and minus": [e, f], "how many states share it": how_many([l for _, l, _ in r])}


def run_joined(args):
    a, b, out = float(args[0]), float(args[1]), {}
    for g in (1, -1):
        e, low, gap = Halves(join(g * a, g * b)).lowest()
        o = order(alike(low))
        single = 0
        for z in np.random.default_rng(7).normal(size=(40, 2, low.shape[1])):                       # any one state of the level, if there are several
            p = order(alike(low @ (z[0] + 1j * z[1]) / np.linalg.norm(z)))
            single = max(single, max(p[k][0] for k in p if k != "no wave") / p["no wave"][0])
        out["grip above zero" if g > 0 else "grip below zero"] = {"next level above the lowest": gap, "energy of a contact": e / len(CONTACTS),
                                                                "states at the lowest level": int(low.shape[1]), "order": o, "largest ratio found for one state of the level": single,
                                                                "strongest wave over none": max(o[k][0] for k in o if k != "no wave") / o["no wave"][0]}
    return out


def leak(a, b, c, sign, r, x):
    e, low, gap = Halves([(sign * x * x * n, l) for n, l in join(a, b)] + [(sign * c * s, l) for s, l, _ in r]).lowest()
    mean = 0
    for s, l, _ in r:
        mask, value = turn(l)
        for y in low.T:
            mean += -sign * s * np.vdot(y, (value * y)[EVERY ^ mask]).real
    return mean / len(r) / low.shape[1], gap, low


def run_leak(args):
    a, b, c, sign = float(args[0]), float(args[1]), float(args[2]), int(args[3])
    r, out = ring_terms(), {"drift over grip, mean sign of a ring, states at the lowest level, next level above it, order at the waves": []}
    for x in (.001, .01, .02, .03, .04, .05, .055, .06, .065, .07, .075, .08, .085, .09, .095, .1, .11, .12, .14, .16, .2, .25, .3):
        m, gap, low = leak(a, b, c, sign, r, x)
        o = order(alike(low))
        out["drift over grip, mean sign of a ring, states at the lowest level, next level above it, order at the waves"].append([x, float(m), int(low.shape[1]), gap, {k: round(v[0], 5) for k, v in o.items()}])
    table = out["drift over grip, mean sign of a ring, states at the lowest level, next level above it, order at the waves"]
    i = next(i for i, row in enumerate(table) if row[1] < .5)
    out["falls through one half at"] = float(brentq(lambda x: leak(a, b, c, sign, r, x)[0] - .5, table[i - 1][0], table[i][0], xtol=1e-4))
    return out


def run_plain(args):
    """The energy of a contact if the halves are plain arrows that follow a wave, for a grip of either sign (turning over all arrows of one kind of voxel takes the one into the other)."""
    a, b = float(args[0]), float(args[1])
    J = [a * np.outer(n, n) + b * (np.eye(3) - np.outer(n, n)) for n in AXES]
    level = lambda k: -np.linalg.svd(sum(np.exp(1j * (np.dot(k, CORNERS[i]) - np.dot(k, CORNERS[0]))) * J[i] for i in range(4)), compute_uv=False)[0] / 4
    rng, X = np.random.default_rng(2), np.array([np.pi / 2, 0, 0])
    found = [minimize(level, X + rng.normal(size=3) * .6, method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-14, "maxiter": 4000}) for _ in range(60)]
    best = min(found, key=lambda r: r.fun)
    return {"no wave": float(level(np.zeros(3))), "layers": float(level(X)), "corner waves": float(level(np.ones(3) * np.pi / 4)), "lowest wave": float(best.fun),
            "it lies off the layers' wave by, in its units": sorted(float(abs(x)) for x in min((best.x + G for G in np.array(list(itertools.product((-2, -1, 0, 1, 2), repeat=3))) * np.pi / 2 if len({int(round(2 * g / np.pi)) % 2 for g in G}) == 1),
                                                                           key=lambda q: min(np.linalg.norm(q - s * X[list(p)]) for p in ((0, 1, 2), (1, 0, 2), (1, 2, 0)) for s in (1, -1))) / (np.pi / 2))}


if __name__ == "__main__":
    start, command, args, folder = time.time(), sys.argv[1], sys.argv[2:-1], sys.argv[-1]
    out = {"signs": run_signs, "joined": run_joined, "leak": run_leak, "plain": run_plain}[command](args)
    os.makedirs(folder, exist_ok=True)
    json.dump(out, open(os.path.join(folder, "_".join([command] + args) + ".json"), "w"), indent=1)
    print(command, args, json.dumps(out)[:3000], "%.0f s" % (time.time() - start))
