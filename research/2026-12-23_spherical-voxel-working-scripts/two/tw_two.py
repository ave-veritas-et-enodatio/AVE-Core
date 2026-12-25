"""Two electrons at once: what one alone can do, what a link is not, how two come to be linked, and how linked the voxels of the empty vacuum are.

Usage: tw_two.py <command> <folder for the output>
  arrow       one half unit from an arrow with a hidden dial, the 16 lists for two, and the six tests that were looked up (Q870, Q871)
  energy      the energy of a fully linked pair from six pairs that are not linked, and the thread of the books in helium (Q872)
  timing      two tests whose timing is published, and what a hidden signal would have to do (Q873)
  light       pairs that light lifts out of the filled levels of the endless net of section 9CH: how far linked (Q874)
  strangers   two electrons with random half units that push each other by their charge, or only where they touch (Q875)
  vacuum      one voxel and two voxels of the empty net: how uncertain, how linked, and the best readings (Q876, Q877)
  seats       how far two ways round a ring of six agree if every voxel sits in a way of its own (Q878)
  lanes       the best pattern that tw_lanes.c finds on a larger block, checked here (Q878; added after)
  joint       the same, and how a voxel sits, in the exact lowest state of the closed block of four (Q876, Q878)
Energies of the net are in units of the plain hop t; lengths in units of a contact. The voxel is that of ../onekind/ok_voxel.py, with a store of 4 (the balance)
and a swap of 1.5 where nothing else is said. Each command takes seconds, `joint` and `vacuum` up to a minute."""
import itertools, json, math, os, sys
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "onekind"))
from ok_voxel import BALANCE, PORTS, STORE, SWAP, Voxels, block, crossing, turned  # noqa: E402

ALPHA, ELECTRON, HBAR_C = 1 / 137.035999, 510998.95, 197.3269804                                      # the weight in eV, hbar c in eV nm
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
MOST = 2 * math.sqrt(2)


def save(folder, name, out):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name + ".json"), "w") as f:
        json.dump(out, f, indent=1)
    print(name, json.dumps(out)[:1800])


# ---------------------------------------------------------------- Q870, Q871

TESTS = {  # name: S, its error, how far apart in meters, whether the two were out of each other's reach
    "electron spins in diamond": (2.42, 0.20, 1280, True), "superconducting circuits": (2.0747, 0.0033, 32.824, True), "light, by satellite": (2.37, 0.09, 1.203e6, True),
    "two electrons in silicon": (2.731, 0.088, 60e-9, False), "light, in the laboratory": (2.82759, 0.00051, None, False), "vibrating silicon beams": (2.174, 0.042, None, False)}


def run_arrow(folder):
    """The dial is an arrow on the half ball round the electron's own direction, with a weight that goes as its height. The answer is the side on which it lies."""
    t = (np.arange(1000000) + 0.5) / 1e6                                                             # height squared
    u, worst = np.sqrt(t), 0
    for degrees in range(1, 180):
        a = math.radians(degrees)
        along = np.arccos(np.clip(-u / np.sqrt(1 - t) / math.tan(a), -1, 1)) / math.pi if degrees != 90 else np.full(len(t), 0.5)
        worst = max(worst, abs(along.mean() - math.cos(a / 2) ** 2))
    lists = [a * b + a * d + c * b - c * d for a, b, c, d in itertools.product((1, -1), repeat=4)]
    shared = lambda degrees: -1 + degrees / 90                                                       # two arrows that point opposite ways, each answering by its side
    save(folder, "arrow", {"largest miss of the arrow": worst, "values of S over the 16 lists": sorted(set(lists)), "lists": len(lists), "arrows set together, at 45 degrees": abs(3 * shared(45) - shared(135)),
                           "tests": {k: {"S": s, "error": e, "errors above 2": (s - 2) / e, "above the quantum rule, in errors": (s - MOST) / e, "apart in m": d, "out of reach": far} for k, (s, e, d, far) in TESTS.items()},
                           "fresh electrons in a full shell, at most": 8.6e-31})


# ---------------------------------------------------------------- Q872

def ray(axis, sign):
    w, v = np.linalg.eigh(SIGMA[axis])
    return v[:, 1 if sign > 0 else 0]


def run_energy(folder):
    rng, worst = np.random.default_rng(1), 0
    linked = np.array([0, 1, -1, 0]) / math.sqrt(2)
    pair = lambda axis, s, r: np.kron(ray(axis, s), ray(axis, r))
    six = [(0.5, pair(0, 1, -1)), (0.5, pair(0, -1, 1)), (0.5, pair(1, 1, -1)), (0.5, pair(1, -1, 1)), (-0.5, pair(2, 1, 1)), (-0.5, pair(2, -1, -1))]
    for _ in range(1000):
        H = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        H = H + H.conj().T
        level = lambda x: (x.conj() @ H @ x).real
        worst = max(worst, abs(level(linked) - sum(c * level(x) for c, x in six)) / np.linalg.norm(H))
    some = [rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)) for _ in range(16)]
    table = np.array([np.outer(x, x.conj()).ravel() for x in (np.kron(a[0], a[1]) for a in some)])
    bohr, over, binds = 0.0529177210903, 0.945818, 24.587387 + 54.417763                             # nm; the mean of 1/r12 in helium in units of 1 / Bohr radius; eV
    thread = math.pi * HBAR_C / bohr * over
    room = (abs(5945204212 - 5945204174) + 6 + 36) * 4.135667696e-9                                   # MHz to eV
    save(folder, "energy", {"largest miss, linked pair from six not linked": worst, "unlinked pairs span so many of 16 numbers": int(np.linalg.matrix_rank(table)), "thread in helium in eV": thread,
                            "both electrons are bound by, in eV": binds, "ratio": thread / binds, "room left by measurement in eV": room, "room over thread": room / thread,
                            "thread over Coulomb's energy of two whole charges, at any distance": math.pi / ALPHA})


# ---------------------------------------------------------------- Q873

def run_timing(folder):
    c, out = 299792458.0, {}
    for name, meters, light, readings in (("electron spins in diamond", 1280, 4.27e-6, 4.18e-6), ("superconducting circuits", 32.824, 109.489e-9, 107.40e-9)):
        out[name] = {"light needs, from the distance, in s": meters / c, "light needs, as published": light, "readings over after": readings, "too late by": 1 - readings / light}
    out["hidden signal, at least, over light's speed"] = 1e4
    out["voxels it crosses while light crosses one"] = 1e4
    save(folder, "timing", out)


# ---------------------------------------------------------------- Q874

def levels(k, M, s=SWAP):
    """The endless net for a wave number k (per contact length): the matrix, and how it changes with each part of k."""
    T, dT = np.zeros((4, 4), complex), np.zeros((3, 4, 4), complex)
    for j in range(4):
        part = crossing(j, s) * np.exp(1j * (PORTS[j] @ k))
        T += part
        dT += 1j * PORTS[j][:, None, None] * part
    H, dH = np.zeros((8, 8), complex), np.zeros((3, 8, 8), complex)
    H[:4, 4:], H[4:, :4], dH[:, :4, 4:], dH[:, 4:, :4] = T, T.conj().T, dT, dT.conj().transpose(0, 2, 1)
    H[range(8), range(8)] += M * np.tile(STORE, 2)
    return H, dH


def how_linked(A):
    """From the four numbers that say how the two half units come out."""
    return 2 * abs(np.linalg.det(A)) / np.linalg.norm(A) ** 2


def run_light(folder):
    rng, out = np.random.default_rng(2), {}
    split, least, tried, weak, turning = 0, 1.0, 0, 0, []
    for M in (3.9, 4.0, 4.2):
        for _ in range(1000):
            k, e = rng.normal(size=3) * 2.5, rng.normal(size=3)
            e /= np.linalg.norm(e)
            H, dH = levels(k, M)
            w, v = np.linalg.eigh(H)
            split = max(split, abs(w[::2] - w[1::2]).max())
            push = np.tensordot(e, dH, 1)
            for lower, upper in itertools.product((0, 2), (4, 6)):
                A = v[:, upper:upper + 2].conj().T @ push @ v[:, lower:lower + 2]
                tried += 1
                if np.linalg.norm(A) < 1e-6 or abs(w[0] - w[2]) < 1e-6 or abs(w[4] - w[6]) < 1e-6:
                    weak += 1
                    continue
                least = min(least, how_linked(A))
            other = rng.normal(size=3)
            other -= (other @ e) * e
            e2 = (e + 1j * other / np.linalg.norm(other)) / math.sqrt(2)
            turning.append(how_linked(v[:, 4:6].conj().T @ np.tensordot(e2, dH, 1) @ v[:, 2:4]))
    out["light that swings"] = {"levels differ in twos by at most": split, "pairs of levels tried": tried, "too weak to judge": weak, "least linked": least, "farthest from 1": 1 - least}
    out["light that turns round, any wave number"] = {"least": min(turning), "middle": float(np.median(turning)), "most": max(turning)}
    M, table, worst = 3.995, [], 0
    top = np.linalg.eigvalsh(levels(np.array([1e-4, 0, 0]), BALANCE)[0])[4] / 1e-4
    around = np.array([1, 1j, 0]) / math.sqrt(2)
    for size in np.concatenate([[1e-6], np.linspace(0.0005, 0.01, 20)]):
        for angle in range(0, 91, 15):
            for turn in (0.3, 1.1):
                a = math.radians(angle)
                n = np.array([math.sin(a) * math.cos(turn), math.sin(a) * math.sin(turn), math.cos(a)])
                H, dH = levels(size * n, M)
                w, v = np.linalg.eigh(H)
                up, low = v[:, 4:6], v[:, 2:4]
                speed = np.linalg.norm([np.trace(up.conj().T @ d @ up).real / 2 for d in dH]) / top
                C = how_linked(up.conj().T @ np.tensordot(around, dH, 1) @ low)
                x = (speed * math.sin(a)) ** 2
                worst = max(worst, abs(C - x / (2 - x)))
                table.append({"speed": speed, "angle": angle, "how far linked": C, "x/(2-x)": x / (2 - x)})
    out["light that turns round, long waves"] = {"top speed in hops": top, "farthest from x/(2-x)": worst, "slowest pair": max(r["how far linked"] for r in table if r["speed"] < 1e-2), "fastest": max(r["speed"] for r in table),
                                                "at right angles and fastest": max(r["how far linked"] for r in table if r["angle"] == 90), "table": table}
    save(folder, "light", out)


# ---------------------------------------------------------------- Q875

def shares(theta, eta):
    """Out of random half units: how strongly the fully linked part and each of the other three parts are pushed to the angle theta, by Mott's formula."""
    s, c = np.sin(theta / 2) ** 2, np.cos(theta / 2) ** 2
    f, g = np.exp(-1j * eta * np.log(s)) / s, np.exp(-1j * eta * np.log(c)) / c
    return abs(f + g) ** 2, abs(f - g) ** 2


def bound_at(theta, eta):
    a, b = shares(theta, eta)
    p = a / (a + 3 * b)
    return MOST * (4 * p - 1) / 3


def run_strangers(folder):
    out = {"only where they touch": {"share of the fully linked part, at every angle": 1.0, "S": MOST}}
    for energy in (1e4, 1e3, 1e2, 10, 1):
        g = 1 + energy / ELECTRON
        speed = math.sqrt(1 - 1 / g ** 2)
        eta = ALPHA / speed
        within = math.degrees(brentq(lambda d: bound_at(math.pi / 2 + d, eta) - 2, 1e-6, math.radians(20)))
        at_all = math.degrees(brentq(lambda d: bound_at(math.pi / 2 + d, eta) - MOST / 3, 1e-6, math.radians(40)))
        grid = np.arange(20, 161, 1)
        out["%g eV" % energy] = {"speed over light's": speed, "eta": eta, "past the bound within, degrees": within, "linked at all within, degrees": at_all, "S by angle": [[int(d), float(bound_at(math.radians(d), eta))] for d in grid]}
    out["without the phases, degrees"] = [math.degrees(math.asin(math.sqrt((1 / (3 / math.sqrt(2) + 1) * 4 - 1) / 3))), math.degrees(math.asin(1 / math.sqrt(3)))]
    save(folder, "strangers", out)


# ---------------------------------------------------------------- Q876, Q877

def place_operators(n):
    """Operators that take a charge out of each of n places; places are filled in order, with a sign for each full one before."""
    a, z, one = np.array([[0, 1], [0, 0]], complex), np.diag([1, -1]) + 0j, np.eye(2) + 0j
    ops = []
    for i in range(n):
        x = np.eye(1)
        for j in range(n):
            x = np.kron(x, z if j < i else a if j == i else one)
        ops.append(x)
    return ops


OUT8 = place_operators(8)
COUNT = np.array([bin(i).count("1") for i in range(16)])


def state(table):
    """The state of two voxels whose eight places are filled together as in the table, as readings on single voxels can see it: nothing that changes a voxel's count."""
    w, v = np.linalg.eigh(table)
    rho = np.eye(256, dtype=complex)
    for m in range(8):
        d = sum(v[i, m].conj() * OUT8[i] for i in range(8))
        rho = rho @ ((1 - w[m]) * np.eye(256) + (2 * w[m] - 1) * (d.conj().T @ d))
    a, b = np.repeat(COUNT, 16), np.tile(COUNT, 16)
    keep = (a[:, None] == a[None]) & (b[:, None] == b[None])
    return np.where(keep, rho, 0)


def flipped(rho):
    """Peres's test: the least level if the second voxel's part is turned over. Below nought means linked."""
    return np.linalg.eigvalsh(rho.reshape(16, 16, 16, 16).transpose(0, 3, 2, 1).reshape(256, 256))


def misfits(rho):
    odd = np.kron(COUNT % 2, COUNT % 2).astype(bool)
    part = rho * np.outer(odd, odd)
    chance = np.trace(part).real
    return part / chance, chance


def answers(x):
    w, v = np.linalg.eigh((x + x.conj().T) / 2)
    return (v * np.where(w >= 0, 1, -1)) @ v.conj().T


def best_readings(rho, starts, seed=3, rounds=400):
    """The largest S by turns: the best two readings on one voxel for given ones on the other, and so on, from random starts."""
    R, rng = rho.reshape(16, 16, 16, 16), np.random.default_rng(seed)
    same = COUNT[:, None] == COUNT[None]
    for_a = lambda B: np.einsum("abcd,db->ac", R, B)                                                   # what is left on the first voxel; the trace with A gives the average
    for_b = lambda A: np.einsum("abcd,ca->bd", R, A)
    found = []
    for _ in range(starts):
        B = [answers(np.where(same, rng.normal(size=(16, 16)) + 1j * rng.normal(size=(16, 16)), 0)) for _ in range(2)]
        last = 0
        for _ in range(rounds):
            A = [answers(for_a(B[0] + B[1])), answers(for_a(B[0] - B[1]))]
            B = [answers(for_b(A[0] + A[1])), answers(for_b(A[0] - A[1]))]
            S = (np.trace(for_b(A[0] + A[1]) @ B[0]) + np.trace(for_b(A[0] - A[1]) @ B[1])).real
            if S - last < 1e-12:
                break
            last = S
        found.append(S)
    return found


def tables(points, M=BALANCE, s=SWAP):
    """How the places of voxels are filled together in the lowest state of the endless net, by a sum over wave numbers. Returns a function of the two voxels."""
    q = np.array(list(itertools.product((np.arange(points) + 0.5) * 2 * math.pi / points, repeat=3)))
    z = np.exp(1j * np.column_stack([np.zeros(len(q)), q]))
    H = np.zeros((len(q), 8, 8), complex)
    H[:, :4, 4:] = np.einsum("qk,kab->qab", z, np.array([crossing(k, s) for k in range(4)]))
    H[:, 4:, :4] = H[:, :4, 4:].conj().transpose(0, 2, 1)
    H[:, range(8), range(8)] += M * np.tile(STORE, 2)
    x = np.linalg.eigh(H)[1][:, :, :4]
    P = np.einsum("qai,qbi->qab", x, x.conj())

    def between(kind, cell):
        """The first voxel is of the first kind, the second of the given kind, so many cells away."""
        far = np.exp(-1j * (q @ np.array(cell)))
        off = np.einsum("q,qab->ab", far, P[:, :4, 4 * kind:4 * kind + 4]) / len(q)
        return np.block([[P[:, :4, :4].mean(0), off], [off.conj().T, P[:, 4 * kind:4 * kind + 4, 4 * kind:4 * kind + 4].mean(0)]])
    return between


def randomness(table):
    w = np.clip(np.linalg.eigvalsh(table), 1e-15, 1 - 1e-15)
    return float(-(w * np.log(w) + (1 - w) * np.log(1 - w)).sum() / len(w) / math.log(2))


def run_vacuum(folder):
    out, linked, least, asked = {}, [], 1.0, 0
    between = tables(16)
    for kind, cell in itertools.product((0, 1), itertools.product(range(-3, 4), repeat=3)):          # every voxel within three cells
        if kind or any(cell):
            asked += 1
            t = between(kind, cell)
            low = float(flipped(state(t))[0])
            if low < 0:
                linked.append([kind, *cell, low])
            else:
                least = min(least, low)
    out["voxels around one, as far as three cells"] = {"asked": asked, "linked with it: kind, cell, least level when flipped": linked, "the lowest of the others": least}
    for points in (12, 24, 36):
        between = tables(points)
        pairs = {"touching": (1, (0, 0, 0)), "one voxel between": (0, (1, 0, 0)), "two voxels between, round the ring of six": (1, (1, 1, -1)), "two voxels between, straight on": (1, (1, 1, 0))}
        row = {"one voxel, share of the most random": randomness(between(1, (0, 0, 0))[:4, :4]), "how full its four places are": np.linalg.eigvalsh(between(1, (0, 0, 0))[:4, :4]).tolist()}
        for name, (kind, cell) in pairs.items():
            t = between(kind, cell)
            rho = state(t)
            some, chance = misfits(rho)
            row[name] = {"strength of the tie": float(np.linalg.norm(t[:4, 4:]) ** 2), "least level when flipped": float(flipped(rho)[0]), "sum of those below nought": float(sum(x for x in flipped(rho) if x < 0)),
                         "both are misfits, chance": chance, "misfits: least level when flipped": float(flipped(some)[0]), "together, share of the most random": randomness(t)}
        out["%d points a side" % points] = row
    rho = state(tables(36)(1, (0, 0, 0)))
    some, _ = misfits(rho)
    S, T = best_readings(rho, 200), best_readings(some, 200)
    c = place_operators(4)
    half = [sum(s[i % 2, j % 2] * c[i].conj().T @ c[j] for i in range(4) for j in range(4) if i // 2 == j // 2) for s in SIGMA]     # for a misfit its two values are 1 and -1
    table = np.array([[np.trace(some @ np.kron(a, b)).real for b in half] for a in half])
    ties, port = np.linalg.svd(table, compute_uv=False), PORTS[0] / np.linalg.norm(PORTS[0])
    along = float(port @ table @ port)
    across = float((np.trace(table) - along) / 2)
    assert abs(table - across * np.eye(3) - (along - across) * np.outer(port, port)).max() < 1e-9                  # one figure along the contact, one for all lines across it
    count = lambda r: [[float(np.trace(r * np.outer(*[np.kron(COUNT == x, COUNT == y)] * 2)).real) for y in range(5)] for x in range(5)]
    out["two that touch (added after)"] = {"S from the half units of two misfits": 2 * math.hypot(ties[0], ties[1]), "how the half units of two misfits agree, along the contact and across it": [along, across], "chance for 0 to 4 charges on the one and on the other": count(rho)}
    out["best readings on two that touch"] = {"S": max(S), "starts": len(S), "S, misfits only": max(T)}
    save(folder, "vacuum", out)


# ---------------------------------------------------------------- Q878

def goes_through(kind, enter, leave, count_is_odd):
    """What the seat of a voxel does when a charge goes in by one port and out by another; a voxel of the second kind has its ports reversed."""
    way = PORTS if kind == 0 else -PORTS
    notch = lambda port, odd: turned(0.5, way[port], 120.0 if odd else -120.0)
    return notch(leave, count_is_odd) @ notch(enter, not count_is_odd)


def about(kind, a, b, count_is_odd=False):
    """The direction about which that is half a turn, as one of the three axes. For an odd count the axes only change their names, all three alike."""
    turn = goes_through(kind, a, b, count_is_odd)
    m = np.array([np.trace(turn @ s).imag / 2 for s in SIGMA])
    axis = int(abs(m).argmax())
    assert abs(abs(m[axis]) - 1) < 1e-12 and abs(np.trace(turn)) < 1e-12
    return axis


def six_rings(L):
    """Every ring of six on a repeating block of L^3 cells, as six pairs (voxel, axis)."""
    e = np.vstack([np.zeros(3, int), np.eye(3, dtype=int)])
    number = lambda kind, cell: 2 * int(np.ravel_multi_index(np.mod(cell, L), (L, L, L))) + kind
    axis = {(kind, a, b): about(kind, a, b) for kind in (0, 1) for a, b in itertools.permutations(range(4), 2)}
    found = {}
    for cell in itertools.product(range(L), repeat=3):
        for i, j, k in itertools.permutations(range(4), 3):
            r = np.array(cell)
            ring = [(0, r, k, i), (1, r + e[i], i, j), (0, r + e[i] - e[j], j, k), (1, r + e[i] - e[j] + e[k], k, i), (0, r - e[j] + e[k], i, j), (1, r + e[k], j, k)]
            ring = [(number(kind, c), axis[kind, a, b]) for kind, c, a, b in ring]
            found[tuple(sorted(ring))] = ring
    return np.array(list(found.values()))


def agree(rings, seats):
    return np.abs(seats[rings[:, :, 0], rings[:, :, 1]]).prod(1)


def improve(rings, seats, rounds=3000):
    """Each voxel in turn takes the best way to sit for the ways the others sit in."""
    n = np.abs(seats)
    through = [np.argwhere(rings[:, :, 0] == v) for v in range(len(n))]
    last = -1
    for _ in range(rounds):
        for v, places in enumerate(through):
            c = np.zeros(3)
            for r, p in places:
                others = [q for q in range(6) if q != p]
                c[rings[r, p, 1]] += n[rings[r, others, 0], rings[r, others, 1]].prod()
            if np.linalg.norm(c) > 1e-14:
                n[v] = c / np.linalg.norm(c)
        now = agree(rings, n).mean()
        if now - last < 1e-13:
            break
        last = now
    return n, now


def run_seats(folder):
    out, rng = {}, np.random.default_rng(4)
    for L, starts in ((2, 400), (4, 12)):
        rings = six_rings(L)
        voxels = 2 * L ** 3
        same = np.tile(np.ones(3) / math.sqrt(3), (voxels, 1))
        best, all_ = 0, []
        for _ in range(starts):
            x = rng.normal(size=(voxels, 3)) ** 3
            n, value = improve(rings, x / np.linalg.norm(x, axis=1)[:, None])
            all_.append(value)
            if value > best + 1e-9:
                best, seat = value, n
        full = agree(rings, seat)
        out["block of %d voxels" % voxels] = {"rings": len(rings), "rings through each voxel": len(rings) * 6 / voxels, "all sit alike": float(agree(rings, same).mean()), "best found": best, "starts": starts,
                                              "starts that reach it": int(sum(a > best - 1e-6 for a in all_)), "rings that agree fully there": int((full > 1 - 1e-6).sum()), "rings that agree by less than a hundredth there": int((full < 0.01).sum()),
                                              "voxels that sit along one axis there": int((np.abs(seat).max(1) > 1 - 1e-6).sum())}
    out["ceiling, by head"] = 1 / 3
    save(folder, "seats", out)


def run_lanes(folder):
    """Every voxel sits along one of the three axes, that is, it joins its ports two by two. The pattern comes from tw_lanes.c."""
    with open(os.path.join(folder, "pattern_6.json")) as f:
        found = json.load(f)
    L, ways = found["cells a side"], np.array(found["way of each voxel"])
    rings = six_rings(L)
    axis = [[about(kind, 0, other) for other in (1, 2, 3)] for kind in (0, 1)]
    for kind in (0, 1):                                                                              # the two other ports are joined by the same axis
        assert [about(kind, *rest) for rest in ((2, 3), (1, 3), (1, 2))] == axis[kind]
    seats = np.zeros((len(ways), 3))
    seats[range(len(ways)), [axis[v % 2][w] for v, w in enumerate(ways)]] = 1
    value = agree(rings, seats)
    save(folder, "lanes", {"voxels": len(ways), "rings": len(rings), "rings that agree fully": int((value > 0.5).sum()), "the others": float(value[value < 0.5].max()), "average over all rings": float(value.mean()),
                           "voxels on two full rings": int((np.bincount(rings[value > 0.5][:, :, 0].ravel(), minlength=len(ways)) == 2).sum()), "ceiling, by head, added after": 1 / 6})


def rings_of(contacts):
    """All closed ways through a block that use every voxel at most once: the voxels in order, and the ports between them."""
    way, seen = {}, set()
    for a, b, k in contacts:
        way.setdefault(a, []).append((b, k))
        way.setdefault(b, []).append((a, k))

    def walk(path):
        here, used = path[-1][0], {(min(p, q), max(p, q), k) for (p, _), (q, k) in zip(path, path[1:])}
        for there, k in way[here]:
            if (min(here, there), max(here, there), k) in used:
                continue
            if there == path[0][0]:
                yield path + [(there, k)]
            elif there not in [p for p, _ in path]:
                yield from walk(path + [(there, k)])
    for start in way:
        for ring in walk([(start, None)]):
            ports = [k for _, k in ring[1:]]
            name = frozenset((min(ring[i][0], ring[i + 1][0]), max(ring[i][0], ring[i + 1][0]), ports[i]) for i in range(len(ports)))
            if name not in seen:
                seen.add(name)
                yield [voxel for voxel, _ in ring[:-1]], ports


def on_seat(v, op, w):
    return np.kron(np.kron(np.eye(math.prod(v.dims[:w])), op), np.eye(math.prod(v.dims[w + 1:])))


def goes_round(v, x, ring):
    """What the voxels are left in if a charge has gone once round a ring, written for a state x of all charges and all seats."""
    voxels, ports = ring
    for i, w in enumerate(voxels):
        enter, leave, kind, odd = ports[i - 1], ports[i], 0 if w < len(v.dims) // 2 else 1, np.asarray(v.on[w]) % 2 == 1
        even, other = (x @ on_seat(v, goes_through(kind, enter, leave, o), w).T for o in (False, True))
        x = np.where(odd[:, None], other, even)
    return x


def run_joint(folder):
    """The closed block of four of section 9CH with eight charges, voxels and seats together, exactly."""
    contacts = block(4)
    v = Voxels(contacts, [0.5] * 4, 8)
    level = v.lowest()
    x = v.found.reshape(v.shape)
    sits = max(abs(np.vdot(x, x @ on_seat(v, s, w).T)) for w in range(4) for s in SIGMA)
    agreements = [abs(np.vdot(x, goes_round(v, x, ring))) for ring in rings_of(contacts)]
    save(folder, "joint", {"level": level, "how a voxel sits, largest mean of its half unit": float(sits), "rings": len(agreements), "least agreement of two ways round": float(min(agreements))})


if __name__ == "__main__":
    {k[4:]: f for k, f in list(globals().items()) if k.startswith("run_")}[sys.argv[1]](sys.argv[2])
