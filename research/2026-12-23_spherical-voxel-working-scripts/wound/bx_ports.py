"""The wound wall said without sheets: what the two sides of one boundary and their ports must do. Lines Q908 to Q914.

One wave a port, nothing said of the inside: at one beat, with all voxels in step, the voxel is a few numbers. d: how far store and ports miss the
balance; r: its own hand. The gap is its mirror image, with -r. The step across the boundary has a plain part a, a part g that prefers one hand
and a part b that is blind to the two modes. A row: N waves side by side at each port and on each side, stepped along by the box.

rest     Q908 and Q909: the levels, the speed and the places at rest from five numbers, and how often random numbers make a light electron.
one      Q910: one wave a port, set by hand, over the whole zone.
short    Q911: an inside that takes one hand out.
touch    reported: what a plain touch of two surfaces can give.
row      Q912 and Q914: how fine the settings have to be with N waves a port.
words    Q913: the wound wall in port words, over the whole zone.
Levels in hops. Writes box_<task>.json into out/."""
import itertools, json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
from wo_strand import E4, SG, I2, X, Z, side                 # noqa: E402

ZX = Z @ X
WAYS = [np.array(x) / np.linalg.norm(x) for x in ([0, 0, 1.], [1, 1, 1.], [2, -1, .5])]
SHARE = 2.9e-6                                               # the electron's weight as a share of the coat's level, a hop here


def crossing(k, a, g, b, motion=1.):
    """From the voxel's two voxels a cell to the gap's. `motion` scales the part that ties the spin to the direction of the place."""
    J = np.zeros((8, 8), complex)
    for i, s in ((0, -1), (1, 1)):
        for f in s * E4:
            J[4 * i:4 * i + 4, 4 * i:4 * i + 4] += np.exp(-1j * k @ f) / 4 * (np.kron(a * Z + g * ZX + b * I2, I2) + 1j * a * motion * np.kron(X, np.tensordot(f, SG, 1)))
    return J


def pair(k, d, r, a, g, b, motion=1.):
    """Voxel and gap with one wave a port."""
    H = np.zeros((16, 16), complex)
    for i, (h, ports) in enumerate(((r, E4), (-r, -E4))):
        H[8 * i:8 * i + 8, 8 * i:8 * i + 8] = side(k, np.array([4. + d]), np.zeros(1), ports) + h * np.kron(I2, np.kron(X, I2))
    J = crossing(k, a, g, b, motion)
    H[8:, :8], H[:8, 8:] = J, J.conj().T
    return H


def rows(k, M, w, j=1.):
    """N waves a port on each side, one store and one wound part a place, and a plain crossing at the end of the row."""
    n = 8 * len(M)
    H = np.zeros((2 * n, 2 * n), complex)
    H[:n, :n], H[n:, n:] = side(k, M, w, E4), side(k, M, -w, -E4)
    J = crossing(k, j, 0., 0.)
    H[2 * n - 8:, n - 8:n], H[n - 8:n, 2 * n - 8:] = J, J.conj().T
    return H


def halves(H, h=1e-5):
    """The four light waves at rest, taken apart by hand: for the left ones (spin against the way they run) and the right ones the speed, least
    and most over three directions, and the share on the voxel's side."""
    e, V = np.linalg.eigh(H(np.zeros(3)))
    P = V[:, np.argsort(abs(e))[:4]]
    n, out = len(e) // 2, {"left": [], "right": []}
    for u in WAYS:
        D = P.conj().T @ ((H(h * u) - H(-h * u)) / (2 * h)) @ P
        S = P.conj().T @ np.kron(np.eye(n), np.tensordot(u, SG, 1)) @ P
        c, U = np.linalg.eigh((D @ S + S @ D) / 2)            # a wave's speed along u times its spin along u
        for name, cut in (("left", c < 0), ("right", c > 0)):
            Q = P @ U[:, cut]
            assert Q.shape[1] == 2, c
            out[name].append((float(np.min(abs(c[cut]))), float(np.max(abs(c[cut]))), float(np.sum(abs(Q[:n]) ** 2) / 2)))
    return {k: {"speeds": [min(x[0] for x in v), max(x[1] for x in v)], "voxel's share": [min(x[2] for x in v), max(x[2] for x in v)]} for k, v in out.items()}


def zone(H, size=8):
    """The lowest level at every wave number of the zone but nought, on size**3 numbers, and the wave number where it lies."""
    B = 2 * math.pi * np.linalg.inv(np.array([E4[1] - E4[0], E4[2] - E4[0], E4[3] - E4[0]])).T
    best = (9., None)
    for m in itertools.product(range(size), repeat=3):
        if any(m):
            q = [(x if x <= size // 2 else x - size) / size for x in m]
            k = q @ B
            v = float(np.min(abs(np.linalg.eigvalsh(H(k)))))
            if v < best[0]:
                best = (v, [round(x, 3) for x in q])
    return {"wave numbers": size ** 3 - 1, "lowest level": best[0], "at": best[1]}


def rest():
    rng, worst = np.random.default_rng(908), {"levels": 0., "speed": 0., "place": 0.}
    c0 = 4 / 3
    for _ in range(1000):
        d, r, a, g, b = rng.uniform(-1, 1, 5)
        Rp, Rm = math.hypot(d + b, g + r), math.hypot(d - b, r - g)
        want = np.sort(np.repeat([a + Rp, a - Rp, -a + Rm, -a - Rm], 2))
        e = np.linalg.eigvalsh(pair(np.zeros(3), d, r, a, g, b))
        # the waves in which the two voxels of a cell beat against each other are 8 hops of store away and are taken out
        flat = np.kron(np.array([1, 1]) / 2 ** .5, np.eye(4))
        Q = np.kron(np.eye(2), flat)
        e = np.linalg.eigvalsh(Q @ pair(np.zeros(3), d, r, a, g, b) @ Q.T)
        worst["levels"] = max(worst["levels"], float(np.max(abs(e - want))))
        a = (Rp + Rm) / 2                                    # the weight set to nought
        fp, fm = math.atan2(g + r, d + b), math.atan2(r - g, d - b)
        got = halves(lambda k: pair(k, d, r, a, g, b, 0.) - (Rm - Rp) / 2 * np.eye(16))
        speed, apart = c0 * abs(math.cos((fp + fm) / 2)), abs(math.sin((fp - fm) / 2))
        worst["speed"] = max(worst["speed"], max(abs(x - speed) for hand in got.values() for x in hand["speeds"]))
        shares = sorted(x for hand in got.values() for x in hand["voxel's share"])
        worst["place"] = max(worst["place"], max(abs(x - y) for x, y in zip(shares, [(1 - apart) / 2] * 2 + [(1 + apart) / 2] * 2)))
    out = {"Q908: largest miss in 1,000 sets": worst, "Q909: share of draws under a limit": {}}
    for name, hand in (("with a hand", 1.), ("without", 0.)):
        count, total = np.zeros(2), 0
        for _ in range(20):
            d, r, a, g, b = rng.uniform(-1, 1, (5, 2000000))
            r, g = hand * r, hand * g
            w = abs(abs(a) - (np.hypot(d + b, g + r) + np.hypot(d - b, r - g)) / 2)
            count += [np.sum(w < 1e-3), np.sum(w < 1e-4)]
            total += len(w)
        out["Q909: share of draws under a limit"][name] = {"draws": total, "one in, under 1e-3 hop": float(total / count[0]), "one in, under 1e-4 hop": float(total / count[1]), "times fewer": float(count[0] / count[1])}
    return out


def one():
    out = {}
    for motion in (1., 0.):
        def H(k):
            return pair(k, 0., 0., .5, -.5, 0., motion)
        e = np.sort(abs(np.linalg.eigvalsh(H(np.zeros(3)))))
        got = halves(H)
        out["with its part in motion" if motion else "without"] = {
            "levels at rest": e[:8].tolist(), "halves": got, "zone": zone(H)}
    return out


def short():
    """The voxel's side with one hand taken out: only the waves of the other are left."""
    U = np.array([[1, 1], [1, -1]]) / 2 ** .5
    keep = np.kron(I2, np.kron(U[:, :1], I2))
    out = {"levels at rest": {}}
    for M in (2., 4., 6.):
        def H(k, M=M):
            return keep.T @ side(k, np.array([M]), np.zeros(1), E4) @ keep
        out["levels at rest"][str(M)] = np.linalg.eigvalsh(H(np.zeros(3))).tolist()

    def two(k):
        return keep.T @ side(k, np.array([4.]), np.zeros(1), E4) @ keep
    u, h = np.array([0, 0, 1.]), 1e-4
    D = (two(h * u) - two(-h * u)) / (2 * h)
    hands = {}
    for name, v in (("neighbors in step", [1, 1]), ("neighbors against each other", [1, -1])):
        P = np.kron(np.array(v)[:, None] / 2 ** .5, I2)
        hands[name] = [float(x) for x in np.diag((P.T @ D @ P).real @ Z.real)]
    out["speed times spin along the way, for each of the two"] = hands
    # lines: wave numbers with p1 + p2 = 0 for the first two ports and cos p1, cos p3 on an ellipse
    B = np.linalg.pinv(np.array(E4))
    line, worst = 0, 0.
    for x in np.linspace(-1, 1, 41):
        for y in np.roots([1, -2 / 3 * x, x * x - 4 / 3]):
            if abs(np.imag(y)) < 1e-12 and abs(np.real(y)) <= 1:
                p1, p3 = math.acos(x), math.acos(float(np.real(y)))
                k = B @ np.array([p1, -p1, p3, -p3])
                if np.linalg.norm([math.sin(p1), math.sin(p3)]) > 1e-6:
                    line += 1
                    worst = max(worst, float(np.min(abs(np.linalg.eigvalsh(two(k))))))
    out["on a line of other wave numbers"] = {"points": line, "largest of their lowest levels": worst}
    return out


def touch():
    """What a touch of two surfaces gives between the two modes of each, in step. A voxel's wave at a place in the direction f from its middle is
    (c1 + c2 i s.f) times a spin. For the gap that place lies in the direction -f. The touch leaves the spin alone (1) or turns it about f (i s.f)."""
    parts = {"plain a": Z, "preference g": ZX, "blind b": I2.astype(complex), "a hand of the boundary's own": X}
    out = {}
    for name, way in (("voxel to gap", -1), ("sheet to sheet on one side", 1)):
        for what in ("spin alone", "spin turned"):
            A = np.zeros((4, 4), complex)
            for f in E4:
                turn = 1j * np.tensordot(f, SG, 1)
                here, there = np.hstack([I2, turn]), np.hstack([I2, way * turn])
                A += there.conj().T @ (I2 if what == "spin alone" else turn) @ here / 4
            got = {k: complex(np.trace(np.kron(P, I2).conj().T @ A) / 4) for k, P in parts.items()}
            assert np.max(abs(A - sum(v * np.kron(parts[k], I2) for k, v in got.items()))) < 1e-14
            out["%s, %s" % (name, what)] = {k: round(v.real, 12) + 0. for k, v in got.items() if abs(v) > 1e-12}
    return out


def least(M, up, down, j_up, j_down):
    """The weight at rest of a row: the smallest size that a chain with one number a place gives to a wave."""
    n = len(M)
    A = np.diag(M) + np.diag(np.r_[up[:n // 2 - 1], j_up, up[n // 2 - 1:]], 1) + np.diag(np.r_[down[:n // 2 - 1], j_down, down[n // 2 - 1:]], -1)
    return float(np.linalg.svd(A, compute_uv=False)[-1])


def allowed(f):
    """The largest x with f(x) = SHARE, by halving."""
    lo, hi = 1e-9, .99
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if f(mid) < SHARE else (lo, mid)
    return lo


def row():
    out = {"Q912: what may be off": {}, "Q914: random settings": {}}
    for N in range(1, 9):
        n = 2 * N
        ones = np.ones(n - 2)
        hand = allowed(lambda x: least(np.zeros(n), ones, x * ones, 1., x))
        miss = allowed(lambda x: least(x * np.ones(n), ones, 0 * ones, 1., 0.))
        out["Q912: what may be off"][N] = {"wrong-hand share": hand, "by the rule": SHARE ** (1 / N), "miss of the balance": miss, "by its rule": SHARE ** (1 / (2 * N)),
                                          "missing from a quarter turn, degrees": 2 * math.degrees(math.atan(hand))}
    rng = np.random.default_rng(914)
    for N in range(2, 9):
        got = []
        for _ in range(1000):
            n = 2 * N
            M = rng.uniform(-.2, .2, n)
            a, w = .4 * rng.uniform(.8, 1.2, n - 2), .5 * rng.uniform(.8, 1.2, n - 2)
            j = rng.uniform(.8, 1.2)
            got.append(least(M, -(a + w), -(a - w), j, j))
        got = np.array(got)
        out["Q914: random settings"][N] = {"under 1e-4 hop": float(np.mean(got < 1e-4)), "middle one": float(np.median(got)), "nine in ten between": [float(np.quantile(got, .05)), float(np.quantile(got, .95))]}
    got = []
    for _ in range(1000):
        d = rng.uniform(-.2, .2)
        a, g = .5 * rng.uniform(.8, 1.2, 2)
        got.append(abs(a - math.hypot(d, g)))
    out["Q914: random settings"]["1, set as in Q910 and off by as much"] = {"under 1e-4 hop": float(np.mean(np.array(got) < 1e-4)), "middle one": float(np.median(got))}
    return out


def words():
    """With this sign of the wound step the left half sits on the voxel's side. wo_strand.py has the other sign, the mirror image of this."""
    out = {}
    for N in (5, 6, 7):
        M, w = np.full(N, 4.), np.full(N, -.5)
        e = np.sort(abs(np.linalg.eigvalsh(rows(np.zeros(3), M, w))))
        out[N] = {"weight": least(np.zeros(2 * N), np.full(2 * N - 2, -.9), np.full(2 * N - 2, .1), 1., 1.), "the full net at rest": e[:6].tolist()}
    M, w = np.full(6, 4.), np.full(6, -.5)
    out["six waves a port, zone"] = zone(lambda k: rows(k, M, w))
    out["six waves a port, not wound: levels at rest"] = np.sort(abs(np.linalg.eigvalsh(rows(np.zeros(3), M, 0 * w))))[:8:2].tolist()
    out["six waves a port, halves"] = halves(lambda k: rows(k, M, w))
    return out


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    out = {"rest": rest, "one": one, "short": short, "touch": touch, "row": row, "words": words}[task]()
    out["seconds"] = round(time.time() - start, 1)
    print(json.dumps(out, indent=1))
    with open(os.path.join(HERE, "out", "box_%s.json" % task), "w") as f:
        json.dump(out, f, indent=1)
