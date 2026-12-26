"""Added after the lines.  The same test while the voxels move: does a voxel still find its own last and next beat from its contacts alone?
drift: every voxel runs straight on at a chance speed, so much of light's on the mean.  tremble: every beat falls a chance step off the voxel's place, so many spacings on the mean.
The rule is fitted on two foams that move in the same way, and tried on a third.  Usage: nl_flow.py drift|tremble size [T]"""
import itertools, sys, time
import numpy as np
from scipy.spatial import Delaunay
from nl_foam import strewn
from nl_tell import looks, fit

def moving(P, V, side, T, rng, M=7, margin=1.7, shake=0.):
    n = len(P); start = rng.random(n); X, lab = [], []
    for m in range(M):
        t = (start + m)*T; Y = P + V*(t - M*T/2)[:, None] + shake/3**.5*rng.normal(size=P.shape)
        for s in itertools.product((0, 1, -1), repeat=3):
            Z = Y + np.array(s)*side; k = np.all((Z > -margin) & (Z < side + margin), axis=1); X.append(np.c_[Z[k], t[k]]); lab += [(i, m) + s for i in np.flatnonzero(k)]
    X, lab = np.concatenate(X), np.array(lab); D = Delaunay(X); core = np.flatnonzero((np.abs(lab[:, 2:]).sum(1) == 0) & np.isin(lab[:, 1], (2, 3, 4)) & np.all((X[:, :3] > 0) & (X[:, :3] < side), axis=1)); is_core = np.zeros(len(X), bool); is_core[core] = True
    tri = np.array(list(itertools.combinations(range(5), 3))); t = np.sort(D.simplices[:, tri].reshape(-1, 3), axis=1); t = np.unique(t[is_core[t].any(1)], axis=0); by = {v: [] for v in core}
    for a, b, c in t:
        if is_core[a]: by[a].append((b, c))
        if is_core[b]: by[b].append((a, c))
        if is_core[c]: by[c].append((a, b))
    out = []
    for v in core: E = np.array(by[v]); nb = np.unique(E); A = np.zeros((len(nb),)*2); i, j = np.searchsorted(nb, E.T); A[i, j] = A[j, i] = 1; own = np.flatnonzero((lab[nb, 0] == lab[v, 0]) & np.all(lab[nb, 2:] == lab[v, 2:], axis=1)); out.append((A, own))
    return out

if __name__ == '__main__':
    kind, size = sys.argv[1], float(sys.argv[2]); T = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; t0 = time.time(); side = 5; rng = np.random.default_rng(5); F, y, sets = [], [], []
    for seed in (1, 2, 3):
        r = np.random.default_rng(700+seed); P = strewn(side**3, .8, r, side); V = r.normal(size=(side**3, 3))/3**.5*(size if kind == 'drift' else 0.); sets.append(moving(P, V, side, T, r, shake=size if kind == 'tremble' else 0.))
    for A, own in sets[0] + sets[1]:
        i, j, f = looks(A); me = np.isin(i, own) & np.isin(j, own); k = np.r_[np.flatnonzero(me), rng.choice(np.flatnonzero(~me), 25, replace=False)]; F.append(f[k]); y.append(me[k])
    rule = fit(np.concatenate(F), np.concatenate(y).astype(float)); hit, both, two, n = [], [], [], []
    for A, own in sets[2]:
        i, j, f = looks(A); b = np.argmax(rule(f) + 1e-9*rng.random(len(f))); hit.append((np.isin(i[b], own)*1. + np.isin(j[b], own)*1.)/2); two.append(len(own)/2); n.append(len(A))
        if len(own) == 2: both.append((A @ A)[own[0], own[1]])
    print(f"{kind} {size}, beat {T}: own beats found {100*np.mean(hit):.0f} in 100 (chance {200/np.mean(n):.0f}), {len(hit)} voxel-beats; own beats that touch at all {100*np.mean(two):.0f} in 100; neighbors that touch both last and next beat {np.mean(both):.2f}  [{time.time()-t0:.0f} s]", flush=True)
