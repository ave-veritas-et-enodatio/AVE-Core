"""Q1967, Q1969, Q1970 and Q1973: exclusion's push in a foam. How many unlike states touching voxels need (angles), what one thickness for all walls and what
plus and minus do to light then (light), and the row of waves of section 9UC beside it (row). Writes out/spin_<part>.json.

Sums over fixed foams, roots, and a search downhill for the best filling. Nothing is stepped in time."""
import sys
import time
from v2_lib import *
from v2_spin_wall import LIGHT, PI2, XQ, WQ
from scipy.optimize import brentq, minimize

FIELDS = 22.5                                                                           # all known matter, in waves like the electron's


def slab_push(alike, t, M, a, n=FIELDS):
    """-dE/dt of the filled waves between two voxels of width a and depth 1/M: positive pushes"""
    u = (XQ + 1) * 30.
    q = u / (2 * t)
    k = np.sqrt(q * q + M * M)
    rho = M / (q + k)
    z = np.exp(-2 * k * a)
    r2 = (rho * (1 - z) / (1 - rho ** 2 * z)) ** 2
    y = r2 * np.exp(-u) * (1 if alike else -1)
    return n * float((WQ * 30. / (2 * t) * q * q * (-4 * q * y / (1 + y))).sum() / (2 * PI2))


def light():
    """Q1969 from the stored steps of section 9YE; Q1970: a push blind to signs beside waves that see them, on Kelvin's checkerboard"""
    from v2_gap_light import Sheets, across, along
    r = {}
    old = load('gap_light')['rows'][0]
    fog = load('gap_fog')
    r['one_thickness_kelvin'] = dict(slower_walls=old['slower_walls'], slower_lumps=old['slower_lumps'])
    r['one_thickness_fog_stored'] = {k: v for k, v in fog.items() if 'planck' in k.lower() or 'even' in k.lower() and not isinstance(v, list)}
    K = fc.kelvin()
    big = np.array([w.area for w in K.walls])
    big = big > big.mean()                                                              # hexagons: between opposites on the checkerboard; squares: between alikes
    S = Sheets(K, 2)

    def slower(th):
        e, m = across(K, th), along(S, th)
        return float(1 - (np.trace(e) * np.trace(m) / 9 / 2) ** -.5)

    rows = []
    for depths in (.5, 1., 2.):
        for t0 in (.1, .25):
            for parts in (5., 8., 12.):                                                 # the gap in reaches of the push
                a, l = 1 - t0, t0 / parts
                M = depths / a
                need = {k: (lambda t, k=k: 3 * LIGHT / t ** 4 - slab_push(k, t, M, a)) for k in (True, False)}
                P0 = np.log(np.mean([need[True](t0), 3 * LIGHT / t0 ** 4])) + t0 / l
                A = {True: .19843 * 3, False: .51552 * 4}

                def gaps(P):
                    g = {}
                    for k in (True, False):
                        ts = np.geomspace(.2, 3, 600) * t0
                        f = np.array([P - t / l - np.log(max(need[k](t), 1e-300)) for t in ts])      # push over pull, as logs
                        c = np.where((f[:-1] > 0) & (f[1:] <= 0))[0]                    # rests: push wins inside, pull outside
                        g[k] = ('shut' if f.max() <= 0 else 'open') if not len(c) else float(np.exp(np.interp(0, [-f[c[0]], -f[c[0] + 1]], np.log([ts[c[0]], ts[c[0] + 1]]))))
                    return g
                lo, hi = P0 - 3, P0 + 3
                for _ in range(40):                                                     # the strength at which the mean gap, by area, is t0
                    m = (lo + hi) / 2
                    g = gaps(m)
                    if 'open' in g.values() or 'shut' in g.values():
                        lo, hi = (lo, m) if 'open' in g.values() else (m, hi)
                        continue
                    mean = sum(A[k] * g[k] for k in A) / sum(A.values())
                    lo, hi = (m, hi) if mean < t0 else (lo, m)
                if any(isinstance(v, str) for v in g.values()):
                    rows.append(dict(depths_across=depths, gap=t0, reaches=parts, rests=False, at_the_end=g))
                    continue
                th = np.where(big, g[False], g[True])
                rows.append(dict(depths_across=depths, gap=t0, reaches=parts, rests=True, alike=g[True], opposite=g[False], alike_thinner_by=1 - g[True] / g[False], light_slower=slower(th)))
    r['two_kinds_of_wall'] = rows
    save('spin_light', r)
    for x in rows:
        print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in x.items()})
    print(r['one_thickness_kelvin'])



def angles():
    """Q1967: how far apart touching voxels can keep a state of 1, 2, 3, 4 or 5 numbers, and how many walls stay pulled. A wall is pushed if the two
    states are more than 94.9 degrees apart (all known matter and light, Q1966)"""
    turn = np.radians(load('spin_phase')['turn_hard_faces_degrees']['all_matter_and_light'])
    r = dict(turn_degrees=float(np.degrees(turn)), least_angle_of_a_full_set={n: float(np.degrees(np.arccos(-1 / (n - 1)))) for n in (2, 3, 4, 5, 6)})
    K = fc.kelvin()
    # Kelvin's foam by hand: its voxels fall into four sets of places, none of which touches itself
    cells = [(np.array(x) + o) for o in (np.zeros(3), np.full(3, .5)) for x in np.ndindex(2, 2, 2)]
    side = 2 ** (1 / 3)
    big = fc.Foam(np.array(cells) * side, np.eye(3) * 2 * side, 'kelvin, 16 voxels')
    colour = np.array([2 * int(2 * (p[0] / side) % 2 > .5) + int(round(sum(np.floor(p / side + 1e-9)))) % 2 for p in np.array(cells) * side])
    corners = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    c = [float(corners[colour[w.a[0]]] @ corners[colour[w.b[0]]]) for w in big.walls]
    r['kelvin_by_hand'] = dict(voxels=big.N, walls=len(big.walls), least_degrees=float(np.degrees(np.arccos(max(c)))), most_degrees=float(np.degrees(np.arccos(max(min(c), -1)))))

    def pairs(foam):
        a = np.array([w.a[0] for w in foam.walls])
        b = np.array([w.b[0] for w in foam.walls])
        ok = a != b
        return a[ok], b[ok], np.array([w.area for w in foam.walls])[ok]

    def corners_of(n):
        """n states as far apart as can be, in n - 1 numbers"""
        x = np.eye(n) - 1 / n
        w, v = np.linalg.eigh(x)
        u = x @ v[:, w > .5]
        return u / np.linalg.norm(u, axis=1, keepdims=True)

    def sort(a, b, N, n, rng, moves=6000):
        """n states on the voxels with as few walls between alikes as a search with a short memory finds"""
        near = [[] for _ in range(N)]
        for i, j in zip(a, b):
            near[i].append(j); near[j].append(i)
        c = rng.integers(0, n, N)
        cnt = np.zeros((N, n), int)
        for i in range(N):
            for j in near[i]:
                cnt[i, c[j]] += 1
        cost = int((c[a] == c[b]).sum())
        best, keep, tabu, who = cost, c.copy(), np.zeros((N, n), int), np.arange(N)
        for it in range(1, moves):
            d = cnt - cnt[who, c][:, None]
            bar = (tabu > it) & (cost + d >= best)
            bar[who, c] = True
            q = np.where(bar, 1e6, d + 1e-3 * rng.random((N, n)))
            i, k = divmod(int(q.argmin()), n)
            cost += int(d[i, k])
            for j in near[i]:
                cnt[j, c[i]] -= 1; cnt[j, k] += 1
            tabu[i, c[i]] = it + 6 + int(rng.integers(6))
            c[i] = k
            if cost < best:
                best, keep = cost, c.copy()
                if best == 0:
                    break
        return keep

    def best(foam, n, seed):
        """n states of n - 1 numbers: first corners of a full set, then every state free to turn"""
        a, b, A = pairs(foam)
        rng = np.random.default_rng(seed)
        c = sort(a, b, foam.N, n, rng)
        x0 = corners_of(n)[c]
        edge = np.cos(turn)
        count = lambda u: ((u[a] * u[b]).sum(1) > edge)

        def f(x, w):
            v = x.reshape(-1, n - 1)
            m = np.linalg.norm(v, axis=1, keepdims=True)
            u = v / m
            z = np.clip(((u[a] * u[b]).sum(1) - edge + 2 * w) / w, -60, 60)
            h = 1 / (1 + np.exp(-z))
            k = h * (1 - h) / w
            g = np.zeros_like(u)
            np.add.at(g, a, k[:, None] * u[b]); np.add.at(g, b, k[:, None] * u[a])
            return float(h.sum()), ((g - (g * u).sum(1, keepdims=True) * u) / m).ravel()
        low = count(x0)
        first, keep = float(low.mean()), low
        if n > 2:
            x = (x0 + 1e-3 * rng.normal(size=x0.shape)).ravel()
            for w in (.1, .05, .03, .02):
                x = minimize(f, x, args=(w,), jac=True, method='L-BFGS-B', options=dict(maxiter=600)).x
                v = x.reshape(-1, n - 1)
                low = count(v / np.linalg.norm(v, axis=1, keepdims=True))
                keep = low if low.sum() < keep.sum() else keep
        return dict(corners_only=first, pulled=float(keep.mean()), pulled_by_area=float(A[keep].sum() / A.sum()))

    foams = [('kelvin, 16', big), ('Weaire and Phelan, 8', fc.weaire_phelan())] + [(f'{"evened" if e else "as they fell"}, 40, {s_}', fc.disordered(s_, 40, e)) for e in (0, 5) for s_ in (700, 701, 702)]
    out = {}
    for name, foam in foams:
        out[name] = {n: best(foam, n, 7) for n in (2, 3, 4, 5, 6)}
        print(name, len(foam.walls), {n: {k: round(v, 4) for k, v in q.items()} for n, q in out[name].items()}, flush=True)
    r['foams'] = out
    save('spin_angles', r)
    print({k: v for k, v in r.items() if k != 'foams'})



def row():
    """Q1973: the row of waves of section 9UC beside full shells. Its filled levels pull a wall shut; full shells push as the square of the hop"""
    r = {}
    # the sea scales with hop and tie together, so its slope with a common fade is itself: a cubic net of one two-part wave with a tie, by differences
    def sea(k, t, n=24):
        q = (np.arange(n) + .5) * np.pi / n
        h = np.exp(-k * t)
        sn = np.sin(q) ** 2
        c = 1 - np.cos(q)
        kin = sn[:, None, None] + sn[None, :, None] + sn[None, None, :]
        tie = .9 * (c[:, None, None] + c[None, :, None] + c[None, None, :])
        return -2 * float(np.sqrt((h * h) * (kin + tie ** 2)).mean())
    e = 1e-5
    r['slope_of_the_sea_over_k_times_sea'] = [float((sea(k, .1 + e) - sea(k, .1 - e)) / (2 * e) / (-k * sea(k, .1))) for k in (1., 5., 20.)]
    SEA = (3000., 3400.)                                                                # beats a voxel under zero, 24 kinds with 28 places (section 9UC)
    SIDE = (4200., 7900.)                                                               # its spring that drives a voxel out of place, and light's that holds it
    HOLD = 508.
    wall = [s_ / 7 for s_ in SEA]
    r['fade_that_holds_rigid_voxels'] = [float(np.sqrt((q - HOLD) / (14 / 3 * w))) for q, w in zip(SIDE, wall[::-1])]
    # check of the 14/3 on Kelvin's foam: sum over a voxel's walls of (normal along a direction) squared
    K = fc.kelvin()
    n = np.array([w.n for w in K.walls])
    r['walls_along_a_direction'] = (2 * n.T @ n).tolist()
    A = np.array([w.area for w in K.walls])
    r['by_area'] = (2 * (n * (A / A.sum() * 7)[:, None]).T @ n).tolist()                # if the sea of a wall goes as its area
    out = []
    for g in (.1, .2, 1 / 3):
        a = 1 - g
        light_ = 9 * LIGHT * a * a / g ** 4 * np.sqrt(2)                                # light's pull on the three walls of a box, beats over d
        for name, k in (('least that holds rigid voxels in place', 1.4), ('hop fades as the tail does, gap of eight reaches', 4 / g)):
            out.append(dict(gap=g, fade=k, fade_from=name, pull_of_the_row_over_light=[k * s_ / light_ for s_ in SEA], full_shells_store_at_rest_beats=[s_ / 2 for s_ in SEA]))
    r['against_light'] = out
    # the balance itself: E = P e^(-2kt) - S e^(-kt); found by search, and ln(2P/S)/k
    r['balance'] = []
    for P_over_S in (1., 10., 1000.):
        t = np.linspace(0, 20, 2000001)
        E = P_over_S * np.exp(-2 * t) - np.exp(-t)
        r['balance'].append(dict(P_over_S=P_over_S, found=float(t[E.argmin()]), rule=float(np.log(2 * P_over_S)), bend_over_k2_sea_there=float((4 * P_over_S * np.exp(-2 * t) - np.exp(-t))[E.argmin()] / np.exp(-t[E.argmin()]))))
    save('spin_row', r)
    print(json.dumps(r, indent=1, default=float))


if __name__ == '__main__':
    t0 = time.time()
    dict(light=light, angles=angles, row=row)[sys.argv[1]]()
    print(round(time.time() - t0, 1), 's')
