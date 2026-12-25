"""What the rule gives on foams of this kind, one wave at a time, before the block is run: no push, no field, only how fast a wave turns and fades.

A wave of wave number k is put on a foam (twisted into the Park angles), followed for some ticks, and its turn and its fading are read from its overlap
with itself. From that: light's speed (the one number set by hand), what a push should give in each direction, and how much goes astray (fog)."""
import time
from fr_lib import *

DIRS = dict(x=[1, 0, 0], diagonal=[1, 1, 1], third=[1, -2, 0.5])
DIRS = {q: np.array(v, float) / np.linalg.norm(v) for q, v in DIRS.items()}


def speed(foams, mu):
    """light's speed for this mu: so that a slow electron's inertia is its rest energy over c^2; mean over foams and three directions"""
    c = 2 * np.prod(foams[0].L) / foams[0].surface.sum() * np.sqrt(1 + 1.87 * mu)
    got = []
    for f in foams:
        r = Run(f, mu, c, light=False)
        for u in np.eye(3):
            for q in (0.08, 0.16):
                k = q * mu / c * u
                v, w = plane(r, k, c)
                C, _ = follow(r, v, 100)
                o, g = turn_of(C, w)
                got.append((q, (o * o - mu * mu) / (k @ k)))
    got = np.array(got)
    a, b = (got[got[:, 0] == q, 1] for q in (0.08, 0.16))
    c2 = (4 * a - b) / 3                                                       # towards wave number nought
    return float(np.sqrt(c2.mean())), float(np.sqrt(c2).std() / np.sqrt(len(c2)))


if __name__ == '__main__':
    t0 = time.time()
    n = 60000
    L = np.full(3, n ** (1 / 3))
    foams = [Foam(thrown(n, L, s), L) for s in (21, 22)]
    vol = np.prod(SIDES)
    out = {}
    for name, ticks, N in (('foam', 118, 360448), ('finer', None, None)):
        if ticks is None:                                                      # voxels 0.7 times as large
            lam = (360448 / vol) ** (1 / 3) / 0.7
            mu = 0.0865
            for _ in range(3):
                c, _e = speed(foams, mu)
                mu = c / lam
            ticks = int(round(T_END / mu))
        mu = T_END / ticks
        c, err = speed(foams, mu)
        lam = c / mu
        N = N or int(round(vol * lam ** 3))
        r = dict(mu=mu, ticks=ticks, c=c, c_err=err, own_speed=2 * np.prod(L) / np.mean([f.surface.sum() for f in foams]), lam=lam, voxels=N, voxels_if_same_sides=vol * lam ** 3,
                 side_of_a_voxel_in_lengths=1 / lam, side_m=HBARC / (MEC2 / 1e3) / lam)
        qs = np.array([0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.3])
        r['q'] = qs.tolist()
        for d, u in DIRS.items():
            tab = []
            for q in qs:
                e = []
                for f in foams:
                    R = Run(f, mu, c, light=False)
                    v, w = plane(R, q / lam * u, c)
                    C, _ = follow(R, v, 70)
                    e.append(turn_of(C, w, skip=4))
                e = np.array(e)
                tab.append([*e.mean(0), *(abs(e[0] - e[1]) / 2)])
            r[d] = tab
            print(name, d, 'turn over Einstein', np.round([t[0] / np.hypot(mu, q * mu) for t, q in zip(tab, qs)], 4), 'fade a tick', np.array2string(np.array(tab)[:, 1], precision=1))
        out[name] = r
        print({k: v for k, v in r.items() if not isinstance(v, list)}, '%.0f s' % (time.time() - t0))
    json.dump(out, open(os.path.join(HERE, 'out', 'paper.json'), 'w'), indent=1, default=float)
