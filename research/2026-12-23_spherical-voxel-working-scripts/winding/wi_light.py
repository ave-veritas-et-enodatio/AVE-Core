"""Q2622. Light's own flicker on a net whose voxels turn light's plane, all the same way or plus and minus voxels opposite ways. A capacitor in every wall (e on
each contact), a coil round every seam (b on each ring), and at voxel v the term w_v (E.curl E + B.curl B), or, added after the lines, a little coil inside each
voxel that touches its own walls and seams only: a charge q that moves along it makes an electric and a magnetic moment, the hand is the sign between the two.
Arguments: cubic, plain or mirror (the last added after the lines), points a side. Units: contacts, speed of light 1, so energies are in hops. Writes out/light_<net>.json."""
import itertools, sys
import numpy as np
from wi_net import HOP, Net, save

name, n = sys.argv[1], int(sys.argv[2])
net = Net(name)
z, nv = net.z, len(net.r)
CO = [(i, j, d, net.r[i] + d / 2) for i, j, d in net.contacts]             # contact, with its middle
nc = len(CO)
out_of = {v: [(c, d) for c, (i, j, d, m) in enumerate(CO) if i == v] + [(c, -d) for c, (i, j, d, m) in enumerate(CO) if j == v] for v in range(nv)}
end = {(c, s): (CO[c][1] if s > 0 else CO[c][0]) for c in range(nc) for s in (1, -1)}


def steps(v):
    return [(c, 1 if np.allclose(CO[c][2], d) else -1, d) for c, d in out_of[v]]


def rings(length):
    """Every ring of this length once a cell: its contacts with sign and middle, its center, its normal and the area it spans."""
    found = {}
    back = np.linalg.inv(net.A)

    def walk(v0, p0, v, p, path):
        if len(path) == length:
            seen = {tuple(np.round(q - s * CO[c][2] / 2, 5) + 0.) for c, s, q in path}
            if v == v0 and np.allclose(p, p0) and len(seen) == length:             # no place twice
                mid = np.array([q for _, _, q in path])
                center = mid.mean(0)
                cell = np.floor((center - 1e-7) @ back + 1e-6)
                key = tuple(sorted(tuple(np.round(q - cell @ net.A, 5) + 0.) for q in mid))
                corner = np.array([q - s * CO[c][2] / 2 for c, s, q in path]) - center
                normal = sum(np.cross(corner[a], corner[(a + 1) % length]) for a in range(length))
                size = np.linalg.norm(normal)
                found.setdefault(key, ([(c, s, q - cell @ net.A) for c, s, q in path], center - cell @ net.A, normal / size, size / 2))
            return
        for c, s, d in steps(v):
            q = p + d
            if len(path) and c == path[-1][0] and s == -path[-1][1] and np.allclose(p + d / 2, path[-1][2]):
                continue
            if np.linalg.norm(q - p0) > length - len(path) - 1 + 1e-6:
                continue
            walk(v0, p0, end[(c, s)], q, path + [(c, s, p + d / 2)])

    for v in range(nv):
        walk(v, net.r[v], v, net.r[v], [])
    return list(found.values())


RI = [r for length in {'cubic': (4,), 'plain': (6,), 'mirror': (4, 6)}[name] for r in rings(length)]
nr = len(RI)
near = {v: [] for v in range(nv)}                                          # the rings round voxel v, with the middle seen from v
back = np.linalg.inv(net.A)
for h, (path, center, normal, _) in enumerate(RI):
    corners = set()
    for (c, s, q) in path:
        for e in (1, -1):
            p = q + e * CO[c][2] / 2
            corners.add(tuple(np.round(p, 5) + 0.))
    for p in corners:
        f = (np.array(p) - net.r) @ back
        v = int(np.argmin(np.abs(f - np.round(f)).sum(1)))
        near[v].append((h, center - np.array(p), normal))
V = abs(np.linalg.det(net.A)) / nv
many = len(near[0])
assert all(len(x) == many for x in near.values())
# the plates of a wall and the length of a seam, from the shape of the net: an even field must have the energy it has in empty space
wall = 6 * V / z
area = np.array([a for _, _, _, a in RI])
if name == 'mirror':                                                       # Kelvin's foam: the seams through its squares are longer than those through its hexagons
    seam = np.where([len(path) == 4 for path, *_ in RI], 4., 2 * np.sqrt(3)) / np.sqrt(2)
else:
    seam = np.full(nr, 3 * V * nv / nr) / area
sE, sB = np.sqrt(wall), np.sqrt(seam * area)
assert np.allclose(sum(s * s * np.outer(r[2], r[2]) for s, r in zip(sB, RI)), V * nv * np.eye(3))
KAPPA = np.sqrt(seam / area / wall)
even_e = {v: np.linalg.inv(sum(np.outer(d, d) for _, d in out_of[v])) for v in range(nv)}
even_b = {v: np.linalg.inv(sum(np.outer(n0, n0) for _, _, n0 in near[v])) for v in range(nv)}


def pieces(K):
    """At each wave number: the curl from contacts to rings, and for each voxel the field vectors from its contacts and from its rings. Fields sit at the middles."""
    C = np.zeros((len(K), nr, nc), complex)
    for h, (path, center, _, _) in enumerate(RI):
        for c, s, q in path:
            C[:, h, c] += KAPPA[h] * s * np.exp(1j * K @ (q - center))
    P = np.zeros((nv, len(K), 3, nc), complex)
    Q = np.zeros((nv, len(K), 3, nr), complex)
    for v in range(nv):
        for c, d in out_of[v]:
            P[v, :, :, c] += np.exp(1j * K @ (d / 2))[:, None] * (even_e[v] @ CO[c][2]) / sE
        for h, r, normal in near[v]:
            Q[v, :, :, h] += np.exp(1j * K @ r)[:, None] * (even_b[v] @ normal) / sB[h]
    return C, P, Q


dag = lambda m: np.conj(np.swapaxes(m, -1, -2))


def root(M):
    e, U = np.linalg.eigh(M)
    if e.min() < -1e-12:
        return None
    return (U * np.sqrt(np.clip(e, 0, None))[:, None, :]) @ dag(U)


def beats(K, w):
    """All rates at K for the term w_v (E.curl E + B.curl B); None if the energy is no longer bounded below."""
    C, P, Q = pieces(K)
    I, J = np.eye(nc), np.eye(nr)
    ME = sum(w[v] * V * dag(P[v]) @ Q[v] @ C for v in range(nv))
    MB = sum(w[v] * V * dag(Q[v]) @ P[v] @ dag(C) for v in range(nv))
    a, b = root(I + ME + dag(ME)), root(J + MB + dag(MB))
    if a is None or b is None:
        return None
    return np.linalg.svd(b @ C @ a, compute_uv=False)


def coils(K, ge, gm, rate, hand, own=True):
    """All rates at K with a coil in each voxel. A charge q on it pushes on the plates of the voxel's walls, a current p through it on the coils of its seams:
    H = 1/2 |b - gm Q+ p|^2 + rate/2 (q^2 + p^2) + walls, hand_v the sign of its magnetic moment. Walls, with own: a capacitor of two halves in a row, each
    voxel's charge in its own half, 1/4 |e - 2 ge P+ q_left|^2 + 1/4 |e - 2 ge P+ q_right|^2. Without: both in the whole of it, 1/2 |e - ge P+ q|^2."""
    C, P, Q = pieces(K)
    P = np.concatenate([ge * np.sqrt(V) * P[v] for v in range(nv)], 1)                     # q (3 a voxel) to contacts
    Q = np.concatenate([gm * hand[v] * np.sqrt(V) * Q[v] for v in range(nv)], 1)
    m, k = 3 * nv, len(K)
    # coordinates a (contacts) and q; speeds e and p. da/dt = dH/de, so H = 1/2 x+ A x + 1/2 y+ B y + cross terms (e with q, a with p)
    N = nc + m
    H = np.zeros((k, 2 * N, 2 * N), complex)
    a, q, e, p = slice(0, nc), slice(nc, N), slice(N, N + nc), slice(N + nc, 2 * N)
    H[:, e, e] = np.eye(nc)
    alone = np.kron(np.eye(nv), np.ones((3, 3)))
    H[:, q, q] = rate * np.eye(m) + (2 * alone if own else 1) * (P @ dag(P))
    H[:, e, q] = -dag(P)
    H[:, q, e] = -P
    H[:, a, a] = dag(C) @ C
    H[:, p, p] = rate * np.eye(m) + Q @ dag(Q)
    H[:, a, p] = -dag(C) @ dag(Q)
    H[:, p, a] = dag(H[:, a, p])
    J = np.zeros((2 * N, 2 * N))
    J[:N, N:], J[N:, :N] = np.eye(N), -np.eye(N)
    r = root(H)
    s = np.sort(np.linalg.eigvalsh(1j * r @ J @ r), axis=1)
    return s[:, N:]


SIDES = net.signs
opposite, alike = SIDES.astype(float), np.ones(nv)
K = net.waves(n)
zero = beats(K, 0 * alike).sum() / 2 / len(K) / nv
k1 = np.array([[0, 0, .02]]) if name == 'cubic' else np.array([[.6, 0, .8]]) * .02
slope = np.sort(beats(k1, .05 * alike)[0])
slope = slope[slope > 1e-3][:2]
out = {'net': name, 'waves in the zone': len(K), 'rings a voxel, and round each voxel': [nr / nv, many],
       'long waves: speed, and turn of the plane a voxel at one radian a voxel, for w = 0.05 (should be 0.1)': [float(slope.mean() / .02), float((slope[1] - slope[0]) / .02 ** 2 / 2)],
       "light's flicker without any turning, joules a voxel": float(zero * HOP)}
rows = []
for w in (.005, .01, .02, .03, .05, .07, .1, .12, .14, .16, .2, .25, .3, .4):
    r = {'w': w, 'turn a voxel': 2 * w}
    for label, s in (('opposite', opposite), ('alike', alike)):
        b = beats(K, w * s)
        r[label + ', joules a voxel gained'] = None if b is None else float((zero - b.sum() / 2 / len(K) / nv) * HOP)
    rows.append(r)
both = [r for r in rows if None not in r.values()]
out['the term w (E.curl E + B.curl B)'] = {
    'rows': rows, 'opposite below alike': [sum(r['opposite, joules a voxel gained'] > r['alike, joules a voxel gained'] + 1e-9 for r in both), 'of', len(both)],
    'alike gains, as a share of what opposite gains': [r['alike, joules a voxel gained'] / r['opposite, joules a voxel gained'] if r['opposite, joules a voxel gained'] else None for r in both]}
coil = []
for rate, g in itertools.product((.5, 1., 2., 4.), (.1, .3, 1.)):
    r = {'own rate of the coil': rate, 'tie': g}
    for own, label in ((True, 'each in its own half of the wall'), (False, 'both in the whole wall')):
        e = {l: coils(K, g, g, rate, s, own).sum() / 2 / len(K) / nv for l, s in (('opposite', opposite), ('alike', alike))}
        s = np.sort(coils(k1, g, g, rate, alike, own)[0])
        s = s[s > 1e-3 * .02][:2]
        r[label] = {'turn a voxel at one radian a voxel, from long waves': float((s[1] - s[0]) / .02 ** 2 / 2 / (s.mean() / .02) ** 3),
                    'alike less opposite, joules a voxel': float((e['alike'] - e['opposite']) * HOP)}
    coil.append(r)
out['a coil in each voxel (added after the lines)'] = {'rows': coil, 'opposite below alike, of %d' % len(coil): {
    l: sum(r[l]['alike less opposite, joules a voxel'] > 0 for r in coil) for l in ('each in its own half of the wall', 'both in the whole wall')}}
save('light_' + name, out, show=False)
import json
print(json.dumps(out))
