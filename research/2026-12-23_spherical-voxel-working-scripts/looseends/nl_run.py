"""Is there a line that neutrons and neutrinos end as well? The strands' lines, counted odd or even, in place of light's line of section 9CL.

Usage: nl_run.py <command> [arguments] <folder for the output>
  count                  line ends on the four strands against half or whole spin, for the fourteen particles of section 9CA and for quarks and carriers (Q1808)
  even                   for which N phases that know the lines only up to N can make two crossings count opposite (Q1809)
  upto <N> <seed> [count]   one voxel with its four neighbors and ten charges: the best phases that know the lines only up to N, going downhill from random ones (Q1809). With the word count the
                         phases also know how many charges sit on the voxel (added after)
  pairs <P> <seed> [x]   the same voxel with pairs let go and taken in on all five voxels with the strength P, and phases that know only odd or even (Q1810). x: every place costs so much
                         more, which takes the vacuum off its balance (added after)
  pairlevels <P>         ends that exclude, with the same pairs: the best phases of the four contacts, and the level without any rule (reference for Q1810)
  quarter                what it costs if a crossing under the rule does not count a quarter of a turn besides, with pairs of 1.5 hops (added after)
  kinds <W> <light> <cost>   a cage of ten voxels with electrons, neutrinos and W's, light's lines and the second line (Q1811). W: how strongly an electron turns into a neutrino and a W.
                         light: the most lines of light on a contact. cost: what a W costs at rest
  coat <K2> [cost]       the same cage with a coat of single ends in step: which lone end lies lower, one that reads the lines or one that does not (Q1812). cost: what a single end of the
                         coat costs on a voxel (added after)
Energies are in plain hops. The voxel, the lines and the cage are those of fl_run.py (section 9CL)."""
import fractions, itertools, math, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.optimize import brentq, minimize
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.environ.get("AVE_SCRIPTS", os.path.join(HERE, ".."))
sys.path[:0] = [os.path.join(S, x) for x in ("fieldlines", "halfunit", "onekind", "notch")]
from fl_run import CAGE, RINGS, Cage, Star, descend, signs_at, strengths  # noqa: E402
from hu_run import BALANCE, STAR, SWAP  # noqa: E402
from ok_voxel import STORE, crossing, save, star_excluding  # noqa: E402


# ---------------------------------------------------------------- the count

def run_count(folder):
    """Line ends by strand and label. A quark is an end on one of three strands, an electron or a neutrino an end on the fourth. An antiparticle ends a line that runs the other way. Charge: a sixth on
    each of the three, minus a half on the fourth, and a half more or less for the label."""
    F = fractions.Fraction
    def of(up=0, down=0, neutrino=0, electron=0, labels=0):                                         # ends, less those of antiparticles; labels: how many whole steps of the label are carried without an end
        ends = up + down + neutrino + electron
        charge = F(up + down, 6) - F(neutrino + electron, 2) + F(up + neutrino - down - electron, 2) + labels
        assert charge.denominator == 1 or ends % 3
        return ends, charge
    nucleus = lambda Z, A: of(up=2 * Z + (A - Z), down=Z + 2 * (A - Z))
    # name: (ends and charge, twice the spin as measured)
    fourteen = {"photon": (of(), 2), "electron": (of(electron=1), 1), "muon": (of(electron=1), 1), "neutrinos": (of(neutrino=1), 1), "W": (of(labels=1), 2), "Z": (of(), 2), "Higgs": (of(), 0),
                "pions": (of(up=1, down=-1), 0), "proton": (nucleus(1, 1), 1), "neutron": (nucleus(0, 1), 1), "deuterium nucleus": (nucleus(1, 2), 2), "helium-3 nucleus": (nucleus(2, 3), 1),
                "helium-4 nucleus": (nucleus(2, 4), 0), "neutral pion": (of(), 0)}
    more = {"up quark": (of(up=1), 1), "down quark": (of(down=1), 1), "gluon": (of(), 2)}
    # atoms used in interferometers: whether a whole neutral atom ends an odd number of lines
    atoms = {"cesium-133": (55, 133), "rubidium-85": (37, 85), "rubidium-87": (37, 87), "strontium-88": (38, 88), "strontium-87": (38, 87), "ytterbium-171": (70, 171), "potassium-39": (19, 39), "potassium-40": (19, 40),
             "lithium-6": (3, 6), "lithium-7": (3, 7), "helium-3": (2, 3), "helium-4": (2, 4), "hydrogen": (1, 1)}
    out = {"fourteen": {}, "more": {}, "atoms": {}}
    for part, table in (("fourteen", fourteen), ("more", more)):
        for name, ((ends, charge), spin) in table.items():
            out[part][name] = {"line ends": ends, "charge": str(charge), "half spin": bool(spin % 2), "odd or even fits": ends % 2 == spin % 2, "charge odd or even fits": charge.denominator == 1 and charge % 2 == spin % 2}
    for name, (Z, A) in atoms.items():
        ends, charge = of(up=2 * Z + A - Z, down=Z + 2 * (A - Z), electron=Z)
        assert charge == 0
        out["atoms"][name] = {"line ends": ends, "odd": bool(ends % 2), "neutrons": A - Z}
        assert ends % 2 == (A - Z) % 2
    out["all fit by line ends"] = all(x["odd or even fits"] for p in ("fourteen", "more") for x in out[p].values())
    out["do not fit by charge, of the fourteen"] = [n for n, x in out["fourteen"].items() if not x["charge odd or even fits"]]
    save(folder, "count", out)


def run_even(folder):
    """Phases as fractions of a turn with the denominator 2N^2: x_1(n + e_2) + x_2(n) - x_2(n + e_1) - x_1(n) = 1/2 for all n, up to whole turns. The left sides add up to nought, so their right sides have to add up to
    a whole number. For even N the rule itself is a way."""
    out = {}
    for N in range(1, 13):
        n = list(itertools.product(range(N), repeat=2))
        number = {x: i for i, x in enumerate(n)}
        M = np.zeros((N * N, 2 * N * N), int)
        for i, (a, b) in enumerate(n):
            for column, s in ((number[a, (b + 1) % N], 1), (number[a, b], -1), (N * N + number[a, b], 1), (N * N + number[(a + 1) % N, b], -1)):
                M[i, column] += s
        assert (M.sum(0) == 0).all()
        whole = N * N % 2 == 0
        rule = np.array([0] * (N * N) + [a % 2 for a, b in n]) / 2                                   # the crossing by the second port counts minus if the line at the first is odd in number
        far = abs((M @ rule - 0.5 + 0.5) % 1 - 0.5).max()
        if whole:
            assert far < 1e-12
        # the most that can be reached: all ways alike, as near to half a turn as a whole number of turns in all allows
        near = min((abs(k / N ** 2 - 0.5), k) for k in range(N * N + 1))
        out[str(N)] = {"possible": bool(whole), "nearest, in degrees, if all ways are alike": 360 * near[1] / N ** 2, "ways that can be right at once": N * N if whole else N * N - 1}
    save(folder, "even", out)


# ---------------------------------------------------------------- one voxel with its four neighbors

class UpTo(Star):
    """The voxel of section 9CL whose phases know the lines at its ports only up to N at a time, and with `count` the number of charges on it besides."""

    def __init__(self, N, n=10, count=False):
        super().__init__("full", n)
        self.base, self.labels = N, N ** 4 * (5 if count else 1)
        self.name = sum((self.lines[j] % N).astype(np.int64) * N ** j for j in range(4))
        if count:
            self.name = self.name + N ** 4 * (n - (2 - self.lines).sum(0)).astype(np.int64)
        self.up = [(A, amp, self.name[f], to, f, B, place) for A, amp, _, to, f, B, place in self.up]


def run_upto(N, seed, *rest):
    folder, count = rest[-1], len(rest) > 1
    star = UpTo(int(N), count=count)
    phase, e, x, way = descend(star, np.random.default_rng(1809000 + int(seed)))
    base = star_excluding(s=SWAP, n=10)
    p = np.bincount(star.name, abs(x) ** 2, star.labels)
    out = {"lines known up to": int(N), "the number of charges on the voxel known": count, "seed": int(seed), "phases that are free": int(sum(len(np.unique(u[2])) for u in star.up)), "rounds": len(way), "level": e, "above charges that exclude": e - base}
    # how two crossings count, for each way in which the lines at two ports can stand (for the first two ports, averaged over the lines at the others)
    N, turns = int(N), {}
    for s in range(0 if count else star.labels):
        d = [s // N ** j % N for j in range(4)]
        for k, l in itertools.combinations(range(4), 2):
            a = s + ((d[k] + 1) % N - d[k]) * N ** k                                                # a charge that comes in by port k is taken from that neighbor: one line more there
            b = s + ((d[l] + 1) % N - d[l]) * N ** l
            z = phase[k][s] * phase[l][a] * np.conj(phase[l][s] * phase[k][b])
            turns.setdefault((d[k], d[l]), []).append((p[s], z))
    if not count:
        out["how two crossings count, by the lines at their two ports: mean over the rest"] = {"%d,%d" % c: [float((sum(w * z for w, z in v) / sum(w for w, _ in v)).real), float(abs(sum(w * z for w, z in v)) / sum(w for w, _ in v))] for c, v in sorted(turns.items())}
    save(folder, "upto_%d_%s%s" % (N, seed, "_count" if count else ""), out)


# ---------------------------------------------------------------- the same with pairs

PAIR = [(a, b) for a in (0, 2) for b in (1, 3)]                                                     # places: plain up, plain down, turned up, turned down. A right half is (plain + turned) / sqrt 2


class Pairs(Star):
    """Five voxels, any even number of charges. A pair of right halves, one up and one down, comes and goes on each voxel with the strength P. level: what every place costs besides."""

    def __init__(self, P, swap=SWAP, level=0.0):
        size = 1 << 19
        bits = np.arange(size, dtype=np.int64)
        odd = bits.copy()
        for shift in (16, 8, 4, 2, 1):
            odd ^= odd >> shift
        states = bits << 1 | odd & 1                                                                # the last place says whether the others are odd in number
        on = lambda v, p: states >> 4 * v + p & 1
        before = lambda v, p: 1 - 2 * (sum((on(v, q) for q in range(p)), 0 * states) & 1)
        number = lambda s: s >> 1
        self.size, self.base, self.labels = size, 2, 16
        self.rest = sum((BALANCE * STORE[p] + level) * on(v, p) for v in range(5) for p in range(4)).astype(float)
        q = np.array([sum(on(v, p) for p in range(4)) for v in range(5)])
        self.count = q
        self.name = sum((q[1 + j] & 1) << j for j in range(4))                                      # a neighbor with q charges has 2 - q lines coming in
        self.up = []
        for a, b, k in STAR:
            T, rows, cols, amps = crossing(k, swap), [], [], []
            for p, r in itertools.product(range(4), repeat=2):
                if abs(T[p, r]) > 1e-14:
                    f = np.flatnonzero(on(b, r) & (1 - on(a, p)))
                    rows.append(number(states[f] ^ (1 << 4 * b + r) ^ (1 << 4 * a + p)))
                    cols.append(f)
                    amps.append(T[p, r] * (before(a, p) * before(b, r))[f])
            to, f, amp = map(np.concatenate, (rows, cols, amps))
            o = np.lexsort((f, to))
            to, f, amp = to[o], f[o], amp[o].astype(complex)
            start = np.searchsorted(to, np.arange(size + 1))
            A = sp.csr_matrix((amp, f, start), shape=(size,) * 2)
            back = sp.csr_matrix((np.arange(len(f)) + 1.0, f, start), shape=(size,) * 2).T.tocsr()
            place = back.data.astype(np.int64) - 1
            B = sp.csr_matrix((amp[place].conj(), back.indices, back.indptr), shape=(size,) * 2)
            self.up.append((A, amp, self.name[f], to, f, B, place))
        rows, cols, amps = [], [], []
        for v in range(5):
            for r, s in PAIR:                                                                       # takes s first, then r
                f = np.flatnonzero(on(v, r) & on(v, s))
                sign = before(v, s)[f] * (before(v, r)[f] * (-1 if s < r else 1))
                rows.append(number(states[f] ^ (1 << 4 * v + r) ^ (1 << 4 * v + s)))
                cols.append(f)
                amps.append(P / 2 * sign)
        M = sp.csr_matrix((np.concatenate(amps).astype(complex), (np.concatenate(rows), np.concatenate(cols))), shape=(size,) * 2)
        self.pair = (M + M.conj().T).tocsr()

    def apply(self, H, x):
        return super().apply(H, x) + self.pair @ x


def by_waves(P, theta, swap=SWAP, level=0.0):
    """Ends that exclude, with pairs: the lowest level of all numbers of charges, and the lowest single wave that can be added, from the matrix for charges and gaps together."""
    h = np.kron(np.eye(5), np.diag(BALANCE * STORE + level)).astype(complex)
    for a, b, k in STAR:
        T = crossing(k, swap) * np.exp(1j * theta[k])
        h[4 * a:4 * a + 4, 4 * b:4 * b + 4] += T
        h[4 * b:4 * b + 4, 4 * a:4 * a + 4] += T.conj().T
    D = np.zeros((20, 20))                                                                          # P c_r c_s = 1/2 sum D_rs c_r c_s with D odd
    for v in range(5):
        for r, s in PAIR:
            D[4 * v + r, 4 * v + s] += P / 2
            D[4 * v + s, 4 * v + r] -= P / 2
    # H = 1/2 (c+, c) [[h, D^+], [D, -h^T]] (c, c+) + 1/2 tr h
    M = np.block([[h, D.conj().T], [D, -h.T]])
    w = np.linalg.eigvalsh(M)
    return float((np.trace(h).real + w[w < 0].sum()) / 2), float(w[w > 0].min())


def best_contacts(P, starts=12, level=0.0):
    rng = np.random.default_rng(1810)
    f = lambda t: by_waves(P, t, level=level)[0]
    found = [minimize(f, t, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-11, maxiter=4000)) for t in [np.zeros(4)] + [rng.uniform(-math.pi, math.pi, 4) for _ in range(starts)]]
    i = int(np.argmin([r.fun for r in found]))
    return found[i].x, float(found[i].fun), [float(r.fun) for r in found]


def plain_best(star, rng, rounds=400):
    """Crossings that read nothing: the best four phases, one for each contact, going downhill."""
    phase, x, last = np.exp(2j * math.pi * rng.uniform(size=4)), rng.normal(size=star.size) * np.exp(-(star.rest - star.rest.min()) / 8) + 0j, []
    for _ in range(rounds):
        x, e, miss = star.relax(star.matrices(np.repeat(phase[:, None], 16, 1)), x, 5)
        last.append(e)
        if len(last) > 5 and last[-6] - last[-1] < 1e-8 and miss < 1e-4:
            break
        z = star.pull(x).sum(1)
        phase = -z.conj() / abs(z)
    return star.lowest(np.repeat(phase[:, None], 16, 1), x)[0], phase


def run_pairlevels(P, folder):
    """In plain parts a crossing under the rule has to count a quarter turn besides, if pairs are to come and go with the same phase on all voxels as for ends that exclude: the rule alone puts the pairs of the middle voxel
    half a turn off. For the search this does not matter, since the four contacts' phases are free there."""
    star = Pairs(float(P))
    theta, e, every = best_contacts(float(P))
    rule = 1j * star.rule()
    out = {"P": float(P), "states": star.size}
    out["ends that exclude, by waves, phases of the contacts nought: the level, and the least that one more wave costs"] = by_waves(float(P), np.zeros(4))
    out["ends that exclude, by waves, phases of the contacts at their best"] = e
    out["those phases, in degrees"] = np.degrees(theta).tolist()
    out["found from each start"] = every
    out["the rule, worked exactly, contacts at nought"] = star.lowest(rule)[0]
    level, x = star.lowest(rule * np.exp(1j * theta)[:, None])
    out["the rule, worked exactly, contacts at their best"] = level
    n = star.count.sum(0)
    out["charges on the five voxels, mean and spread"] = [float(abs(x) ** 2 @ n), float(math.sqrt(abs(x) ** 2 @ n ** 2 - (abs(x) ** 2 @ n) ** 2))]
    rng = np.random.default_rng(11)
    plain = [plain_best(star, rng) for _ in range(3)]
    out["crossings that read nothing, contacts at their best, three starts"] = [p[0] for p in plain]
    out["they lie higher by"] = min(p[0] for p in plain) - e
    save(folder, "pairlevels_" + P, out)


def run_quarter(folder):
    star, P = Pairs(1.5), 1.5
    waves = [by_waves(P, np.full(4, x))[0] for x in (0.0, math.pi / 2)]
    exact = [star.lowest(q * star.rule())[0] for q in (1j, 1)]
    assert max(abs(a - b) for a, b in zip(waves, exact)) < 1e-7
    save(folder, "quarter", {"P": P, "with a quarter of a turn at each crossing": exact[0], "without": exact[1], "the pairs of the middle voxel half a turn off cost": exact[1] - exact[0]})


def run_pairs(P, seed, *rest):
    folder, level = rest[-1], float(rest[0]) if len(rest) > 1 else 0.0
    star = Pairs(float(P), level=level)
    phase, e, x, way = descend(star, np.random.default_rng(1810000 + int(seed)))
    base = best_contacts(float(P), 4, level)[1]
    far, squares = star.opposite(phase, x)
    save(folder, "_".join(["pairs", P, seed] + (["level" + rest[0]] if level else [])), {"P": float(P), "seed": int(seed), "every place costs besides": level, "rounds": len(way), "level": e, "above ends that exclude": e - base, "how far two crossings are from counting opposite": far, "ways of the lines checked for that": squares,
                                            "charges, mean": float(abs(x) ** 2 @ star.count.sum(0)), "way down": way[::max(1, len(way) // 200)]})


# ---------------------------------------------------------------- electrons, neutrinos and W's on the cage

def second_lines():
    """All ways in which the twelve contacts of the cage can hold an odd or an even number of the second line, sorted by where lines end."""
    every = np.array(list(itertools.product((0, 1), repeat=12))).T
    at = np.array([sum(every[e] for e, (a, b, _) in enumerate(CAGE) if v in (a, b)) & 1 for v in range(10)])
    return every, {key: every[:, (at == np.array(key)[:, None]).all(0)] for key in {tuple(x) for x in at.T}}


def run_kinds(W, most, cost, folder):
    """Two ends of the second line and two charges beside light's lines and the second line's: two electrons, or one electron, a neutrino and a W, or two neutrinos and two W's. On a voxel there is room for one electron, one neutrino
    and one W. The charges and the ends that balance them sit still on T0 and E12."""
    W, most, cost, still, K2 = float(W), int(most), float(cost), (0, 4 + 3), 3.0
    U, K = strengths()
    cage, (_, by_ends) = Cage(most), second_lines()
    kinds = [(e, n, w) for i in range(3) for e in itertools.combinations(range(10), 2 - i) for n in itertools.combinations(range(10), i) for w in itertools.combinations(range(10), i)]
    parts, begin_at, total, dead = [], [], 0, 0
    bit = 1 << np.arange(12)
    for e, n, w in kinds:
        charge, ends = np.zeros(10, int), np.zeros(10, int)
        for v in e + w:
            charge[v] += 1
        for v in e + n:
            ends[v] += 1
        for v in still:
            charge[v] -= 1
            ends[v] += 1
        light = cage.lines(charge).T
        base = 2 * most + 1
        key = sum((light[c] + most).astype(np.int64) * base ** c for c in range(12))
        o = np.argsort(key)
        light, key = light[:, o], key[o]
        second = by_ends[tuple(ends & 1)]
        code = bit @ second
        p = np.argsort(code)
        second, code = second[:, p], code[p]
        parts.append((light, key, second, code))
        begin_at.append(total)
        total += light.shape[1] * second.shape[1]
        dead += light.shape[1] == 0
    number = {k: i for i, k in enumerate(kinds)}
    base = 2 * most + 1

    def build(rule):
        """rule: signs read from the second line, in crossings of ends and in its rings; a voxel's own order for an electron and a neutrino on it. Otherwise signs by order, put in by hand, and plain rings."""
        rows, cols, data, rest = [], [], [], []
        def add(i, j, l, l_to, s, s_to, amount):
            """From part i to part j, for whole columns of light's lines (from l to l_to) and of the second line's (from s to s_to), with one sign for each column of the second."""
            ns = parts[j][2].shape[1]
            m = parts[i][2].shape[1]
            rows.append((begin_at[j] + l_to[:, None] * ns + s_to[None, :]).ravel())
            cols.append((begin_at[i] + l[:, None] * m + s[None, :]).ravel())
            data.append(np.broadcast_to(amount, (len(l), len(s))).ravel())
        for i, (e, n, w) in enumerate(kinds):
            light, key, second, code = parts[i]
            L, M = np.arange(light.shape[1]), np.arange(second.shape[1])
            rest.append(np.repeat(U / 2 * (light ** 2).sum(0) + 4 * K + 4 * K2 + cost * len(w), len(M)))
            for r in RINGS:
                step = np.zeros(12, int)
                for c, s in r:
                    step[c] = s
                ok = np.flatnonzero(abs(light + step[:, None]).max(0) <= most)                       # light's ring current, plain
                to = np.searchsorted(key, sum((light[c, ok] + step[c] + most).astype(np.int64) * base ** c for c in range(12)))
                add(i, i, ok, to, M, M, -K / 2)
                lines, sign = second.copy(), np.ones(len(M))
                for c, _ in reversed(r):
                    if rule:
                        sign = sign * signs_at(lines, c, {})
                    lines[c] ^= 1
                to = np.searchsorted(code, bit @ lines)
                add(i, i, L, L, M, to, -K2 / 2 * sign)                                               # half of it, since the matrix is added to its mirror image
            for c, (a, b, _) in enumerate(CAGE):                                                    # from b to a
                step = np.zeros(12, int)
                step[c] = 1
                ok = np.flatnonzero(abs(light + step[:, None]).max(0) <= most)
                charged = sum((light[x, ok] + step[x] + most).astype(np.int64) * base ** x for x in range(12))
                for kind, have in (("e", e), ("n", n), ("w", w)):
                    if b not in have or a in have:
                        continue
                    new = tuple(sorted(set(have) - {b} | {a}))
                    k = (new, n, w) if kind == "e" else (e, new, w) if kind == "n" else (e, n, new)
                    j = number[k]
                    sign = np.ones(len(M))
                    if kind != "w":
                        if rule:
                            own = 1
                            if kind == "n":
                                own = (-1) ** ((a in e) + (b in e))                                  # an electron on the same voxel stands before the neutrino
                            sign = own * signs_at(second, c, {}) * 1.0
                        else:
                            place = lambda v, x: 2 * v + (x == "n")
                            taken = [place(v, "e") for v in e] + [place(v, "n") for v in n]
                            x, y = sorted((place(a, kind), place(b, kind)))
                            sign = sign * (-1) ** sum(x < t < y for t in taken)
                        lines = second.copy()
                        lines[c] ^= 1
                        s_to = np.searchsorted(parts[j][3], bit @ lines)
                        assert (parts[j][3][s_to] == bit @ lines).all()
                    else:
                        s_to = M
                    if kind == "n":
                        l, l_to = L, np.arange(len(L))
                        assert (parts[j][1] == key).all()
                    else:
                        l, l_to = ok, np.searchsorted(parts[j][1], charged)
                        assert (parts[j][1][l_to] == charged).all()
                    add(i, j, l, l_to, M, s_to, -sign)
            for v in e:                                                                             # an electron turns into a neutrino and a W on its voxel; no line moves
                if v not in n and v not in w:
                    j = number[tuple(x for x in e if x != v), tuple(sorted(n + (v,))), tuple(sorted(w + (v,)))]
                    assert (parts[j][1] == key).all() and (parts[j][3] == code).all()
                    # by order: the electron's place and the neutrino's are next to each other
                    add(i, j, L, L, M, M, -W * np.ones(len(M)))
        A = sp.csr_matrix((np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))), shape=(total, total))
        return (A + A.T + sp.diags(np.concatenate(rest))).tocsr()

    out = {"an electron turns into a neutrino and a W with": W, "a W costs": cost, "most lines of light on a contact": most, "hold of the second line's rings": K2, "ways to place the particles": len(kinds), "of these without any way for light's lines": int(dead), "states": total}
    levels = {}
    for name, rule in (("signs read from the second line", True), ("signs by order, put in by hand", False)):
        H = build(rule)
        assert abs(H - H.T).max() < 1e-12
        rng = np.random.default_rng(7)
        w, x = eigsh(H, k=6, which="SA", v0=rng.normal(size=total), tol=1e-12, ncv=60, maxiter=4000)
        o = np.argsort(w)
        assert np.linalg.norm(H @ x - x * w, axis=0).max() < 1e-6
        levels[name] = w[o].tolist()
        first = np.concatenate([np.full(parts[i][0].shape[1] * parts[i][2].shape[1], len(k[0])) for i, k in enumerate(kinds)])
        out[name] = {"six lowest levels": levels[name], "in the lowest: share with two electrons, one, none": [float((x[:, o[0]] ** 2)[first == m].sum()) for m in (2, 1, 0)]}
    out["largest difference"] = float(max(abs(a - b) for a, b in zip(*levels.values())))
    save(folder, "kinds_%s_%d_%s" % (str(W), most, str(cost)), out)


# ---------------------------------------------------------------- a coat of single ends

def run_coat(K2, *rest):
    """The second line is odd or even on each of the cage's twelve contacts, and may end anywhere, since single ends are let go and taken in on every voxel. Its four rings carry the rule; a wrong one costs 2 K2. The coat's ends
    slip across each contact in step with the strength S, which flips the line there. One further end hops."""
    folder, cost, K2 = rest[-1], float(rest[0]) if len(rest) > 1 else 0.0, float(K2)
    every = np.array(list(itertools.product((0, 1), repeat=12))).T
    at = np.array([sum(every[c] for c, (a, b, _) in enumerate(CAGE) if v in (a, b)) & 1 for v in range(10)])       # voxels on which an odd number of lines ends
    size, weight = 1 << 12, 1 << np.arange(11, -1, -1)
    one = lambda to, amp: sp.csr_matrix((amp, (to, np.arange(size))), shape=(size, size))
    flip = [np.arange(size) ^ int(weight[c]) for c in range(12)]
    rings = sp.csr_matrix((size, size))
    for r in RINGS:
        lines, sign = every.copy(), np.ones(size)
        for c, _ in reversed(r):
            sign = sign * signs_at(lines, c, {})
            lines[c] ^= 1
        R = one(weight @ lines, sign)
        assert abs(R - R.T).max() == 0 and abs(R @ R - sp.identity(size)).max() == 0
        rings = rings + R
    slip = sum(one(f, np.ones(size)) for f in flip)
    hop = {}
    for name in ("reads the lines", "reads nothing"):
        H = sp.csr_matrix((10 * size, 10 * size))
        for c, (a, b, _) in enumerate(CAGE):
            step = one(flip[c], signs_at(every, c, {}) * 1.0 if name == "reads the lines" else np.ones(size))
            move = sp.csr_matrix(([1.0], ([a], [b])), shape=(10, 10))
            H = H + sp.kron(move, step) + sp.kron(move.T, step.T)
        hop[name] = H.tocsr()
    lift = lambda M: sp.kron(sp.identity(10), M, format="csr")
    R10, S10 = lift(rings), lift(slip)
    alone = sp.diags(cost * at.sum(0).astype(float))                                                # single ends of the coat: where the lines end and no further end sits
    beside = sp.diags(cost * np.concatenate([(at ^ (np.arange(10) == v)[:, None]).sum(0) for v in range(10)]).astype(float))
    def level(slip_by, name=None):
        H = -K2 * (R10 if name else rings) - slip_by * (S10 if name else slip) - (hop[name] if name else 0 * slip) + (beside if name else alone)
        return float(eigsh(H.tocsr(), k=1, which="SA", v0=np.random.default_rng(3).normal(size=H.shape[0]), tol=1e-11, ncv=40)[0][0])
    out = {"K2": K2, "a single end costs": cost, "scan": []}
    for share in (0, .05, .1, .15, .2, .25, .3, .35, .4, .5, .6, .8, 1, 2, 5, 20):
        e = level(share * K2), level(share * K2, "reads the lines"), level(share * K2, "reads nothing")
        out["scan"].append({"S over K2": share, "no end": e[0], "an end that reads the lines gains": e[0] - e[1], "an end that reads nothing gains": e[0] - e[2]})
    d = lambda share: level(share * K2, "reads the lines") - level(share * K2, "reads nothing")
    signs = [x["an end that reads the lines gains"] > x["an end that reads nothing gains"] for x in out["scan"]]
    assert signs[0] and not signs[-1] and sum(a != b for a, b in zip(signs, signs[1:])) == 1
    i = signs.index(False)
    out["they are level at S over K2"] = brentq(d, out["scan"][i - 1]["S over K2"], out["scan"][i]["S over K2"], xtol=1e-6)
    out["they are level at S, in hops"] = out["they are level at S over K2"] * K2
    save(folder, "coat_" + str(K2) + ("_cost" + str(cost) if cost else ""), out)


if __name__ == "__main__":
    command, *rest = sys.argv[1:]
    globals()["run_" + command](*rest)
