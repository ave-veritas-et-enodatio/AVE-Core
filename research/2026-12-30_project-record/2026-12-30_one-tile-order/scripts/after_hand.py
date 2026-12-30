"""After the audit, point 2. The bare shape goes into itself when two axes are swapped, and bumps turn into dents. First: which swaps carry the
eight-children rule into itself? Then the same random strengths as in chair_hand.py, once free and once made equal for a place and its swapped place
(= contact and mirror contact equally strong). Mean over the three axes, six face and four body diagonals, so that the box's own border drops out."""
import sys; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from chair_light import *
SW = {'x<->y': (1, 0, 2), 'y<->z': (0, 2, 1), 'x<->z': (2, 1, 0)}
def P(p): M = np.zeros((3, 3), int); M[range(3), p] = 1; return M
KEY = {tuple(np.r_[G.ravel(), u]) for G, u in H}
def tie(cap, coil, S):
    c2, l2 = cap.copy(), coil.copy(); cl = {tuple(c): i for i, c in enumerate(CELLS)}
    for i, c in enumerate(CELLS):
        j = cl[tuple(S @ c)]
        for a, s in enumerate(SIDES): b = int(np.nonzero((SIDES == S @ s).all(1))[0][0]); c2[i, a] = (cap[i, a] * cap[j, b])**.5
        for a, x in enumerate(EDGES): b = EDGEV[tuple(S @ edge_vec(*x))]; l2[i, a] = (coil[i, a] * coil[j, b])**.5
    return c2, l2
if __name__ == '__main__':
    if sys.argv[1] == 'rule':
        for nm, p in SW.items():
            S = P(p); im = {tuple(np.r_[(S @ G @ S).ravel(), S @ u]) for G, u in H}; print(nm, 'carries the rule of eight into itself:', im == KEY, f'({len(im & KEY)} of 8)')
        sys.exit()
    seed, m = int(sys.argv[1]), int(sys.argv[2]); r = np.random.default_rng(seed); cap = 2.0**r.uniform(-1, 1, (7, 6)); coil = 2.0**r.uniform(-1, 1, (7, 12)); cell, turn = int(r.integers(7)), int(r.integers(24))
    a, p, _ = labels(m, seed_cell=cell, seed_turn=turn); e = np.eye(3)
    U = [e[0], e[1], e[2]] + [e[i] + s * e[j] for i, j in ((0, 1), (1, 2), (0, 2)) for s in (1, -1)] + [np.array([1, x, y]) for x in (1, -1) for y in (1, -1)]; w = np.array([1/3]*3 + [1/6]*6 + [1/4]*4)
    for nm, (c, l) in (('free', (cap, coil)), ('tied', tie(cap, coil, P(SW['x<->y'])))):
        b = build(a, p, c, l, 'x'); b.lift = 1.0; x = tensor(b, U=np.array(U, float)); h = x[:, 3] / x[:, :2].mean(); k = [h[:3].mean() / 2, h[3:9].mean() / 2, h[9:].mean() / 2]
        print(json.dumps(dict(seed=seed, wide=2**m, strengths=nm, hand_axis=round(k[0], 9), hand_face=round(k[1], 9), hand_body=round(k[2], 9), mean=float(np.mean(k)), single_direction_spread=float(h.std() / 2))), flush=True)
