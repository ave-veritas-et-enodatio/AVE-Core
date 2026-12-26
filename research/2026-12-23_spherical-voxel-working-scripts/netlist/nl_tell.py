"""Added after the lines.  What one voxel can know of its own wires in a foam that lasts: who touches it, and which of those touch each other.
For every voxel-beat a rule picks the pair of walls that looks most like (last beat, next beat).  The rule is fitted on two foams and tried on a third.
usage: nl_tell.py T.  Written into out/nl_tell_T.json."""
import itertools, json, sys, time
import numpy as np
from scipy.spatial import Delaunay
from nl_foam import strewn
from nl_lasting import foam

def links(P, side, T, M, rng):
    """for each voxel-beat: its neighbors, who of them touch, and which two are its own last and next beat"""
    X, lab, core = foam(P, side, T, M, rng, 1.7); D = Delaunay(X); S = D.simplices; out = []
    tri = np.array(list(itertools.combinations(range(5), 3))); t = np.sort(S[:, tri].reshape(-1, 3), axis=1); t = t[(t < core).any(1)]; t = np.unique(t, axis=0); by = [[] for _ in range(core)]
    for a, b, c in t:
        if a < core: by[a].append((b, c))
        if b < core: by[b].append((a, c))
        if c < core: by[c].append((a, b))
    for v in range(core):
        E = np.array(by[v]); nb = np.unique(E); A = np.zeros((len(nb),)*2); i, j = np.searchsorted(nb, E.T); A[i, j] = A[j, i] = 1; own = np.flatnonzero((lab[nb, 0] == lab[v, 0]) & np.all(lab[nb, 2:5] == 0, axis=1)); out.append((A, own))
    return out

def looks(A):
    """what tells about each pair of walls"""
    s = A.sum(1); i, j = np.triu_indices(len(A), 1); c = (A @ A)[i, j]; f = np.c_[s[i] + s[j], np.abs(s[i] - s[j]), c, A[i, j], np.full(len(i), len(A))]; return i, j, np.c_[f, f[:, :3]**2, f[:, 0]*f[:, 2], f[:, 2]*f[:, 3]]

def fit(F, y, steps=60):
    mu, sd = F.mean(0), F.std(0) + 1e-9; Z = np.c_[(F - mu)/sd, np.ones(len(F))]; w = np.zeros(Z.shape[1])
    for _ in range(steps): p = 1/(1 + np.exp(-Z @ w)); g = Z.T @ (y - p) - 1e-3*w; H = (Z*(p*(1-p))[:, None]).T @ Z + 1e-3*np.eye(len(w)); w += np.linalg.solve(H, g)
    return lambda F: np.c_[(F - mu)/sd, np.ones(len(F))] @ w

if __name__ == '__main__':
    T = float(sys.argv[1]); t0 = time.time(); side = 5; M = max(3, int(round(4/T))); sets = []
    for seed in (1, 2, 3): rng = np.random.default_rng(700+seed); P = strewn(side**3, .8, rng, side); sets.append(links(P, side, T, M, rng))
    rng = np.random.default_rng(5); F, y = [], []
    for A, own in sets[0] + sets[1]:
        i, j, f = looks(A); me = np.isin(i, own) & np.isin(j, own); k = np.r_[np.flatnonzero(me), rng.choice(np.flatnonzero(~me), 25, replace=False)]; F.append(f[k]); y.append(me[k])
    rule = fit(np.concatenate(F), np.concatenate(y).astype(float)); hit = []; order = []
    for A, own in sets[2]:
        i, j, f = looks(A); r = rule(f) + 1e-9*rng.random(len(f)); b = np.argmax(r); hit.append((np.isin(i[b], own)*1. + np.isin(j[b], own)*1.)/2); me = np.flatnonzero(np.isin(i, own) & np.isin(j, own))
        if len(me): order.append((r > r[me[0]]).mean())
    n = np.mean([len(A) for A, _ in sets[2]]); touch = np.mean([A[np.ix_(o, o)].max() if len(o) > 1 else 0 for A, o in sets[2]]); res = dict(T=T, found=float(np.mean(hit)), chance=float(2/n), voxels=len(hit), pairs_that_look_more_like_it=float(np.mean(order)), own_touch_each_other=float(touch)); json.dump(res, open(f'out/nl_tell_{T}.json', 'w'))
    print(f"T={T}: own wires found {res['found']*100:.0f} in 100 (chance {res['chance']*100:.0f}), {res['voxels']} voxel-beats; of a voxel's pairs {res['pairs_that_look_more_like_it']*100:.0f} in 100 look more like last and next beat than the real one does; last and next beat touch each other at {touch*100:.0f} in 100   [{time.time()-t0:.0f} s]")
