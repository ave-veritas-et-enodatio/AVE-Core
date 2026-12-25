"""Second workings for the step on two electrons at once, each by another way than tw_two.py.

Usage: tw_check.py <folder with the outputs of tw_two.py>
  arrow       the arrow with a hidden dial, and two arrows set together, by drawing dials at random
  helium      the mean of one over the distance of helium's two electrons, by a small trial wave of Hylleraas' kind
  light       the four numbers are a real quaternion; the bound from the agreement of the answers along all lines; and a net in which the two kinds of voxel differ, where it has to fail
  mirror      Dirac's equation for the pair: the positron's arrow is the electron's seen in a mirror; and the figure for light that turns round
  strangers   the state of two electrons after they have pushed each other, written out, and judged by Wootters' and the Horodeckis' formulas
  block       two voxels of the closed block of four: from the exact state of voxels and seats, against the table of filled places
  rings       the mark left round a ring of six, from the seats' full states; and that the agreements of all rings through one contact add up to at most one
Everything is written to check.json. About a minute."""
import itertools, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tw_two as tw  # noqa: E402
from ok_voxel import Voxels, block, one_charge, patterns  # noqa: E402

rng = np.random.default_rng(11)


def lines(n):
    x = rng.normal(size=(n, 3))
    return x / np.linalg.norm(x, axis=1)[:, None]


def check_arrow():
    x = lines(4000000)
    x = x[rng.random(len(x)) < x[:, 2]]                                                              # more dials near the electron's own direction, none on the far half
    miss = max(abs((x @ [math.sin(a), 0, math.cos(a)] > 0).mean() - math.cos(a / 2) ** 2) for a in map(math.radians, (20, 60, 90, 120, 160)))
    y, at = lines(2000000), lambda d: np.array([math.sin(math.radians(d)), 0, math.cos(math.radians(d))])
    E = lambda a, b: (np.sign(y @ at(a)) * -np.sign(y @ at(b))).mean()
    return {"dials drawn": len(x), "largest miss": miss, "two arrows set together": abs(E(0, 45) + E(0, -45) + E(90, 45) - E(90, -45))}


def check_helium():
    """Trial wave: a sum of s^i t^j u^k exp(-a s), with s = r1 + r2, t = r1 - r2, u = r12. Energies by sums over a fine grid of the three distances."""
    from scipy.linalg import eigh
    from numpy.polynomial import laguerre, legendre
    a, best = 1.755, None
    s, ws = laguerre.laggauss(30)
    v, wv = legendre.leggauss(30)
    v, wv = (v + 1) / 2, wv / 2
    s, ws = s / (2 * a), ws / (2 * a)
    S, X, Y = np.meshgrid(s, v, v, indexing="ij")
    U, T = S * X, S * X * Y                                                                          # 0 < t < u < s
    W = ws[:, None, None] * wv[None, :, None] * wv[None, None, :] * S * U * U * (S * S - T * T)       # measure u (s^2 - t^2) ds dt du, with the steps of the grid; exp(-2 a s) is in ws
    powers = [(0, 0, 0), (0, 0, 1), (0, 2, 0), (1, 0, 0), (2, 0, 0), (0, 0, 2), (1, 0, 1), (0, 2, 1), (0, 0, 3), (2, 0, 1), (1, 0, 2), (0, 2, 2)]
    f, fs, ft, fu = [], [], [], []
    p = lambda x, n: x ** n if n >= 0 else 0 * x
    for i, j, k in powers:
        f.append(S ** i * T ** j * U ** k)
        fs.append((i * p(S, i - 1) - a * S ** i) * T ** j * U ** k)
        ft.append(j * S ** i * p(T, j - 1) * U ** k)
        fu.append(k * S ** i * T ** j * p(U, k - 1))
    n = len(f)
    N, H, R = np.zeros((n, n)), np.zeros((n, n)), np.zeros((n, n))
    r1r2 = (S * S - T * T) / 4
    for i, j in itertools.product(range(n), repeat=2):
        N[i, j] = (W * f[i] * f[j]).sum()
        R[i, j] = (W * f[i] * f[j] / U).sum()
        kinetic = fs[i] * fs[j] + ft[i] * ft[j] + fu[i] * fu[j]
        cross = (S * (U * U - T * T) * (fs[i] * fu[j] + fu[i] * fs[j]) + T * (S * S - U * U) * (ft[i] * fu[j] + fu[i] * ft[j])) / (U * (S * S - T * T))
        H[i, j] = (W * (kinetic + cross)).sum() - (W * 2 * S / r1r2 * f[i] * f[j]).sum() + R[i, j]
    w, c = eigh(H, N)
    c = c[:, 0]
    return {"level in units of 27.2 eV": float(w[0]), "published": -2.903724377, "mean of 1 over the distance": float(c @ R @ c / (c @ N @ c)), "used in tw_two.py": 0.945818}


def turned_pair(v):
    """A level that comes in twos: the second state is the first one mirrored through the middle of a contact and run backwards in time."""
    flip = np.kron([[0, 1], [1, 0]], np.kron(np.diag([1, -1]), np.array([[0, 1], [-1, 0]])))          # the two voxels change places, one pattern changes sign, the half unit is turned over
    x = v[:, 0]
    return np.column_stack([x, flip @ x.conj()]), flip


def check_light():
    miss = quaternion = 0
    least = 9
    for M in (3.9, 4.0, 4.2):
        for _ in range(300):
            k, e = rng.normal(size=3) * 2.5, lines(1)[0]
            H, dH = tw.levels(k, M)
            w, v = np.linalg.eigh(H)
            up, flip = turned_pair(v[:, 4:6])
            low, _ = turned_pair(v[:, 2:4])
            miss = max(miss, abs(flip @ H.conj() @ flip.T - H).max(), np.linalg.norm(H @ up - w[4] * up), np.linalg.norm(H @ low - w[2] * low))
            h = 1e-5
            push = (tw.levels(k + h * e, M)[0] - tw.levels(k - h * e, M)[0]) / (2 * h)                # by a small step in the wave number
            A = up.conj().T @ push @ low
            quaternion = max(quaternion, (abs(A[1, 1] - A[0, 0].conj()) + abs(A[1, 0] + A[0, 1].conj())) / np.linalg.norm(A))
            pair = (A / np.linalg.norm(A)).ravel()
            t = np.linalg.svd([[np.vdot(pair, np.kron(a, b) @ pair).real for b in tw.SIGMA] for a in tw.SIGMA], compute_uv=False)
            least = min(least, 2 * math.hypot(t[0], t[1]))
    unlike = []
    for _ in range(300):                                                                             # a store of 4.4 on the one kind of voxel and 3.6 on the other: no mirror
        k, e = rng.normal(size=3) * 2.5, lines(1)[0]
        H, dH = tw.levels(k, 4.0)
        H = H + 0.4 * np.diag(np.concatenate([tw.STORE, -tw.STORE]))
        w, v = np.linalg.eigh(H)
        A = v[:, 4:6].conj().T @ np.tensordot(e, dH, 1) @ v[:, 2:4]
        unlike.append(tw.how_linked(A))
    return {"mirror and time run backwards leave the net as it is, farthest": miss, "farthest from a real quaternion": quaternion, "least bound over all lines": least, "with unlike voxels, least and middle": [min(unlike), float(np.median(unlike))]}


def check_mirror():
    """A push along w lifts a pair out of the filled levels of Dirac's equation. Each half unit is read by one who flies along with its electron or positron."""
    s, one, none = tw.SIGMA, np.eye(2), np.zeros((2, 2))
    alpha, beta = [np.block([[none, x], [x, none]]) for x in s], np.block([[one, none], [none, -one]])
    turn = np.array([[0, 1], [-1, 0]])
    straight = round_ = push = 0
    for _ in range(400):
        p, e, f = rng.normal(size=3) * 10 ** rng.uniform(-2, 2), *lines(2)
        E = math.sqrt(1 + p @ p)
        boost = ((E + 1) * np.eye(4) + sum(a * b for a, b in zip(alpha, p)) @ beta) / math.sqrt(2 * E * (E + 1))
        up, low = boost[:, :2], boost[:, 2:]                                                         # the electron's two states, and the two that are filled at the same wave number
        H = sum(a * b for a, b in zip(alpha, p)) + beta
        push = max(push, abs(H @ up - E * up).max() / E, abs(H @ low + E * low).max() / E)
        pair = lambda e: up.conj().T @ sum(a * b for a, b in zip(alpha, e)) @ low @ turn             # a missing electron is a positron with its half unit turned over
        along = p / np.linalg.norm(p)
        A = pair(e)
        w = e - (1 - 1 / E) * (e @ along) * along
        w /= np.linalg.norm(w)
        psi = (A / np.linalg.norm(A)).ravel()
        table = np.array([[np.vdot(psi, np.kron(a, b) @ psi).real for b in s] for a in s])
        straight = max(straight, abs(table - (np.eye(3) - 2 * np.outer(w, w))).max())                 # what the answers have in common is a mirror across w
        g = np.cross(e, f)
        g /= np.linalg.norm(g)
        x = p @ p / E ** 2 * (1 - (np.cross(e, g) @ along) ** 2)                                     # light that runs along e x g and turns round
        round_ = max(round_, abs(tw.how_linked(pair(e + 1j * g)) - x / (2 - x)))
    return {"levels": push, "swinging: farthest from a mirror": straight, "turning: farthest from x/(2-x)": round_}


def judge(rho):
    """How far linked, by Wootters' formula, and the largest S, by the Horodeckis'."""
    y = np.kron(tw.SIGMA[1], tw.SIGMA[1])
    w = np.sort(np.sqrt(np.clip(np.linalg.eigvals(rho @ y @ rho.conj() @ y).real, 0, None)))[::-1]
    t = np.linalg.svd([[np.trace(rho @ np.kron(a, b)).real for b in tw.SIGMA] for a in tw.SIGMA], compute_uv=False)
    return max(0, w[0] - w[1] - w[2] - w[3]), 2 * math.hypot(t[0], t[1])


def check_strangers():
    """Each of the four ways to start with, up or down on either side; the two electrons may come out straight or swapped, and a swap counts minus."""
    worst = 0
    swap = np.eye(4)[[0, 2, 1, 3]]
    for energy, degrees in itertools.product((1e4, 10, 1), (40, 60, 75, 85, 90, 100, 130)):
        g, a = 1 + energy / tw.ELECTRON, math.radians(degrees)
        eta = tw.ALPHA / math.sqrt(1 - 1 / g ** 2)
        amplitude = lambda x: np.exp(-1j * eta * math.log(math.sin(x / 2) ** 2)) / math.sin(x / 2) ** 2
        out = amplitude(a) * np.eye(4) - amplitude(math.pi - a) * swap
        rho = out @ out.conj().T
        rho /= np.trace(rho).real
        C, S = judge(rho)
        p = tw.shares(a, eta)
        p = p[0] / (p[0] + 3 * p[1])
        worst = max(worst, abs(C - max(0, 2 * p - 1)), abs(S - abs(tw.bound_at(a, eta))))
    return {"farthest from tw_two.py": worst}


def check_block():
    contacts = block(4)
    v = Voxels(contacts, [0.5] * 4, 8)
    level = v.lowest()
    x = v.found.reshape(v.shape)
    every = np.arange(1 << 16)
    states = every[np.array([bin(i).count("1") for i in every]) == 8]
    number = {int(s): i for i, s in enumerate(states)}
    y = rng.normal(size=v.shape) + 1j * rng.normal(size=v.shape)                                     # any state, not the lowest: going round a ring and then letting the charges hop is the same as the other way about
    hop = lambda z: v.apply(z.ravel()).reshape(v.shape)
    kept = max(np.linalg.norm(hop(tw.goes_round(v, y, ring)) - tw.goes_round(v, hop(y), ring)) / np.linalg.norm(hop(y)) for ring in tw.rings_of(contacts))
    mine = np.array([sum((i >> p & 1) << (3 - p) for p in range(4)) for i in range(16)])             # tw_two.py writes the first place as the highest digit
    best = min((np.linalg.eigvalsh(one_charge(contacts, 4, u))[:8].sum(), i) for i, u in enumerate(patterns(contacts, 4)))
    u = list(patterns(contacts, 4))[best[1]]
    e, y = np.linalg.eigh(one_charge(contacts, 4, u))
    table = y[:, :8] @ y[:, :8].conj().T
    worst, odd = 0, []
    for a, b in itertools.combinations(range(4), 2):
        rho = np.zeros((256, 256), complex)
        rest = [w for w in range(4) if w not in (a, b)]
        for c, d in itertools.product(range(16), repeat=2):
            rows, ids = [], []
            for i, j in itertools.product(range(16), repeat=2):
                s = i << 4 * a | j << 4 * b | c << 4 * rest[0] | d << 4 * rest[1]
                if s in number:
                    rows.append(number[s])
                    ids.append(16 * mine[i] + mine[j])
            if rows:
                part = x[rows]
                rho[np.ix_(ids, ids)] += part @ part.conj().T
        n = np.repeat(tw.COUNT, 16), np.tile(tw.COUNT, 16)
        rho = np.where((n[0][:, None] == n[0][None]) & (n[1][:, None] == n[1][None]), rho, 0)
        places = [4 * a + p for p in range(4)] + [4 * b + p for p in range(4)]
        same = tw.state(table[np.ix_(places, places)])
        worst = max(worst, abs(rho - same).max())
        odd.append(float(tw.flipped(rho)[0]))
    return {"level, voxels and seats": level, "level, from filled places": float(best[0]), "largest difference of any entry, all six pairs of voxels": worst, "least level when flipped, by pair": odd, "every ring keeps its sign for good, farthest": kept}


def check_rings():
    rings = tw.six_rings(2)
    worst = 0
    ports = [(0, 0, 1), (1, 1, 2), (0, 2, 0), (1, 0, 1), (0, 1, 2), (1, 2, 0)]                       # one ring of six: kind of voxel, port in, port out
    for _ in range(200):
        seats = rng.normal(size=(6, 2)) + 1j * rng.normal(size=(6, 2))
        seats /= np.linalg.norm(seats, axis=1)[:, None]
        whole, gone, odd = np.ones(1), np.ones(1), rng.random(6) < 0.5                               # each voxel may hold an odd or an even count
        for x, (kind, a, b), o in zip(seats, ports, odd):
            whole, gone = np.kron(whole, x), np.kron(gone, tw.goes_through(kind, a, b, o) @ x)
        n = [[np.vdot(x, s @ x).real for s in tw.SIGMA] for x in seats]
        worst = max(worst, abs(abs(np.vdot(whole, gone)) - math.prod(abs(m[tw.about(kind, a, b, o)]) for m, (kind, a, b), o in zip(n, ports, odd))))
    names = {tuple(tw.about(kind, 0, b, o) for b in (1, 2, 3)) for kind in (0, 1) for o in (False, True)}
    assert all(sorted(x) == [0, 1, 2] for x in names)                                                # three axes for the three ways to join four ports two by two, for either count
    e = np.vstack([np.zeros(3, int), np.eye(3, dtype=int)])
    L, most, mean = 3, 0, 0
    number = lambda kind, cell: 2 * int(np.ravel_multi_index(np.mod(cell, L), (L, L, L))) + kind
    through, all_rings = {}, {}
    for cell in itertools.product(range(L), repeat=3):
        for i, j, k in itertools.permutations(range(4), 3):
            r = np.array(cell)
            ring = [(0, r, k, i), (1, r + e[i], i, j), (0, r + e[i] - e[j], j, k), (1, r + e[i] - e[j] + e[k], k, i), (0, r - e[j] + e[k], i, j), (1, r + e[k], j, k)]
            named = [(number(kind, c), tw.about(kind, a, b)) for kind, c, a, b in ring]
            all_rings[tuple(sorted(named))] = named
            for kind, c, a, b in ring:
                through.setdefault((number(0, c if kind == 0 else c - e[b]), b), {})[tuple(sorted(named))] = named
    for spread in (1, 3, 9):
        for _ in range(20):
            n = rng.normal(size=(2 * L ** 3, 3)) ** spread
            n = abs(n) / np.linalg.norm(n, axis=1)[:, None]
            value = {name: math.prod(n[v, m] for v, m in ring) for name, ring in all_rings.items()}
            most = max(most, max(sum(value[name] for name in some) for some in through.values()))
            mean = max(mean, np.mean(list(value.values())))
    some, pushed = np.array(list(next(iter(through.values())).values())), 0
    for _ in range(300):                                                                             # push that sum up as far as it goes
        x = rng.normal(size=(2 * L ** 3, 3))
        n, value = tw.improve(some, x / np.linalg.norm(x, axis=1)[:, None])
        pushed = max(pushed, value * len(some))
    return {"product of the six against the full states, farthest": worst, "rings through one contact": sorted({len(s) for s in through.values()}), "largest sum over the rings through one contact, drawn at random": most,
            "the same, pushed up as far as it goes": pushed, "largest average met at random": mean}


if __name__ == "__main__":
    folder, out = sys.argv[1], {}
    for name in ("arrow", "helium", "light", "mirror", "strangers", "block", "rings"):
        out[name] = globals()["check_" + name]()
        print(name, json.dumps(out[name]), flush=True)
    with open(os.path.join(folder, "check.json"), "w") as f:
        json.dump(out, f, indent=1)
