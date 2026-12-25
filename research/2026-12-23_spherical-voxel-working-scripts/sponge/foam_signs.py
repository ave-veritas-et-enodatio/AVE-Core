"""Q1625, Q1626: can every voxel of a foam be opposite to its neighbors?

A corner of a foam joins four voxels.  A corner is 'in order' when two of the four are plus and two are minus
(then 4 of the 6 windows that meet there lie between unlike voxels, the most there can be).

part kelvin : every way of giving signs with all corners in order, on periodic pieces of Kelvin's foam and on open pieces
part other  : the best share of corners in order in the Weaire-Phelan foam and in foams without order (slow cooling)
"""
import sys, itertools, collections
import numpy as np
from scipy.spatial import Delaunay

# ------------------------------------------------------------------ Kelvin's foam: bcc sites, coordinates doubled
SQ = [np.array(v) for v in ((2,0,0),(0,2,0),(0,0,2))]                       # through a square window
HX = [np.array(v) for v in itertools.product((-1,1), repeat=3)]              # through a six-sided window

def corners_of_kelvin(sites, wrap):
    """all fours of voxels that meet at a corner: two square pairs that cross at right angles"""
    out = set()
    for a in sites:
        for ax in range(3):
            b = tuple(np.array(a) + SQ[ax])
            others = [i for i in range(3) if i != ax]
            mid = np.array(a) + SQ[ax]//2
            ring = []
            for s1, s2 in ((1,1),(1,-1),(-1,-1),(-1,1)):
                v = mid.copy(); v[others[0]] += s1; v[others[1]] += s2
                ring.append(tuple(v))
            for i in range(4):
                four = [wrap(t) for t in (a, b, ring[i], ring[(i+1) % 4])]
                if None not in four:
                    out.add(tuple(sorted(four)))
    return sorted(out)

def count_all(n, corners, keep=None, limit=10**6):
    """every assignment with all corners in order, by trying and following up; returns the list (or its cut to `keep`)"""
    at = [[] for _ in range(n)]
    for c, four in enumerate(corners):
        for v in set(four): at[v].append(c)
    order, seen, queue = [], set(), collections.deque()
    for start in range(n):                                                  # sites in the order in which corners link them
        if start in seen or not at[start]: continue
        queue.append(start); seen.add(start)
        while queue:
            v = queue.popleft(); order.append(v)
            for c in at[v]:
                for w in corners[c]:
                    if w not in seen: seen.add(w); queue.append(w)
    val = [0]*n; found = set(); steps = [0]
    def put(v, s, trail):
        stack = [(v, s)]
        while stack:
            v, s = stack.pop()
            if val[v] == s: continue
            if val[v] == -s: return False
            val[v] = s; trail.append(v)
            for c in at[v]:
                four = corners[c]; vs = [val[w] for w in four]
                p, m = vs.count(1), vs.count(-1)
                if p > 2 or m > 2: return False
                if p == 2 and m < 2:
                    stack += [(w, -1) for w in four if val[w] == 0]
                elif m == 2 and p < 2:
                    stack += [(w, 1) for w in four if val[w] == 0]
        return True
    sys.setrecursionlimit(100000)
    def go(i):
        steps[0] += 1
        while i < len(order) and val[order[i]] != 0: i += 1
        if i == len(order):
            found.add(tuple(val[v] for v in (keep if keep is not None else order)))
            return len(found) < limit
        for s in (1, -1):
            trail = []
            if put(order[i], s, trail):
                if not go(i+1): return False
            for v in trail: val[v] = 0
        return True
    go(0)
    return found, order if keep is None else keep, steps[0]

def kelvin():
    print("KELVIN'S FOAM: 14 neighbors, 24 corners a voxel. Every way of having all corners in order.")
    for L in (2, 3, 4, 5, 6):
        P = 2*L
        sites = [t for t in itertools.product(range(P), repeat=3) if t[0]%2 == t[1]%2 == t[2]%2]
        idx = {t:i for i,t in enumerate(sites)}
        wrap = lambda t: idx[tuple(int(x) % P for x in t)]
        cor = corners_of_kelvin(sites, wrap)
        sol, order, steps = count_all(len(sites), cor)
        kinds = collections.Counter()
        for s in sol:
            val = dict(zip(order, s)); un_s = un_h = 0; tetra = 0
            for t in sites:
                me = val[idx[t]]
                like = [h for h in HX if val[wrap(np.array(t)+h)] == me]
                un_h += 8 - len(like)
                un_s += sum(val[wrap(np.array(t)+sg*q)] != me for q in SQ for sg in (1,-1))
                if len(like) == 4 and all(abs(np.dot(a,b)) == 1 and np.dot(a,b) < 0 for a,b in itertools.combinations(like,2)): tetra += 1
            kinds[(un_h/len(sites), un_s/len(sites), tetra/len(sites))] += 1
        print(f"  periodic piece of {len(sites):4d} voxels, {len(cor):5d} corners: {len(sol)} ways   "
              + "; ".join(f"{n} with unlike neighbors {int(a)} of 8 through six-sided and {int(b)} of 6 through square windows, share of voxels whose like neighbors form a tetrahedron {c:.0f}"
                          for (a,b,c),n in sorted(kinds.items())) + f"   ({steps} trials)")
    # open pieces: no period is assumed
    for R in (3, 4, 5, 6):
        rng = range(-R, R+1)
        sites = [t for t in itertools.product(rng, repeat=3) if t[0]%2 == t[1]%2 == t[2]%2 and sum(x*x for x in t) <= R*R]
        idx = {t:i for i,t in enumerate(sites)}
        wrap = lambda t: idx.get(tuple(int(x) for x in t))
        cor = corners_of_kelvin(sites, wrap)
        core = [idx[t] for t in sites if sum(x*x for x in t) <= 4]           # a voxel with its 14 neighbors
        inside = sorted({v for c in cor for v in c}); ren = {v:i for i,v in enumerate(inside)}
        cor2 = [tuple(ren[v] for v in c) for c in cor]
        if not all(v in ren for v in core): continue
        try:
            sol, _, steps = count_all(len(inside), cor2, keep=[ren[v] for v in core])
        except RecursionError:
            print("  too deep"); continue
        print(f"  open piece of {len(inside):4d} voxels, {len(cor):5d} corners: {len(sol)} ways to sign the middle voxel with its 14 neighbors   ({steps} trials)")

# ------------------------------------------------------------------ other foams: best share by slow cooling
def corners_of_points(P):
    """corners of the voxel pattern of points P in a unit box that repeats"""
    n = len(P)
    sh = np.array(list(itertools.product((-1,0,1), repeat=3)))
    X = (P[None] + sh[:,None]).reshape(-1,3); own = np.tile(np.arange(n), len(sh)); s = np.repeat(np.arange(len(sh)), n)
    keep = np.all((X > -0.75) & (X < 1.75), 1); X, own, s = X[keep], own[keep], s[keep]
    T = Delaunay(X).simplices
    cen = X[T].mean(1)
    T = T[np.all((cen >= 0) & (cen < 1), 1)]
    return own[T], X, T, own

def lloyd(P, steps, rng, m=40):
    """move each point to the middle of its voxel (grid sum), so that voxels come out of like size"""
    from scipy.spatial import cKDTree
    g = (np.arange(m)+.5)/m; G = np.stack(np.meshgrid(g,g,g, indexing='ij'), -1).reshape(-1,3)
    for _ in range(steps):
        t = cKDTree(P % 1, boxsize=1); _, i = t.query(G)
        d = G - P[i]; d -= np.round(d)
        c = np.stack([np.bincount(i, d[:,k], len(P)) for k in range(3)], 1) / np.maximum(np.bincount(i, minlength=len(P)), 1)[:,None]
        P = (P + c) % 1
    return P

def cool(cor, n, rng, sweeps=3000, t0=1.2, t1=0.05, many=48):
    """best share of corners in order; `many` tries side by side, colored updates (no two voxels of one color share a corner)"""
    at = [set() for _ in range(n)]
    for four in cor:
        for v in four: at[v].update(four)
    color = -np.ones(n, int)
    for v in rng.permutation(n):
        used = {color[w] for w in at[v] if w != v}
        c = 0
        while c in used: c += 1
        color[v] = c
    cor = np.asarray(cor)
    groups = []
    for c in range(color.max()+1):
        vs = np.where(color == c)[0]
        rows, who = [], []
        for j, v in enumerate(vs):
            r = np.where((cor == v).any(1))[0]; rows.append(r); who.append(np.full(len(r), j))
        groups.append((vs, np.concatenate(rows), np.concatenate(who)))
    S = rng.choice((-1, 1), size=(many, n)).astype(np.int8)
    cost = np.array([3., 0, 1., 0, 0, 0, 1., 0, 3.])                        # |sum| 0 good, 2 off by one, 4 all alike: only order counts below
    cost = np.array([1., 0, 1., 0, 0, 0, 1., 0, 1.])
    best = 0
    for k in range(sweeps):
        T = t0*(t1/t0)**(k/(sweeps-1))
        for vs, r, who in groups:
            tot = S[:, cor[r]].sum(2)                                       # tries x corners
            me = S[:, vs][:, who]
            de = cost[tot - 2*me + 4] - cost[tot + 4]
            dE = np.zeros((many, len(vs))); np.add.at(dE.T, who, de.T)
            flip = rng.random(dE.shape) < np.exp(-np.maximum(dE, 0)/T)
            S[:, vs] = np.where(flip, -S[:, vs], S[:, vs])
    tot = S[:, cor].sum(2); good = (tot == 0).mean(1)
    return good, S

def windows_share(cor, S, X=None):
    """share of windows between unlike voxels, and how the corners split"""
    tot = np.abs(S[cor].sum(1))
    pairs = {tuple(sorted((a,b))) for four in cor for a,b in itertools.combinations(four,2) if a != b}
    un = np.mean([S[a] != S[b] for a,b in pairs])
    return (tot==0).mean(), (tot==2).mean(), (tot==4).mean(), un

def other(which):
    rng = np.random.default_rng(1625)
    if which == 'wp':
        base = np.array([(0,0,0),(.5,.5,.5),(.25,0,.5),(.75,0,.5),(.5,.25,0),(.5,.75,0),(0,.5,.25),(0,.5,.75)])
        for L in (1, 2, 3):
            P = np.array([(b + np.array(t))/L for t in itertools.product(range(L), repeat=3) for b in base]) % 1
            P = (P + 0.013) % 1
            cor, *_ = corners_of_points(P)
            good, S = cool(cor, len(P), rng, sweeps=1500 if L < 3 else 900, many=32 if L < 3 else 16)
            b = np.argmax(good); w = windows_share(cor, S[b])
            print(f"  Weaire-Phelan, {len(P):4d} voxels, {len(cor)/len(P):.2f} corners a voxel: best share of corners in order {good.max():.4f} (tries {np.sort(good)[-4:].round(4)}); three to one {w[1]:.3f}, all alike {w[2]:.3f}; windows between unlike voxels {w[3]:.3f}")
    if which in ('thrown', 'evened'):
        n = 300
        for trial in range(2):
            P = rng.random((n, 3))
            if which == 'evened': P = lloyd(P, 25, rng)
            cor, *_ = corners_of_points(P)
            good, S = cool(cor, n, rng, sweeps=700, many=16)
            b = np.argmax(good); w = windows_share(cor, S[b])
            print(f"  without order, {'as thrown' if which=='thrown' else 'evened out'}, {n} voxels, {len(cor)/n:.2f} corners a voxel: best share of corners in order {good.max():.4f} (tries {np.sort(good)[-4:].round(4)}); three to one {w[1]:.3f}, all alike {w[2]:.3f}; windows between unlike voxels {w[3]:.3f}")
    if which == 'check':                                                    # the same cooling on Kelvin's foam has to find the known answer 1
        L = 4
        P = np.array([(np.array(t)+b)/L for t in itertools.product(range(L), repeat=3) for b in ((0,0,0),(.5,.5,.5))])
        sites = [t for t in itertools.product(range(2*L), repeat=3) if t[0]%2 == t[1]%2 == t[2]%2]
        idx = {t:i for i,t in enumerate(sites)}
        cor = np.array(corners_of_kelvin(sites, lambda t: idx[tuple(int(x) % (2*L) for x in t)]))
        good, S = cool(cor, len(sites), rng, sweeps=900, many=16)
        print(f"  check, Kelvin's foam of {len(sites)} voxels by the same cooling: best share {good.max():.4f} (tries {np.sort(good)[-4:].round(4)})")

if __name__ == '__main__':
    part = sys.argv[1]
    if part == 'kelvin': kelvin()
    else: other(part)
