"""What sets the voxel's size? Lines V1 to V10 of the test note, worked on nets built from coordinates.

Usage: python3 size_tests.py <out.json>
Eigenvalues of fixed matrices, sums and arithmetic on published limits. Nothing is stepped in time.
Lengths in the spacing d; light's frequencies in sqrt(kappa/rho); the charge's levels in hops."""
import itertools
import json
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.optimize import minimize

from size_nets import cubic, diamond, directions, quartic, srs

# ---------------------------------------------------------------- published inputs (sources in the result note)
HBAR_C = 1.973269804e-7            # eV m; Planck's constant is an input
ME = 510998.95                     # eV
E2_OLD = 7.3e20                    # eV, the figure the branch used
E2_NEW = 6.9e20                    # eV, LHAASO 2024, slower light, 95 per cent
E_BURST = 7e12                     # eV, top of the band used in that analysis
Z_BURST, H0, OMEGA_M = 0.151, 67.36, 0.315
E_TOP = 3.735e15 - 0.411e15        # eV, LHAASO 2026, Cygnus X-3, less one error
L_TOP = (8.95 - 0.96) * 3.0857e19  # m, its distance less one error
E_ELECTRON = 1.12e15 - 0.09e15     # eV, no more than the least energy of the parent of the Crab's highest light
CAVITY, CAVITY_K = 1e-17, 2 * np.pi / 1064e-9
SHARP = 10.3e12                    # eV, scale of electron-electron contact terms
C0 = {"srs": 32.0, "diamond": 16 / 3, "simple cubic": 1.0}       # light's speed squared by pencil, kappa d^2/rho
BETA = {"srs": lambda n: 3 / 16 - quartic(n) / 24, "diamond": lambda n: (3 - quartic(n)) / 36,
        "simple cubic": lambda n: quartic(n) / 24}
BETA_MIN = {"srs": 3 / 16 - 1 / 24, "diamond": 1 / 18, "simple cubic": 1 / 72}

nets = [srs(), diamond(), cubic()]
DIRS = directions()
out = {}                           # one table a process; the lines run side by side and are gathered at the end


def report(name, **items):
    out[name] = json.loads(json.dumps(items, default=float))


def rolloff(frequency, h=0.02):
    """beta in w = c k (1 - beta k^2 + ...), from two sizes of k; `frequency(k)` is already divided by c."""
    def at(k):
        return (1 - frequency(k) / k) / k ** 2
    return (4 * at(h / 2) - at(h)) / 3


def two_waves(net, k, **stores):
    w2 = net.light(k, **stores)
    return np.sqrt(w2[-2:])


# ---------------------------------------------------------------- V1, V2: the roll-off on three nets, and the ceiling
def rolloff_lines():
    ceilings = {}
    for net in nets:
        c = np.sqrt(C0[net.name])
        off, speed, unlike, counts = 0.0, 0.0, 0.0, set()
        for n in DIRS:
            for size in (1e-3, 0.3, 1.0):
                w2 = net.light(size * n)
                counts.add(int((w2 > 1e-9 * w2[-1]).sum()))
                unlike = max(unlike, abs(w2[-1] / w2[-2] - 1))
            speed = max(speed, abs(two_waves(net, 1e-3 * n)[0] / (1e-3 * c) - 1))
            for wave in (0, 1):
                off = max(off, abs(rolloff(lambda k: two_waves(net, k * n)[wave] / c) - BETA[net.name](n)))
        least = min(rolloff(lambda k: two_waves(net, k * n)[0] / c) for n in DIRS)
        # the least beta lies along an edge (srs, diamond) or a body diagonal (simple cubic), both in the list
        ceilings[net.name] = {"old": HBAR_C / E2_OLD / np.sqrt(2 * least), "new": HBAR_C / E2_NEW / np.sqrt(2 * least)}
        report(f"{'V1' if net.name == 'srs' else 'V2'} {net.name}", waves=sorted(counts), two_waves_unlike=unlike,
               speed_off_from_pencil=speed, beta_off_from_pencil=off, least_beta=least,
               ceiling_old_limit_m=ceilings[net.name]["old"], ceiling_new_limit_m=ceilings[net.name]["new"])
    report("V2 ratios to srs", diamond=ceilings["diamond"]["old"] / ceilings["srs"]["old"],
           cubic=ceilings["simple cubic"]["old"] / ceilings["srs"]["old"])
    return ceilings


# ---------------------------------------------------------------- V3: a push between neighboring rings
def ring_push(net, reach=4):
    """Classes of ring pairs by the distance between centers: distance -> list of (ring, ring, shift, cosine)."""
    centers, axes = net.ring_geometry()
    classes = {}
    for r, q in itertools.product(range(len(centers)), repeat=2):
        for shift in itertools.product(range(-reach, reach + 1), repeat=3):
            move = np.array(shift) @ net.cell
            gap = np.linalg.norm(centers[q] + move - centers[r])
            if gap > 1e-9:
                classes.setdefault(round(gap, 6), []).append((r, q, move, float(axes[r] @ axes[q])))
    return [(g, classes[g]) for g in sorted(classes)[:5]]


def push_line(strength=0.01):
    for net in nets:
        rows = []
        for gap, pairs in ring_push(net):
            r = np.array([p[0] for p in pairs])
            q = np.array([p[1] for p in pairs])
            moves = np.array([p[2] for p in pairs])
            cosines = np.array([p[3] for p in pairs])

            def split(size):
                worst = 0.0
                for n in DIRS:
                    k = size * n
                    push = np.zeros((len(net.rings),) * 2, complex)
                    np.add.at(push, (r, q), cosines * np.exp(1j * moves @ k))
                    w = two_waves(net, k, stiffness=np.eye(len(net.rings)) + strength * push)
                    worst = max(worst, 2 * (w[1] - w[0]) / (w[1] + w[0]))
                return worst
            a, b = split(0.01), split(0.04)
            power = float(np.log(b / a) / np.log(4)) if b > 1e-10 else None
            rows.append({"distance": gap, "neighbors": len(pairs) / len(net.rings), "split_at_0.01": a,
                         "split_at_0.04": b, "power": power})
        report(f"V3 {net.name}", classes=rows)


# ---------------------------------------------------------------- V4: taking the roll-off away
def cubic_exact_stores(net, k):
    """Stiffness 5/3 on squares and -1/12 on flat pairs; inertia 4/3 on contacts and -1/12 on pairs in line."""
    along = [int(np.argmax(np.abs(u))) for u in net.unit]
    inertia = np.array([4 / 3 - (2 + 2 * np.cos(k[a])) / 12 for a in along])
    stiff = []
    for ring in net.rings:
        plane = {along[e] for e, _, _ in ring}
        stiff.append(5 / 3 - sum(2 + 2 * np.cos(k[a]) for a in plane) / 12)
    return {"stiffness": np.diag(stiff), "inertia": inertia}


def nulling_line():
    net = nets[2]

    def wave(n, which):
        return lambda k: two_waves(net, k * n, **cubic_exact_stores(net, k * n))[which]
    worst = max(abs(rolloff(wave(n, w), 0.04)) for n in DIRS for w in (0, 1))

    def next_order(n, which, h=0.2):
        def at(k):
            return (1 - wave(n, which)(k) / k) / k ** 4
        return (4 * at(h / 2) - at(h)) / 3
    turn = np.pi * (1 + 5 ** 0.5) * (np.arange(800) + 0.5)
    up = 1 - 2 * (np.arange(800) + 0.5) / 800
    sphere = np.stack([np.sqrt(1 - up ** 2) * np.cos(turn), np.sqrt(1 - up ** 2) * np.sin(turn), up], 1)
    gammas = np.array([[next_order(n, w) for w in (0, 1)] for n in np.vstack([DIRS, sphere])])
    assert gammas.min() > 0
    least = gammas.min()
    delay = 1.5 * (E_BURST / E2_NEW) ** 2                  # share of the light's travel time that the burst allows
    ceiling = HBAR_C / E_BURST * (delay / (5 * least)) ** 0.25
    report("V4a simple cubic, exact stores", largest_beta_left=worst, next_order_least=least,
           next_order_greatest=gammas.max(), next_order_along_edge=gammas[0].tolist(), one_over_180=1 / 180)
    report("V4c ceiling with the roll-off nulled", allowed_delay_share=delay, ceiling_m=ceiling)
    for net in nets[:2]:
        c = np.sqrt(C0[net.name])

        def beta_with(setting, n):
            def f(k):
                w2 = net.light(k * n)[-1]
                m = net.curl(k * n)
                m = m.conj().T @ m
                full = np.linalg.eigvalsh(m + setting * m @ m)[-1]    # the even store on each contact's rings
                assert abs(full - (w2 + setting * w2 ** 2)) < 1e-9 * full
                return np.sqrt(full) / c
            return rolloff(f)
        plain = np.array([beta_with(0, n) for n in DIRS])
        rows = {}
        for setting in (-0.005, 0.005, 0.01):
            moved = np.array([beta_with(setting, n) for n in DIRS]) - plain
            rows[setting] = {"moved_by": float(moved.mean()), "uneven_by": float(np.ptp(moved)),
                             "spread": float(np.ptp(moved + plain))}
        report(f"V4b {net.name}", settings=rows, spread_by_pencil=1 / 36 if net.name == "srs" else 1 / 54)


# ---------------------------------------------------------------- V5: the top of light's band
def band_top_line():
    pencil = {"srs": np.sqrt(1.5), "diamond": np.sqrt(3), "simple cubic": 2 * np.sqrt(3)}
    tops = {}
    for net in nets:
        grid = np.array(list(itertools.product(np.linspace(0, 1, 13)[:-1], repeat=3))) @ net.recip
        height = [net.light(k)[-1] for k in grid]
        best = max(-minimize(lambda k: -net.light(k)[-1], grid[i], method="Nelder-Mead",
                             options={"xatol": 1e-7, "fatol": 1e-13}).fun for i in np.argsort(height)[-6:])
        tops[net.name] = np.sqrt(best / C0[net.name])
        report(f"V5 {net.name}", top_in_c_over_d=tops[net.name], pencil=pencil[net.name],
               off=abs(tops[net.name] / pencil[net.name] - 1), ceiling_m=tops[net.name] * HBAR_C / E_TOP)
    return tops


# ---------------------------------------------------------------- V6: the electron's wave on the same net
def half_turn_signs(net, repeats=2, turned=None):
    """A sign on every contact of a block of `repeats` cells each way so that every smallest ring has the product -1,
    or only the kinds of ring listed in `turned`."""
    cells = list(itertools.product(range(repeats), repeat=3))
    where = {c: i for i, c in enumerate(cells)}
    rows = []
    for base in cells:
        for kind, ring in enumerate(net.rings):
            row = np.zeros(net.m * len(cells) + 1, int)
            for e, _, b in ring:
                row[net.m * where[tuple((np.array(b) + base) % repeats)] + e] ^= 1
            row[-1] = int(turned is None or kind in turned)
            rows.append(row)
    table, pivots, at = np.array(rows), [], 0
    for col in range(table.shape[1] - 1):
        hit = next((r for r in range(at, len(table)) if table[r, col]), None)
        if hit is None:
            continue
        table[[at, hit]] = table[[hit, at]]
        for r in range(len(table)):
            if r != at and table[r, col]:
                table[r] ^= table[at]
        pivots.append(col)
        at += 1
    assert not table[at:, -1].any(), "no such signs"
    sign = np.ones(table.shape[1] - 1, int)
    for r, col in enumerate(pivots):
        if table[r, -1]:
            sign[col] = -1
    return cells, where, sign


class Hopper:
    """The charge's levels on a doubled block with half a turn through every smallest ring; positions in the phases."""

    def __init__(self, net, repeats=2, turned=None):
        cells, where, sign = half_turn_signs(net, repeats, turned)
        self.size = net.n * len(cells)
        self.i, self.j, self.v, self.s = [], [], [], []
        for base in cells:
            for e, (i, j, shift, v) in enumerate(net.contacts):
                to = tuple((np.array(base) + shift) % repeats)
                self.i.append(where[base] * net.n + i)
                self.j.append(where[to] * net.n + j)
                self.v.append(v)
                self.s.append(sign[where[base] * net.m + e])
        self.v, self.s = np.array(self.v), np.array(self.s)
        self.cells, self.n = cells, net.n

    def matrix(self, k, level=None):
        h = np.zeros((self.size,) * 2, complex)
        np.add.at(h, (self.i, self.j), self.s * np.exp(1j * self.v @ k))
        h = h + h.conj().T
        return h if level is None else h + np.diag(level)

    def levels(self, k, level=None):
        return np.linalg.eigvalsh(self.matrix(k, level))


def diamond_two_state(k, contacts):
    """The same background seen by a two-part unit turned 120 degrees about every contact it crosses (four levels)."""
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    d = sum(np.exp(1j * u @ k) * (np.cos(np.pi / 3) * np.eye(2) - 1j * np.sin(np.pi / 3) * np.tensordot(u, pauli, 1))
            for u in contacts)
    return np.linalg.eigvalsh(np.block([[np.zeros((2, 2)), d], [d.conj().T, np.zeros((2, 2))]]))


def diamond_v(k):
    """Size of the second-step part V: levels are +-sqrt(4 +- V). Pencil: three products of sines and cosines."""
    x, y, z = np.asarray(k) * (4 / np.sqrt(3)) / 2
    return 4 * np.sqrt((np.sin(y) * np.cos(z)) ** 2 + (np.sin(z) * np.cos(x)) ** 2 + (np.sin(x) * np.cos(y)) ** 2)


def coefficients(energy, h=0.02):
    """First and second coefficients a1, a2 of energy(q)/q = 1 + a1 q + a2 q^2 + ..., from four sizes of q."""
    q = h * np.array([0.5, 1.0, 1.5, 2.0])
    fit = np.linalg.solve(np.vander(q, 4, increasing=True), np.array([energy(x) / x for x in q]))
    return fit[1] / fit[0], fit[2] / fit[0], fit[0]


def least_pair(k, electron, positron, starts):
    """Least total energy of an electron and a positron that share the wave vector k, sought over all three parts."""
    size = np.linalg.norm(k)

    def total(p):
        return (electron(k * p[0] + size * np.array([0, p[1], p[2]])) +
                positron(k * (1 - p[0]) - size * np.array([0, p[1], p[2]])))
    best = min((minimize(total, [x, 0.003, -0.002], method="Nelder-Mead",
                         options={"xatol": 1e-9, "fatol": 1e-17, "maxiter": 4000}) for x in starts), key=lambda r: r.fun)
    return best.fun, best.x


def threshold(n, light, electron, positron, low, high, starts=(0.05, 0.15, 0.3, 0.5, 0.7, 0.85, 0.95)):
    """Smallest k along n at which light can part into the pair."""
    for _ in range(22):
        mid = np.sqrt(low * high)
        energy, _ = least_pair(mid * n, electron, positron, starts)
        low, high = (low, mid) if energy < light(mid * n) else (mid, high)
    _, share = least_pair(high * n, electron, positron, starts)
    return high, float(share[0]), float(np.hypot(share[1], share[2]))


def electron_lines():
    sc, dia = nets[2], nets[1]
    rng = np.random.default_rng(7)

    # (a) simple cubic: levels against the closed form, then the coefficients at the meeting
    hop = Hopper(sc)
    off = 0.0
    corner = None
    for corner_try in itertools.product((0, np.pi / 2), repeat=3):
        if np.abs(hop.levels(np.array(corner_try))).max() < 1e-9:
            corner = np.array(corner_try)
    for _ in range(200):
        q = rng.uniform(-np.pi, np.pi, 3)
        want = 2 * np.sqrt((np.sin(q) ** 2).sum())
        off = max(off, np.abs(np.abs(hop.levels(corner + q)) - want).max())
    rows = []
    for n in DIRS:
        for sign in (+1, -1):
            level = (lambda q: hop.levels(corner + q * n)[4]) if sign > 0 else (lambda q: -hop.levels(corner + q * n)[3])
            a1, a2, speed = coefficients(level)
            rows.append((a1, a2 + quartic(n) / 6, speed, a2 / (quartic(n) / 6)))
    rows = np.array(rows)
    report("V6a simple cubic", meeting_at=corner.tolist(), levels_off_from_closed_form=off, first_order_largest=np.abs(rows[:, 0]).max(),
           second_order_over_pencil=[rows[:, 3].min(), rows[:, 3].max()], speed=[rows[:, 2].min(), rows[:, 2].max()])

    # (b) diamond: the sign pattern, the two-part unit and the closed form against each other; then the eight meetings
    hop_d = Hopper(dia)
    a = 4 / np.sqrt(3)
    start = np.pi / (2 * a) * np.ones(3)
    spread = np.ptp(hop_d.levels(start)[:8])
    off_signs = off_two = 0.0
    shift = None
    for trial in itertools.product((-1, 1), repeat=3):
        q = np.array([0.31, -0.47, 0.83])
        v = diamond_v(q)
        want = np.sort(np.repeat([s * np.sqrt(4 + t * v) for s in (-1, 1) for t in (-1, 1)], 4))
        if np.abs(hop_d.levels(np.array(trial) * np.pi / (2 * a) + q) - want).max() < 1e-9:
            shift = np.array(trial) * np.pi / (2 * a)
    contacts = dia.unit * np.array([1 if c[0] == 0 else -1 for c in dia.contacts])[:, None]
    for _ in range(200):
        q = rng.uniform(-3, 3, 3)
        v = diamond_v(q)
        want = np.sort([s * np.sqrt(4 + t * v) for s in (-1, 1) for t in (-1, 1)])
        off_two = max(off_two, np.abs(diamond_two_state(q, contacts) - want).max())
        if shift is not None:
            off_signs = max(off_signs, np.abs(hop_d.levels(shift + q) - np.repeat(want, 4)).max())
    meetings = [2 * np.pi / a * np.array(m, float) for m in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]
    meetings += [np.pi / a * np.array(m, float) for m in ((1, 1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, -1))]
    electrons, positrons, speeds = [], [], []
    for point in meetings:
        for n in DIRS:
            e1, e2, ve = coefficients(lambda q: diamond_two_state(point + q * n, contacts)[1] + 2)
            p1, p2, vp = coefficients(lambda q: -2 - diamond_two_state(point + q * n, contacts)[0])
            electrons.append(e1), positrons.append(p1), speeds.extend((ve, vp))
    report("V6b diamond", lowest_eight_spread_at_start=spread, sign_pattern_shift=None if shift is None else shift.tolist(),
           sign_pattern_off_from_closed_form=off_signs, two_part_unit_off_from_closed_form=off_two,
           electron_first_order=[min(electrons), max(electrons)], positron_first_order=[min(positrons), max(positrons)],
           pencil=1 / (2 * np.sqrt(3)), speed=[min(speeds), max(speeds)], speed_pencil=2 / np.sqrt(3), meetings=len(meetings))

    # (c) the energy at which light parts into the pair, on the exact levels; units hbar c/d, both long-wave speeds one
    def light_cubic(k):
        return 2 * np.sqrt((np.sin(k / 2) ** 2).sum())

    def light_diamond(k):
        return np.sqrt(dia.light(k)[-1] / C0["diamond"])
    mass = 1e-4

    def pair_cubic(p):
        return np.sqrt(mass ** 2 + (np.sin(p) ** 2).sum())
    v_hop = 2 / np.sqrt(3)

    def electron_diamond(p):
        return (2 - np.sqrt(4 - np.sqrt(diamond_v(p) ** 2 + (4 * v_hop * mass) ** 2))) / v_hop

    def positron_diamond(p):
        return (np.sqrt(4 + np.sqrt(diamond_v(p) ** 2 + (4 * v_hop * mass) ** 2)) - 2) / v_hop
    rows = {}
    for label, n in (("edge", [1, 0, 0]), ("diagonal", [1, 1, 1])):
        n = np.array(n) / np.linalg.norm(n)
        pencil = (64 * mass ** 2 / quartic(n)) ** 0.25
        k, share, side = threshold(n, light_cubic, pair_cubic, pair_cubic, pencil / 2, pencil * 2)
        rows[f"simple cubic, {label}"] = {"k": k, "pencil": pencil, "ratio_k4": (k / pencil) ** 4, "share": share, "sideways": side}
        pencil = (18 * mass ** 2) ** (1 / 3)
        k, share, side = threshold(n, light_diamond, electron_diamond, positron_diamond, pencil / 2, pencil * 2)
        rows[f"diamond, {label}"] = {"k": k, "pencil": pencil, "ratio_k3": (k / pencil) ** 3, "electron_share": share, "sideways": side}
    report("V6c light parts into a pair", **rows)

    # the same on diamond with the rest rate put in as the branch does it, by a ripple of level from cell to cell. Only a
    # clean ripple will do: one that gives sqrt(rest^2 + q^2) in every direction and does not also slide the meetings apart
    ripple, clean = 2e-3, []
    for s in itertools.product((0, 1), repeat=3):
        for both in (+1, -1):
            pattern = np.array([(-1) ** int(np.dot(s, c)) * (1 if i == 0 else both) for c in hop_d.cells for i in range(hop_d.n)])
            lev = hop_d.levels(shift, ripple * pattern)
            gap = lev[4] - lev[3]
            if gap < 1e-4:
                continue
            q = 0.004
            worst = 0.0
            for n in DIRS[[0, 3, 9, 13, 14, 15]]:
                near = hop_d.levels(shift + q * n, ripple * pattern)
                worst = max(worst, abs((near[4] - near[3]) / 2 / np.hypot(gap / 2, v_hop * q) - 1))
            if worst < 1e-3:
                clean.append((s, both, gap, (lev[3] + lev[4]) / 2, pattern))
    s, both, gap, middle, pattern = clean[0]
    rest = gap / 2 / v_hop

    def electron(p):
        return (hop_d.levels(shift + p, ripple * pattern)[4] - middle) / v_hop

    def positron(p):
        return (middle - hop_d.levels(shift + p, ripple * pattern)[3]) / v_hop
    pencil = (18 * rest ** 2) ** (1 / 3)
    k, share, side = threshold(np.array([1.0, 0, 0]), light_diamond, electron, positron, pencil / 1.5, pencil * 1.5, starts=(0.1, 0.25))
    report("V6c with the branch's ripple", clean_ripples=len(clean), pattern=[list(map(int, s)), int(both)], gap_in_hops=gap,
           rest_rate=rest, k=k, pencil=pencil, ratio_k3=(k / pencil) ** 3, electron_share=share, sideways=side)

    # (d) the ceilings
    report("V6d ceilings", light_energy_eV=E_TOP,
           cubic_edge_m=8 * ME * HBAR_C / E_TOP ** 2, cubic_diagonal_m=8 * np.sqrt(3) * ME * HBAR_C / E_TOP ** 2,
           diamond_m=18 * ME ** 2 * HBAR_C / E_TOP ** 3)


# ---------------------------------------------------------------- V7: uneven voxels
def travel(power):
    """Integral of (1+z)^power c/H over the burst's redshift, in m."""
    z = np.linspace(0, Z_BURST, 20001)
    f = (1 + z) ** power * 2.99792458e5 / (H0 * np.sqrt(OMEGA_M * (1 + z) ** 3 + 1 - OMEGA_M)) * 3.0857e22
    return float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(z)))


def uneven_line(size=0.05, tilt=16, turn=32):
    ceilings = {}
    x, w = np.polynomial.legendre.leggauss(tilt)
    phi = 2 * np.pi * (np.arange(turn) + 0.5) / turn
    for net in nets[:2]:
        def wave(k):
            w2, vec = net.light(k, vectors=True)
            return np.sqrt(w2[-2:]), vec[:, -2:]
        ratios = []
        for n in DIRS[[0, 3, 9, 13, 14]]:
            omega, incoming = wave(size * n)
            step = 1e-4
            group = (wave((size + step) * n)[0] - wave((size - step) * n)[0]) / (2 * step)
            total = np.zeros(2)
            for ct, wt in zip(x, w):
                for p in phi:
                    m = np.array([np.sqrt(1 - ct ** 2) * np.cos(p), np.sqrt(1 - ct ** 2) * np.sin(p), ct])
                    k = size
                    for _ in range(4):                         # the k along m whose frequency is the incoming one
                        slope = (wave((k + step) * m)[0][0] - wave((k - step) * m)[0][0]) / (2 * step)
                        k -= (wave(k * m)[0][0] - omega[0]) / slope
                    out_vec = wave(k * m)[1]
                    overlap = (np.abs(out_vec) ** 2).T @ (np.abs(incoming) ** 2)      # [wave out, wave in]
                    total += wt * 2 * np.pi / turn * k ** 2 / slope * overlap.sum(0)
            rate = 2 * np.pi * omega ** 2 / 4 * net.volume / (2 * np.pi) ** 3 * total  # for sigma = 1
            ratios.extend(rate / group / (size ** 4 / (2 * np.pi * net.m / net.volume)))
        number = net.m / net.volume
        k_burst, k_top = E_BURST / HBAR_C, E_TOP / HBAR_C
        burst = (2 * np.pi * number / (k_burst ** 4 * travel(3))) ** (1 / 3)
        galaxy = (2 * np.pi * number / (k_top ** 4 * L_TOP)) ** (1 / 3)
        ceilings[net.name] = {"burst": burst, "galaxy": galaxy}
        report(f"V7 {net.name}", contacts_per_volume=number, sum_over_pencil=[min(ratios), max(ratios)],
               ceiling_burst_m=burst, ceiling_galaxy_m=galaxy, alike_to_at_5e_28={"burst": (burst / 5e-28) ** 1.5, "galaxy": (galaxy / 5e-28) ** 1.5},
               ceiling_if_uneven_by_1_per_cent_m=galaxy * 0.01 ** (-2 / 3), ceiling_if_uneven_by_1e_6_m=galaxy * 1e-6 ** (-2 / 3))
    return ceilings


# ---------------------------------------------------------------- V8, V9, V10
def other_lines(ceilings, tops):
    spread = max(1 / 36, 1 / 54)
    cavity = np.sqrt(CAVITY / spread) / CAVITY_K
    sharp = HBAR_C / SHARP
    short = HBAR_C / E_ELECTRON
    arrival = ceilings["srs"]["new"]
    report("V8 the others alone", cavity_m=cavity, sharpness_m=sharp, shortened_electron_m=short,
           weaker_than_arrival_times_by=[cavity / arrival, sharp / arrival, short / arrival])

    names = ["spacing", "inertia", "stiffness", "hop", "link", "pull"]
    table = np.array([[1, -0.5, 0.5, 0, 0, 0],                      # light's speed: sqrt(stiffness/inertia) d
                      [1, 0, 0, 1, 0, 0],                           # the electron's limiting speed: hop d
                      [0, 0.5, 0.5, 0, 0, 0],                       # fine-structure constant: 1/sqrt(inertia stiffness)
                      [0, 0, 0, 0, 1, 0],                           # rest energy: link
                      [0, 0, 0, 0, 0, 1.0]])                        # strength of gravity: 1/pull at fixed light's speed
    free = np.linalg.svd(table)[2][-1]
    free = free / free[0]
    tied = np.array([[1.5, -0.5, 0, 0, 0.5], [1, 0, 1, 0, 0], [0.5, 0.5, 0, 0, 0.5], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1.0]])
    report("V9 the count", rank=int(np.linalg.matrix_rank(table)), dials=len(names), free_direction=dict(zip(names, np.round(free, 12).tolist())),
           rank_if_stiffness_is_pull_times_spacing=[int(np.linalg.matrix_rank(tied)), "of 5 dials: spacing, inertia, hop, link, pull"])

    d = 5e-28
    energy = HBAR_C / d
    report("V10 as an energy", hbar_c_over_d_GeV=energy / 1e9, joule=energy * 1.602176634e-19, electrons=energy / ME,
           size_ratio_greatest_to_least=ceilings["simple cubic"]["old"] / ceilings["srs"]["old"],
           top_of_band_over_E2={name: tops[name] * np.sqrt(2 * BETA_MIN[name]) for name in tops},
           top_of_band_GeV={name: tops[name] * np.sqrt(2 * BETA_MIN[name]) * E2_NEW / 1e9 for name in tops},
           top_of_band_Hz={name: tops[name] * np.sqrt(2 * BETA_MIN[name]) * E2_NEW / 4.135667696e-15 for name in tops},
           electron_Hz=ME / 4.135667696e-15)


def run(line):
    """One line's results. V8 to V10 need the ceilings and the band tops, so they are worked with V1, V2 and V5."""
    if line == "arrival":
        other_lines(rolloff_lines(), band_top_line())
    else:
        {"push": push_line, "nulling": nulling_line, "electron": electron_lines, "uneven": uneven_line}[line]()
    return out


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        for part in pool.map(run, ["uneven", "electron", "arrival", "push", "nulling"]):
            out.update(part)
    ordered = dict(sorted(out.items(), key=lambda item: (int(item[0][1:].split()[0].rstrip("abcd")), item[0])))
    for name, items in ordered.items():
        print(name)
        for key, value in items.items():
            print("   ", key, "=", value)
    json.dump(ordered, open(sys.argv[1], "w"), indent=1)
