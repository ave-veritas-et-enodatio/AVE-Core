"""How much slower than light the fastest electrons are on foam: single even waves at a rest rate of nearly nought (added after the runs).

w^2 = mu^2 + c^2 k^2 (1 - B k^2 d^2). An electron far faster than its own rest rate then runs at c (1 - 3/2 B k^2 d^2), and Einstein's law wants it
at c (1 - 1/2 g^2). Where the two are alike, the voxels are as wide as such an electron allows."""
from fr_paper import *

if __name__ == '__main__':
    n = 60000; L = np.full(3, n ** (1 / 3))
    foams = [Foam(thrown(n, L, s), L) for s in (21, 22)]
    c0 = 2 * np.prod(L) / np.mean([f.surface.sum() for f in foams])
    out = {}
    for mu in (0.02, 0.01):
        rows = []
        for f in foams:
            r = Run(f, mu, c0, light=False)
            for u in DIRS.values():
                for k in (.15, .3, .45):
                    v, w = plane(r, k * u, c0)
                    C, _ = follow(r, v, 80)
                    o, _g = turn_of(C, w, skip=6)
                    rows.append((k, (o * o - mu * mu) / (k * k)))
        rows = np.array(rows)
        a = np.polyfit(rows[:, 0] ** 2, rows[:, 1], 1)
        out[mu] = dict(c=float(np.sqrt(a[1])), over_own_speed=float(np.sqrt(a[1]) / c0), B=float(-a[0] / a[1]), spread=float((rows[:, 1] - np.polyval(a, rows[:, 0] ** 2)).std() / a[1]))
    B = out[0.01]['B']
    E = 2.3e15                                                                 # eV, the fastest electrons known, in the Crab nebula
    g = E / (MEC2 * 1e3)
    out['widest_voxel_m'] = HBARC * 1e6 / E / g / np.sqrt(3 * B)
    out['neat_rows_along_a_contact_m'] = HBARC * 1e6 / E / g / np.sqrt(2 / 6)
    print(out)
    json.dump(out, open(os.path.join(HERE, 'out', 'grain.json'), 'w'), indent=1)
