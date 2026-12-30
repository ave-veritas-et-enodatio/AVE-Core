"""Light on the 3D one-shape order when the shape is as lopsided as we like.

Each of the shape's seven cubes gets its own half-capacitor toward each of its six sides (42 numbers) and its own share of
the coil at each of its twelve edges (84 numbers), all drawn at random between 1/2 and 2, once, in the shape's own frame.
The shape is then turned as the order turns it. Two cubes that touch put their half-capacitors in series; the four cubes
round an edge add their coil shares. So nothing is trimmed: the part has no symmetry at all and even one hand.
Compared with: the same lopsided shape in neat rows (every shape turned the same way).
Box: one labelled cube grown m times, 2^m cubes wide (a repeating box: its border does not fit exactly).
"""
import sys, json, time; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from light import *
from chair import H, CELLS, ROT, cells, grow
import itertools
SIDES = np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
EDGES = [(d, a, b) for d in range(3) for a in (1, -1) for b in (1, -1)]      # along d, at the corner (a, b) of the other two axes in cyclic order
def edge_vec(d, a, b): v = np.zeros(3, int); v[(d + 1) % 3] = a; v[(d + 2) % 3] = b; return v
EDGEV = {}                                                                 # an edge of a cube is known by the direction from the middle to the edge's middle
for i, e in enumerate(EDGES): EDGEV[tuple(edge_vec(*e))] = i

def labels(m, seed_cell=0, seed_turn=0):
    """one labelled cube grown m times: turn and place-in-shape for each of the (2^m)^3 cubes"""
    # grow the whole shape, cut out the block that comes from one of its cubes
    G = ROT[seed_turn]; T = grow(m, G, np.zeros(3, int)); n = 2**m; c0 = cells(G, np.zeros(3, int))[seed_cell] * n
    turn = -np.ones((n, n, n), int); place = turn.copy(); tile = turn.copy(); from chair import RID
    for q, (g, t) in enumerate(T):
        c = cells(g, t) - c0; ok = np.all((c >= 0) & (c < n), 1)
        for j in np.nonzero(ok)[0]: x, y, z = c[j]; turn[x, y, z] = RID[tuple(g.ravel())]; place[x, y, z] = j; tile[x, y, z] = q
    assert (turn >= 0).all(); return turn, place, tile

def build(turn, place, cap, coil, name):
    n = turn.shape[0]; idx = np.arange(n**3).reshape(n, n, n); e = np.eye(3, dtype=int)
    X = np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing='ij'), -1).reshape(-1, 3)
    tr, pl = turn.ravel(), place.ravel()
    # tables: for each turn, which own side / own edge looks along a world side / edge
    side = np.array([[int(np.nonzero((SIDES == G.T @ s).all(1))[0][0]) for s in SIDES] for G in ROT])
    ed = np.array([[EDGEV[tuple(G.T @ edge_vec(*x))] for x in EDGES] for G in ROT])
    tail, head, vec, shift, C = [], [], [], [], []
    for d in range(3):
        Y = X + e[d]; sh = Y // n; j = idx[tuple((Y % n).T)]
        a = cap[pl, side[tr, 2 * d]]; b = cap[pl[j], side[tr[j], 2 * d + 1]]
        tail.append(np.arange(n**3)); head.append(j); vec.append(np.repeat(e[d][None], n**3, 0)); shift.append(sh); C.append(2 * a * b / (a + b))
    loops, L = [], []
    def link(d, c): sh = c // n; q = c % n; return d * n**3 + idx[tuple(q)], sh
    for d in range(3):                                                    # the edge along d that touches cubes c, c+i, c+j, c+i+j
        i, j = (d + 1) % 3, (d + 2) % 3
        for c in X:
            l1, s1 = link(i, c); l2, s2 = link(j, c + e[i]); l3, s3 = link(i, c + e[j]); l4, s4 = link(j, c)
            loops.append([(l1, 1, s1), (l2, 1, s2), (l3, -1, s3), (l4, -1, s4)]); tot = 0
            for a, b in ((1, 1), (-1, 1), (1, -1), (-1, -1)):            # the cube at c sees this edge toward (+,+), and so on
                q = c + e[i] * (a < 0) + e[j] * (b < 0); w = idx[tuple(q % n)]; tot += coil[pl[w], ed[tr[w], EDGEV[tuple(edge_vec(d, a, b))]]] / 4
            L.append(tot)
    net = N.Net(n**3, np.concatenate(tail), np.concatenate(head), np.concatenate(vec).astype(float), np.concatenate(C), loops, np.array(L), float(n**3), name, np.concatenate(shift))
    b = Bench(net, box=np.full(3, float(n)), at=X.astype(float)); return b

def tensor(b, qs=(0.02,), U=None):
    """pace^2 for each direction and both waves at very long waves; and the hand"""
    U = dirs(12, 7) if U is None else U; r = []
    for u in U:
        for q in qs: W, w = b.waves(u, q); W = W / q**2; r.append((W[0, 0].real, W[1, 1].real, W[0, 1].real, (W[0, 1] - W[1, 0]).imag / 2 / q))
    return np.array(r)

if __name__ == '__main__':
    seed, m = int(sys.argv[1]), int(sys.argv[2]); r = np.random.default_rng(seed); cap = 2.0**r.uniform(-1, 1, (7, 6)); coil = 2.0**r.uniform(-1, 1, (7, 12)); t0 = time.time()
    def show(b, name, hand=True):
        b.pace2(); U = dirs(8, 7); x = tensor(b, U=U); W = x[:, :3]; lo = (W[:, 0] + W[:, 1]) / 2 - np.hypot((W[:, 0] - W[:, 1]) / 2, W[:, 2]); hi = W[:, 0] + W[:, 1] - lo
        mean = (lo.mean() + hi.mean()) / 2; out = dict(name=name, seed=seed, m=m, parts=b.n, pace=float(mean**.5), uneven=float((hi.max() - lo.min()) / mean / 2), hand=float(x[:, 3].mean() / mean / 2), hand_spread=float(x[:, 3].std() / mean / 2), sec=round(time.time() - t0, 1))
        print(json.dumps(out), flush=True); return out
    if m == 0:                                                            # neat rows: the shape and one spare cube, all turned alike, two cubes wide
        turn = np.zeros((2, 2, 2), int); place = np.zeros((2, 2, 2), int)
        for j, c in enumerate(CELLS): place[tuple(c)] = j
        show(build(turn, place, cap, coil, 'x'), 'neat rows of the lopsided shape')
    else:
        a, p, _ = labels(m, seed_cell=int(r.integers(7)), seed_turn=int(r.integers(24))); show(build(a, p, cap, coil, 'x'), 'one-shape order')
