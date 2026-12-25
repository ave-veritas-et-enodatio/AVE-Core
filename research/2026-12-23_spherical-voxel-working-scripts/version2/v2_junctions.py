"""Q1975 to Q1983: a grid of Josephson junction loops beside the voxel circuit. Writes out/junctions.json.

One scale for all nets: r = E_L/E_C, coil energy (hbar/e)^2/L over capacitor energy e^2/2C. With a line's store U = e^2/C and a ring's spring
K = (hbar/e)^2/L this is r = 2 K/U. The edges between light and no light are section 9TD's (traffic/out/edge_*.json).
Everything is at rest: stored numbers, closed formulas and sums over wave numbers, no steps in time.
Run without a word for all but the second way of Q1980; with "energies" and the name of a foam for that one (out/junctions_<foam>.json)."""
import sys
import time
from v2_lib import *

KIN = {'three ports': 'three', 'four ports': 'four', 'six ports, cubic': 'cubic', 'twelve ports': 'twelve', 'foam by its walls, all alike': 'faces',
       'foam by its walls': 'faces_shaped', 'foam by its seams, all alike': 'seams', 'foam by its seams': 'seams_shaped'}
TR = Path(__file__).parent.parent / 'traffic' / 'out'
RK = H / Q ** 2                                                                         # 25,813 ohms
G = 6.6743e-11


def nets():
    """Q1975, Q1976: the melt and the vacuum on one scale"""
    ohms = json.loads((TR / 'edge_rest.json').read_text())
    voxel = [Z0 / z / ALPHA for z in ohms['ohms at the voxel']]                         # 1/alpha with the known particles' help taken out
    slow = [Z0 / z / ALPHA for z in ohms['ohms at the edge, as slow light reads it']]
    out = {}
    for name, f in KIN.items():
        e = json.loads((TR / f'edge_{f}.json').read_text())
        q = e['at the edge']['sqrt(K/U)']
        ours = 1 / ALPHA / (4 * np.pi * e['shape'])
        vox = [v / (4 * np.pi * e['shape']) for v in voxel]
        out[name] = dict(melt=2 * q ** 2, ours=2 * ours ** 2, ours_at_voxel=[2 * v ** 2 for v in vox], times=(ours / q) ** 2,
                         times_at_voxel=[(v / q) ** 2 for v in vox], ohms_times=ours / q, ohms_times_at_voxel=[v / q for v in vox],
                         jitter=e['at the edge']['jitter with K as given'], one_over_strength=e['at the edge']['1/alpha by small signals'],
                         ring_energy_beats=1 / (4 * np.pi * ALPHA) if f in ('cubic',) else None)
    n = Lumps(fc.kelvin())                                                              # the same from version 2's own parts
    big = n.C > n.C.mean()
    EC, EL = Q ** 2 / (2 * n.C * EPS0 * D), (HBAR / Q) ** 2 / (n.L * MU0 * D)
    beat = HBAR * C / D
    return dict(nets=out, slow_light=dict(at_the_edge=slow, ours_over_edge=[1 / ALPHA / s for s in slow], ours_over_edge_at_voxel=[v / s for v in voxel for s in slow]),
                sixty_eight=RK / Z0, two_ways=dict(from_68=(RK / Z0) ** 2 / (2 * np.pi ** 2), from_parts=2 * (HBAR / Q ** 2) ** 2 * EPS0 / MU0),
                foam_parts=dict(large_wall_beats=float(EC[big][0] / beat), small_wall_beats=float(EC[~big][0] / beat), seam_beats=float(EL[0] / beat),
                                ratio_large=float(EL[0] / EC[big][0]), ratio_small=float(EL[0] / EC[~big][0])))


def grid():
    """Q1977, Q1978: the other edge, against the lab's films, and ohms with pairs"""
    def cost(dim, ground, m=1200):
        """G00: the potential of an island that holds one unit, in units over the junction's capacitance"""
        if dim == 2:
            k = (np.arange(m) + .5) * np.pi / m
            c = 2 - 2 * np.cos(k)
            return float((1 / (c[:, None] + c[None, :] + ground)).mean())
        k = (np.arange(400) + .5) * np.pi / 400
        c = 2 - 2 * np.cos(k)
        return float(np.mean([(1 / (c[:, None] + c[None, :] + x + ground)).mean() for x in c]))
    f = dict(least=.61, averages=1.0, most=1.03, published_cubes=1.196)
    film = {}
    for name, c0 in (('1.1 fF and 0.012 fF', .012 / 1.1), ('a hundred cells of reach', 1e-4)):
        g = cost(2, c0)
        film[name] = dict(potential=g, reach_in_cells=c0 ** -.5, edge={k: v * g for k, v in f.items()}, by_log=float(np.log(np.sqrt(32) * c0 ** -.5) / 2 / np.pi))
    g = cost(3, 0.)
    a, L, Cj = 5e-6, 1.25 * MU0 * 5e-6, 1.1e-15                                         # a loop 5 micrometres wide, for the picture only
    return dict(film=film, measured=1 / 1.7, measured_over_cost=1 / 1.7 / film['1.1 fF and 0.012 fF']['potential'],
                cubic_grid=dict(potential=g, watson=0.252731, edge={k: v * 4 * g / 6 for k, v in f.items()}),
                pairs=dict(h_over_4e2=RK / 4, ohms_at_the_edge=[2 * RK * s / 4 for s in (0.1838, .2)], over_h_4e2=[2 * .1838, 2 * .2], row=[RK / 16, RK / 12]),
                loop_in_a_film=dict(henry=L, ratio_with_pairs=2 * (HBAR / (2 * Q) ** 2) ** 2 * Cj / L))


def jitter(foam, m):
    """mean square of each ring's flux at rest for strength 1, in radians squared: 2 pi L [sqrt M]; the springs' own energies as weights"""
    n = Lumps(foam)
    s = np.zeros(n.ns)
    ks = even_grid(foam, m)
    ks = ks[:len(ks) // 2]
    for k in ks:
        B = n.D1(k) / np.sqrt(n.C)[None, :] / np.sqrt(n.L)[:, None]
        U, w, _ = np.linalg.svd(B, full_matrices=False)
        s += (np.abs(U) ** 2) @ w
    j2 = 2 * np.pi * n.L * s / len(ks)
    w = 1 / n.L
    return float((w * j2).sum() / w.sum()), float(j2.mean()), float(np.median(j2))


def strain():
    """Q1980: does a stretch, or a fall without order, move the melt?"""
    K = fc.kelvin()
    base = {m: jitter(K, m)[0] for m in (4, 6, 8)}
    e = json.loads((TR / 'edge_faces_shaped.json').read_text())['at the edge']
    mark = e['jitter with K as given']                                                  # mean square, in radians squared, where Kelvin's foam ties up
    res = dict(kelvin=dict(per_strength=base, one_over_strength_at_mark=base[8] / mark, stored=e['1/alpha by small signals']))
    axes = {'axis': np.array([1., 0, 0]), 'face diagonal': np.array([1., 1, 0]) / np.sqrt(2), 'body diagonal': np.ones(3) / np.sqrt(3)}
    rows = []
    for name, a in axes.items():
        for s in (-.3, -.2, -.1, -.03, .03, .1, .2, .3):
            M = (1 + s) ** -.5 * np.eye(3) + ((1 + s) - (1 + s) ** -.5) * np.outer(a, a)
            tilt = 0.
            f = fc.Foam(K.pts, K.cell @ M, f'stretched {s}', reach=3)
            if max(len(c) for w in f.walls for c in w.seams) > 3:                       # past 26 per cent along an axis four voxels meet at a seam
                tilt = .005                                                             # by symmetry only: half a per cent of a skew shear parts them
                f = fc.Foam(K.pts, K.cell @ M @ (np.eye(3) + tilt * np.array([[0, .3, .7], [0, 0, 1.], [0, 0, 0]])), f'stretched {s}', reach=3)
            j = jitter(f, 8)
            rows.append(dict(along=name, stretch=s, walls=2 * len(f.walls), skewed_by=tilt, melt_moves=j[0] / base[8] - 1, plain_mean=j[1]))
    res['stretched'] = rows
    wp = jitter(fc.weaire_phelan(), 4)
    res['weaire_phelan'] = wp[0] / base[8] - 1
    for even in (0, 5):
        v = [jitter(fc.disordered(700 + i, 40, even), 2) for i in range(6)]
        res['evened' if even else 'as they fell'] = dict(melt_moves=[x[0] / base[8] - 1 for x in v], mean=float(np.mean([x[0] for x in v]) / base[8] - 1))
    return res


def edge(foam, m, lo=8., hi=60., steps=26, say=False, fine=1e-6, close=2e-4, at=None):
    """Q1980, second way: 1/strength at which the tied line and the free one have the same energy, by section 9TD's rule in its first order:
    tied, every ring by itself, worked exactly; free, every ring a spring of its own, set by its own jitter."""
    n = Lumps(foam)
    ks = even_grid(foam, m)
    ks = ks[:len(ks) // 2]
    D = [n.D1(k) for k in ks]
    ring = np.zeros(n.ns)
    np.add.at(ring, n.r, 1 / n.C[n.c])
    c = np.arange(-12, 13.)

    def tied(b):
        e = 0.
        for a, l in zip(ring / b, b / n.L):
            H_ = np.diag(a / 2 * c ** 2) - l / 2 * (np.eye(25, k=1) + np.eye(25, k=-1))
            e += np.linalg.eigvalsh(H_)[0]
        return e

    def free(b):
        U, K = 1 / (b * n.C), b / n.L
        kap = K.copy()                                                                  # always from the full springs: a ring that has let go stays gone
        for it in range(600):
            j, kin = np.zeros(n.ns), 0.
            for d in D:
                Y = d * np.sqrt(U)[None, :]
                w2, v = np.linalg.eigh((Y.conj().T * kap) @ Y)
                ok = w2 > 1e-10 * w2[-1]
                w = np.sqrt(w2[ok])
                j += .5 * (np.abs(Y @ v[:, ok]) ** 2 / w).sum(1)
                kin += w.sum() / 4
            j, kin = j / len(D), kin / len(D)
            new = K * np.exp(-j / 2)
            new = np.maximum(new, 1e-6 * K)                                             # a ring at a very small wall lets go altogether
            if np.abs(new / kap - 1).max() < fine:
                break
            kap = new
        gone[0] = int((kap < 2e-6 * K).sum())
        return kin - (K * np.exp(-j / 2)).sum(), j, it

    gone = [0]
    if at:                                                                              # what it costs to tie up all lines at a strength of 1/at
        return tied(at / (4 * np.pi)) - free(at / (4 * np.pi))[0]
    a, z = lo / (4 * np.pi), hi / (4 * np.pi)
    for _ in range(steps):
        b = np.sqrt(a * z)
        e, j, it = free(b)
        gap = e - tied(b)
        if say:
            print(f'  1/strength {4*np.pi*b:.4f}  free less tied {gap:.5f}  turns {it}  rings that let go {gone[0]} of {n.ns}', flush=True)
        a, z = (a, b) if gap < 0 else (b, z)
        if z / a - 1 < close:
            break
    return dict(one_over_strength=float(4 * np.pi * np.sqrt(a * z)), rings=n.ns, let_go=gone[0], voxels=n.nv)


def stretched(name, s):
    K = fc.kelvin()
    a = {'axis': np.array([1., 0, 0]), 'face': np.array([1., 1, 0]) / np.sqrt(2), 'body': np.ones(3) / np.sqrt(3)}[name]
    M = (1 + s) ** -.5 * np.eye(3) + ((1 + s) - (1 + s) ** -.5) * np.outer(a, a)
    f = fc.Foam(K.pts, K.cell @ M, f'{name} {s}', reach=3)
    if max(len(c) for w in f.walls for c in w.seams) > 3:
        f = fc.Foam(K.pts, K.cell @ M @ (np.eye(3) + .005 * np.array([[0, .3, .7], [0, 0, 1.], [0, 0, 0]])), f'{name} {s}', reach=3)
    return f


def ledger(N):
    """Q1981 to Q1983: gaps, a level, a tide, what falls in, a steady flux"""
    F = [N[k]['ohms_times'] for k in ('foam by its walls', 'six ports, cubic', 'four ports')] + \
        [x for k in ('foam by its walls', 'six ports, cubic', 'four ports') for x in N[k]['ohms_times_at_voxel']]
    lo, hi = min(F), max(F)
    gap = dict(share_must_grow=[lo, hi], thickest_wall_that_can=[1 / hi, 1 / lo],
               stretch={str(g): [((f - 1) * g / (1 - f * g)) if f * g < 1 else None for f in (lo, hi)] for g in (.003, .01, .03, .05, .1)})
    M = 10 * 1.989e30
    rs = 2 * G * M / C ** 2
    dens = M * C ** 2 / (4 / 3 * np.pi * rs ** 3)
    out = {}
    for s in (3.5e-29, 7e-32):
        room = 8 / (3 * np.sqrt(3)) * s ** 3                                            # four-port net, contact s
        price = 6.9 * HBAR * C / s
        out[f'{s:g}'] = dict(price_J=price, falls_in_J=dens * room, over_price=dens * room / price, tide=(s / rs) ** 2)
    angle = [float(np.degrees(np.arccos(1 / f ** 2))) for f in (lo, hi)]
    ring = dict(foam=[HBAR ** 2 / Q ** 2 / (l * MU0) / (HBAR * C) for l in Lumps(fc.kelvin()).L[:1]][0], cubic=1 / (4 * np.pi * ALPHA))
    K = fc.kelvin()
    pull = np.sqrt(2) * np.pi ** 2 / 720 * sum(w.area / w.h ** 3 for w in K.walls) / K.N   # light's pull on all walls of a voxel, over the cube of the share
    beat = HBAR * C / D
    pays = dict(beat_J=beat, tie_up_a_foam_voxel_beats=edge(K, 6, at=1 / ALPHA) / K.N, seams_a_voxel=len(Lumps(K).L) / K.N,
                open_all_gaps_beats={str(g): [pull / g ** 3 * (1 - f ** -3) for f in (lo, hi)] for g in (.01, .03, .1)})
    vox = [Z0 / z for z in json.loads((TR / 'edge_rest.json').read_text())['ohms at the voxel']]
    return dict(gap=gap, pays=pays, ten_suns=dict(radius_m=rs, energy_density=dens, by_spacing=out),
                level=dict(clocks=14e-9, error=11e-9, moved_by_a_whole_level=[3e-9, 14e-9, 25e-9], asked=[lo - 1, hi - 1]),
                flux=dict(degrees=angle, beats_stored_a_ring=ring, beats_at_voxel={k: [v * x for x in vox] for k, v in ring.items()}))


if __name__ == '__main__' and len(sys.argv) > 1:
    t0 = time.time()
    for word in sys.argv[2:]:
        kind, x = word.split(':')
        if kind in ('axis', 'face', 'body'):
            foam, m = stretched(kind, float(x)), 6
        elif kind == 'kelvin':
            foam, m = fc.kelvin(), int(x)
        elif kind == 'wp':
            foam, m = fc.weaire_phelan(), int(x)
        else:
            foam, m = fc.disordered(int(x), 16, 5 if kind == 'evened' else 0), 2
        v = edge(foam, m, say=foam.N > 10) if foam.N < 10 else edge(foam, m, 9., 30., say=True, fine=1e-4, close=3e-3)
        save(f'junctions_{kind}_{x}', dict(foam=word, grid=m, **v))
        print(word, v, round(time.time() - t0, 1), 's', flush=True)
    sys.exit()

if __name__ == '__main__':
    t0 = time.time()
    res = nets()
    res['grid'] = grid()
    res['ledger'] = ledger(res['nets'])
    save('junctions', res)
    print(json.dumps(res, indent=1, default=float)[:9000])
    print(round(time.time() - t0, 1), 's', flush=True)
    res['strain'] = strain()
    save('junctions', res)
    print(json.dumps(res['strain'], indent=1, default=float))
    print(round(time.time() - t0, 1), 's')
