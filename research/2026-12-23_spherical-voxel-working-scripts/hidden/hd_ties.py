"""Which ties of a few waves leave color, the weak force, light and spin untouched? Line Q950.

One family of left-handed two-part waves: Q, L, u^c, d^c, e^c and the right-handed neutrino's partner n^c. For every set of two, three or four
kinds: how many combinations none of the forces' turns moves, first by the labels alone (as if each wave were a kind of its own), then as ties of
one family on one voxel, 32 places in all, filled one wave to a place, with spin. Exact null spaces. Writes out/ties.json."""
import itertools, json, os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
I = lambda n: np.eye(n)
E = lambda n, i, j: np.eye(n)[:, i:i + 1] @ np.eye(n)[j:j + 1]
RAISE3, H3 = [E(3, 0, 1), E(3, 1, 2)], [np.diag([1., -1, 0]), np.diag([0., 1, -1])]
RAISE2, H2 = E(2, 0, 1), np.diag([1., -1])
KIND = {"Q": (3, 2, 1), "u": (-3, 1, -4), "d": (-3, 1, 2), "L": (1, 2, -3), "e": (1, 1, 6), "n": (1, 1, 0)}      # color, weak, six times light's label
STRANDS = {"Q": 1, "u": -1, "d": -1, "L": 0, "e": 0, "n": 0}


def turns(kind, spin):
    """Raising turns and counts of one kind of wave: color, weak, spin."""
    c, w, y = KIND[kind]
    n, s = abs(c), 2 if spin else 1
    col = (lambda m: m if c == 3 else -m.T) if n == 3 else (lambda m: np.zeros((1, 1)))
    wk = (lambda m: m) if w == 2 else (lambda m: np.zeros((1, 1)))
    k = lambda a, b, d: np.kron(np.kron(a, b), d)
    up = [k(col(m), I(w), I(s)) for m in RAISE3] + [k(I(n), wk(RAISE2), I(s))]
    down = [k(col(m.T), I(w), I(s)) for m in RAISE3] + [k(I(n), wk(RAISE2.T), I(s))]
    count = [k(col(m), I(w), I(s)) for m in H3] + [k(I(n), wk(H2), I(s)), y * np.eye(n * w * s)]
    if spin:
        up, down, count = up + [k(I(n), I(w), RAISE2)], down + [k(I(n), I(w), RAISE2.T)], count + [k(I(n), I(w), H2)]
    return up + down, [np.diag(m) for m in count]


def by_labels(kinds):
    """Combinations untouched if every wave is a kind of its own, spin left out."""
    parts = [turns(k, False) for k in kinds]
    sizes = [len(p[1][0]) for p in parts]
    count = [sum(np.multiply.outer(np.multiply.outer(np.ones(int(np.prod(sizes[:i]))), p[1][a]), np.ones(int(np.prod(sizes[i + 1:])))).ravel() for i, p in enumerate(parts)) for a in range(4)]
    keep = np.flatnonzero(np.all([abs(c) < 1e-9 for c in count], axis=0))
    if not len(keep):
        return 0
    rows = []
    for a in range(6):
        rows.append(sum(np.kron(np.kron(np.eye(int(np.prod(sizes[:i]))), p[0][a]), np.eye(int(np.prod(sizes[i + 1:]))))[:, keep] for i, p in enumerate(parts)))
    return len(keep) - np.linalg.matrix_rank(np.concatenate(rows), tol=1e-9)


def on_a_voxel(number):
    """Ties of `number` waves of one family on one voxel, sorted by kind."""
    mode, up, count, at = [], [], [], 0
    big = [np.zeros((32, 32)) for _ in range(8)]
    cnt = np.zeros((5, 32))
    for k in KIND:
        u, c = turns(k, True)
        n = len(c[0])
        for a in range(8):
            big[a][at:at + n, at:at + n] = u[a]
        cnt[:, at:at + n] = c
        mode += [k] * n
        at += n
    out = {}
    states = {}
    for s in itertools.combinations(range(32), number):
        if np.all(abs(cnt[:, s].sum(1)) < 1e-9):
            states.setdefault("".join(sorted(mode[i] for i in s)), []).append(s)
    for kinds, st in states.items():
        rows = []
        for m in big:
            target, r, c, v = {}, [], [], []
            for j, s in enumerate(st):
                for p, i in enumerate(s):
                    for q in np.flatnonzero(m[:, i]):
                        if q in s and q != i:
                            continue
                        t = list(s); t[p] = q
                        sign = (-1) ** sum(1 for x in range(number) for y in range(x) if t[y] > t[x])
                        r.append(target.setdefault(tuple(sorted(t)), len(target))); c.append(j); v.append(sign * m[q, i])
            if target:
                M = np.zeros((len(target), len(st)))
                np.add.at(M, (r, c), v)
                rows.append(M)
        free = len(st) - (np.linalg.matrix_rank(np.concatenate(rows), tol=1e-9) if rows else 0)
        if free:
            out[kinds] = int(free)
    return out


if __name__ == "__main__":
    out = {}
    for number in (2, 3, 4):
        labels = {"".join(k): int(by_labels(k)) for k in itertools.combinations_with_replacement(KIND, number) if sum(KIND[x][2] for x in k) == 0 and sum(STRANDS[x] for x in k) % 3 == 0}
        labels = {k: v for k, v in labels.items() if v}
        voxel = on_a_voxel(number) if number % 2 == 0 else {}
        out[number] = {"kinds by their labels": labels, "one family on one voxel, with spin": voxel, "independent ties there": sum(voxel.values())}
        print(number, out[number])
    four = out[4]["kinds by their labels"]
    triple = [k for k in four if sorted(STRANDS[x] for x in k) in ([0, 1, 1, 1], [-1, -1, -1, 0])]
    out["a balanced triple of strands and a lepton"] = triple
    print("triples with a lepton:", triple, "| kinds:", [len(out[n]["kinds by their labels"]) for n in (2, 3, 4)], "on one voxel:", len(out[4]["one family on one voxel, with spin"]), out[4]["independent ties there"])
    json.dump(out, open(os.path.join(HERE, "out", "ties.json"), "w"), indent=1)
