"""Q974: can the walls of a foam carry three phases so that the three walls round every seam differ?"""
import itertools, sys
import numpy as np
from scipy.spatial import Voronoi

def best(n, open_pairs=()):
    """n voxels that all touch (but for the pairs left out): most seams with three different phases, and how many patterns reach it"""
    E = [e for e in itertools.combinations(range(n), 2) if e not in open_pairs]; ix = {e: i for i, e in enumerate(E)}
    T = [t for t in itertools.combinations(range(n), 3) if all(e in ix for e in itertools.combinations(t, 2))]; C = np.array(list(itertools.product(range(3), repeat=len(E))), dtype=np.int8)
    good = np.zeros(len(C), int)
    for t in T: a, b, c = (C[:, ix[e]] for e in itertools.combinations(t, 2)); good += (a != b) & (b != c) & (a != c)
    return len(T), good.max(), int((good == good.max()).sum())//6, C, good, E, T

def strewn(n, gap, rng, side=1.):
    """n points in a cube that repeats, none nearer than gap times the side of a voxel's cube"""
    g = gap*(side**3/n)**(1/3); P = []
    while len(P) < n:
        p = rng.random(3)*side
        if not P or np.min(np.linalg.norm((np.array(P) - p + side/2) % side - side/2, axis=1)) > g: P.append(p)
    return np.array(P)

if __name__ == '__main__':
    print("voxels that all meet at one corner")
    for n in (3, 4, 5):
        T, g, k, *_ = best(n); print(f"   {n}: {g} of {T} seams can have three different phases, in {k} way(s) up to names")
    # eight voxels at a corner of the net with 24 neighbors: four pairs of opposite ones that don't touch
    E = [e for e in itertools.combinations(range(8), 2) if e[0]//2 != e[1]//2]; col = {frozenset(e): c for e, c in zip([(0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2)], (0, 0, 1, 1, 2, 2))}
    t = [t for t in itertools.combinations(range(8), 3) if len({i//2 for i in t}) == 3]; print(f"   8, as on the net with 24 neighbors: {sum(len({col[frozenset((i//2, j//2))] for i, j in itertools.combinations(s, 2)}) == 3 for s in t)} of {len(t)}")
    # a swap: a and b (0, 1) touch after it, not before; c, d, e (2, 3, 4) round them
    T, g, k, C, good, E, _ = best(5, ((0, 1),)); print(f"\na swap of neighbors. Before it, nine walls and {T} seams: {g} of {T} can be right, in {k} way(s)")
    ix = {e: i for i, e in enumerate(E)}; out = set()
    for c in C[good == g]:
        for new in range(3): out.add(sum(len({new, c[ix[(0, j)]], c[ix[(1, j)]]}) == 3 for j in (2, 3, 4)))
    print(f"   the wall that opens then has three seams. Right among them, whatever phase it takes: {sorted(out)} of 3")
    print("\nnumber of sides of a wall in foams strewn in space")
    for name, gap in (("by pure chance", 0.), ("none nearer than 0.8 of a cube's side", .8)):
        tot = []; H = np.zeros(20)
        for seed in range(6):
            P = strewn(400, gap, np.random.default_rng(100+seed)); I = np.array(list(itertools.product((0, 1, -1), repeat=3))); A = (P[None] + I[:, None]).reshape(-1, 3); A = np.concatenate([P, A[len(P):][np.all((A[len(P):] > -.45) & (A[len(P):] < 1.45), axis=1)]]); V = Voronoi(A); h = np.zeros(20)
            for (i, j), v in zip(V.ridge_points, V.ridge_vertices):
                if -1 in v or min(i, j) >= len(P): continue
                h[len(v)] += 1 if max(i, j) < len(P) else .5
            tot.append(h[1::2].sum()/h.sum()); H += h
        H /= H.sum(); print(f"   {name}: odd {np.mean(tot)*100:.1f} +- {np.std(tot)/6**.5*100:.1f} per cent, sides on the mean {(H*np.arange(20)).sum():.2f}; shares of 3 to 8 sides " + " ".join(f"{100*q:.0f}" for q in H[3:9]))
    rng = np.random.default_rng(5); P = rng.random((60, 4)); I = np.array(list(itertools.product((0, 1, -1), repeat=4))); A = (P[None] + I[:, None]).reshape(-1, 4); A = np.concatenate([P, A[60:][np.all((A[60:] > -.3) & (A[60:] < 1.3), axis=1)]])
    from scipy.spatial import Delaunay
    D = Delaunay(A); print(f"\nstrewn in four directions: voxels at a corner {D.simplices.shape[1]} (no corner has more: {np.unique(np.round(D.simplices.shape[1]))})")
    in_ = D.simplices[(D.simplices < 60).any(1)]; print(f"   corners looked at {len(in_)}; so at least 3 of 10 seams go wrong at every one")
