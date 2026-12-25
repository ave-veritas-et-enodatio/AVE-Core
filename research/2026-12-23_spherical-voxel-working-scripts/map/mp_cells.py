"""Added after, for Grant's remark that this describes a metamaterial. No line was fixed beforehand for any of it.
(a) A ladder of cells with a coil and a capacitor in series and a coil and a capacitor to ground: the two resonances and the gap.
(b) Hidden parts in the contacts and rings of the four-port net: the same bulk, and which way they can shift light's miss.
(c) Voxels that store nothing on the four-port net, with real answers of every kind the tetrahedron allows: which give two clean waves of light."""
import itertools
import json
import numpy as np
from scipy.optimize import brentq
from mp_lib import *
from mp_real import parts

out = {}

# ---------------------------------------------------------------- (a) the ladder
def ladder(ws, wh, zc=1.0, wr=1.0):
    """series coil L1, shunt capacitor C2 set by zc and wr = 1/sqrt(L1 C2); C1 and L2 from the two resonances; returns cos(turn per cell) as a function of w"""
    L1, C2 = zc / wr, 1 / (zc * wr)
    C1, L2 = 1 / (ws ** 2 * L1), 1 / (wh ** 2 * C2)
    return lambda w: 1 - (w * L1 - 1 / (w * C1)) * (w * C2 - 1 / (w * L2)) / 2


row = {}
for det in (0.0, 1e-3, 1e-2, 0.1):
    wm = 0.5; ws, wh = wm * (1 + det / 2), wm * (1 - det / 2)
    f = ladder(ws, wh)
    worst = 0
    v = 0.5                                                              # speed in cells per unit time near the gap: 1/(2 sqrt(L1 C2)) = wr/2
    m = abs(ws - wh) / 2
    for b in (1e-3, 3e-3, 1e-2, 3e-2, 0.1):
        up = brentq(lambda w: f(w) - np.cos(b), max(ws, wh) + 1e-15, 2.0)
        dn = brentq(lambda w: f(w) - np.cos(b), 0.1, min(ws, wh) - 1e-15)
        ask = np.sqrt(m ** 2 + (v * b) ** 2)
        got = (up - dn) / 2
        if b <= 1e-2:
            worst = max(worst, abs(got / ask - 1))
    # inside the gap no wave runs
    mid = f((ws + wh) / 2)
    row[det] = dict(series=ws, shunt=wh, turn_per_cell_nought_at=[brentq(lambda w: 1 - f(w) if det == 0 else (w - ws), ws * .9, ws * 1.1) if det else ws, wh],
                    half_the_distance=m, worst_miss_of_the_electrons_form=worst, cos_in_the_middle=float(mid))
out['ladder'] = dict(cells=row, note='gap edges are the zeros of the series impedance and of the shunt admittance, exactly')
al, L, d = 7.2973525643e-3, 3.8615926743523754e-13, 3.5e-29
out['trim'] = dict(distance_of_the_two_over_c_per_hop=2 * d / L, at_5e_28=2 * 5e-28 / L)

# ---------------------------------------------------------------- (b) hidden parts
net = four(); C0 = 6 * net.V / net.z; L0 = 4 / np.sqrt(3)
rng = np.random.default_rng(1012)


def low(k, eff):
    lam = np.linalg.eigvalsh(net.K(k).conj().T @ net.K(k))[-2:]
    r = []
    for x in lam:
        w0 = np.sqrt(x / (L0 * C0))
        r.append(brentq(lambda w: w * w * eff(w) - w0 * w0, 1e-9, w0 * (1 + 1e-12)))
    return np.array(r)


def hidden(n, slow):
    """a store that is 1 at rest and has n hidden resonances: Foster's form, shares p, rates q (in c/d), the rest plain"""
    p = rng.dirichlet(np.ones(n + 1)); q = slow * (1 + 4 * rng.random(n))
    return lambda w: p[0] + sum(p[i + 1] / (1 - (w / q[i]) ** 2) for i in range(n))


dd = np.vstack([dirs(8, 5), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]])
plain = {kd: np.array([1 - low(kd * u, lambda w: 1.0) / kd for u in dd]) for kd in (0.01, 0.05)}
res = dict(slowest_hidden_rate=[], least_extra=np.inf, most_over_plain=0, worst_long_wave=0)
for t in range(200):
    slow = rng.choice([1.0, 2.0, 5.0]); g, h = hidden(int(rng.integers(1, 4)), slow), hidden(int(rng.integers(1, 4)), slow)
    eff = lambda w: g(w) * h(w)
    m1 = np.array([1 - low(0.01 * u, eff) / 0.01 for u in dd]); m5 = np.array([1 - low(0.05 * u, eff) / 0.05 for u in dd])
    res['least_extra'] = min(res['least_extra'], float((m5 - plain[0.05]).min()))
    res['most_over_plain'] = max(res['most_over_plain'], float((m5 / plain[0.05]).max()))
    res['worst_long_wave'] = max(res['worst_long_wave'], float(abs(m1).max()))
del res['slowest_hidden_rate']
res['plain_miss_at_0.05_over_kd2'] = [float((plain[0.05] / 0.05 ** 2).min()), float((plain[0.05] / 0.05 ** 2).max())]
out['hidden_parts_200_draws'] = res

# ---------------------------------------------------------------- (c) voxels without a store, real answers
PE, PH, Q = parts(N4); rest = np.eye(8) - PE - PH; base = PE - PH
turns = []
for p in itertools.permutations(range(3)):
    for s in itertools.product((1, -1), repeat=3):
        R = np.zeros((3, 3))
        for i in range(3):
            R[i, p[i]] = s[i]
        if np.linalg.det(R) > 0:
            im = N4 @ R.T; perm = [int(np.argmin(np.linalg.norm(N4 - v, axis=1))) for v in im]
            if all(np.linalg.norm(N4[perm[j]] - im[j]) < 1e-9 for j in range(4)):
                turns.append((R, perm))
P1 = np.zeros((8, 8), complex); om = np.exp(2j * np.pi / 3)
for R, perm in turns:
    M = np.zeros((12, 12))
    for j in range(4):
        M[3 * perm[j]:3 * perm[j] + 3, 3 * j:3 * j + 3] = R
    ch = 1
    if abs(np.trace(R)) < 1e-9:                                          # a third of a turn: which way about the port it keeps
        ax = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]); keep = [j for j in range(4) if perm[j] == j][0]
        ch = om if ax @ N4[keep] > 0 else om.conjugate()
    P1 += np.conj(ch) * (Q.conj().T @ M @ Q) / 12
J = 1j * (P1 - (rest - P1))                                             # turns one left-over pattern into the other: real, and not its own mirror
w, vv = np.linalg.eigh((Q @ rest @ Q.conj().T).real); b2 = Q.conj().T @ vv[:, w > .5]
Zax = np.outer(b2[:, 0], b2[:, 0].conj()) - np.outer(b2[:, 1], b2[:, 1].conj())


def waves(SA, SB, kd):
    n, sp, split = 0, [], 0
    for u in np.vstack([dirs(60, 812), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]]):
        D = np.kron(np.diag(np.exp(-1j * kd * (N4 @ u))), np.eye(3))
        U = np.zeros((16, 16), complex); U[:8, 8:] = Q.conj().T @ D.conj() @ Q @ SB; U[8:, :8] = Q.conj().T @ D @ Q @ SA
        l = -np.angle(np.linalg.eigvals(U)) / kd; run = l[(abs(l) < 4) & (abs(l) > 0.04)]
        n = max(n, len(run)); sp += list(abs(run)); f = run[run > 0]; split = max(split, f.max() - f.min())
    return dict(waves_each_way=n / 2, slowest=float(min(sp)), fastest=float(max(sp)), split=float(split))


real = lambda S: float(abs((Q @ S @ Q.conj().T).imag).max()); recip = lambda S: float(abs((Q @ S @ Q.conj().T) - (Q @ S @ Q.conj().T).T).max())
out['no_store'] = {}
for nm, SA, SB in (('both left-over patterns kept', base + rest, base + rest), ('both turned over', base - rest, base - rest),
                   ('one kept, one turned over, the other way about on the neighbour', base + Zax, base - Zax),
                   ('each turned into the other, neighbours each other\'s image through the contact', base + J, base + J),
                   ('each turned into the other, all voxels of one hand', base + J, base - J),
                   ('the answer i of section 9HA', base + 1j * rest, base + 1j * rest)):
    r = {kd: waves(SA, SB, kd) for kd in (0.02, 0.04, 0.08)}
    miss = [max(abs(q['slowest'] - .5), abs(q['fastest'] - .5)) for q in r.values()]
    out['no_store'][nm] = dict(real_answer=real(SA) < 1e-12, alike_both_ways_through=recip(SA) < 1e-12, at=r, power_of_miss=slope(list(r), miss))
json.dump(out, open('out/cells.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
