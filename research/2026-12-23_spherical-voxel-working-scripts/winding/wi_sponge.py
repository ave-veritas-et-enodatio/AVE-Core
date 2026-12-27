"""Q2623. Does a sponge wind plus against minus by its shape alone? A weightless wave of each hand in a voltage that is plus on one net of tunnels and minus on the
other. gyroid: the three-port net and its mirror image, V = V0 (sin x cos y + sin y cos z + sin z cos x). diamond: two four-port nets alike in shape,
V = V0 (cos x cos y cos z - sin x sin y sin z). Speeds at long waves, by plane waves. Also the flicker: which sponge would the waves rather have?
Units: contacts of one net's voxels, energies in hops (h-bar c over a contact). Writes out/sponge.json."""
import itertools
import numpy as np
from wi_net import S, save

TWO = 2 * np.pi
# strength of each plane wave of the voltage, for V0 = 1, G in units of 2 pi / a
def term(f, m=16, reach=99):
    x = np.stack(np.meshgrid(*[np.arange(m) * TWO / m] * 3, indexing='ij'), -1)
    F = np.fft.fftn(f(x[..., 0], x[..., 1], x[..., 2])) / m ** 3
    g = {tuple(int((c + m // 2) % m - m // 2) for c in i): F[tuple(i)] for i in np.argwhere(abs(F) > 1e-9)}
    return {k: v for k, v in g.items() if sum(q * q for q in k) <= reach}


s, c = np.sin, np.cos
gyroid = lambda x, y, z: s(x) * c(y) + s(y) * c(z) + s(z) * c(x)
diamond = lambda x, y, z: c(x) * c(y) * c(z) - s(x) * s(y) * s(z)
SPONGES = {
    # name: (voltage, cell edge in contacts, voxels of both nets a cell, voltage at a voxel over V0, plane waves up to this length squared, and fewer)
    'gyroid, three ports and mirror image': (term(gyroid), 2 * np.sqrt(2), 16, 1.5, 30, 20),
    'the same with sharp edges (added after the lines)': (term(lambda *r: np.tanh(4 * gyroid(*r)), 48), 2 * np.sqrt(2), 16, np.tanh(6), 38, 26),
    'diamond, four ports and the same again': (term(diamond), 4 / np.sqrt(3), 16, 1., 30, 20),
    'the same with sharp edges, four ports (added after the lines)': (term(lambda *r: np.tanh(4 * diamond(*r)), 48), 4 / np.sqrt(3), 16, np.tanh(4), 38, 26)}


def waves(top, parity):
    r = range(-int(top ** .5), int(top ** .5) + 1)
    return np.array([g for g in itertools.product(r, repeat=3) if sum(q * q for q in g) <= top and parity(g)])


def table(V, a, G):
    where = {tuple(g): i for i, g in enumerate(G)}
    M = np.zeros((len(G), len(G)), complex)
    for i, g in enumerate(G):
        for d, v in V.items():
            j = where.get(tuple(np.add(g, d)))
            if j is not None:
                M[j, i] += v
    return M


def speed(hand, M, V0, a, G):
    """First-order change with k of the two levels that start at nought (for a hand and a voltage these are exact speeds at long waves)."""
    k = G * TWO / a
    H = hand * np.kron(np.eye(len(G)), np.zeros((2, 2))) + V0 * np.kron(M, np.eye(2))
    for i, q in enumerate(k):
        H[2 * i:2 * i + 2, 2 * i:2 * i + 2] += hand * np.einsum('c,cab->ab', q, S)
    e, U = np.linalg.eigh(H)
    near = np.argsort(abs(e - e0(e, U, G)))[:2]
    v = U[:, near]
    n = np.array([.36, -.48, .8])
    dH = hand * np.kron(np.eye(len(G)), np.einsum('c,cab->ab', n, S))
    w = np.linalg.eigvalsh(v.conj().T @ dH @ v)
    return float(e[near].mean()), float((w[1] - w[0]) / 2), float(abs(e[near[0]] - e[near[1]]))


def e0(e, U, G):
    """The level whose waves lean most on the even wave."""
    i = [j for j in range(len(G)) if not G[j].any()][0]
    w = (abs(U[2 * i:2 * i + 2]) ** 2).sum(0)
    return e[int(np.argmax(w))]


out = {}
for name, (V, a, n, peak, many, few) in SPONGES.items():
    parity = (lambda g: sum(g) % 2 == 0) if 'three ports' in name or 'edges (' in name else (lambda g: len({q % 2 for q in g}) == 1)
    big, small = waves(many, parity), waves(few, parity)
    M, M2 = table(V, a, big), table(V, a, small)
    rows = []
    for top in (.1, .2, .5, 1., 1.5, 2., 3.):                                # voltage at the voxels, in hops
        V0 = top / peak
        L, R = speed(1, M, V0, a, big), speed(-1, M, V0, a, big)
        L2, R2 = speed(1, M2, V0, a, small), speed(-1, M2, V0, a, small)
        rows.append({'voltage at a voxel, hops': top, 'speed left, right, against light': [L[1], R[1]], 'left over right less one': L[1] / R[1] - 1,
                     'the same with fewer waves': L2[1] / R2[1] - 1, 'level left, right, hops': [L[0], R[0]]})
    d = np.array([abs(r['left over right less one']) for r in rows])
    v = np.array([r['voltage at a voxel, hops'] for r in rows])
    size = [float(np.log(d[i + 1] / d[i]) / np.log(v[i + 1] / v[i])) for i in range(len(d) - 1) if d[i] > 1e-12]
    out[name] = {'cell in contacts, voxels a cell': [a, n], 'plane waves': [len(big), len(small)], 'grows as this power of the voltage, from one row to the next, where it is over 1e-12': size, 'rows': rows,
                 'voltage of a plane wave of the pattern, its length 2 pi over': float(np.sqrt(min(sum(q * q for q in g) for g in V)) * TWO / a)}
save('sponge', out)
