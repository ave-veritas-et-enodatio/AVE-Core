"""Added after the lines.  The same with one plain rule.  In a foam that lasts, a neighbor's beat comes either before a voxel's own beat or after it.
So it touches the voxel's last beat or its next one and never both.  The rule: of all pairs of walls that do not touch and have no neighbor in common, take the pair that together touches most of the others.
And a control: a foam of flashes, strewn alike in all four directions, where no voxel has an own wire.  Usage: nl_tell2.py"""
import itertools, json, time
import numpy as np
from scipy.spatial import Delaunay
from nl_foam import strewn
from nl_tell import links

def flashes(n, gap, rng):
    side = n**.25; P = []; 
    while len(P) < n:
        p = rng.random(4)*side
        if not P or np.min((((np.array(P) - p + side/2) % side - side/2)**2).sum(1)) > gap**2: P.append(p)
    P = np.array(P); X = [P]
    for s in itertools.product((0, 1, -1), repeat=4):
        if any(s): Y = P + np.array(s)*side; X.append(Y[np.all((Y > -1.7) & (Y < side + 1.7), axis=1)])
    X = np.concatenate(X); D = Delaunay(X); tri = np.array(list(itertools.combinations(range(5), 3))); t = np.sort(D.simplices[:, tri].reshape(-1, 3), axis=1); t = np.unique(t[(t < n).any(1)], axis=0); by = [[] for _ in range(n)]
    for a, b, c in t:
        if a < n: by[a].append((b, c))
        if b < n: by[b].append((a, c))
        if c < n: by[c].append((a, b))
    out = []
    for v in range(n): E = np.array(by[v]); nb = np.unique(E); A = np.zeros((len(nb),)*2); i, j = np.searchsorted(nb, E.T); A[i, j] = A[j, i] = 1; out.append(A)
    return out

def halves(A, rng):
    """share of the other neighbors that a pair touches, for pairs that do not touch and have none in common; best pair first"""
    c = A @ A; i, j = np.triu_indices(len(A), 1); k = (A[i, j] == 0) & (c[i, j] == 0); i, j = i[k], j[k]; u = A.sum(1); q = (u[i] + u[j])/(len(A) - 2) + 1e-9*rng.random(len(i)); o = np.argsort(-q); return i[o], j[o], q[o]

if __name__ == '__main__':
    t0 = time.time(); rng = np.random.default_rng(1); res = {}
    for T in (.7, 1., 1.15, 1.5, 1.9):
        hit, own_c, own_q, top = [], [], [], []
        for seed in (1, 2):
            r = np.random.default_rng(700+seed); P = strewn(125, .8, r, 5)
            for A, own in links(P, 5, T, max(3, int(round(4/T))), r):
                i, j, q = halves(A, rng); hit.append(((i[0] in own) + (j[0] in own))/2); top.append(q[1])
                if len(own) == 2: own_c.append((A @ A)[own[0], own[1]]); own_q.append(A[own].sum()/(len(A) - 2))
        res[T] = dict(found=float(np.mean(hit)), common=float(np.max(own_c)), share=float(np.mean(own_q)), next=float(np.mean(top))); print(f"voxels that last, a beat every {T}: last and next beat found {np.mean(hit)*100:.0f} in 100; neighbors that touch both: at most {np.max(own_c):.0f}; the two touch {np.mean(own_q)*100:.0f} in 100 of the others, the next best pair {np.mean(top)*100:.0f}; {len(hit)} voxel-beats  [{time.time()-t0:.0f} s]", flush=True)
    for gap in (0., .7):
        A = flashes(400, gap, np.random.default_rng(3)); q = [halves(a, rng)[2][:2] for a in A]; q = np.array([x for x in q if len(x) == 2]); res[f"flashes {gap}"] = dict(first=float(q[:, 0].mean()), second=float(q[:, 1].mean()), walls=float(np.mean([len(a) for a in A]))); print(f"flashes, none nearer than {gap}: {np.mean([len(a) for a in A]):.1f} walls; best pair touches {q[:, 0].mean()*100:.0f} in 100 of the others, the next best {q[:, 1].mean()*100:.0f}  [{time.time()-t0:.0f} s]", flush=True)
    from nl_phases import Q
    D = np.isclose(Q @ Q.T, .5).astype(float); i, j, q = halves(D, rng); print(f"the net with 24 neighbors: {int(np.isclose(q, q[0], atol=1e-6).sum())} pairs alike, each touches {q[0]*100:.0f} in 100 of the others; so nothing tells")
    json.dump({str(k): v for k, v in res.items()}, open('out/nl_tell2.json', 'w'))
