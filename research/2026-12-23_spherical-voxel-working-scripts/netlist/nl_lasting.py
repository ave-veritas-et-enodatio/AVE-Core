"""Q975: a foam of voxels that last, unrolled beat by beat and cut into walls in four directions together.  Does the netlist tell the own wire from a neighbor's?
usage: nl_lasting.py seed.  Mean spacing (n^-1/3) = 1, light's speed = 1.  Beats at even steps of T, each voxel with a chance start."""
import itertools, json, sys, time
import numpy as np
from scipy.spatial import Delaunay, ConvexHull
from nl_foam import strewn

def foam(P, side, T, M, rng, margin):
    """events (place, moment) of voxels that last, with copies round the box; returns points and (voxel, beat) of each"""
    n = len(P); start = rng.random(n); X = np.concatenate([np.c_[P, (start + m)*T] for m in range(M)]); who = np.array([(i, m) for m in range(M) for i in range(n)])
    box = np.array([side]*3 + [M*T]); out = [X]; lab = [np.c_[who, np.zeros((len(X), 4), int)]]
    for s in itertools.product((0, 1, -1), repeat=4):
        if s == (0, 0, 0, 0): continue
        Y = X + np.array(s)*box; k = np.all((Y > -margin) & (Y < box + margin), axis=1); out.append(Y[k]); lab.append(np.c_[who[k], np.tile(s, (k.sum(), 1))])
    return np.concatenate(out), np.concatenate(lab), len(X)

def walls(X, core):
    """every wall that a core event has: seams, size, distance"""
    D = Delaunay(X); S = np.sort(D.simplices, axis=1); S = S[(S < core).any(1)]
    # centers of the circumscribed balls
    A = X[S[:, 1:]] - X[S[:, :1]]; c = np.linalg.solve(A, (A**2).sum(-1)[..., None]/2)[..., 0]; C = X[S[:, 0]] + c
    pairs = np.array(list(itertools.combinations(range(5), 2))); E = S[:, pairs].reshape(-1, 2); sid = np.repeat(np.arange(len(S)), 10); k = E[:, 0] < core; E = E[k]; sid = sid[k]
    key = E[:, 0]*len(X) + E[:, 1]; o = np.argsort(key, kind='stable'); key = key[o]; sid = sid[o]; E = E[o]; cut = np.flatnonzero(np.r_[True, key[1:] != key[:-1], True]); res = []
    for a, b in zip(cut[:-1], cut[1:]):
        i, j = E[a]; s = sid[a:b]; third = S[s]; m = len(np.unique(third)) - 2; d = X[j] - X[i]; L = np.linalg.norm(d); B = np.linalg.svd(d[None]/L)[2][1:]; V = C[s] @ B.T
        try: v = ConvexHull(V).volume
        except Exception: v = 0.
        res.append((i, j, m, b - a, v, L))
    return np.array(res)

if __name__ == '__main__':
    seed = int(sys.argv[1]); rng = np.random.default_rng(700+seed); side = 5; n = side**3; P = strewn(n, .8, rng, side); t0 = time.time(); out = []
    for T in (.7, .85, 1., 1.15, 1.3, 1.5, 1.7, 1.9):
        M = max(3, int(round(4/T))); X, lab, core = foam(P, side, T, M, rng, 1.7); W = walls(X, core); i, j = W[:, 0].astype(int), W[:, 1].astype(int); own = (lab[i, 0] == lab[j, 0]) & np.all(lab[j, 2:5] == 0, axis=1)
        seams, size = W[:, 2], W[:, 4]
        # each voxel-beat with all its walls: which two have the most seams
        both = np.concatenate([np.c_[i, seams, own, size], np.c_[j[j < core], seams[j < core], own[j < core], size[j < core]]]); 
        # walls to a copy count for the event inside only; add the far side by the copy's twin
        found = []; count = []; found_s = []
        # full list of walls of event e: as first (i) or second (j) end, and through copies
        base = {tuple(l[:2]): q for q, l in enumerate(lab[:core])}; far = np.array([base[tuple(l[:2])] for l in lab[j]]); full = [[] for _ in range(core)]
        for a, b, s, w, z in zip(i, far, seams, own, size):
            full[a].append((s, w, z)); 
        for a, b, s, w, z, jj in zip(i, far, seams, own, size, j):
            if jj < core: full[b].append((s, w, z))
        for f in full:
            f = np.array(f); count.append(len(f)); r = f[:, 0] + 1e-6*rng.random(len(f)); found.append(f[np.argsort(-r)[:2], 1].sum()/2); found_s.append(f[np.argsort(-f[:, 2])[:2], 1].sum()/2)
        V = (W[:, 4]*W[:, 5])/4; wgt = np.where(j < core, 1., .5); vol = (V*wgt).sum()/(side**3*M*T); own_share = own.sum()/core
        row = dict(T=T, beats=M, walls=float(np.mean(count)), own_touch=float((wgt*own).sum()/core), seams_own=float(seams[own].mean()), seams_other=float(np.average(seams[~own], weights=wgt[~own])), size_own=float(size[own].mean()), size_other=float(np.average(size[~own], weights=wgt[~own])), found_by_seams=float(np.mean(found)), found_by_size=float(np.mean(found_s)), chance=float(2/np.mean(count)), room=float(vol)); out.append(row)
        print(f"seed {seed} T={T}: {row['walls']:.1f} walls a beat; own ones touch {row['own_touch']:.3f}; seams own {row['seams_own']:.2f}, others {row['seams_other']:.2f}, ratio {row['seams_own']/row['seams_other']:.3f}; size own {row['size_own']:.3f}, others {row['size_other']:.3f}, ratio {row['size_own']/row['size_other']:.2f}; own ones among the two with most seams {row['found_by_seams']:.2f}, among the two largest {row['found_by_size']:.2f} (chance {row['chance']:.2f}); room check {row['room']:.4f}  [{time.time()-t0:.0f} s]", flush=True)
    json.dump(out, open(f'out/nl_lasting_{seed}.json', 'w'))
