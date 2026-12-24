"""Fixed lines Q133 to Q139: an odd port forming in one place, on the four-port net whose ports balance the voxel's own store.
Usage: place_tests.py charge|hold:<swap>|cost:<swap>|wide:<0 to 3>|join|wave <out json>     (needs store_net.py of the step before beside it)"""
import sys, json, itertools, numpy as np
from store_net import *
part, out = sys.argv[1:3]; r = {}; rng = np.random.default_rng(5); al = 1 / 137.035999; lam = 3.8615927e-13; grain = 5e-28
def one_port(s, m):
    """What passes through port m, seen from the A voxel: plain hop and steered swap, four by four."""
    return np.kron(np.diag([-1., 1]), np.eye(2)) + np.kron(np.array([[0, 1], [1, 0]]), 1j * s * np.tensordot(E4[m], SG, 1))
def place(s, which):
    """The voxels touched and all that passes among them through the changed ports. which: 0 to 3, one port of an A voxel; all: its four ports."""
    ms = range(4) if which == "all" else [which]; x = [np.zeros(3)] + [E4[m] for m in ms]; h = np.zeros((4 * len(x), 4 * len(x)), complex)
    for i, m in enumerate(ms): t = one_port(s, m); h[:4, 4 * i + 4:4 * i + 8] = t; h[4 * i + 4:4 * i + 8, :4] = t.conj().T
    return x, h
def green(ks, w, W, U, x, z):
    """The even medium's answer (z - H)^-1 between the voxels touched."""
    g = np.einsum("kan,kn,kbn->kab", U, 1 / (z - W), U.conj()) * w[:, None, None]; n = len(x); G_ = np.zeros((4 * n, 4 * n), complex); kd = lambda i: 0 if i == 0 else 4
    for i in range(n):
        for j in range(n): G_[4 * i:4 * i + 4, 4 * j:4 * j + 4] = np.einsum("k,kab->ab", np.exp(-1j * ks @ (x[j] - x[i])), g[:, kd(i):kd(i) + 4, kd(j):kd(j) + 4])
    return G_
def cluster(s, M, L, p):
    """A closed block of L by L by L repeats with a strength of its own on every contact: p(cell, port)."""
    a = [E4[0] - E4[i] for i in (1, 2, 3)]; n = L ** 3; idx = lambda c: int(np.ravel_multi_index(tuple(np.mod(c, L)), (L, L, L))); H = np.kron(np.eye(2 * n), M * np.diag([1., 1, -1, -1])).astype(complex); sh = [np.zeros(3, int)] + [-np.eye(3, dtype=int)[i] for i in range(3)]
    for c in itertools.product(range(L), repeat=3):
        i = idx(c)
        for m in range(4): j = n + idx(np.array(c) + sh[m]); t = p[i, m] * one_port(s, m); H[4 * i:4 * i + 4, 4 * j:4 * j + 4] += t; H[4 * j:4 * j + 4, 4 * i:4 * i + 4] += t.conj().T
    return H
if part == "charge":                                                             # Q133
    for s in (1., 1.5, 3.):
        worst = []
        for t in range(4): W, U = np.linalg.eigh(cluster(s, 4.05, 3, rng.uniform(0, 10, (27, 4)))); P = U[:, W < 0] @ U[:, W < 0].conj().T; q = np.diag(P).real.reshape(-1, 4).sum(1); worst.append(float(abs(q - 2).max())); assert (W < 0).sum() == 108
        r[str(s)] = dict(voxels=54, trials=4, farthest_from_two_units=max(worst))
if part[:4] == "hold":                                                           # Q134, Q138
    s = float(part[5:]); h0 = hops(s); c = 4 * s / 3
    for which in (0, "all"):
        x, h = place(s, which); rows = []
        for R, N in ((.2, 28), (.1, 32), (.05, 40), (.025, 44)):
            ks, w = crowded(N, 1 - min(.5, max(.03, .3 * R / c))); W, U = np.linalg.eigh(matrix(h0, 4 + R, ks)); br = []
            for t in np.cos(np.linspace(0, np.pi / 2, 7)): mu = np.linalg.eigvals(green(ks, w, W, U, x, R * t * (1 - 1e-9)) @ h); p = [1 + 1 / m.real for m in mu if abs(m.imag) < 1e-7 * abs(m) and abs(m) > 1e-9]; br.append(sorted(round(v, 7) for v in p if -.0 <= v <= 10))
            rows.append(dict(leftover=R, strengths_at_level_over_leftover={round(float(t), 4): b for t, b in zip(np.cos(np.linspace(0, np.pi / 2, 7)), br)}))
        r[str(which)] = rows
    ks, w = crowded(24, .9); W, U = np.linalg.eigh(matrix(h0, 4.1, ks)); r["four_ports_alike"] = float(max(np.ptp([np.sort_complex(np.round(np.linalg.eigvals(green(ks, w, W, U, place(s, m)[0], .03) @ place(s, m)[1]), 12))[-1].real for m in range(4)]), 0))
if part[:4] == "cost":                                                           # Q135
    s = float(part[5:]); h0 = hops(s); R = .05; ks, w = crowded(28, .85); W, U = np.linalg.eigh(matrix(h0, 4 + R, ks)); gx, gw = np.polynomial.legendre.leggauss(36); om = np.tan(np.pi / 4 * (gx + 1)) * 3; ow = gw * np.pi / 4 * 3 / np.cos(np.pi / 4 * (gx + 1)) ** 2; ps = np.array([0, .25, .5, .75, .9, .99, 1.01, 1.1, 1.25, 1.5, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    for which in (0, "all"):
        x, h = place(s, which); tot = np.zeros(len(ps)); lin = 0.
        for o, v in zip(om, ow): g = green(ks, w, W, U, x, 1j * o) @ h; tot -= v / np.pi * np.array([np.log(np.abs(np.linalg.det(np.eye(len(g)) - (p - 1) * g))) for p in ps]); lin += v / np.pi * np.trace(g).real
        P = np.einsum("k,kan,kbn->ab", w * 0 + w, U[:, :, :4], U[:, :, :4].conj()); r[str(which)] = dict(steady_pull=lin, sea_change=dict(zip(map(str, ps), tot.tolist())), after_the_steady_pull_over_square=dict(zip(map(str, ps), ((tot - (ps - 1) * lin) / (ps - 1) ** 2).tolist())))
    L = 4; e = []
    for p in (.99, 1., 1.01, 3.): q = np.ones((L ** 3, 4)); q[0, 0] = p; e.append(-.5 * abs(np.linalg.eigvalsh(cluster(s, 4 + R, L, q))).sum())
    r["block_of_128_voxels"] = dict(steady_pull=(e[2] - e[0]) / .02, change_at_3=e[3] - e[1])
if part[:4] == "wide":                                                           # Q136, Q137: patterns, a quarter of the levels at a time
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    def run(F0, E, X=40., tight=True):
        f = lambda x, y: (lambda F, G_, m: [-(E + m) * G_, -2 * G_ / x + (E - m) * F])(y[0], y[1], 1 - (y[0] ** 2 - y[1] ** 2)); x0 = 1e-4; m0 = 1 - F0 ** 2; up = lambda x, y: y[0]; dn = lambda x, y: y[1]; up.terminal = dn.terminal = True; up.direction = dn.direction = -1
        return solve_ivp(f, (x0, X), [F0, (E - m0) * F0 * x0 / 3], events=(up, dn), rtol=1e-10 if tight else 1e-6, atol=1e-13 if tight else 1e-9, dense_output=tight)
    side = lambda F0, E, X, tight=True: (lambda S: 1 if len(S.t_events[0]) else -1)(run(F0, E, X, tight)); rows = []
    for E in np.concatenate([np.arange(.3, .9, .05), np.arange(.9, .996, .01), [.995]])[int(part[5:])::4]:
        X = 45 / np.sqrt(1 - E * E); g = np.linspace(np.sqrt(1 - E) * 1.001, 4, 60); sg = [side(a, E, X, False) for a in g]; k = next((i for i in range(len(g) - 1) if sg[i] != sg[i + 1]), None)
        if k is None: rows.append(dict(level=float(E), found=False)); continue
        a, b, sa = g[k], g[k + 1], sg[k]
        for _ in range(44): m_ = (a + b) / 2; a, b = (m_, b) if side(m_, E, X) == sa else (a, m_)
        S = run(a, E, X); xe = min([S.t[-1]] + [t[0] for t in S.t_events if len(t)]); x = np.linspace(1e-4, xe * .92, 6000); F, G_ = S.sol(x); cut = np.argmin(F ** 2 + G_ ** 2) + 1; x, F, G_ = x[:cut], F[:cut], G_[:cut]; q = lambda y: float(np.trapezoid(y * x * x, x)); lh = 4 * np.pi * q(F ** 2 + G_ ** 2); cost = .5 * 4 * np.pi * q((F ** 2 - G_ ** 2) ** 2) / lh
        rows.append(dict(level=float(E), found=True, middle_value=float(a), pull=lh, cost=cost, total=float(E) + cost, rms_width=float(np.sqrt(q((F ** 2 + G_ ** 2) * x * x) / q(F ** 2 + G_ ** 2))), left_over_at_the_middle=1 - a * a))
    r["patterns"] = rows
if part == "join":                                                                # the four quarters together, against the medium and against positronium
    rows = sorted(sum([json.load(open(out.replace("join", f"wide_{i}")))["patterns"] for i in range(4)], []), key=lambda x: x["level"]); r["patterns"] = rows; ok = [x for x in rows if x["found"]]; held = [x for x in ok if x["total"] < 1]; pull = min(x["pull"] for x in (held or ok)); s = 1.5; c = 4 * s / 3; R0 = c * grain / lam; V1 = VOL / 2
    r.update(least_pull_at_all=min(x["pull"] for x in ok), least_pull_that_holds=pull if held else None, stiffness_ceiling_hops_a_voxel=V1 * R0 ** 2 / (pull * c ** 3), rest_energy_in_hops=R0)
    e = {}                                                                        # the sea's own part of the stiffness
    for sw in (1., 1.5, 3.):
        ks, w = crowded(40, .97); E_ = lambda M: -np.einsum("k,kn->", w, np.linalg.eigvalsh(matrix(hops(sw), M, ks))[:, 4:]) / 2; d = .1; e[str(sw)] = float((E_(4 + d) + E_(4 - d) - 2 * E_(4)) / d ** 2)
    r["seas_own_part_hops_a_voxel"] = e; psi = (al / 2) ** 3 / np.pi; r["positronium_lowest_level_moves_by_MHz"] = pull * psi * 510998.95 / 4.135667696e-15 / 1e6
if part == "wave":                                                               # Q139
    for s in (1., 1.5, 3.):
        h = hops(s); R = .1; W, U = np.linalg.eigh(matrix(h, 4 + R, np.zeros(3))[0]); u = U[:, 4:6]; rest = [np.linalg.eigvalsh(-(lambda t: t + t.conj().T)(u[:4].conj().T @ one_port(s, m) @ u[4:])).tolist() for m in range(4)]; n = np.array([.36, .48, .8]); k = 1e-3 * n; W, U = np.linalg.eigh(matrix(h, 4 + R, k)[0]); u = U[:, 4:6]; cur = [np.linalg.eigvalsh((lambda t: 1j * (t - t.conj().T))(u[:4].conj().T @ (one_port(s, m) * np.exp(1j * k @ E4[m])) @ u[4:])) for m in range(4)]
        r[str(s)] = dict(brought_in_at_rest_by_each_port=rest, current_over_momentum_along_port=[(c_ / (k @ E4[m])).tolist() for m, c_ in enumerate(cur)])
json.dump(r, open(out, "w"), indent=1); print(json.dumps(r)[:6000])
