"""Q1955 and Q1957: light in a foam whose walls between opposites have one thin gap and whose walls between alikes have another.
Writes out/gap_light.json (part kelvin) and out/gap_fog.json (part fog).

The two even fields in the walls themselves (foamcell/fc_lib.py): the square of the index over the gap's own speed is 2 when all gaps are
one share of the spacing. Beside it the net of lumps, by hand 0.625 + 0.1875 (r + 1/r) times that, r the ratio of the two shares."""
import sys
import time
from multiprocessing import Pool
from v2_lib import *
import fc_fog
from fc_lib import LP, Sheets, across, along, disordered, speeds, DIRS


def signs(foam):
    from v2_gap_foam import best_pattern
    s = best_pattern(foam)
    return np.array([s[w.a[0]] != s[w.b[0]] for w in foam.walls])


def lumps_index(foam, thick):
    """square of the index from the net of lumps at a small wave number, over the even share's, for four directions and both swings"""
    from v2_gap_foam import pieces
    n = Lumps(foam)
    f = pieces(n)
    x = np.log(thick / n.h)
    C_, L_ = n.C * np.exp(-x), n.L * (f @ np.exp(x))
    out = []
    for u in DIRS.values():
        k = 1e-3 * np.array(u) / np.linalg.norm(u)
        s = np.linalg.svd(n.D1(k) / np.sqrt(C_)[None, :] / np.sqrt(L_)[:, None], compute_uv=False)
        s = np.sort(s[s > 1e-9])[:2] / 1e-3
        out.append((s ** -2.).tolist())
    return out


def kelvin():
    t0 = time.time()
    res = dict(rows=[])
    k1 = fc.kelvin()
    big = np.array([w.area for w in k1.walls])
    big = big > big.mean()
    hl, hs = k1.walls[int(np.nonzero(big)[0][0])].h, k1.walls[int(np.nonzero(~big)[0][0])].h
    # the checkerboard has two voxels in its cell, but the gaps repeat with one
    fine = {s: Sheets(k1, s) for s in (1, 2, 4)}
    for ratio in (1., hs / hl, 1.22, 1.4, 1.67, 2., 2.15, 2.24, 2.48, 3., 4., 6.):
        th = np.where(big, 1., ratio)
        e = across(k1, th)
        m = {s: along(sh, th) for s, sh in fine.items()}
        n2 = {s: float(np.trace(e) * np.trace(x) / 9 / 2) for s, x in m.items()}
        r = ratio * hl / hs
        res['rows'].append(dict(thickness_ratio=ratio, share_ratio=r, walls_index2=n2, tables_off_round=float(max(abs(e - np.trace(e) / 3 * np.eye(3)).max(), abs(m[4] - np.trace(m[4]) / 3 * np.eye(3)).max())),
                                lumps_by_hand=.625 + .1875 * (r + 1 / r), lumps=float(np.mean(lumps_index(k1, th))), lumps_spread=float(np.ptp(lumps_index(k1, th))),
                                slower_walls=float(1 - n2[4] ** -.5), slower_lumps=float(1 - (.625 + .1875 * (r + 1 / r)) ** -.5),
                                ohms_over_even_share=float(np.sqrt(np.trace(m[4]) / np.trace(e)))))
    # second way: the lowest two waves in the walls themselves at a small wave number, four directions
    th = np.where(big, 1., 2.24)
    way = []
    for name, u in DIRS.items():
        k = .02 * np.array(u) / np.linalg.norm(u)
        w = fine[2].waves(k, th, 3)[1:]                                                 # the first is the common level of all voxels, at nought
        way.append(dict(direction=name, index2=(.02 ** 2 / w / 2).tolist()))
    res['waves_themselves'] = way
    wp = fc.weaire_phelan()
    opp = signs(wp)
    res['weaire_phelan'] = []
    for ratio in (1.22, 2.24):
        th = np.where(opp, 1., ratio)
        e, m = across(wp, th), along(Sheets(wp, 2), th)
        v = [np.sqrt(speeds(e, m, u) * 2) for u in list(DIRS.values()) + [(0, 1, 0), (0, 0, 1), (1, -1, 0)]]
        res['weaire_phelan'].append(dict(thickness_ratio=ratio, speeds_over_even_share=np.array(v).tolist(), slowest=float(np.min(v)), fastest=float(np.max(v))))
    save('gap_light', res)
    for r in res['rows']:
        print({k: (float(f'{v:.5g}') if isinstance(v, float) else v) for k, v in r.items()})
    print(way, res['weaire_phelan'], round(time.time() - t0, 1), 's')


RATIOS = (1., 1.22, 2.24)


def box(job):
    N, even, seed = job
    f = disordered(seed, N, even)
    opp = signs(f)
    return [(across(f, th), fc_fog.along_fast(f, th)) for th in (np.where(opp, 1., r) for r in RATIOS)]


def fog():
    t0 = time.time()
    res = {}
    for name, even, n in (('thrown', 0, 160), ('evened', 3, 120)):
        with Pool(4) as p:
            v = p.map(box, [(20, even, 1000 + s) for s in range(n)], chunksize=2)
        res[name] = []
        for i, r in enumerate(RATIOS):
            q = fc_fog.summary(np.array([x[i][0] for x in v]), np.array([x[i][1] for x in v]), 20)
            q['thickness_ratio'] = r
            q['slower_than_even_share'] = float(1 - (q['eps'] * q['mu'] / 2) ** -.5)
            res[name].append(q)
            print(name, r, {k: float(f'{q[k]:.4g}') for k in ('g', 'g_error', 'in_planck_lengths', 'slower_than_even_share', 'eps', 'mu')}, round(time.time() - t0, 1), 's', flush=True)
        save('gap_fog', res)


if __name__ == '__main__':
    {'kelvin': kelvin, 'fog': fog}[sys.argv[1]]()
