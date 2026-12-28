"""Asked by the independent check of 2026-12-28 (its point S2): does light stay even, and do 377 ohms stay, once a foam's corners are free and walls may lean?

One voxel of Kelvin's foam, repeated without end. Free: its 6 corners, the middle point of each of its 7 walls (so walls can bow), and the shape of the box at a fixed room of 1.
A wall is a capacitor whose gap is the whole way between its two voxels, a seam a coil round the triangle of its three voxels, both counted by what stands across:
C = A.d/d^2 with A the wall as a vector, K = l.T/T^2 with T the triangle as a vector. While each wall stands square to its way these are area/gap and length/triangle, and then
sum of A d = the room and sum of l T = the room, in every direction (an identity). Nothing is stepped in time: least level by Newton's rule, and light's pace at long waves from the
circuit itself.

se_lean.py            all cases, out/se_lean.txt"""
import itertools
import os
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
a = 2 ** (1 / 3)
WAYS = np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1], [2, 0, 0], [0, 2, 0], [0, 0, 2]]) * a / 2      # to one of each two neighbors: 4 hexagons, 3 squares
V24 = np.array([p for q in itertools.product((-1, 1), repeat=2) for r in ((0, q[0], 2 * q[1]), (0, 2 * q[1], q[0])) for p in (r, (r[1], r[0], r[2]), (r[1], r[2], r[0]))]) * a / 4
V24 = np.unique(np.round(V24, 12), axis=0)
assert len(V24) == 24
GRID = np.array([p for p in itertools.product(range(-2, 3), repeat=3)])
BCC = np.array([p for p in GRID if len({x % 2 for x in p}) == 1]) * a / 2                                       # voxels near the first one

# the corners that are the same but for a step of the net
reps, kind, step = [], [], []
for v in V24:
    for k, r in enumerate(reps):
        d = v - r
        if np.abs(BCC - d).sum(1).min() < 1e-9:
            kind.append(k), step.append(d)
            break
    else:
        kind.append(len(reps)), step.append(np.zeros(3)), reps.append(v)
reps, kind, step = np.array(reps), np.array(kind), np.array(step)
assert len(reps) == 6


def around(n, idx):
    """corners of one wall in order round its way n"""
    e = np.linalg.svd(n[None])[2][1:]
    m = V24[idx].mean(0)
    t = np.arctan2((V24[idx] - m) @ e[1], (V24[idx] - m) @ e[0])
    o = [idx[i] for i in np.argsort(t)]
    p = V24[o]
    A = sum(np.cross(p[i] - m, p[(i + 1) % len(p)] - m) for i in range(len(p))) / 2
    return o if A @ n > 0 else o[::-1]


RING = [around(w, [i for i, v in enumerate(V24) if abs(v @ w - w @ w / 2) < 1e-9]) for w in WAYS]
assert [len(r) for r in RING] == [6] * 4 + [4] * 3

# seams: each lies between the first voxel and two more; one of each kind (12)
SEAM = []
for i, j in itertools.combinations(range(24), 2):
    others = [b for b in BCC if b @ b > 0 and all(abs(V24[k] @ b - b @ b / 2) < 1e-9 for k in (i, j))]
    if len(others) == 2 and abs(np.linalg.norm(V24[i] - V24[j]) - a / 2 ** 1.5) < 1e-9:
        key = {tuple(sorted(tuple(np.round(q - o, 6) + 0.0) for q in (np.zeros(3), *others))) for o in (np.zeros(3), *others)}
        if not any(key & k for *_, k in SEAM):
            SEAM.append((i, j, others[0], others[1], key))
assert len(SEAM) == 12


def way_of(b):
    """which way, and its sign, for a step b between two neighbors"""
    for k, w in enumerate(WAYS):
        for s in (1, -1):
            if np.abs(b - s * w).max() < 1e-6:
                return k, s
    raise ValueError(b)


LOOP = []                                                                       # for each seam: three ways, each with its sign and the voxel it starts from
for i, j, p, q, _ in SEAM:
    if np.cross(p, q) @ (V24[j] - V24[i]) < 0:
        p, q = q, p
    LOOP.append((i, j, p, q, [(*way_of(p), np.zeros(3)), (*way_of(q - p), p), (*way_of(-q), q)]))


def shape(x, box):
    """places of the 24 corners, the walls' middles and the ways, from the free numbers"""
    u, m = x[:18].reshape(6, 3), x[18:39].reshape(7, 3)
    M = np.eye(3)
    if box is not None:
        M = M + np.array([[box[0], box[3], box[4]], [box[3], box[1], box[5]], [box[4], box[5], box[2]]])
        M = M / np.linalg.det(M) ** (1 / 3)
    P = (reps[kind] + u[kind] + step) @ M.T
    mid = np.array([V24[r].mean(0) + u[kind[r]].mean(0) for r in RING]) + m
    return P, mid @ M.T, WAYS @ M.T, M


def parts(x, box):
    """film: the pieces of each wall as vectors; C and K of the circuit"""
    P, mid, W, M = shape(x, box)
    pieces, C, A = [], [], []
    for r, m, w in zip(RING, mid, W):
        p = P[r] - m
        t = np.cross(p, np.roll(p, -1, 0)) / 2
        pieces.append(t)
        A.append(t.sum(0))
        C.append(t.sum(0) @ w / (w @ w))
    K, T = [], []
    for i, j, p, q, _ in LOOP:
        t = np.cross(M @ p, M @ q) / 2
        K.append((P[j] - P[i]) @ t / (t @ t))
        T.append(t)
    return np.concatenate(pieces), np.array(C), np.array(K), np.array(A), np.array(T), W, P


def film(pieces, eps):
    s = np.linalg.norm(pieces, axis=1)
    return (s + eps * pieces[:, 2] ** 2 / s).sum()                              # a wall pulls by 1 + eps cos^2 of the lean between its own way and z


KS = np.array(list(itertools.product((np.arange(6) + .5) / 6, repeat=3))) - .5
REC = 2 * np.pi * np.linalg.inv(np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) * a / 2)
CURL = None


def curls(k0):
    """three walls round each seam at a wave k0 (measured in the box at rest, for the phases only count steps of the net)"""
    D = np.zeros((len(k0), 12, 7), complex)
    for e, (_, _, _, _, loop) in enumerate(LOOP):
        for w, s, o in loop:
            start = o if s > 0 else o - WAYS[w]
            D[:, e, w] += s * np.exp(1j * k0 @ start)
    return D


def noise(C, K):
    """light's noise of the voxel in beats, springs, and its slopes with C and K"""
    global CURL
    if CURL is None:
        CURL = curls(KS @ REC.T)
    r = 1 / np.sqrt(C)
    D = CURL * r
    S = np.einsum("kei,e,kej->kij", D.conj(), K, D)
    w2, v = np.linalg.eigh(S)
    w = np.sqrt(np.maximum(w2, 0))
    on = w > 1e-5
    E = w.sum() / 2 / len(S)
    dC = -np.einsum("km,kim->i", np.where(on, w, 0), abs(v) ** 2) / C / 4 / len(S)
    f = np.einsum("kei,kim->kem", D, v)
    dK = np.einsum("km,kem->e", np.where(on, 1 / np.where(on, w, 1), 0), abs(f) ** 2) / 4 / len(S)
    return E, dC, dK


def slope(z, eps, f, light, held, h=1e-5):
    """slope of the level; walls and circuit by the chain rule, places by small steps both ways"""
    def geo(z):
        pieces, C, K, *_ = parts(z[:39], z[39:] if held is None else held)
        return film(pieces, eps), C, K
    if light:
        _, C, K = geo(z)
        _, dC, dK = noise(C, K)
    g = np.zeros_like(z)
    for i in range(len(z)):
        d = np.zeros_like(z)
        d[i] = h
        up, dn = geo(z + d), geo(z - d)
        g[i] = f * (up[0] - dn[0]) / (2 * h)
        if light:
            g[i] += (dC @ (up[1] - dn[1]) + dK @ (up[2] - dn[2])) / (2 * h)
    return g


def rest(eps=0.0, f=1.0, light=False, held=None):
    """least level by Newton's rule, the box free or held in a shape; idle numbers (a common shift, turns of the box) are left out by a floor on what counts as stiff"""
    n = 45 if held is None else 39
    z = np.zeros(n)
    for turn in range(12):
        g = slope(z, eps, f, light, held)
        H = np.array([(slope(z + d, eps, f, light, held) - slope(z - d, eps, f, light, held)) / 2e-4 for d in np.eye(n) * 1e-4])
        w, v = np.linalg.eigh((H + H.T) / 2)
        on = abs(w) > 1e-3 * f
        move = v[:, on] @ ((v[:, on].T @ g) / w[on])
        z = z - move * min(1, .1 / max(abs(move).max(), 1e-12))
        if abs(move).max() < 1e-9:
            break
    box = z[39:] if held is None else held
    return parts(z[:39], box), shape(z[:39], box)[3], w[on].min()


def hold():
    """does light's noise hold the voxel's shape at a held room? softest ways to move with corners, middles and box free, for films of 0, 0.5 and 1 N"""
    z = np.zeros(45)
    N = noise(*parts(np.zeros(39), None)[1:3])[0]
    out = []
    for f in (0.0, 0.5, 1.0):
        H = np.array([(slope(z + d, 0.0, f * N / A1, True, None) - slope(z - d, 0.0, f * N / A1, True, None)) / 2e-3 for d in np.eye(45) * 1e-3])
        w = np.linalg.eigvalsh((H + H.T) / 2)
        out.append(f"   film of {f:g} N: {(w < -1e-3).sum()} ways under nought, the lowest {w[0]:+.3f} beats")
    return out


def pace(C, K, M, way, k=2e-3):
    """light's two paces along a way, from the circuit itself at a wave much longer than a voxel"""
    q = np.asarray(way, float)
    q = q / np.linalg.norm(q) * k
    D = curls((M.T @ q)[None])[0] / np.sqrt(C)
    w = np.sqrt(np.maximum(np.linalg.eigvalsh(D.conj().T @ (K[:, None] * D)), 0))
    return np.sort(w)[1:3] / k                                                  # the lowest is nought: the voltage's own


def tell(tag, got):
    (pieces, C, K, A, T, W, P), M, soft = got
    e = np.einsum("l,la,lb->ab", C, W, W)                                       # epsilon, and one over mu, of the foam as a whole
    m = np.einsum("e,ea,eb->ab", K, T, T)
    lean = np.degrees(np.arccos(np.clip([x @ w / np.linalg.norm(x) / np.linalg.norm(w) for x, w in zip(A, W)], -1, 1)))
    vz, vx = pace(C, K, M, (0, 0, 1)), pace(C, K, M, (1, 0, 0))
    three = lambda q: " ".join(f"{n} {100 * (q[i, i] - 1):+.3f}" for i, n in enumerate("xyz"))
    ohm = lambda a, b: 100 * (1 / np.sqrt(e[a, a] * m[b, b]) - 1)               # ohms = root of mu over epsilon
    return [tag, f"   walls {np.linalg.norm(pieces, axis=1).sum():.5f}; box {np.round(100 * (np.diag(M) - 1), 3) + 0.0} per cent; walls lean by up to {lean.max():.3f} degrees",
            f"   epsilon less 1, per cent: {three(e)};  one over mu less 1: {three(m)}",
            f"   light's pace less c, per cent: along z {100 * (vz[0] - 1):+.3f} {100 * (vz[1] - 1):+.3f}; along x {100 * (vx[0] - 1):+.3f} {100 * (vx[1] - 1):+.3f}",
            f"   ohms less 377, per cent: along z {ohm(0, 1):+.3f}; along x, electric side on y {ohm(1, 2):+.3f}, on z {ohm(2, 1):+.3f}; softest way to move {soft:.3f}"]


A1 = film(parts(np.zeros(39), None)[0], 0.0)
STRETCH = np.array([-.005, -.005, .01, 0, 0, 0])                                # one per cent longer along z at the same room
CASES = [("film alone, all walls pull alike, box free", 0.0, False, None), ("film alone, a wall pulls up to 1 per cent harder, the more it looks along z, box free", 0.01, False, None),
         ("the same, box held", 0.01, False, np.zeros(6)), ("film alone, all walls pull alike, box held 1 per cent longer along z at the same room", 0.0, False, STRETCH),
         ("light's noise and a film of 1 N, all walls pull alike, box free", 0.0, True, None), ("light's noise and a film of 1 N, up to 1 per cent harder along z, box free", 0.01, True, None),
         ("light's noise and a film of 1 N, all walls pull alike, box held 1 per cent longer along z", 0.0, True, STRETCH)]


def case(k):
    if k == len(CASES):
        return ["light's noise at a held room, ways to move the corners, middles and box"] + hold()
    tag, eps, light, held = CASES[k]
    return tell(tag, rest(eps, noise(*parts(np.zeros(39), None)[1:3])[0] / A1 if light else 1.0, light, held))


if __name__ == "__main__":
    out = [f"Kelvin's foam, flat walls: {A1:.5f} walls a voxel, light's noise {noise(*parts(np.zeros(39), None)[1:3])[0]:.3f} beats with springs on this grid of waves"]
    with Pool(4) as p:
        for r in p.map(case, [6, 5, 4, 7, 3, 2, 1, 0], chunksize=1)[::-1]:
            out += r
    print("\n".join(out))
    open(f"{HERE}/out/se_lean.txt", "w").write("\n".join(out) + "\n")
