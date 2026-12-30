"""Which order hides its directions from light? Same wall rule everywhere (capacitor = wall area / distance between the two
middles, coil = triangle area / seam length), so the order is the only thing that differs. Lengths in s, the side of a cube
with one part's room. W(k)/k^2 = 1 - B(dir)(ks)^2 + ...  B's mean is the lag, B's spread over directions the skew,
and the difference between light's two straight waves the split. In pace instead of beats squared: half of each.
"""
import sys, json, time, numpy as np
sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from light import *
from ico import approximant

def from_points(P, box, name, shake=1e-7, seed=0):
    P = np.array(P, float) + np.random.default_rng(seed).normal(0, shake * box, np.shape(P))
    n = N._from_points(P % box, float(box), 1.0, 1.0, 1.0, name); n.C = np.maximum(n.C, 1e-14); return n

def crystal(basis, m, name):
    g = np.array([[i, j, k] for i in range(m) for j in range(m) for k in range(m)], float)
    return from_points(np.concatenate([g + np.array(b) for b in basis]), m, name)
FCC = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]
A15 = [(0, 0, 0), (.5, .5, .5), (.25, 0, .5), (.75, 0, .5), (.5, .25, 0), (.5, .75, 0), (0, .5, .25), (0, .5, .75)]
DIA = FCC + [tuple(x + .25 for x in b) for b in FCC]

def study(net, name, qs=None, nd=24, box=None):
    t0 = time.time(); b = Bench(net, box=box); b.pace2(); s = b.s; side = b.box.max() / s
    if qs is None: qs = np.array([1, 2, 3]) * min(0.12, 0.55 / side * 1.0)
    U = np.concatenate([[(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1)], dirs(nd)]); U = U / np.linalg.norm(U, axis=1)[:, None]
    M, S, H = [], [], []
    for u in U:
        r = [read(b.waves(u, q / s)[0], q / s, s) for q in qs]; M.append([x[0] for x in r]); S.append([x[1] for x in r]); H.append([x[2] for x in r])
    M, S, H = map(np.array, (M, S, H)); V = np.vander(qs**2, len(qs), increasing=True); co = np.linalg.solve(V, M.T).T
    p0 = co[:, 0]; B = -co[:, 1] / p0.mean(); Sp = S / qs**2 / p0.mean()
    # split at (ks)^2: the straight-line fit of S/q^2 against q^2, taken at zero
    s2 = np.linalg.solve(V, Sp.T).T[:, 0]
    out = dict(name=name, parts=net.n, links=len(net.tail), side=float(side), pace=float(np.sqrt(p0.mean())), uneven0=float((p0.max() - p0.min()) / p0.mean()),
               lag=float(B[5:].mean()), skew=float(B.max() - B.min()), skew_rms=float(B[5:].std()), split_max=float(s2.max()), split_mean=float(s2[5:].mean()),
               hand=float(np.abs(H / qs / p0.mean()).max()), along={str(tuple(np.round(U[i], 3))): float(B[i]) for i in range(5)}, seconds=time.time() - t0)
    print(f"{name:34s} parts {net.n:5d}  pace {out['pace']:.6f} uneven {out['uneven0']:.1e} | lag {out['lag']:.5f} skew {out['skew']:.1e} (rms {out['skew_rms']:.1e}) split max {out['split_max']:.1e} mean {out['split_mean']:.1e} hand {out['hand']:.1e}  [{out['seconds']:.0f}s]", flush=True)
    return out

if __name__ == '__main__':
    what = sys.argv[1]; res = []
    if what == 'rows':
        res += [study(N.cubes(), 'cubes'), study(crystal([(0, 0, 0), (.5, .5, .5)], 2, 'x'), "Kelvin's cells (bcc)"), study(crystal(FCC, 2, 'x'), 'twelve-sided cells (fcc)'),
                study(crystal(A15, 1, 'x'), 'two-kinds cells (A15)', qs=np.array([.1, .2, .3])), study(crystal(DIA, 2, 'x'), 'diamond places')]
    if what == 'ico':
        for ps in ((1, 1), (2, 1)) + (((3, 2),) if len(sys.argv) > 2 else ()):
            X, w, box, S = approximant((ps,) * 3); res.append(study(from_points(X, box[0], 'x'), f'icosahedral, two bricks {ps[0]}/{ps[1]}'))
            X, w, box, S = approximant((ps,) * 3, 'ball', 1.17); res.append(study(from_points(X, box[0], 'x'), f'icosahedral, evenly spaced {ps[0]}/{ps[1]}'))
    if what == 'foam':
        for n in (64, 216):
            for sd in (1, 2): res.append(study(N.foam(n, sd), f'foam {n} seed {sd}')); res.append(study(N.foam(n, sd, even=3), f'evened foam {n} seed {sd}'))
    json.dump(res, open(f'/tmp/work/out/nets_{what}.json', 'w'), indent=1)
