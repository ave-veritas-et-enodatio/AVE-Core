"""When do voxels at one potential go into step, and what light does then (Q1922 to Q1927).

Units: eps0 = 1, lengths in d (cube root of a voxel's space), energies in e^2/(eps0 d) = 4 pi alpha hbar c/d unless a name
says otherwise. '..._a' means in alpha hbar c/d. Sums over the waves of a fixed net. Nothing is stepped in time.
"""
import itertools
import sys
import time
from fc_lib import ALPHA, C, D, EPS0, H, HBAR, LP, Q, DIRS, Sheets, across, cubes, disordered, kelvin, load, rhombic, save, weaire_phelan
from fc_light import as_nodes
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.optimize import brentq, minimize_scalar

XI = 2.837297                                                     # a charge in a cubic box with even counter-charge (standard)
FPA = 4 * np.pi                                                   # e^2/(eps0 d) in alpha hbar c/d


# ------------------------------------------------------------------------------------------ nets of capacitors

class Net:
    """Voxels in a cubic box of side L that repeats, contacts with capacitors, scaled so that eps_eff = 1 and d = 1."""

    def __init__(self, name, pts, L, links):
        """links: (i, j, vector from i to j, capacitor), each contact once."""
        self.name, self.n = name, len(pts)
        s = (self.n / L ** 3) ** (1 / 3)
        self.L = L * s
        self.i, self.j = np.array([l[0] for l in links]), np.array([l[1] for l in links])
        self.r = np.array([l[2] for l in links]) * s
        c = np.array([l[3] for l in links], float)
        T = np.einsum('l,la,lb->ab', c, self.r, self.r) / self.L ** 3
        assert abs(T - np.trace(T) / 3 * np.eye(3)).max() < 1e-9 * np.trace(T), name
        self.c = c / (np.trace(T) / 3)
        self.z = 2 * len(links) / self.n

    def lap(self, k, w):
        M = np.zeros((len(k), self.n, self.n), complex)
        ph = np.exp(1j * k @ self.r.T) * w
        for l, (i, j) in enumerate(zip(self.i, self.j)):
            M[:, i, i] += w[l]
            M[:, j, j] += w[l]
            M[:, i, j] -= ph[:, l]
            M[:, j, i] -= ph[:, l].conj()
        return M

    def waves(self, m):
        """All waves of a box of m by m by m small boxes, half of them (k and -k are alike), with weights; k = 0 left out."""
        g = np.array(list(itertools.product(range(m), repeat=3)))
        k = 2 * np.pi / self.L * ((g + m / 2) % m - m / 2) / m
        return k[np.any(g != 0, 1)]

    def cost(self, m=16):
        """Field energy of one whole charge on a voxel, mean over the voxels, and of one charge moved through each contact."""
        k = self.waves(m)
        G, R = np.zeros(self.n), np.zeros(len(self.r))
        for part in np.array_split(k, max(1, len(k) * self.n ** 2 // 400000)):
            inv = np.linalg.inv(self.lap(part, self.c))
            G += np.einsum('kii->i', inv).real
            ph = np.exp(1j * part @ self.r.T)
            R += (inv[:, self.i, self.i] + inv[:, self.j, self.j] - ph.conj() * inv[:, self.i, self.j]
                  - ph * inv[:, self.j, self.i]).real.sum(0) if self.n > 1 else \
                (2 * inv[:, [0], 0].real * (1 - np.cos(part @ self.r.T))).sum(0)
        z = np.linalg.pinv(self.lap(np.zeros((1, 3)), self.c)[0], hermitian=True).real    # the box's own even part
        G += np.diag(z)
        R += z[self.i, self.i] + z[self.j, self.j] - 2 * z[self.i, self.j]
        n = m ** 3
        # half of e^2 G; a box repeats, so the far copies are taken out by the known amount
        return G / n / 2 + XI / (4 * np.pi * self.L * m) / 2, R / n / 2


def from_foam(f, thick, name):
    L = (f.N * f.d3) ** (1 / 3)
    pts, links, cell = f.pts, [(w.a[0], w.b[0], w.r, w.area / t) for w, t in zip(f.walls, thick)], f.cell
    if f.N == 1:                                                  # the one-voxel boxes, written in a cubic box
        nn = {'cubes': 1, 'Kelvin': 2, 'rhombic dodecahedra': 4}[f.name]
        a = nn ** (1 / 3)
        base = np.array({1: [(0, 0, 0)], 2: [(0, 0, 0), (.5, .5, .5)],
                         4: [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]}[nn]) * a
        ll = []
        for i, p in enumerate(base):
            for _, _, r, c in links:
                j = int(np.argmin([np.linalg.norm(((p + r - b) / a + .5) % 1 - .5) for b in base]))
                ll.append((i, j, r, c))
        return Net(name, base, a, ll)
    return Net(name, pts, L, links)


def bare(name):
    """The older nets: like contacts between nearest neighbors."""
    if name == 'three contacts':
        p = np.array([(1, 1, 1), (3, 7, 5), (7, 5, 3), (5, 3, 7)]) / 8
        p = np.r_[p, (p + .5) % 1]
        h = 1 / (2 * np.sqrt(2))
    elif name == 'four ports':
        p = np.array([(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)])
        p = np.r_[p, p + .25]
        h = np.sqrt(3) / 4
    links = []
    for i, j in itertools.product(range(len(p)), repeat=2):
        for s in itertools.product((-1, 0, 1), repeat=3):
            r = p[j] + s - p[i]
            if abs(np.linalg.norm(r) - h) < 1e-9 and (i < j or (i == j and s > (0, 0, 0))):
                links.append((i, j, r, 1.0))
    return Net(name, p, 1.0, links)


# ------------------------------------------------------------------- the second way: springs weakened by their own swing

def swing(net, k, S, store=None):
    """Mean square of the phase across each contact when the contacts hold with stiffness S; mean beat of the swing."""
    A = net.lap(k, S)
    if store is None:
        E = np.linalg.inv(net.lap(k, net.c))
    else:
        E = np.broadcast_to(np.eye(net.n) * store, A.shape)
    w, u = np.linalg.eigh(E)
    r = (u * np.sqrt(np.clip(w, 0, None))[:, None, :]) @ u.conj().transpose(0, 2, 1)
    w2, v = np.linalg.eigh(r @ A @ r)
    w2 = np.clip(w2, 1e-30, None)
    X = r @ v
    F = 0.5 * np.einsum('kia,ka,kja->kij', X, 1 / np.sqrt(w2), X.conj())
    ph = np.exp(1j * k @ net.r.T)
    b = (F[:, net.i, net.i] + F[:, net.j, net.j] - 2 * (ph.conj() * F[:, net.i, net.j]).real if net.n > 1
         else 2 * F[:, [0], 0].real * (1 - np.cos(k @ net.r.T)))
    return b.real.mean(0), np.sqrt(w2).sum(1).mean() / net.n


def edge(net, pattern, store=None, m=5):
    """Couplings J * pattern. From which sum per voxel on a state in step can stand, and from which on it lies lower than
    the loose one, whose energy is counted as nought. With 'store' each voxel has a store of its own instead."""
    k = net.waves(m) + 1e-9
    kinds = np.unique(np.round(np.c_[net.c, pattern], 9), axis=0, return_inverse=True)[1].ravel()
    nk = kinds.max() + 1

    def state(x):
        """x: stiffness S of the strongest kind; the other kinds follow so that J keeps its pattern."""
        lr = np.zeros(nk)
        for _ in range(60):
            S = x * pattern * np.exp(lr[kinds])
            b, beat = swing(net, k, S, store)
            new = -(b - b[0]) / 2                                 # S = J pattern exp(-b/2): only the ratio is free
            nl = np.array([new[kinds == q].mean() for q in range(nk)])
            if abs(nl - lr).max() < 1e-10:
                break
            lr = nl
        J = x * np.exp(b[0] / 2)
        tot = 2 * (J * pattern).sum() / net.n
        en = beat / 4 - S.sum() / net.n
        return tot, en, b.mean()
    r = minimize_scalar(lambda q: state(np.exp(q))[0], bounds=(-14, 3), method='bounded', options=dict(xatol=1e-6))
    q0 = r.x
    cross = brentq(lambda q: state(np.exp(q))[1], q0, q0 + 6)
    out = dict(can_stand=r.fun, lies_lower=state(np.exp(cross))[0], swing_there=state(np.exp(cross))[2])
    return out


if __name__ == '__main__':
    t0 = time.time()
    res = {}
    what = sys.argv[1:] or ['lift', 'mirror', 'cost', 'edge', 'free', 'noise', 'opposite', 'numbers']

    if 'lift' in what:
        print('--- a coil across every wall in one ratio to its capacitor: every wave lifted alike')
        rows = []
        for f, s in ((cubes(), 2), (kelvin(), 2), (rhombic(), 2), (weaire_phelan(), 1), (disordered(11, 8), 1)):
            sh = Sheets(f, s)
            for kind in ('share', 'equal'):
                th = f.share(kind)
                k = np.array(DIRS['oblique']) * 1.3 / f.d
                A, M, _ = sh.matrices(k, th)
                free = sla.eigh(A.toarray(), M.toarray(), eigvals_only=True)
                lo = 0.37 / f.d ** 2
                A, M, _ = sh.matrices(k, th, coil=np.full(len(f.walls), lo))
                lock = sla.eigh(A.toarray(), M.toarray(), eigvals_only=True)
                n = f.N + 12
                rows.append(dict(foam=f.name, walls=kind, waves=len(free), worst_of_lowest=float(abs(lock[:n] - free[:n] - lo).max() / lo),
                                 worst_of_all=float((abs(lock - free - lo) / (lock)).max()),
                                 at_rest_before=int((abs(free) < 1e-6).sum()), those_after=float(lock[:f.N].max() / lo)))
                print(rows[-1])
        res['lift'] = rows
        save('lock_lift', rows)

    if 'mirror' in what:
        print('--- light on cubes along an axis, meeting a stretch in which the cells are in step')
        # one wall long: a line of length 1; at each seam the two half cross-walls, each a line of length 1/2 that ends in a
        # short, stand in series. In step: the beat squared is less by the floor squared, in the walls and the cross-walls.
        def cell(beat2):
            """Voltage and current through half a seam, one wall, half a seam (own ohms 1, own speed 1)."""
            q = np.sqrt(beat2 + 0j)
            Zs = 1j * q * np.sinc(q / 2 / np.pi) / np.cos(q / 2)          # two halves: 2 tan(q/2), as impedance times beat
            return q, Zs

        def chain(beat, floor):
            """ABCD table of one voxel, for real beat; per square: series coil mu t, across: capacitor less the coil."""
            b2 = beat ** 2 - floor ** 2
            q = np.sqrt(b2 + 0j)
            Z = beat / q                                                 # series coil beat*L, across (beat^2-floor^2)/beat*C
            line = np.array([[np.cos(q), 1j * Z * np.sin(q)], [1j * np.sin(q) / Z, np.cos(q)]])
            half = np.array([[1, 1j * Z * np.tan(q / 2)], [0, 1]])
            return half @ line @ half
        rows = []
        for floor in (0.02, 0.2):
            for x in (0.01, 0.1, 0.5, 0.9, 1.5):
                beat = x * floor
                M0 = chain(beat, 0.0)
                w, v = np.linalg.eig(M0)
                kf = np.arccos(np.clip(M0[0, 0].real, -1, 1))
                Zb = np.sqrt(M0[0, 1] / M0[1, 0])
                Zb = Zb if Zb.real > 0 else -Zb
                deep = 1 / np.sqrt(abs(floor ** 2 - beat ** 2)) / np.sqrt(2)      # voxels, for the fade below the floor
                row = dict(floor=floor, beat_over_floor=x, fade_voxels=deep)
                for n in (1, int(np.ceil(deep)), int(np.ceil(5 * deep))):
                    T = np.linalg.matrix_power(chain(beat, floor), n)
                    a, b, c, d = T.ravel()
                    den = a + b / Zb + c * Zb + d
                    row[f'back_{n}'] = complex((a + b / Zb - c * Zb - d) / den)
                    row[f'through_{n}'] = complex(2 / den)
                    row[f'sum_{n}'] = float(abs(row[f'back_{n}']) ** 2 + abs(row[f'through_{n}']) ** 2)
                rows.append(row)
                print({k_: (np.round(v_, 5) if not isinstance(v_, (int, float)) else round(v_, 6)) for k_, v_ in row.items()})
        res['mirror'] = [{k_: ([v_.real, v_.imag] if isinstance(v_, complex) else v_) for k_, v_ in r.items()} for r in rows]
        save('lock_mirror', res['mirror'])

    nets = None
    if 'cost' in what or 'edge' in what or 'numbers' in what:
        foams = [cubes(), kelvin(), rhombic(), weaire_phelan()]
        nets = {(f.name, kind): from_foam(f, f.share(kind), f.name) for f in foams for kind in ('share', 'equal')}
        for nm in ('three contacts', 'four ports'):
            nets[nm, 'share'] = bare(nm)

    if 'cost' in what:
        print('--- what one more charge on a voxel costs, in alpha hbar c/d')
        rows = []
        for (nm, kind), net in nets.items():
            m = [20, 28] if net.n <= 2 else [12, 16] if net.n <= 4 else [8, 12]
            a, b = (net.cost(x) for x in m)
            rows.append(dict(net=nm, walls=kind, z=net.z, cost_a=float(b[0].mean() * FPA), coarser=float(a[0].mean() * FPA),
                             kinds=sorted(set(np.round(b[0] * FPA, 4))), pair_a=sorted(set(np.round(b[1] * FPA, 4))),
                             pair_over_two=float((b[1] * net.c).sum() / net.c.sum() / (2 * b[0].mean()))))
            print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in rows[-1].items()})
        for s in range(1, 11):
            f = disordered(s, 40, 3 if s > 5 else 0)
            for kind in ('share', 'equal'):
                net = None
                th = f.share(kind)
                c = np.array([w.area for w in f.walls]) / th
                r = np.array([w.r for w in f.walls])
                i, j = np.array([w.a[0] for w in f.walls]), np.array([w.b[0] for w in f.walls])
                Lp = np.zeros((40, 40))
                for a, b, x in zip(i, j, c):
                    if a != b:
                        Lp[a, a] += x
                        Lp[b, b] += x
                        Lp[a, b] -= x
                        Lp[b, a] -= x
                eps = np.trace(across(f, th)) / 3
                G = np.diag(np.linalg.pinv(Lp / eps, hermitian=True))
                cost = (G / 2 + XI / (4 * np.pi * 40 ** (1 / 3)) / 2) * FPA
                rows.append(dict(net=f.name, walls=kind, cost_a=float(cost.mean()), least=float(cost.min()), most=float(cost.max())))
        for kind in ('share', 'equal'):
            for tag in ('evened', ''):
                v = [r['cost_a'] for r in rows if r['net'].startswith('without') and r['walls'] == kind and (('evened' in r['net']) == bool(tag))]
                lo = min(r['least'] for r in rows if r['net'].startswith('without') and r['walls'] == kind and (('evened' in r['net']) == bool(tag)))
                hi = max(r['most'] for r in rows if r['net'].startswith('without') and r['walls'] == kind and (('evened' in r['net']) == bool(tag)))
                print(kind, tag or 'thrown', 'means', np.round([min(v), max(v)], 4), 'single voxels', round(lo, 3), round(hi, 3))
        save('lock_cost', rows)

    if 'edge' in what:
        print('--- the edge between loose and in step, as the sum over a voxel\'s walls over the cost of one charge')
        cu = nets['cubes', 'share']
        own = edge(cu, np.ones(3), store=1.0, m=8)               # a store of its own in each voxel, U = 1; cost of a charge U/2
        cal = {k: v / 0.5 for k, v in own.items() if k != 'swing_there'}
        # published: 2 d g (J/U) = 0.299 for d = 3 at many charges a voxel; coupling of the phases 2 g J, six neighbors
        cal.update(by_averages=1.0, published=2 * 0.299 / 0.5)
        print('cubes, each voxel with a store of its own:', {k: round(v, 4) for k, v in cal.items()})
        rows = []
        for (nm, kind), net in nets.items():
            if net.n > 8 or (kind == 'equal' and nm != 'Kelvin') or nm == 'Weaire and Phelan':
                continue
            m = {1: 10, 2: 10, 4: 7, 8: 5}[net.n]
            G, dE = net.cost(16 if net.n < 8 else 10)
            for pat, p in (('as the capacitors', net.c), ('all walls alike', np.ones(len(net.c)))):
                if pat != 'as the capacitors' and nm not in ('Kelvin',):
                    continue
                e = edge(net, p / p.max(), m=m)
                c1 = G.mean()
                per = 1 / net.z
                # second order: what charges that only try the contacts add to light's store at the edge by averages
                J = c1 * p / (2 * p.sum() / net.n)
                chi = np.einsum('l,la,lb->ab', J ** 2 / dE ** 3, net.r, net.r) / net.L ** 3
                rows.append(dict(net=nm, walls=kind, couplings=pat, z=net.z, cost_a=float(c1 * FPA), by_averages_a=float(c1 * FPA),
                                 can_stand=float(e['can_stand'] / c1), lies_lower=float(e['lies_lower'] / c1),
                                 lies_lower_a=float(e['lies_lower'] * FPA), per_wall_by_averages_a=float(c1 * FPA * per),
                                 per_wall_second_way_a=float(e['lies_lower'] * FPA * per), swing_there=float(e['swing_there']),
                                 store_added_at_edge=float(np.trace(chi) / 3)))
                print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in rows[-1].items()}, round(time.time() - t0, 1), 's', flush=True)
        save('lock_edge', dict(calibration=cal, rows=rows))

    if 'free' in what:
        print('--- the free side: does the state feel a steady twist, and so has light a floor?')
        # One row of N voxels of a box of cubes, closed through the box; all others stay neutral. Charges -2 to 2 a voxel.
        g = lambda N: np.array(list(itertools.product(range(N), range(4), range(4))))
        rows = []
        for x in (1.0, 0.5):
            last = None
            for N in (3, 4, 5, 6, 7):
                q = 2 * np.pi * g(N) / np.array([N, 4, 4])
                lam = 2 * (3 - np.cos(q).sum(1))
                G = np.array([(np.cos(q[1:, 0] * r) / lam[1:]).sum() / len(q) for r in range(N)])
                E1 = 0.2527310 / 2                                # one charge on cubes, in e^2/(eps0 a)
                st = [c for c in itertools.product(range(-2, 3), repeat=N) if sum(c) == 0]
                num = {c: i for i, c in enumerate(st)}
                S = np.array(st)
                diag = 0.5 * sum(G[(i - j) % N] * S[:, i] * S[:, j] for i in range(N) for j in range(N))
                J = x * E1 / 6
                r, c, f = [], [], []
                for a, i in num.items():
                    for v in range(N):
                        b = list(a)
                        b[v] -= 1
                        b[(v + 1) % N] += 1
                        j = num.get(tuple(b))
                        if j is not None:
                            r.append(j), c.append(i), f.append(v == N - 1)
                r, c, f = np.array(r), np.array(c), np.array(f)
                low = []
                for turn in (0, np.pi):
                    v = -J / 2 * np.exp(1j * turn * f)
                    M = sp.csr_matrix((v, (r, c)), shape=(len(st),) * 2)
                    low.append(spla.eigsh(M + M.getH() + sp.diags(diag), k=1, which='SA', tol=1e-14)[0][0])
                feel = float(low[1] - low[0]) / J
                rows.append(dict(sum_over_cost=x, voxels=N, states=len(st), feels=feel, against_last=feel / last if last else None))
                last = feel
                print(rows[-1])
        save('lock_free', rows)

    if 'noise' in what:
        print('--- what light\'s own noise does to the phase across a wall; the noise itself; the pull on thin walls')
        rows = []
        for f, m in ((cubes(), 16), (kelvin(), 10), (weaire_phelan(), 3)):
            g = (np.array(list(itertools.product(range(m), repeat=3))) + 0.5) / m
            B = 2 * np.pi * np.linalg.inv(f.cell).T
            sq, two, every = np.zeros(len(f.walls)), 0.0, 0.0
            for k in g @ B:
                w, v = as_nodes(f, k, vectors=True)
                w, v = np.sqrt(np.clip(w[f.N:], 1e-12, None)), v[:, f.N:]
                sq += (abs(v) ** 2 / (2 * w)).sum(1)
                two += w[:2 * f.N].sum() / 2
                every += w.sum() / 2
            sq *= FPA * ALPHA / len(g)
            pull = np.pi ** 2 * np.sqrt(2) / 720 * sum(w.area / w.h ** 3 for w in f.walls) / f.N
            rows.append(dict(foam=f.name, degrees=sorted(set(np.round(np.degrees(np.sqrt(sq)), 3))), coupling_lost=float(1 - np.exp(-sq.max() / 2)),
                             light_noise=float(two / len(g) / f.N), all_noise=float(every / len(g) / f.N), pull_times_share_cubed=float(pull),
                             share_where_equal=float((pull / (two / len(g) / f.N)) ** (1 / 3))))
            print(rows[-1])
        save('lock_noise', rows)

    if 'opposite' in what:
        print('--- if a wall would rather have its two sides opposite: how much more coupling before the cells lock')
        rows = []
        for f in (cubes(), kelvin(), rhombic(), weaire_phelan(), disordered(3, 40, 3), disordered(3, 40)):
            net = from_foam(f, f.share('share'), f.name) if f.N <= 8 else None
            r = np.array([w.r for w in f.walls])
            i, j = np.array([w.a[0] for w in f.walls]), np.array([w.b[0] for w in f.walls])
            m = {1: 24, 8: 8, 40: 2}[f.N]
            g = np.array(list(itertools.product(range(m), repeat=3))) / m
            B = 2 * np.pi * np.linalg.inv(f.cell).T
            lo, hi = 0, 0
            for k in g @ B:
                A = np.zeros((f.N, f.N), complex)
                np.add.at(A, (i, j), np.exp(1j * r @ k))
                A = A + A.conj().T
                w = np.linalg.eigvalsh(A)
                lo, hi = min(lo, w[0]), max(hi, w[-1])
            rows.append(dict(foam=f.name, walls=2 * len(f.walls) / f.N, together=float(hi), opposite=float(-lo), more=float(-hi / lo)))
            print(rows[-1])
        save('lock_opposite', rows)

    if 'numbers' in what:
        cost = {(r['net'], r['walls']): r['cost_a'] for r in load('lock_cost')}
        ed = {(r['net'], r['walls'], r['couplings']): r for r in load('lock_edge')['rows']}
        unit = HBAR * C / D                                      # J
        print('--- one plain charge a voxel, as free to cross as an electron: t_j = hbar c A_j / 2V, so the sum is hbar c S/V')
        rows = []
        for f in (cubes(), kelvin(), rhombic(), weaire_phelan()) + tuple(disordered(s, 40, 3 if s > 5 else 0) for s in range(1, 11)):
            A, h = np.array([w.area for w in f.walls]), np.array([w.h for w in f.walls])
            n = np.array([w.n for w in f.walls])
            t = A / (2 * f.V / f.N)
            T = np.einsum('w,wi,wj->ij', 2 * t * h, n, n) / f.N   # sum over a voxel's walls, both sides
            assert abs(T - np.eye(3)).max() < 1e-9
            tot = 4 * t.sum() / f.N
            c1 = cost[f.name, 'share']
            r = dict(foam=f.name, sum=float(tot), cost_a=c1, over_by_averages=float(tot / (c1 * ALPHA)), ohms_needed=float(tot / c1 * 2 * H / Q ** 2),
                     hold_back_db=float(20 * np.log10(tot / (c1 * ALPHA))))
            e = ed.get((f.name, 'share', 'as the capacitors'))
            if e:
                r.update(over_if_lies_lower=float(tot / (c1 * ALPHA * e['lies_lower'])), over_if_can_stand=float(tot / (c1 * ALPHA * e['can_stand'])),
                         ohms_most=float(tot / c1 / e['can_stand'] * 2 * H / Q ** 2),
                         hold_back_most_db=float(20 * np.log10(tot / (c1 * ALPHA * e['can_stand']))))
            rows.append(r)
            print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
        out = dict(plain=rows)

        print('--- how the floor grows past the edge, by averages: one voxel in its neighbors\' mean')
        N = 12
        n = np.arange(-N, N + 1)
        up = np.diag(np.ones(2 * N), 1)

        def mean(x):
            """<cos> of a voxel for a sum of x times the edge."""
            p = 0.9
            for _ in range(20000):
                v = np.linalg.eigh(np.diag(n ** 2.0) - x * p * (up + up.T) / 2)[1][:, 0]
                q = float(v @ (up + up.T) @ v) / 2
                if abs(q - p) < 1e-14:
                    break
                p = q
            return p
        slope = [mean(1 + e) ** 2 / e for e in (0.08, 0.04, 0.02)]
        slope0 = slope[2] + (slope[2] - slope[1])
        print('square of the mean per step past the edge', np.round(slope, 4), 'at the edge', round(slope0, 4))
        fl = {}
        for nm in ('cubes', 'Kelvin'):
            f = cubes() if nm == 'cubes' else kelvin()
            c = from_foam(f, f.share('share'), nm)
            Ct = 2 * c.c.sum() / c.n                              # all the walls' capacitors of a voxel, eps0 d
            e = ed[nm, 'share', 'as the capacitors']
            # floor squared = (e/hbar)^2 J/C for one ratio; J in alpha hbar c/d: 4 pi alpha^2 J_tot/C_tot (c/d)^2
            f0 = lambda jt: np.sqrt(4 * np.pi * ALPHA ** 2 * jt / Ct) / (2 * np.pi)
            j2 = e['lies_lower_a']
            a = dict(walls_together=Ct, floor_at_second_edge=float(f0(j2 * np.exp(-1))), floor_twice_past=None,
                     floor_plain=float(f0([r for r in rows if r['foam'] == nm][0]['sum'] / ALPHA)))
            a['floor_at_second_edge_Hz'] = a['floor_at_second_edge'] * C / D
            a['floor_at_second_edge_eV'] = a['floor_at_second_edge_Hz'] * H / Q
            a['floor_plain_Hz'] = a['floor_plain'] * C / D
            full = f0(e['by_averages_a']) * C / D                 # by averages at the edge, if nothing weakened it
            a['nearness'] = float((2.418e-4 / full) ** 2 / slope0)
            a['nearness_planck'] = float((2.418e-4 / (full * D / LP)) ** 2 / slope0)
            fl[nm] = a
            print(nm, a)
        out.update(slope=slope0, floor=fl)

        me = 9.1093837e-31 * C ** 2
        c1 = cost['Kelvin', 'share']
        out['charge_on_one_voxel_electron_weights'] = c1 * ALPHA * unit / me
        out['charge_on_one_voxel_GeV'] = c1 * ALPHA * unit / Q / 1e9
        out['wall_cap_F'] = [EPS0 * D * x for x in sorted(set(np.round(from_foam(kelvin(), kelvin().share('share'), 'K').c, 6)))]
        # a wall that leaked like a resistor: light's store falls as exp(-t/RC); light of the sky's first glow is 4.35e17 s old
        out['leak_ohms'] = 4.35e17 / out['wall_cap_F'][-1]
        print({k: v for k, v in out.items() if k not in ('plain', 'floor')})
        save('lock_numbers', out)
    print(round(time.time() - t0, 1), 's')
