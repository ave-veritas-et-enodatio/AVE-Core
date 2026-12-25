"""Second ways for Q850 to Q859. Each number is worked again with other means than the first time."""
import importlib.util, json, math, os, sys
import numpy as np
import st_growth as g, st_pairs as p, st_voxel as v
from scipy.optimize import brentq
from scipy.special import hyperu

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
load = lambda n: json.load(open(os.path.join(OUT, n + ".json")))
out, grown, voxel = {}, load("growth"), load("voxel")


def any_medium(seed, n=6, waves=40, gap=.3):
    """Q850: media made of chance numbers, alike under a swap of the arrow of time and nothing else. Do pairs of loads ring at twice the gap there too?"""
    r = np.random.default_rng(seed); T = np.kron(np.eye(n), 1j * p.S[1]); H = []
    for _ in range(waves):
        A = r.normal(size=(2 * n, 2 * n)) + 1j * r.normal(size=(2 * n, 2 * n)); A = A + A.conj().T
        A = (A + T @ A.conj() @ T.conj().T) / 2
        B = np.zeros((4 * n, 4 * n), complex); B[:2 * n, :2 * n] = A; B[2 * n:, 2 * n:] = -A.conj(); H.append(B)
    O = np.zeros((4 * n, 4 * n), complex); O[:2 * n, 2 * n:] = T; O[2 * n:, :2 * n] = T.conj().T
    lean, chi, first, edge = p.answer(np.array(H), O, gap)
    f = lambda q: 1 - gap / lean * chi(q)
    return brentq(f, 0, first * (1 - 1e-9), xtol=1e-14) / 2 / gap - 1


out["Q850: ten media of chance numbers, ripple over twice the gap, less 1, at the most"] = max(abs(any_medium(s)) for s in range(10))
k, s = .1, None                                                                          # the cone's part of the threshold law, from a sum over a ball instead of the whole zone
C = {n: p.small_gap(n, 48)["K, hops, from gaps of 0.15, 0.2 and 0.25"][0] for n in ("cubic", "four-port")}
out["Q850: K from a coarser sum"] = C

# growth: small fixed steps by hand, in the square of the scale, and the quark lane's own script
def by_hand(mu, n=4000, **kw):
    z = np.array(start := g.start(**kw), float); t, h = math.log(kw.get("mt", g.MT)), (math.log(mu) - math.log(kw.get("mt", g.MT))) / n
    f = lambda x: np.array(g.slope(0, x))
    for _ in range(n):
        a = f(z); b = f(z + h / 2 * a); c = f(z + h / 2 * b); d = f(z + h * c); z = z + h / 6 * (a + 2 * b + 2 * c + d)
    return z


spec = importlib.util.spec_from_file_location("ga_higgs", os.path.join(HERE, "..", "gather", "ga_higgs.py"))
sys.path.insert(0, os.path.join(HERE, "..", "gather")); there = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(there)
    other = {w: float(there.run(g.MT, g.MH, g.AS)(mu)[4]) for w, mu in g.SPACINGS.items()}
except Exception as e:                                                                    # their script may need its own folder's files
    other = repr(e)
out["Q853: self-push at the three spacings: first way, by hand, by the quark lane's script"] = {w: [grown[w]["self-push there"]["as measured"], float(by_hand(mu)[4]), other[w] if isinstance(other, dict) else other] for w, mu in g.SPACINGS.items()}


def heavy_by_hand(mu, push, n=20000):
    """Q854 again: one step deep, from a very large self-push, small fixed steps, the other strengths from their closed forms where there are any."""
    z = np.array(g.go(g.start(), g.MT, mu, 1)); z[4] = push
    t, end = math.log(mu), math.log(150.); h = (end - t) / n; f = lambda x: np.array(g.slope(0, x, 1)); path = []
    # the first steps are finer, since a large self-push falls fast
    marks = np.concatenate([t + h * np.linspace(0, 1, 2001)[:-1], t + h * np.arange(1, n + 1)])
    for a0, a1 in zip(marks[:-1], marks[1:]):
        q = a1 - a0; a = f(z); b = f(z + q / 2 * a); c = f(z + q / 2 * b); d = f(z + q * c); z = z + q / 6 * (a + 2 * b + 2 * c + d); path.append((math.exp(a1), z[4]))
    m, lam = np.array(path)[::-1].T
    return brentq(lambda x: 2 * np.interp(x, m, lam) * g.V ** 2 - x * x, 160, 260)


out["Q854: from a self-push of 200, by hand, one step deep"] = {w: heavy_by_hand(mu, 200.) for w, mu in g.SPACINGS.items()}
out["Q852: share if the strong push and all other growth were left out"] = {w: 6 / g.F * g.start()[3] * math.log(mu / g.MT) for w, mu in g.SPACINGS.items()}
mu = g.SPACINGS["5e-28 m"]                                                               # the measure must say "all of it" when the top quark's pull has no bound at the voxel's scale
z = g.go(g.start(), g.MT, mu, 1); row = {}
for y in (1., 10., 100.):
    s = g.solve_ivp(g.slope, (math.log(mu), math.log(245.)), [z[0], z[1], z[2], y, y], args=(1,), rtol=1e-10, atol=1e-13, dense_output=True, method="LSODA").sol
    t = np.linspace(math.log(245.), math.log(mu), 400001); row[y] = 1 - math.exp(-6 / g.F * float(np.trapezoid(s(t)[3], t)))
out["Q852: the same measure for pulls squared of 1, 10 and 100 at the voxel's scale"] = row


def block(n):
    """Q856 again: 2 n^3 plain stores joined as on the four-port net, all levels of the whole block at once."""
    idx = lambda i, j, l, s: 2 * ((i % n) * n * n + (j % n) * n + l % n) + s
    M = np.zeros((2 * n ** 3,) * 2)
    for i in range(n):
        for j in range(n):
            for l in range(n):
                for a, b, c in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)):
                    A, B = idx(i, j, l, 0), idx(i - a, j - b, l - c, 1); M[A, B] -= 1.5; M[B, A] -= 1.5
    w = np.linalg.eigvalsh(M + 6.0000001 * np.eye(len(M)))
    return float((1 / (2 * np.sqrt(w[1:]))).sum() / len(w) / v.OMEGA)


def zone_with_zero(n):
    q = (np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing="ij"), -1).reshape(-1, 3)) / n * 2 * math.pi
    f = np.abs(np.exp(1j * (q @ np.linalg.inv(v.PRIM).T) @ v.PORTS.T).sum(1)); w = np.sort(np.concatenate([1.5 * (4 - f), 1.5 * (4 + f)]) + 1e-7)[1:]
    return float((1 / (2 * np.sqrt(w))).sum() / 2 / n ** 3 / v.OMEGA)


out["Q856: trembling on a closed block of 2 x 8^3 voxels, all at once and by waves"] = [block(8), zone_with_zero(8)]


def blot(R):
    """Q856 again: the level held at nought on one voxel and at its full height beyond R contacts; the cost of the best shape between, in V^2 d Omega / hbar c."""
    from scipy.sparse import lil_matrix, csr_matrix
    from scipy.sparse.linalg import spsolve
    N = int(R / 1.1) + 3; r = np.arange(-N, N + 1); cells = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3)
    A = cells @ v.PRIM; B = A + v.PORTS[0]; pos = np.concatenate([A, B]); near = np.linalg.norm(pos, axis=1) < R
    num = {tuple(np.round(q * 1000).astype(int)): i for i, q in enumerate(pos[near])}; P = pos[near]; side = np.concatenate([np.ones(len(A)), -np.ones(len(B))])[near]
    rows, cols, vals, rhs = [], [], [], np.zeros(len(P)); bonds = []
    for i, (q, s) in enumerate(zip(P, side)):
        for d in v.PORTS * s:
            j = num.get(tuple(np.round((q + d) * 1000).astype(int)))
            if j is None:
                bonds.append((i, -1))
            elif s > 0:
                bonds.append((i, j))
    zero = num[(0, 0, 0)]; free = np.array([i for i in range(len(P)) if i != zero]); at = {i: a for a, i in enumerate(free)}
    L = {}
    for i, j in bonds:                                                                   # cost 1.5/2 (x_i - x_j)^2 a contact; the outside sits at 1
        for a, b in ((i, j), (j, i)):
            if a >= 0 and a != zero:
                L[(at[a], at[a])] = L.get((at[a], at[a]), 0) + 1
                if b == -1:
                    rhs[a] += 1
                elif b != zero:
                    L[(at[a], at[b])] = L.get((at[a], at[b]), 0) - 1
    ij = np.array(list(L)).T; x = spsolve(csr_matrix((list(L.values()), ij), shape=(len(free),) * 2), rhs[free])
    full = np.zeros(len(P) + 1); full[free] = x; full[-1] = 1.
    return .75 * sum((full[i] - full[j]) ** 2 for i, j in bonds)


one = 1 / (2 * voxel["answer at one voxel to a steady push there"]["endless net"]); held = {R: blot(R) for R in (8., 12.)}
out["Q856: blotting the level out at one voxel: from the waves, and shape by shape with the edge at 8 and 12 contacts, and drawn out to no edge"] = [one, held[8.], held[12.], 1 / (1 / held[12.] - (1 / held[8.] - 1 / held[12.]) / (1 / 8. - 1 / 12.) / 12.)]
r = np.linspace(0, 40, 400001); out["Q856: mean square of an average of width 1, over 1/(16 pi^2)"] = float(np.trapezoid(r * np.exp(-r * r), r) / (8 * math.pi ** 2) * 16 * math.pi ** 2)
RE, OWN = 3.8615926744e-13, v.HC / 125.13                                                 # the electron's own length and the ripple's


def noise(R):
    """The trembling left in an average of width R when the ripple's own weight is counted in, GeV: by the closed form and as a sum over the waves. Long before the electron's length it falls as 1/R^2 and no longer as 1/R."""
    x = (R / OWN) ** 2; e = np.logspace(-9, math.log10(60), 200001); f = e * np.exp(-e) / (e + x)       # e = (wave number times R) squared
    return v.HC / (4 * math.pi * OWN) * math.sqrt(hyperu(2, 2, x)), v.HC / (4 * math.pi * R) * math.sqrt(np.trapezoid(f, e))


one_way, other_way = noise(RE)
out["at the electron's own length"] = {"trembling, eV": [one_way * 1e9, other_way * 1e9], "level over it": v.V / one_way, "dB": 20 * math.log10(v.V / one_way), "trembling if the ripple had no weight, eV": v.HC / (4 * math.pi * RE) * 1e9}
out["width at which level and trembling are equal, with the ripple's weight, m"] = brentq(lambda R: noise(R)[0] - v.V, 1e-20, 1e-18, xtol=1e-26)
out["top quark that a coat without a self-push asks for, GeV: strong push 0.1180, 0.1171, 0.1189"] = {w: [brentq(lambda m: g.up(mu, mt=m, a3=a)[4], 165, 178, xtol=1e-6) for a in (.1180, .1171, .1189)] for w, mu in g.SPACINGS.items()}
out["self-push at the voxel for a ripple 15 GeV under and 15 GeV over the measured one"] = {w: [float(g.up(mu, mh=g.MH + q)[4]) for q in (-15, 15)] for w, mu in g.SPACINGS.items()}
first = voxel["a store with a quartic part"]
out["ripple for a store with a quartic part on each voxel 5e-28 m apart, GeV: quartic part, second unit over the first, self-push, ripple"] = [
    [float(q), 1 + first[q]["second unit over the first, less 1"], first[q]["self-push"], g.ripple_with_push(g.SPACINGS["5e-28 m"], first[q]["self-push"])] for q in ("0.01", "0.1", "1.0")]
out["second unit over the first, less 1, for a ripple 15 GeV over the measured one at 5e-28 m"] = first["0.001"]["second unit over the first, less 1"] / voxel["the same from the plain wave"]["0.001"] * out["self-push at the voxel for a ripple 15 GeV under and 15 GeV over the measured one"]["5e-28 m"][1]


def off(w, top, dtop):
    """How far a coat without a self-push misses the measured ripple, in uncertainties: top quark, strong push and 0.5 GeV for the way of working (my estimate), added in squares."""
    r = grown[w]["ripple without self-push there, GeV"]
    by_top, by_push = (r["top 172.85999999999999"] - r["top 172.28"]) / .58, (r["strong push 0.1171"] - r["strong push 0.1189"]) / 2
    at, spread = r["as measured"] + (top - g.MT) * by_top, math.sqrt((dtop * by_top) ** 2 + by_push ** 2 + .25)
    return [at, spread, (at - g.MH) / spread]


out["ripple of a coat without a self-push, its uncertainty, and how many of them it is off: top quark 172.57 +- 0.29, and 172.1 +- 0.6"] = {w: [off(w, 172.57, .29), off(w, 172.1, .6)] for w in g.SPACINGS}
out["ripple for a turn in four directions and for one unit and no second, 5e-28 m, one step deep, GeV"] = [g.ripple_with_push(g.SPACINGS["5e-28 m"], voxel[k]["self-push"], steps=1) for k in ("a turn in four directions", "one unit and no second")]
json.dump(out, open(os.path.join(OUT, "check.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
