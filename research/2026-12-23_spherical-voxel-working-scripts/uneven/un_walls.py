"""Lines Q2608 and Q2609. Filled levels of one two-part wave: against a contact screw, and at a wall between two forms of opposite hand.
Contact: exp(i (90 degrees + thread of the one voxel + thread of the other) s), s the spin along the contact, strength 1. Two orders: threads alike
on all voxels, or opposite on neighbors. Four-port net cut across one contact in four, cubic net cut across a face.
Added after the lines: 'cubic-slant', the cubic net cut across two or all three kinds of contact; 'inner', the four-port net with threads that lead through
an inner state on each voxel, as in un_thread.py, wound opposite ways on plus and minus voxels and the other way round beyond the wall.
python3 un_walls.py ports|cubic|cubic-slant|inner; writes out/walls_<that>.json."""
import sys
import numpy as np
from un_net import D, S, S0, SD, lattice, save, screw

R = np.pi / 2


def ports_bulk(chi, n):
    w = np.exp(1j * lattice(n) @ D.T)
    return -np.linalg.svd(np.einsum('kj,jab->kab', w, screw(chi)), compute_uv=False).sum(1).mean() / 2           # per voxel


def cubic_bulk(chi, n):
    x = (np.arange(n) + .5) * 2 * np.pi / n
    k = np.stack(np.meshgrid(x, x, x, indexing='ij'), -1).reshape(-1, 3)
    c, s = np.cos(k).sum(1), np.linalg.norm(np.sin(k), axis=1)
    return -(abs(np.cos(chi) * c + np.sin(chi) * s) + abs(np.cos(chi) * c - np.sin(chi) * s)).mean()


def ports_slab(order, delta, L, n):
    """Layers of A and B joined by contacts 1, 2, 3; contact 0 joins A of layer m to B of layer m + 1. Two walls, each across contacts 0 only."""
    a = np.array([D[2] - D[1], D[3] - D[1]])
    normal = D[0]
    b = 2 * np.pi * np.linalg.inv(np.vstack([a, normal])).T[:2]
    f = (np.stack(np.meshgrid(np.arange(n), np.arange(n), indexing='ij'), -1).reshape(-1, 2) + .5) / n
    k = f @ b
    side = np.where(np.arange(L) < L // 2, 1, -1)
    tA, tB = side * delta, side * delta * (1 if order == 'alike' else -1)
    B = np.zeros((len(k), 2 * L, 2 * L), complex)
    for m in range(L):
        for j in (1, 2, 3):
            B[:, 2 * m:2 * m + 2, 2 * m:2 * m + 2] += np.exp(1j * k @ D[j])[:, None, None] * screw(R + tA[m] + tB[m])[j]
        q = (m + 1) % L
        B[:, 2 * m:2 * m + 2, 2 * q:2 * q + 2] += np.exp(1j * k @ D[0])[:, None, None] * screw(R + tA[m] + tB[q])[0]
    whole = -np.linalg.svd(B, compute_uv=False).sum(1).mean()                                                     # per column, one contact 0 at each wall
    # the same column with no wall
    B0 = np.zeros((len(k), 2, 2), complex)
    ref = 0
    for z in 2 * np.pi * (np.arange(L)) / L:
        t = screw(R + delta + delta * (1 if order == 'alike' else -1))
        ref += -np.linalg.svd(np.einsum('kj,jab->kab', np.exp(1j * k @ D.T) * np.exp(1j * z * np.array([1, 0, 0, 0])), t), compute_uv=False).sum(1).mean()
    return (whole - ref) / 2


def cubic_slab(order, delta, L, n):
    """2 x 2 voxels in the plane of the wall, L layers, two walls. Threads by checkerboard if opposite."""
    x = (np.arange(n) + .5) * np.pi / n
    cost = 0
    side = np.where(np.arange(L) < L // 2, 1, -1)
    idx = lambda i, j, m: 2 * ((i % 2) * 2 * L + (j % 2) * L + m % L)
    th = lambda i, j, m, wall: (side[m % L] if wall else 1) * delta * (1 if order == 'alike' else (-1) ** (i + j + m))
    out = []
    for wall in (True, False):
        k = np.stack(np.meshgrid(x, x, indexing='ij'), -1).reshape(-1, 2)
        H = np.zeros((len(k), 8 * L, 8 * L), complex)
        for i in range(2):
            for j in range(2):
                for m in range(L):
                    a = idx(i, j, m)
                    for c, (p, q, r) in enumerate(((i + 1, j, m), (i, j + 1, m), (i, j, m + 1))):
                        b, t = idx(p, q, r), R + th(i, j, m, wall) + th(p % 2, q % 2, r % L, wall)
                        w = np.exp(1j * k[:, c]) if c < 2 else np.ones(len(k))
                        H[:, a:a + 2, b:b + 2] += w[:, None, None] * (np.cos(t) * S0 + 1j * np.sin(t) * S[c])
        H = H + H.conj().transpose(0, 2, 1)
        e = np.linalg.eigvalsh(H)
        out.append(np.where(e < 0, e, 0).sum(1).mean())
    return (out[0] - out[1]) / 2 / 4                                                  # per wall and contact


def slant_slab(normal, order, delta, L, n):
    """The same for walls across (1,1,0), where contacts along x and y cross, or (1,1,1), where all do. Layers by the sum i + j or i + j + l; the same
    code gives a cut across a face with (0,0,1). Cell: a1 and a2 in the wall, a3 through L layers."""
    a1, a2, a3 = {(1, 1, 0): ((1, -1, 0), (0, 0, 2), (L, 0, 0)), (1, 1, 1): ((1, -1, 0), (0, 1, -1), (L, 0, 0)), (0, 0, 1): ((1, 1, 0), (1, -1, 0), (0, 0, L))}[normal]
    M = np.array([a1, a2, a3])
    inv = np.linalg.inv(M)
    home = lambda r: np.floor(r @ inv + 1e-9).astype(int)
    box = np.stack(np.meshgrid(*[np.arange(-2, L + 2)] * 3, indexing='ij'), -1).reshape(-1, 3)
    cell = [tuple(r) for r in box[(home(box) == 0).all(1)]]
    where = {r: i for i, r in enumerate(cell)}
    side = lambda r: 1 if (np.dot(r, normal) % L) < L // 2 else -1
    thread = lambda r, wall: (side(r) if wall else 1) * delta * (1 if order == 'alike' else (-1) ** (sum(r) % 2))
    x = (np.arange(n) + .5) * 2 * np.pi / n
    k = np.stack(np.meshgrid(x, x, indexing='ij'), -1).reshape(-1, 2)
    out, cuts = [], 0
    for wall in (True, False):
        H = np.zeros((len(k), 2 * len(cell), 2 * len(cell)), complex)
        for r, i in where.items():
            for c in range(3):
                q = np.array(r) + np.eye(3, dtype=int)[c]
                h = home(q)
                p = tuple(int(v) for v in np.rint(q - h @ M))
                j, t = where[p], R + thread(r, wall) + thread(p, wall)
                cuts += wall and side(r) != side(p)
                H[:, 2 * i:2 * i + 2, 2 * j:2 * j + 2] += np.exp(1j * k @ h[:2])[:, None, None] * (np.cos(t) * S0 + 1j * np.sin(t) * S[c])
        e = np.linalg.eigvalsh(H + H.conj().transpose(0, 2, 1))
        out.append(np.where(e < 0, e, 0).sum(1).mean())
    return (out[0] - out[1]) / cuts                                                   # per contact cut, both walls


def inner_slab(order, chi, g, E0, L, n):
    """Layers of A and B as in ports_slab. On each voxel the wave and an inner state, at +E0 on A and -E0 on B, tied to the neighbors' waves by g and the
    thread of that port; the leftover of plus against minus is trimmed as in un_thread.py, alike on both sides of the wall and for both orders.
    Gives the cost per contact cut and the filled levels per voxel without a wall."""
    a = np.array([D[2] - D[1], D[3] - D[1]])
    b = 2 * np.pi * np.linalg.inv(np.vstack([a, D[0]])).T[:2]
    k = (np.stack(np.meshgrid(np.arange(n), np.arange(n), indexing='ij'), -1).reshape(-1, 2) + .5) / n @ b
    out, turn = [], 1 if order == 'opposite' else -1                                  # B's port points the other way, so opposite threads turn alike along the contact
    trim = 16 * g * g * np.cos(chi) ** 2 / E0
    for wall in (True, False):
        side = np.where(np.arange(L) < L // 2, 1, -1) if wall else np.ones(L)
        H = np.zeros((len(k), 8 * L, 8 * L), complex)
        put = lambda i, j, w, m: H.__setitem__((slice(None), slice(2 * i, 2 * i + 2), slice(2 * j, 2 * j + 2)), H[:, 2 * i:2 * i + 2, 2 * j:2 * j + 2] + w[:, None, None] * m)
        one = np.ones(len(k))
        for m in range(L):
            put(4 * m, 4 * m, one, -trim / 2 * S0)                                    # wave on A, wave on B, inner state of A, of B; halves, as H + H^+ is taken
            put(4 * m + 1, 4 * m + 1, one, trim / 2 * S0)
            put(4 * m + 2, 4 * m + 2, one, E0 / 2 * S0)
            put(4 * m + 3, 4 * m + 3, one, -E0 / 2 * S0)
            for j in range(4):
                q = (m + 1) % L if j == 0 else m
                w = np.exp(1j * k @ D[j])
                put(4 * m, 4 * q + 1, w, 1j * SD[j])
                put(4 * m + 2, 4 * q + 1, w, g * screw(side[m] * chi)[j])
                put(4 * q + 3, 4 * m, w.conj(), g * screw(turn * side[q] * chi)[j])
        e = np.linalg.eigvalsh(H + H.conj().transpose(0, 2, 1))
        out.append(np.where(e < 0, e, 0).sum(1).mean())
    return [(out[0] - out[1]) / 2, out[1] / 2 / L]


what, d = sys.argv[1], np.pi / 8
if what == 'cubic-slant':
    sizes = {(0, 0, 1): ((8, 8),), (1, 1, 0): ((8, 12), (12, 12), (12, 18)), (1, 1, 1): ((8, 12), (16, 12), (16, 24))}
    save('walls_cubic-slant', {'cost per contact cut, in steps, threads of 22.5 degrees, opposite on neighbors, for growing slabs and grids':
                               {str(w): [slant_slab(w, 'opposite', d, L, n) for L, n in z] for w, z in sizes.items()}})
    sys.exit()
if what == 'inner':
    save('walls_inner', {'inner states at 4 steps, for growing slabs and grids: cost per contact cut, and levels per voxel with no wall, in steps':
                         {'thread %g degrees, g = %g, %s' % (np.degrees(chi), g, o): [inner_slab(o, chi, g, 4., L, n) for L, n in ((8, 12), (16, 12), (16, 18))]
                          for chi in (d, 2 * d) for g in (.3, .6, 1.) for o in ('alike', 'opposite')}})
    sys.exit()
deg = [0, 15, 30, 45, 60, 75, 80, 85, 90]
if what == 'ports':
    bulk = {str(x): [ports_bulk(np.radians(x), n) for n in (24, 36)] for x in deg}
    size = lambda order, dd: [ports_slab(order, dd, L, n) for L, n in ((12, 24), (24, 24), (24, 36))]
else:
    bulk = {str(x): [cubic_bulk(np.radians(x), n) for n in (32, 48)] for x in deg}
    size = lambda order, dd: [cubic_slab(order, dd, L, n) for L, n in ((8, 6), (12, 6), (12, 9))]
walls = {o: {('%g degrees a port' % np.degrees(dd)): size(o, dd) for dd in ((d,) if what == 'cubic' else (d / 2, d, 1.5 * d))} for o in ('alike', 'opposite')}
low = min(bulk, key=lambda x: bulk[x][-1])
save('walls_' + what, {'levels per voxel, in steps, by screw of a contact in degrees': bulk, 'lowest at': low,
                       'alike less opposite at 22.5 degrees a port, per voxel': bulk['45'][-1] - bulk['90'][-1],
                       'cost of a wall per contact cut, in steps, for growing slabs and grids': walls})
