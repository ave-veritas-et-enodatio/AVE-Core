"""Counter-case to "rows can't even out a lopsided part".
A. The same lopsided shape in true neat rows: the outline fills space by plain shifts (the shifts with x + 2y + 4z = 0 mod 7), so no
   spare cube is needed. Every shape stands the same way.
B. Rows that repeat, with the parts turned: a cube cut into 24 lopsided wedges, all alike, each turned another way. Written as a
   block of 4x4x4 cubes: each wedge holds the same random draw, and the 24 turns about the block's middle carry it round. No strength
   is trimmed against another.
Unevenness = (fastest - slowest) / mean of light's pace, steady fields, as in chair_even.py."""
import sys, json, numpy as np; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from chair_even import networks, bulk, pace, dirs
from chair import ROT, CELLS
U = dirs(200, 3); un = lambda C, L: (lambda q: float((q.max() - q.min()) / q.mean()))(pace(bulk(C), bulk(L), U))
X = np.stack(np.meshgrid(*[np.arange(7)] * 3, indexing='ij'), -1); res = (X @ np.array([1, 2, 4])) % 7
code = np.array([int(c @ np.array([1, 2, 4])) % 7 for c in CELLS]); assert sorted(code) == list(range(7))
place = np.zeros((7, 7, 7), int)
for j, r in enumerate(code): place[res == r] = j
# every shape whole: the cube at x with place j has its shape's corner at x - CELLS[j]; all seven cubes agree
for j, c in enumerate(CELLS): assert (np.roll(place, tuple(-c), (0, 1, 2))[place == [k for k, d in enumerate(CELLS) if not d.any()][0]] == j).all()
turn = np.zeros((7, 7, 7), int)
def symmetric(seed, n=4):
    """links of an n-cube block: one random strength for each set of links that the 24 turns about the block's middle carry into each other"""
    r = np.random.default_rng(seed); mid = (n - 1) / 2; key = {}; C, L = ([np.zeros((n, n, n)) for _ in range(3)] for _ in range(2))
    for d in range(3):
        for x in np.ndindex(n, n, n):
            p = np.array(x, float); p[d] += .5; im = []
            for G in ROT:
                q = G @ (p - mid) + mid; e = int(np.nonzero(G[:, d])[0][0]); q[e] -= .5; k = np.rint(q).astype(int); assert abs(q - k).max() < 1e-9; im.append((e, *map(int, k % n)))
            key[(d, *x)] = min(im)
    names = sorted(set(key.values())); c, l = ({k: 2.0**v for k, v in zip(names, r.uniform(-1, 1, len(names)))} for _ in range(2))
    for (d, *x), k in key.items(): C[d][tuple(x)] = c[k]; L[d][tuple(x)] = l[k]
    return C, L
out = []
for seed in range(1, 9):
    r = np.random.default_rng(seed); cap = 2.0**r.uniform(-1, 1, (7, 6)); coil = 2.0**r.uniform(-1, 1, (7, 12))
    a = un(*networks(turn, place, cap, coil)); C, L = symmetric(seed); b = un(C, L); sp = max(np.concatenate([np.ravel(c) for c in C])) / min(np.concatenate([np.ravel(c) for c in C]))
    out.append(dict(seed=seed, rows_all_alike=a, rows_turned=b, spread_turned=float(sp))); print(out[-1], flush=True)
json.dump(out, open('/tmp/work/out/rows.json', 'w'), indent=1)
