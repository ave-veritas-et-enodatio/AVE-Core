"""Light's own noise for each part (half a quantum for each beat), in units of hbar c / s. Walls of no area are taken out
by letting their voltage follow the others (they hold no charge), so that they add no beats."""
import sys, json; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from nets3d import *
def noise(net, m, cut=1e-5, box=None):
    b = Bench(net, box=box); C = b.C; z = C < cut * np.median(C); a = ~z; w = 1 / np.sqrt(C[a]); tot = 0; g = (np.arange(m) + 0.5) / m * 2 * np.pi
    for x in g:
        for y in g:
            for t in g:
                K, _ = b.tables(np.array([x, y, t]) / b.box); M = (K.conj().T @ sp.diags(b.iL) @ K).toarray(); A = M[np.ix_(a, a)]
                if z.any(): A = A - M[np.ix_(a, z)] @ np.linalg.pinv(M[np.ix_(z, z)], rcond=1e-6, hermitian=True) @ M[np.ix_(z, a)]
                A = w[:, None] * A * w[None]; tot += np.sqrt(np.abs(np.linalg.eigvalsh((A + A.conj().T) / 2))).sum()
    return tot / m**3 / 2 / net.n * b.s, int(z.sum())
if __name__ == '__main__':
    out = {}
    def go(nm, net, m): v, z = noise(net, m); out[nm] = v; print(f'{nm:36s} parts {net.n:4d} links {len(net.tail):5d} (of no area {z:4d})  noise {v:.4f} hbar c/s', flush=True)
    go('cubes', N.cubes(), 24); go("Kelvin's cells", crystal([(0, 0, 0), (.5, .5, .5)], 2, 'x'), 4)
    for ps, m in (((1, 1), 4), ((2, 1), 1)):
        X, w, box, S = approximant((ps,) * 3); go(f'icosahedral, two bricks {ps[0]}/{ps[1]}', from_points(X, box[0], 'x'), m)
        X, w, box, S = approximant((ps,) * 3, 'ball', 1.17); go(f'icosahedral, evenly spaced {ps[0]}/{ps[1]}', from_points(X, box[0], 'x'), m)
    go('foam 64', N.foam(64, 1), 1); go('evened foam 64', N.foam(64, 1, even=3), 1)
    hc = 197.3269804e6 * 1e-15 * 1.602176634e-19                          # hbar c in J m
    for k in out: print(f'  {k}: {out[k] * hc / 1e-31:.3e} J for a part 1e-31 m wide')
    json.dump(out, open('/tmp/work/out/noise.json', 'w'), indent=1)
