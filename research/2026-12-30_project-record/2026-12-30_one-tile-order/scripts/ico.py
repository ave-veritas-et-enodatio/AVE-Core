"""Icosahedral order with a big repeating box (an approximant), so that the bench can hold it.

Whole-number points of a six-dimensional grid, seen in our three directions, kept if their shadow in the other three
directions falls inside a window. With the true golden number the pattern never repeats; with a Fibonacci fraction
p/q in its place it repeats in a cubic box, larger and larger: 1/1, 2/1, 3/2, 5/3. The parts sit at the kept points,
walls stand square to the line between two middles, as in the sweep's bench.
window 'brick': the 30-faced shadow of the six-dimensional cube. The points are then the corners of the order made of two bricks.
window 'ball' : a round window of a chosen size: fewer, more evenly spaced parts (no two too close).
"""
import numpy as np, itertools
t = (1 + 5**0.5) / 2; N0 = np.sqrt(1 + t * t)
def star(p, q):
    """six directions; p/q = the golden number, or a fraction close to it"""
    return np.array([(p, -q, 0), (-p, -q, 0), (0, p, -q), (0, -p, -q), (-q, 0, p), (-q, 0, -p)], float)
REAL = np.array([(1, t, 0), (-1, t, 0), (0, 1, t), (0, -1, t), (t, 0, 1), (t, 0, -1)]) / N0         # edges of length 1

def in_brick(X, S):
    """inside the shadow of the unit cube centered at zero, for the window's star S (rows)"""
    ok = np.ones(len(X), bool)
    for i, j in itertools.combinations(range(6), 2):
        n = np.cross(S[i], S[j]); L = np.linalg.norm(n)
        if L < 1e-9: continue
        ok &= np.abs(X @ n) <= 0.5 * np.abs(S @ n).sum() + 1e-9
    return ok

def approximant(ps=((1, 1),) * 3, window='brick', size=1.0, off=None, seed=0):
    """points in one box. ps: the fraction used along each of the three axes (all alike -> cubic box)"""
    S = np.zeros((6, 3))
    for ax, (p, q) in enumerate(ps): S[:, ax] = star(p, q)[:, ax] 
    scale = np.array([(p * t + q) / (t * t + 1) for p, q in ps])                                     # so that lengths match the true window
    S = S / N0 / scale * 1.0
    box = np.array([2 * (p * t + q) / N0 for p, q in ps])
    if off is None: off = np.random.default_rng(seed).normal(size=3) * 1e-3
    # all whole-number points whose real place is in the box: walk three numbers, solve the box for the other three
    R = int(np.ceil(box.max() + 3)); g = np.arange(-R, R + 1); P, Q = [], []
    # n1-n2, n1+n2 ... : x = (n1-n2 + t(n5+n6))/N0, y = (t(n1+n2)+(n3-n4))/N0, z = (t(n3+n4)+(n5-n6))/N0
    for a in range(-4 * R, 4 * R + 1):            # a = n1-n2
        x = a / N0
        for b in range(-4 * R, 4 * R + 1):        # b = n5+n6
            X = (a + t * b) / N0
            if not (-1e-9 <= X < box[0] - 1e-9): continue
            wx = (ps[0][0] * a - ps[0][1] * b) / N0 / scale[0] - off[0]
            if abs(wx) > 2.2: continue
            P.append((a, b))
    P = np.array(P)
    def pairs(ax):
        o = []
        p, q = ps[ax]
        for a in range(-4 * R, 4 * R + 1):
            for b in range(-4 * R, 4 * R + 1):
                X = (a + t * b) / N0
                if -1e-9 <= X < box[ax] - 1e-9 and abs((p * a - q * b) / N0 / scale[ax] - off[ax]) <= 2.2: o.append((a, b, X, (p * a - q * b) / N0 / scale[ax]))
        return np.array(o)
    A, B, C_ = pairs(0), pairs(1), pairs(2)      # A: (n1-n2, n5+n6); B: (n3-n4, n1+n2); C: (n5-n6, n3+n4)
    pts, sh = [], []
    for a, b, X, wx in A:
        for c, d, Y, wy in B:
            if (a + d) % 2: continue
            for e, f, Z, wz in C_:
                if (c + f) % 2 or (e + b) % 2: continue
                pts.append((X, Y, Z)); sh.append((wx, wy, wz))
    pts, sh = np.array(pts), np.array(sh); rel = sh - off
    if window == 'brick': ok = in_brick(rel, S)
    else: ok = np.linalg.norm(rel, axis=1) <= size
    return pts[ok], sh[ok], box, S

if __name__ == '__main__':
    for ps in ((1, 1), (2, 1), (3, 2), (5, 3)):
        X, w, box, S = approximant((ps,) * 3); d = X[:, None] - X[None]; d -= box * np.round(d / box); r = np.linalg.norm(d, axis=2) + 9 * np.eye(len(X))
        print(ps, len(X), 'box', box[0].round(4), 'closest', r.min().round(4), 'density', (len(X) / box.prod()).round(4))
        for R in (1.0, 1.1, 1.2):
            X, w, box, S = approximant((ps,) * 3, 'ball', R); d = X[:, None] - X[None]; d -= box * np.round(d / box); r = np.linalg.norm(d, axis=2) + 9 * np.eye(len(X)); print('   ball', R, len(X), r.min().round(3))
