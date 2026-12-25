"""The rule of lo_sizes.py against whole matrices, on the closed block of 4 (Q493), and what a pointer does on one voxel.

Usage: lo_check.py <command> <places> <grip> <drift> <folder for the output>     or     lo_check.py pair <store> <folder for the output>
  rule    the 16 levels of the left-over halves to third order, worked with determinants: one place for a charge on each voxel and 2 charges, or four places and 8 charges
  whole   the lowest 16 levels of the whole matrix of charges and pointers, 1,536 states with one place, 3,294,720 with four
  both    puts the two side by side
  pair    two voxels joined by all four contacts, five charges: whether the electron's half unit and a left-over half are joined in second and in third order in the drift (Q494)
On such a small block rings of two and of four voxels close as well, and a state can come back to the vacuum between two events; then the vacuum's own part is taken out, as
third order asks for."""
import functools, itertools, json, os, sys, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh
from lo_medium import CLICK, LEFT, STORE, block, crossing                                                 # this one also says where the scripts of earlier sections are
from hu_run import Joined, Net, by_count
from nt_voxel import patterns
from lo_sizes import ONE, Vacuum, events, nodes, sort_out

CONTACTS, V = block(4), 4


def best_vacuum(places):
    hop, rest, n = ([np.array([[-1.0]])] * 4, np.zeros(1), 2) if places == 1 else ([crossing(k, 1.5) for k in range(4)], 4.0 * STORE, 8)
    found = sorted((Vacuum(V, CONTACTS, hop, rest, u, n) for u in patterns(CONTACTS, V)), key=lambda v: v.E)
    assert found[1].E - found[0].E > 1e-3
    return found[0], found[1].E - found[0].E


def once(voxels):
    return tuple(sorted(v for v in set(voxels) if list(voxels).count(v) % 2))


def by_rule(places, g, h):
    vac, next_one = best_vacuum(places)
    t, w = nodes(ends=(0, .05, .2, .5, 1., 1.8, 3, 5, 8, 13, 20), each=5)
    ev = events(vac, g, h)

    def turned(things):
        out = set()
        for x in things:
            out ^= {vac.at[x]}
        return tuple(sorted(out))

    def home(flips):
        """The voxels to turn over as a whole so that the signs are those of the vacuum, or None."""
        side, todo = {0: 0}, [0]
        while todo:
            v = todo.pop()
            for k in range(4):
                i = vac.at[v, k]
                a, b, _ = CONTACTS[i]
                o, s = b if a == v else a, side[v] ^ (i in flips)
                if o not in side:
                    side[o] = s
                    todo.append(o)
                elif side[o] != s:
                    return None
        return tuple(v for v in side if side[v])

    @functools.lru_cache(None)
    def mean(voxels):
        return np.linalg.det(vac.X.conj().T @ (vac.even(voxels)[:, None] * vac.X))

    @functools.lru_cache(None)
    def two(left, f1, right):
        """One stretch of time: the integral, and the integral with the time as a factor. The vacuum's own part is taken out."""
        A = np.array([np.linalg.det((vac.even(left)[:, None] * vac.X).conj().T @ q) * np.exp(l) for q, l in vac.run(f1, right, t)])
        G = home(f1)
        if G is not None:
            A = A - mean(once(left + G)) * mean(once(G + right))
        return (w * A).sum(), (w * t * A).sum()

    @functools.lru_cache(None)
    def three(left, f2, middle, f1, right):
        Y1, Y2, m = vac.run(f1, right, t), vac.run(f2, left, t), vac.even(middle)[:, None]
        Q1, L1, Q2, L2 = np.stack([q for q, _ in Y1]), np.array([l for _, l in Y1]), np.stack([q for q, _ in Y2]), np.array([l for _, l in Y2])
        A = np.linalg.det(np.einsum("smi,tmj->stij", Q2.conj(), m * Q1)) * np.exp(L2.conj()[:, None] + L1[None])
        G1, G2 = home(f1), home(f2)
        if G1 is not None:
            A = A - (np.linalg.det(np.einsum("smi,mj->sij", Q2.conj(), (vac.even(middle) * vac.even(G1))[:, None] * vac.X)) * np.exp(L2.conj()))[:, None] * mean(once(G1 + right))
        if G2 is not None:
            A = A - mean(once(left + G2)) * (np.linalg.det(np.einsum("mi,tmj->tij", ((vac.even(G2) * vac.even(middle))[:, None] * vac.X).conj(), Q1)) * np.exp(L1))[None]
        if G1 is not None and G2 is not None:
            A = A + mean(once(left + G2)) * mean(once(G2 + middle + G1)) * mean(once(G1 + right))
        return (w[:, None] * w[None] * A).sum()

    full = [functools.reduce(np.kron, [e[1].get(v, ONE) for v in range(V)]) * e[0] for e in ev]
    flips = [turned(e[2]) for e in ev]
    h1, h2, s2, h3 = (np.zeros((16, 16), complex) for _ in range(4))
    for F, e in zip(full, ev):
        c = sort_out(e[2], vac)
        if c:
            h1 += F * c[0] * mean(once(c[1] + e[3]))
    which = {}
    for i, f in enumerate(flips):
        which.setdefault(f, []).append(i)
    chains = 0
    for i, j in itertools.product(range(len(ev)), repeat=2):                                        # j first, then i, then k
        c = sort_out(ev[i][2] + ev[j][2], vac)
        if c:
            a, b = two(once(c[1] + ev[i][3]), flips[j], once(ev[j][3]))
            h2 -= full[i] @ full[j] * c[0] * a
            s2 += full[i] @ full[j] * c[0] * b
        between = turned(ev[i][2] + ev[j][2])
        for f, ks in which.items():
            if home(tuple(set(between) ^ set(f))) is None:
                continue
            for k in ks:
                c = sort_out(ev[k][2] + ev[i][2] + ev[j][2], vac)
                h3 += full[k] @ full[i] @ full[j] * c[0] * three(once(c[1] + ev[k][3]), between, once(ev[i][3]), flips[j], once(ev[j][3]))
                chains += 1
    h3 -= 0.5 * (h1 @ s2 + s2 @ h1)
    still = vac.E + g * len(CONTACTS) / 16                                                          # the part of a grip that does not depend on anything
    out = {"vacuum": vac.E, "next pattern of signs above it": next_one, "chains": chains, "not a mirror of itself by": float(max(abs(m - m.conj().T).max() for m in (h1, h2, h3)))}
    for name, m in (("to first order", h1), ("to second order", h1 + h2), ("to third order", h1 + h2 + h3)):
        out[name] = (still + np.linalg.eigvalsh((m + m.conj().T) / 2)).tolist()
    return out


def by_whole(places, g, h):
    own = np.ones((4, 4)) - np.eye(4)
    if places == 4:
        joined = Joined(CONTACTS, V, 8)
        size, moves = joined.net.size, [[by_count(CLICK[a]) for a in range(4)]] * V
        hop = lambda x: joined.apply(x, moves).reshape(size, *(4,) * V)
    else:
        occ = [sum(1 << v for v in c) for c in itertools.combinations(range(V), 2)]
        at, size, H = {o: i for i, o in enumerate(occ)}, len(occ), 0
        for a, b, k in CONTACTS:
            T = sp.lil_matrix((size, size))
            for o in occ:
                if o >> b & 1 and not o >> a & 1:
                    T[at[o ^ 1 << a ^ 1 << b], at[o]] = -1
            turn = functools.reduce(sp.kron, [sp.csr_matrix(CLICK[k] if v == a else CLICK[k].T if v == b else np.eye(4)) for v in range(V)])
            part = sp.kron(T.tocsr(), turn, format="csr")
            H = H + part + part.T
        hop = lambda x: (H @ x.ravel()).reshape(size, *(4,) * V)
    stand = np.array(list(itertools.product(range(4), repeat=V)))
    grip = g * sum(((stand[:, a] == k) & (stand[:, b] == k)).astype(float) for a, b, k in CONTACTS).reshape((4,) * V)

    def apply(z):
        x = z.reshape(size, *(4,) * V)
        y = hop(x) + grip[None] * x
        for v in range(V):                                                                          # a pointer goes from any port to any other by itself
            y = y - h * (x.sum(1 + v, keepdims=True) - x)
        return y.ravel()
    assert np.allclose(own @ np.arange(4.), np.arange(4.).sum() - np.arange(4.))
    rng, count, full = np.random.default_rng(11), [0], size * 4 ** V

    def counted(z):
        count[0] += 1
        return apply(np.asarray(z, complex))
    start = rng.normal(size=full) + 0j
    if places == 4:
        start = (start.reshape(size, -1) * np.exp(-(joined.net.rest - joined.net.rest.min()) / 8)[:, None]).ravel()
    e, x = eigsh(LinearOperator((full, full), matvec=counted, dtype=complex), k=18 if places == 1 else 16, which="SA", v0=start, tol=1e-9, ncv=48)
    i = np.argsort(e)
    miss = max(np.linalg.norm(apply(x[:, j]) - e[j] * x[:, j]) for j in i[:16])
    return {"states": full, "levels": e[i].tolist(), "times applied": count[0], "off by at most": float(miss)}


def pair(store):
    """Second and third order in the drift from the whole matrix, projected on the lowest level: the part that goes as (direction of the electron's half unit) times (that of the left-over half)."""
    contacts, D = [(0, 1, k) for k in range(4)], 16
    net = Net(contacts, 2, 5, M=store)
    H, N, own = net.matrix([[by_count(CLICK[a]) for a in range(4)]] * 2).toarray(), net.size, np.ones((4, 4)) - np.eye(4)
    drift = -np.kron(np.eye(N), np.kron(own, np.eye(4)) + np.kron(np.eye(4), own))
    left = [[sum(np.kron(np.diag(net.count[v] % 2 == m), np.kron(LEFT[x][m], np.eye(4)) if v == 0 else np.kron(np.eye(4), LEFT[x][m])) for m in (0, 1)) for x in range(3)] for v in (0, 1)]
    states = np.sort([sum(1 << p for p in c) for c in itertools.combinations(range(8), 5)])
    at, half = {int(s): i for i, s in enumerate(states)}, []
    for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]):                            # the half units of all charges together
        S = np.zeros((N, N), complex)
        for v, pattern, a, b in itertools.product(range(2), repeat=4):
            to, start, mine = 4 * v + 2 * pattern + a, 4 * v + 2 * pattern + b, 15 << 4 * v
            for i, s in enumerate(map(int, states)):
                if m[a][b] and s >> start & 1 and not (s ^ 1 << start) >> to & 1:
                    r = s ^ 1 << start
                    S[at[r | 1 << to], i] += m[a][b] / 2 * (-1) ** (bin(r & mine & (1 << start) - 1).count("1") + bin(r & mine & (1 << to) - 1).count("1"))
        half.append(np.kron(S, np.eye(D)))
    e, x = np.linalg.eigh(H)
    many = int((e < e[0] + 1e-8).sum())
    P, Q, R = x[:, :many], x[:, many:], 1 / (e[many:] - e[0])
    A, B, C = Q.conj().T @ drift @ P, P.conj().T @ drift @ P, Q.conj().T @ drift @ Q
    norm = A.conj().T @ (R[:, None] ** 2 * A)
    second = -A.conj().T @ (R[:, None] * A)
    third = A.conj().T @ (R[:, None] * (C @ (R[:, None] * A))) - (B @ norm + norm @ B) / 2
    out = {"states": N * D, "states at the lowest level": many, "store": store}
    L, S = [[P.conj().T @ (1j * m) @ P for m in v] for v in left], [P.conj().T @ m @ P for m in half]
    size = np.sqrt(np.trace(S[0] @ S[0]).real / many)
    for name, h in (("second order", second), ("third order", third)):
        t = np.array([[[np.trace(h @ L[v][a] @ S[b]).real / many / size for b in range(3)] for a in range(3)] for v in (0, 1)])
        out[name] = {"join along the same axis": float(np.trace(t.mean(0)) / 3), "largest other part": float(abs(t - np.trace(t.mean(0)) / 3 * np.eye(3)).max())}
    return out


def compare(folder, places, g, h):
    r, w = (json.load(open(os.path.join(folder, "check_%s_%s_%s_%s.json" % (x, places, g, h)))) for x in ("rule", "whole"))
    A, B = np.array(r["to third order"]), np.array(w["levels"][:16])
    off = lambda A: float(abs((A - A.mean()) - (B - B.mean())).max())
    more = {"next level of the whole matrix above the 16": w["levels"][16] - w["levels"][15]} if len(w["levels"]) > 16 else {}
    return more | {"spread of the 16 levels": float(B.max() - B.min()), "largest difference, means set equal": off(A), "its share of the spread": off(A) / float(B.max() - B.min()),
            "difference of the means": float(A.mean() - B.mean()), "share if worked to second order only": off(np.array(r["to second order"])) / float(B.max() - B.min()),
            "levels by the rule less the mean": (A - A.mean()).round(6).tolist(), "levels by the whole matrix less the mean": (B - B.mean()).round(6).tolist()}


if __name__ == "__main__":
    start, words, folder = time.time(), sys.argv[1:-1], sys.argv[-1]
    if words[0] == "pair":
        out = pair(float(words[1]))
    elif words[0] == "both":
        out = compare(folder, *words[1:])
    else:
        out = {"rule": by_rule, "whole": by_whole}[words[0]](int(words[1]), float(words[2]), float(words[3]))
    os.makedirs(folder, exist_ok=True)
    json.dump(out, open(os.path.join(folder, "check_%s.json" % "_".join(words)), "w"), indent=1)
    print(*words, json.dumps(out)[:1800], "%.0f s" % (time.time() - start))
