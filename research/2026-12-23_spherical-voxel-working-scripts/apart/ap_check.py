"""Second workings of Q754 to Q762, each by another way than the first.
Usage: ap_check.py"""
import itertools, json, math, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

start = time.time(); r = {}
S = {n: json.load(open(n + ".json")) for n in ("sum", "nets", "measured", "list", "price")}
HBARC = .1973269804                                                                                        # GeV fm
MW, MZ, ME, MPI, MT = 80.3625, 91.1879, .51099895e-3, .13957039, 172.52
C2 = (MW / MZ) ** 2; S2 = 1 - C2
LEFT = {"neutrino": (-.5, .5), "electron": (-.5, -.5), "up quark": (1 / 6, .5), "down quark": (1 / 6, -.5)}

# ---- Q754: in space. Volts of light and of the Z round a left half, as a right half feels them, against volts on the first net from a point and a cloud, the cloud laid down shell by shell ----
def volts_books(share, label, x):
    """Over e^2/(4 pi) and the first net's own strength 1/cos^2; x = distance in reaches of the cloud."""
    q = share + label; z = MZ / MW
    return C2 * q / x - (label - q * S2) * math.exp(-z * x) / x                                             # the right half of an electron holds -1 of the first net's kind: the sign is taken out


def first_net(x):
    """Volts at x from one unit on a point, felt by the first net alone: light's part and the Z's."""
    return (C2 + S2 * math.exp(-MZ / MW * x)) / x


def from_shells(share, label, x, n=4000):
    """Point plus cloud: each thin shell of the cloud lies evenly round the point, and its volts at x are the mean of the first net's volts over the shell."""
    t, w = np.polynomial.legendre.leggauss(60); z = MZ / MW
    edges = np.concatenate([np.linspace(0, x, 41), x + np.geomspace(1e-3, 45, 60)]); total = share * first_net(x)
    for a, b in zip(edges[:-1], edges[1:]):
        R = .5 * (b - a) * t + .5 * (a + b); lo, hi = np.minimum(R, x), np.maximum(R, x)
        mean = C2 / hi + S2 * np.exp(-z * hi) / hi * np.sinh(z * lo) / (z * lo)
        total += label * float((.5 * (b - a) * w * R * np.exp(-R) * mean).sum())
    return total


r["Q754"] = {k: max(abs(from_shells(y, t, x) / volts_books(y, t, x) - 1) for x in (.02, .1, .3, 1., 2., 5., 12.) if abs(volts_books(y, t, x)) > 1e-9) for k, (y, t) in LEFT.items()}

# ---- Q755: one length only. The second net as a leaky line in the round, its current followed outward step by step instead of solved in waves ----
def leaky(reach):
    """Current still in the second net at distance R, for one unit fed in: volts v and current c, c' = - R^2 v / reach^2, v' = -c / R^2, no volts far out."""
    f = lambda R, y: [-y[1] / R ** 2, -R * R * y[0] / reach ** 2]; far = 30 * reach; a = reach / 1000
    end = solve_ivp(f, (far, a), [math.exp(-far / reach) / far, (1 + far / reach) * math.exp(-far / reach)], rtol=1e-11, atol=1e-30, dense_output=True)
    unit = end.y[1, -1] * 1.; return lambda R: 1 - end.sol(R)[1] / unit


got = leaky(20.); r["Q755"] = {"within one reach, by following the current": float(got(20.)), "on the net": S["nets"]["20 contacts"]["within one reach: net and law"][0], "largest difference from the law": max(abs(float(got(R)) - (1 - (1 + R / 20) * math.exp(-R / 20))) for R in np.linspace(1, 200, 80))}

# ---- Q755, uneven nets again, larger, settled step by step (conjugate gradients) instead of solved outright: far out, all round ----
def far_out(n=41, seed=7, spread=10.):
    rng = np.random.default_rng(seed); shape = (n, n, n); face = lambda a: tuple(n - 1 if i == a else n for i in range(3))
    g1, g2 = ([spread ** rng.random(face(a)) for a in range(3)] for _ in range(2)); tie = spread ** rng.random(shape); inner = np.zeros(shape); inner[1:-1, 1:-1, 1:-1] = 1
    def run(g, v):
        out = np.zeros(shape)
        for a in range(3):
            c = g[a] * np.diff(v, axis=a); lo, hi = [slice(None)] * 3, [slice(None)] * 3; lo[a], hi[a] = slice(0, -1), slice(1, None); out[tuple(lo)] -= c; out[tuple(hi)] += c
        return out
    def leave(v): x, y = v; return np.stack([inner * (run(g1, inner * x) + tie * (inner * x - y)) + (1 - inner) * x, run(g2, y) + tie * (y - inner * x)])
    def settle(i1, i2):
        s = np.zeros((2,) + shape); s[0][n // 2, n // 2, n // 2], s[1][n // 2, n // 2, n // 2] = i1, i2; x = np.zeros_like(s); res = s.copy(); p = res.copy(); rr = (res * res).sum()
        for _ in range(4000):
            q = leave(p); al = rr / (p * q).sum(); x += al * p; res -= al * q; new = (res * res).sum()
            if new < 1e-22: break
            p = res + new / rr * p; rr = new
        return x[0]
    a, b = settle(.5, .5), settle(1., 0.); d = np.sqrt(((np.indices(shape) - n // 2) ** 2).sum(0)); out = {}
    for lo, hi in ((0, .5), (2, 3), (5, 6), (10, 11), (15, 16)):
        w = (d >= lo) & (d < hi); q = a[w] / b[w]; out["%g to %g contacts" % (lo, hi)] = [float(a[w].sum() / b[w].sum()), float(q.min()), float(q.max())]
    return out


r["Q755, uneven nets, 41 voxels a side: volts of a half into each net over those of a whole into the first; all round, least, most"] = far_out()

# ---- Q756, Q757: spinors and gamma matrices, summed over all hands and angles, with the usual couplings to the Z ----
I2, Z2 = np.eye(2), np.zeros((2, 2)); PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
GAMMA = [np.block([[Z2, I2], [I2, Z2]]).astype(complex)] + [np.block([[Z2, s], [-s, Z2]]) for s in PAULI]; G5 = np.diag([-1, -1, 1, 1]).astype(complex); METRIC = np.diag([1., -1, -1, -1])
slash = lambda p: sum(METRIC[m, m] * p[m] * GAMMA[m] for m in range(4))


def spread(kind, E, light_alone=False, mix=.2315, wide=2.4955):
    """Rate at each angle for electron + positron into a pair, from traces; no hand is picked out."""
    label, q = {"lepton": (-.5, -1.), "up": (.5, 2 / 3), "down": (-.5, -1 / 3)}[kind]; s = E * E; z = 0 if light_alone else s / complex(s - MZ ** 2, s / MZ * wide) / (4 * mix * (1 - mix))
    v = lambda t, c: 2 * (t / 1 - 2 * c * mix) * .5; a = lambda t: t                                         # half of the usual g_V and g_A times two
    ge = [q * -1. * g for g in GAMMA]; tables = [(GAMMA, GAMMA, complex(-q)), ([g @ (v(-.5, -1.) * np.eye(4) - a(-.5) * G5) for g in GAMMA], [g @ (v(label, q) * np.eye(4) - a(label) * G5) for g in GAMMA], z)]
    t, w = np.polynomial.legendre.leggauss(6); out = []
    p, pb = E / 2 * np.array([1, 0, 0, 1.]), E / 2 * np.array([1, 0, 0, -1.]); bar = lambda m: GAMMA[0] @ m.conj().T @ GAMMA[0]
    for c in t:
        k, kb = E / 2 * np.array([1, math.sqrt(1 - c * c), 0, c]), E / 2 * np.array([1, -math.sqrt(1 - c * c), 0, -c]); total = 0
        for (A, B, x), (C, D, y) in itertools.product(tables, repeat=2):
            lepton = np.array([[np.trace(slash(pb) @ A[m] @ slash(p) @ bar(C[n])) for n in range(4)] for m in range(4)]); other = np.array([[np.trace(slash(k) @ B[m] @ slash(kb) @ bar(D[n])) for n in range(4)] for m in range(4)])
            total += x * np.conj(y) * np.einsum("mn,ma,nb,ab->", lepton, METRIC, METRIC, other)
        out.append(total.real / s ** 2)
    out = np.array(out); return t, w, out


def rate_and_lean(kind, E, **more):
    t, w, out = spread(kind, E, **more); fit = np.polynomial.polynomial.polyfit(t, out, 2)                  # a + b c + d c^2, exact
    return float((w * out).sum()), float(fit[1] / (2 * (fit[0] + fit[2] / 3)))


unlike = lambda A: math.sqrt((1 - 4 * A / 3) / (1 + 4 * A / 3)); m = S["measured"]; strong = lambda E: 1 + 1 / (1 / .1180 + 23 / (6 * math.pi) * math.log(E / MZ)) / math.pi
by = {}
for E in m["by the count"]:
    mu, A = rate_and_lean("lepton", float(E)); had = 3 * (2 * rate_and_lean("up", float(E))[0] + 3 * rate_and_lean("down", float(E))[0]) / mu * strong(float(E)); by[E] = [A, unlike(A), had]
r["Q756"] = {"largest difference in the lean": max(abs(by[E][0] - m["by the count"][E]["lean"]) for E in by), "in the ratio": max(abs(by[E][1] - m["by the count"][E]["unlike over like"]) for E in by)}
r["Q757"] = {"largest difference in hadrons over muon pairs": max(abs(by[E][2] - m["by the count"][E]["hadrons over muon pairs"]) for E in by),
             "largest difference from the standard theory's own rates": max(abs(by[E][2] / m["Q757"]["the standard theory's own rates, hadrons over muons"][E] - 1) for E in by),
             "whole thirds on points, light alone": 3 * (2 * rate_and_lean("up", 200., light_alone=True)[0] + 3 * rate_and_lean("down", 200., light_alone=True)[0]) / rate_and_lean("lepton", 200., light_alone=True)[0] * strong(200.)}

# ---- Q758: slow neutrinos and the right half of an electron as a push between spread charges: what stands between a point and its opposite cloud acts as a push at a point ----
reach = HBARC / MW; push = lambda q: 4 * math.pi / 137.035999 * q * reach ** 2 / HBARC ** 2                 # e^2 times the charge on the point times the square of the reach, GeV^-2: volts summed over space
want = 2 * math.sqrt(2) * 1.1663788e-5 * .231; q = brentq(lambda q: push(q) - want, 0, 2)
R = np.linspace(1e-4, 40, 400001); left_inside = (1 + R) * np.exp(-R)                                        # what a neutrino shows within R, over its point's charge
volts = np.array([np.trapezoid(left_inside[i:] / R[i:] ** 2, R[i:]) for i in range(0, len(R), 4000)]); summed = float(np.trapezoid(left_inside * R / 3, R))       # integral of R^2 volts = integral of R^3/3 times the field
r["Q758"] = {"on the point, units": q, "volts summed over space, over charge times reach squared": summed, "first way": m["Q758"]["all experiments"]["from the muon's life, light's strength far out"][0]}

# ---- Q759: all states of two on a cube of eight voxels, with labels. A swap turns alike ones into the same state ----
cube = np.array(list(itertools.product((0, 1), repeat=3))); n = 16                                          # eight places times two labels
even = np.ones(8) / math.sqrt(8); once = [(1 - 2 * cube[:, a]) / math.sqrt(8) for a in range(3)]            # at rest, and the three slowest waves across
none_left = np.array([[0, 1], [-1, 0]]) / math.sqrt(2)                                                      # up-down less down-up
def states(alike):
    kept = {"at rest": 0, "once round": 0}
    for name, orbits in (("at rest", [np.outer(even, even)]), ("once round", [(np.outer(even, o) - np.outer(o, even)) / math.sqrt(2) for o in once])):
        for o in orbits:
            psi = np.einsum("xy,ab->xayb", o, none_left).reshape(n, n); psi = (psi + psi.T) / 2 if alike else psi; kept[name] += int(np.linalg.norm(psi) > 1e-9)
    return kept
two, hole = states(True), states(False)
r["Q759"] = {"two alike": two, "an end and a hole": hole, "states without a twist": 2 * sum(two.values()) + sum(hole.values())}

# ---- Q760: least energy of a unit of charge spread over electrons and pions, as the density grows ----
def pions(n):
    """Share of the charge on pions at least energy, electrons as free waves, neutrinos gone; n per fm^3."""
    x = np.linspace(0, 1, 20001); k = np.cbrt(3 * math.pi ** 2 * n * x) * HBARC; y = k / ME; root = np.sqrt(1 + y * y)
    e = ME ** 4 / (8 * math.pi ** 2) * (y * root * (2 * y * y + 1) - np.arcsinh(y)) / HBARC ** 3 + n * (1 - x) * MPI; return 1 - x[e.argmin()]
lo, hi = .005, .05
for _ in range(40):
    mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if pions(mid) < 1e-9 else (lo, mid)
r["Q760"] = {"density where pions come in, per fm^3": hi, "first way": S["price"]["Q760"]["electrons per fm^3 and per m^3 where their last level reaches a pion's weight"][0]}

# ---- Q761: a top quark at rest into a light quark and a W, with spinors and the W's three ways to swing ----
def top():
    P = (MT ** 2 - MW ** 2) / (2 * MT); w = np.array([MT - P, 0, 0, P]); b = np.array([P, 0, 0, -P]); swings = {"across, one way": np.array([0, 1, 1j, 0]) / math.sqrt(2), "across, the other way": np.array([0, 1, -1j, 0]) / math.sqrt(2), "along": np.array([P, 0, 0, MT - P]) / MW}
    left = (np.eye(4) - G5) / 2; t = slash(np.array([MT, 0, 0, 0.])) + MT * np.eye(4); bar = lambda m: GAMMA[0] @ m.conj().T @ GAMMA[0]; out = {}
    for k, e in swings.items():
        v = sum(METRIC[m, m] * np.conj(e[m]) * GAMMA[m] for m in range(4)) @ left; out[k] = np.trace(slash(b) @ v @ t @ bar(v)).real
    return out
o = top(); r["Q761"] = {"along, share": o["along"] / sum(o.values()), "across, the two ways": [o[k] / sum(o.values()) for k in o if k != "along"], "first way": S["price"]["Q761"]["coat's share of the W's, by the count"]}

# ---- Q762: the strengths run again from their measured values, second order, whole families, both hands alike above ----
B1 = np.array([41 / 10, -19 / 6, -7]); B2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
a0 = np.array([5 / 3 * (1 / 127.951) / (1 - .23122), (1 / 127.951) / .23122, .1180])
run = solve_ivp(lambda t, a: a * a / (2 * math.pi) * (B1 + B2 @ a / (4 * math.pi)), (0, 40), a0, rtol=1e-10, atol=1e-14, dense_output=True)
inv = lambda t: 1 / run.sol(t); gap = lambda t: 5 / 3 * inv(t)[0] - inv(t)[1] - 2 / 3 * inv(t)[2]            # share line = right label + two thirds of the strands
t = brentq(gap, 20, 33); r["Q762"] = {"scale, GeV": 91.1876 * math.exp(t), "label": float(inv(t)[1]), "strands": float(2 / 3 * inv(t)[2]), "sum": float(2 * inv(t)[1] + 2 / 3 * inv(t)[2]), "light": float(5 / 3 * inv(t)[0] + inv(t)[1]), "first way": S["price"]["Q762"]["scale, GeV"]}
r["seconds"] = round(time.time() - start, 1); json.dump(r, open("check.json", "w"), indent=1); print(json.dumps(r, indent=1))
