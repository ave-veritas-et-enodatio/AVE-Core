"""Many ends of two-wire lines at once, where a full twist in a line counts plus (the plain rule) or minus: do they run in step, and is light left free?

Usage: mi_ends.py <command> [arguments] <folder for the output>
  one                          one plain end: its levels, its spin, and whether ends that do not push each other have a least energy (Q437)
  instep                       the plain medium at rest with all 24 ways to stand, at most one end on a grain, for many costs (Q438)
  block                        a closed block of 2 x 2 x 3 grains worked exactly, against the mean field of the same block (Q439)
  tremble <points>             the harmonic trembling about the mean field, on a grid of points^3 waves (Q439)
  random <part>                the plain medium with the strengths of the random media of ../single/first_<part>.json (Q440)
  net <m>                      the balanced four-port surface, m = twice the grains in a voxel radius, gaps closed to ends (Q441)
  push                         a push V between like ends on neighboring grains and a pull between unlike ones (Q442)
  ring <keep> <points> <longest>  with the minus: what half a turn of phase round a ring costs, for an endless cross-section (Q443)
  pull <points>                with the minus: the pull between two like ends on one grain that pairs them (Q444)
  sea <points>                 with the minus: how many ends stand on a grain once they have filled up (added after)
keep: full (all 24 ways to stand) or short (the four lowest).
Energies are in units of D/3 = hbar v/a, lengths in grains.

The medium and its frames come from ../single/sg_ends.py. A plain medium is the same medium with every sign set to plus; its ends are then
particles that do not exclude each other. In the mean field each grain has a state of its own, z |no end> + u_g |minus end, frame g> + w_g |plus end, frame g>,
and the sum of the energies is brought down one grain after the other, each time to the least it can be with its neighbors held."""
import itertools, json, math, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh, spsolve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "single"))
from sg_ends import FRAMES, IN_PLANE, PLAIN, TURNS, bottom, cost_for, grain_points, look, moves_of, pieces, turn  # noqa: E402

ALPHA = 1 / 137.036
ROCK_SALT = 1.747565                                                                            # Madelung's number for charges that take turns on a cubic grid (standard)
WAYS = [tuple(int(s * (i == a)) for i in range(3)) for a in range(3) for s in (1, -1)]         # the six steps
PARTNER = np.array([look(g @ IN_PLANE)[0] for g in FRAMES])                                    # how the plus end of a new strip stands, if the minus end stands as g
NORMAL, FLOW, LINE = [np.array([R[:, i] for R in TURNS]) for i in range(3)]                     # the three directions of an end, for each way to stand
SIDES = {"cheap side": -0.5, "dear side": 0.5}


# ---------------------------------------------------------------- the plain medium

def plain_spot(medium):
    """Turning on the spot, with every sign plus."""
    S = np.zeros((24, 24), complex)
    for b, h, t in moves_of(medium, 1):
        if b == (0, 0, 0):
            for i, g in enumerate(FRAMES):
                S[look(g @ h)[0], i] -= t
    return S


def plain_steps(medium):
    """For each of the six steps: the strength with which an end takes it, and whether a new strip lies along it from the minus to the plus end; for each way to stand."""
    run = np.array([sum(t * (abs(D @ np.array(d)) == 1) for D, t in ((LINE, medium["slide"]), (NORMAL, medium["step"][0]), (FLOW, medium["step"][1]))) for d in WAYS], float)
    lie = np.array([(LINE @ np.array(d) == 1) * medium["pair"] for d in WAYS], float)
    return run, lie


def plain_lightest(medium):
    """Energy of the lightest plain end at rest without pair-making, for a cost of nought."""
    run, _ = plain_steps(medium)
    return float(np.linalg.eigvalsh(plain_spot(medium) - np.diag(run.sum(0)))[0])


def plain_costs(medium=PLAIN):
    """What a plain end costs on the two sides, if an end with the minus costs -1/2 and +1/2 at rest there. The added cost is the same for both rules."""
    return {side: cost_for(medium, level) + plain_lightest(medium) for side, level in SIDES.items()}


def lowest_form(medium, cost, waves):
    """Ends that do not push each other are a sum over waves of quadratic forms. They have a least energy only if every form is positive; the lowest value and its wave."""
    S, (run, lie), low = plain_spot(medium), plain_steps(medium), []
    for k in waves:
        turn_by = np.exp(1j * np.array(WAYS) @ np.array(k))[:, None]
        E, back = [S + np.diag(cost - (run * c).sum(0)) for c in (turn_by.conj(), turn_by)]
        X = np.zeros((24, 24), complex)
        X[np.arange(24), PARTNER] = -(lie * turn_by).sum(0)
        low.append(float(np.linalg.eigvalsh(np.block([[E, X], [X.conj().T, back.conj()]]))[0]))
    n = int(np.argmin(low))
    return low[n], [float(x) for x in waves[n]]


def corner(points):
    """Waves from rest to the shortest, one of each kind that the cube's turns and mirrors make alike."""
    return [k for k in itertools.product(np.linspace(0, math.pi, points), repeat=3) if k[0] >= k[1] >= k[2]]


# ---------------------------------------------------------------- Q437

def run_one(folder):
    S = plain_spot(PLAIN)
    run, lie = plain_steps(PLAIN)
    e, u = np.linalg.eigh(S - np.diag(run.sum(0)))
    low = u[:, 0]
    turned = max(abs(np.array([low[look(turn(axis, 90) @ g)[0]] for g in FRAMES]) - low).max() for axis in (1, 2, 3))
    minus = np.linalg.eigvalsh(sum(-t * np.array([[s * (j == i) for i in range(24)] for j, s in [look(g @ h) for g in FRAMES]]) for b, h, t in moves_of(PLAIN, 1)))
    out = {"plain end at rest, levels for a cost of nought": np.unique(e.round(9)).tolist(), "states at the lowest": int((abs(e - e[0]) < 1e-9).sum()),
           "change of the lightest state under a quarter turn of space": float(turned), "with the minus, lowest": float(minus[0]), "the same by the formula": -bottom(PLAIN),
           "plain end lower by": float(minus[0] - e[0]), "by hand": 6 * (2 - math.sqrt(2)), "cost of a plain end": plain_costs()}
    for side, K in plain_costs().items():
        value, wave = lowest_form(PLAIN, K - plain_lightest(PLAIN), corner(7))
        out["least of the quadratic forms, " + side] = {"value": value, "at the wave": wave, "by hand, K - D": K - PLAIN["pair"]}
    save(folder, "one", out)


# ---------------------------------------------------------------- the mean field with all 24 ways to stand

class Cell:
    """Eight grains, 2 x 2 x 2, repeated without end; a batch of media (or costs) and of starts is worked at once. No grain is its own neighbor, so a step on the even or on
    the odd grains always brings the energy down."""

    def __init__(self, media, costs, starts, seed):
        self.shape = (len(media), starts, 8)
        self.level, self.V = np.linalg.eigh(np.array([plain_spot(m) + c * np.eye(24) for m, c in zip(media, costs)]))
        both = [plain_steps(m) for m in media]
        self.run, self.lie = np.array([b[0] for b in both]), np.array([b[1] for b in both])    # media, steps, ways to stand
        self.next = np.array([[x ^ (1 << (i // 2)) for i in range(6)] for x in range(8)])       # with two grains a side, a step either way leads to the same neighbor
        self.even = np.array([x for x in range(8) if bin(x).count("1") % 2 == 0])
        self.odd = np.array([x for x in range(8) if bin(x).count("1") % 2 == 1])
        rng = np.random.default_rng(seed)
        v = rng.normal(size=self.shape + (49,)) + 1j * rng.normal(size=self.shape + (49,))
        v[..., 0] *= np.array([0.3, 1, 3, 10, 30, 100])[np.arange(starts) % 6][None, :, None]  # from nearly full to nearly empty
        v /= np.linalg.norm(v, axis=-1, keepdims=True)
        self.z, self.u, self.w = v[..., 0], v[..., 1:25], v[..., 25:]
        self.lean = np.zeros((starts, 3))                                                       # what a plus end picks up in phase along a step in each direction

    def part(self, which):
        """Some of the media, or the best start of every medium three times over."""
        new = object.__new__(Cell)
        new.__dict__.update(self.__dict__)
        for name in ("level", "V", "run", "lie", "z", "u", "w"):
            setattr(new, name, getattr(self, name)[which])
        new.shape = new.z.shape
        return new

    def fields(self, x):
        """What the neighbors of the grains x offer to a minus and to a plus end there."""
        a, b = self.z.conj()[..., None] * self.u, self.z.conj()[..., None] * self.w
        A, B = 0, 0
        for i, d in enumerate(WAYS):
            y, c = self.next[x, i], np.exp(1j * self.lean @ np.array(d))[None, :, None, None]
            r, l = self.run[:, None, None, i], self.lie[:, None, None, i]
            A = A - r * a[:, :, y] * c.conj() - l * b.conj()[:, :, y][..., PARTNER] * c
            B = B - r * b[:, :, y] * c - (l * a.conj()[:, :, y])[..., PARTNER] * c              # turning in the plane twice leads back, so the same list serves both ways
        return A, B

    def settle(self, x):
        """Each grain of x to its least energy. That energy lies d below the lowest level the grain has by itself, and d solves one equation, whose left side
        rises and bends down; Newton's steps from below come to it without passing it."""
        A, B = self.fields(x)
        f = np.concatenate([np.einsum("mgi,msxg->msxi", self.V.conj(), F) for F in (A, B)], -1)
        level = np.concatenate([self.level, self.level], -1)[:, None, None, :]
        top = np.minimum(0, self.level[:, 0])[:, None, None]
        gap, f2 = level - top[..., None], abs(f) ** 2
        alone = f2.sum(-1) < 1e-120                                                              # nothing offered: the grain stays as it is
        f2 = np.where(alone[..., None], 1.0, f2)
        far = gap - top[..., None]
        room = far ** 2 + 4 * (top[..., None] * gap + f2)
        d = (2 * (top[..., None] * gap + f2) / (far + np.sqrt(np.maximum(room, 0)))).max(-1)     # the root for each level alone; the largest is still below the true one
        for _ in range(200):
            part = f2 / (d[..., None] + gap)
            step = (top + part.sum(-1) - d) / (1 + (part / (d[..., None] + gap)).sum(-1))
            d = d + step
            if (abs(step) <= 1e-15 * d).all():
                break
        d = d[..., None] + gap
        z = 1 / np.sqrt(1 + (f2 / d ** 2).sum(-1))
        c = -f / d * z[..., None]
        new = [np.einsum("mgi,msxi->msxg", self.V, c[..., s]) for s in (slice(0, 24), slice(24, 48))]
        self.z[:, :, x] = np.where(alone, self.z[:, :, x], z)
        self.u[:, :, x], self.w[:, :, x] = [np.where(alone[..., None], old[:, :, x], v) for old, v in zip((self.u, self.w), new)]

    def energy(self):
        """Energy a grain."""
        x = np.arange(8)
        A, B = self.fields(x)
        a, b = self.z.conj()[..., None] * self.u, self.z.conj()[..., None] * self.w
        spot = sum((abs(np.einsum("mgi,msxg->msxi", self.V.conj(), F)) ** 2 * self.level[:, None, None]).sum((-1, -2)) for F in (self.u, self.w))
        return (spot + ((a.conj() * A).sum((-1, -2)) + (b.conj() * B).sum((-1, -2))).real) / 8

    def run_down(self, sweeps, small=1e-13):
        """All media together, each until fifty sweeps no longer lower its energy."""
        old, live, done = self.energy(), np.arange(self.shape[0]), 0
        while len(live) and done < sweeps:
            some = self.part(live)
            for _ in range(50):
                some.settle(self.even)
                some.settle(self.odd)
            self.z[live], self.u[live], self.w[live] = some.z, some.u, some.w
            new, done = some.energy(), done + 50
            fell = (old[live] - new).max(1)
            old[live] = new
            live = live[fell >= small]
        return done, len(live)

    def stiffness(self, lean=0.1):
        """The best state of every medium, led into a phase that rises evenly along each axis in turn: energy a grain over 1 - cos(rise)."""
        e = self.energy()
        best = e.argmin(1)
        new = self.part(slice(None))
        for name in ("z", "u", "w"):
            setattr(new, name, np.repeat(getattr(self, name)[np.arange(len(best)), best][:, None], 3, 1))
        new.lean = lean * np.eye(3)
        new.shape = new.z.shape
        new.run_down(6000)
        return (new.energy() - e.min(1)[:, None]) / (1 - math.cos(lean))

    def read(self, m):
        """The best start of medium m: ends to a grain, amplitude between no end and one end, and whether neighbors share one phase."""
        e = self.energy()[m]
        s = int(np.argmin(e))
        a = self.z[m, s].conj()[:, None] * self.u[m, s]
        b = self.z[m, s].conj()[:, None] * self.w[m, s]
        n = (abs(self.u[m, s]) ** 2 + abs(self.w[m, s]) ** 2).sum(-1)
        size = np.sqrt((abs(a) ** 2 + abs(b) ** 2).sum(-1))
        phase = [np.vdot(np.r_[a[x], b[x].conj()], np.r_[a[y], b[y].conj()]) / max(size[x] * size[y], 1e-300) for x in range(8) for y in self.next[x]]
        return {"energy a grain": float(e[s]), "ends to a grain": [float(n.min()), float(n.max())], "amplitude between no end and one end": [float(size.min()), float(size.max())],
                "neighbors alike in phase, least": float(min(p.real for p in phase)), "starts that reach it": int((e < e[s] + 1e-6).sum()), "of": self.shape[1]}


def kind(r):
    n, a = r["ends to a grain"], r["amplitude between no end and one end"]
    if a[0] > 1e-3:
        return "in step" if r["neighbors alike in phase, least"] > 0 else "in step, with a sign that changes from grain to grain"
    if a[1] < 1e-3 and n[1] < 1e-3:
        return "empty"
    if a[1] < 1e-3 and n[0] > 1 - 1e-3:
        return "full"
    return "other"


def run_instep(folder):
    costs = list(plain_costs().values()) + [2.9] + [float(k) for k in range(2, -15, -1)] + [-14.9, 3.1, -15.1]
    names = list(plain_costs()) + ["%g" % k for k in costs[2:]]
    cell = Cell([PLAIN] * len(costs), [K - plain_lightest(PLAIN) for K in costs], 6, 437)
    sweeps, left = cell.run_down(6000)
    assert not left
    stiff, out = cell.stiffness(), {"sweeps": sweeps}
    for i, (name, K) in enumerate(zip(names, costs)):
        r = dict(cell.read(i), **{"stiffness along the three axes": stiff[i].tolist()})
        out[name] = dict(r, cost=K, kind=kind(r), **{"by hand": {"ends to a grain": min(max((3 - K) / 18, 0), 1), "energy a grain": -(3 - K) ** 2 / 36 if -15 < K < 3 else min(K + 6, 0)}})
    save(folder, "instep", out)


# ---------------------------------------------------------------- Q440

def run_random(part, folder):
    with open(os.path.join(HERE, "..", "single", "first_%d.json" % part)) as f:
        rows = [r for r in json.load(f)["rows"] if r["found"] == "at rest" and round(r["pairs_of_levels_that_change"]) == 1]
    media = [dict(turn=tuple(r["turn"]), slide=r["slide"], step=tuple(r["step"]), pair=r["pair"], shared=r["shared"], electric=0.0) for r in rows]
    costs = [r["cost_there"] + bottom(m) for r, m in zip(rows, media)]                           # cost_there is counted from an end at rest without pair-making
    cell = Cell(media, costs, 12, [440, part])
    sweeps, left = cell.run_down(6000)
    assert not left
    stiff, out, count = cell.stiffness(), [], {}
    for i, (r, m) in enumerate(zip(rows, media)):
        got = cell.read(i)
        k = kind(got)
        count[k] = count.get(k, 0) + 1
        reach, alike = 2 * (m["slide"] + sum(m["step"])), costs[i] - 2 * (m["turn"][0] * math.cos(math.radians(90) * m["shared"]) + m["turn"][1] + m["turn"][2])
        n = min(max((reach + m["pair"] - alike) / 2 / (reach + m["pair"]), 0), 1)
        got["by hand, for ends that stand every way alike"] = alike * n - (reach + m["pair"]) * n * (1 - n)  # an upper bound
        if k == "empty":                                                                         # added after: no wave of any length comes up by itself either
            _, wave = lowest_form(m, costs[i], corner(9))
            down = minimize(lambda k: lowest_form(m, costs[i], [k])[0], wave, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-9, "initial_simplex": np.array(wave) + 0.2 * np.eye(4, 3)})
            got["least of the quadratic forms"], got["at the wave"] = float(down.fun), down.x.tolist()
        if k.startswith("in step"):                                                              # with light as fast as the ends' top speed, a third of the pair strength
            got["light's rest rate along the three axes, c/a"] = [math.sqrt(4 * math.pi * ALPHA * 3 * j / m["pair"]) for j in stiff[i]]
        out.append(dict(got, kind=k, stiffness=stiff[i].tolist(), cost_with_the_minus=r["cost_there"], cost_of_a_plain_end=costs[i] + plain_lightest(m), turn=r["turn"], shared=r["shared"], pair=r["pair"], slide=r["slide"], step=r["step"]))
    save(folder, "random_%d" % part, {"media": len(rows), "sweeps": sweeps, "kinds": count, "rows": out})


# ---------------------------------------------------------------- the plain end's lightest state only: three states to a grain

HOP, PAIR = 1.0, 0.5                                                                            # strengths of one link; they follow from the 24 ways (checked in `reduced`)
UP, DOWN = [np.array([[0, i == 0, i == 1], [0, 0, 0], [0, 0, 0]], float) for i in range(2)]     # take away a plus end, a minus end; states: none, plus, minus
CHARGE = np.diag([0.0, 1, -1])


def reduced(medium=PLAIN):
    """The two strengths of a link, from the lightest state."""
    run, lie = plain_steps(medium)
    e, u = np.linalg.eigh(plain_spot(medium))
    low = u[:, 0]
    hop = [float((abs(low) ** 2 * r).sum()) for r in run]
    pair = [abs((low.conj() * l * low.conj()[PARTNER]).sum()) for l in lie]
    return hop, [float(p) for p in pair], [float(e[0]), float(e[abs(e - e[0]) > 1e-9][0])]


def links_of(shape):
    """The links of a closed block: from, to, direction, and whether the link passes the seam."""
    places = list(itertools.product(*[range(n) for n in shape]))
    number = {p: i for i, p in enumerate(places)}
    out = []
    for p in places:
        for a in range(3):
            q = tuple((c + (i == a)) % shape[i] for i, c in enumerate(p))
            out.append((number[p], number[q], a))
    return out, len(places)


def three_state_mean_field(level, links, grains, phase, push, starts, seed, sweeps=20000):
    """Least energy with a state of its own on every grain. level: energy of a plain end on the spot; phase: what a plus end picks up along a link in each direction."""
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(starts, grains, 3)) + 1j * rng.normal(size=(starts, grains, 3))
    v[:, :, 0] *= 10.0 ** rng.uniform(-1, 1.5, starts)[:, None]
    v /= np.linalg.norm(v, axis=-1, keepdims=True)
    near = [[] for _ in range(grains)]
    for x, y, a in links:
        near[x].append((y, np.exp(-1j * phase[a])))                                            # a plus end that comes from y to x runs against the link
        near[y].append((x, np.exp(1j * phase[a])))
    assert all(x != y for x, y, _ in links)

    def one(x):
        p, m, q = 0, 0, 0
        for y, c in near[x]:
            z, up, down = [v[:, y, i] for i in range(3)]
            a, b = z.conj() * up, z.conj() * down
            p = p - HOP * c * a - PAIR * c * b.conj()
            m = m - HOP * np.conj(c) * b - PAIR * np.conj(c) * a.conj()
            q = q + abs(up) ** 2 - abs(down) ** 2
        return p, m, q

    def energy():
        e = level * (1 - abs(v[:, :, 0]) ** 2).sum(1)
        for x in range(grains):
            p, m, q = one(x)
            a, b = v[:, x, 0].conj() * v[:, x, 1], v[:, x, 0].conj() * v[:, x, 2]
            e = e + (a.conj() * p + b.conj() * m).real + push / 2 * q * (abs(v[:, x, 1]) ** 2 - abs(v[:, x, 2]) ** 2)
        return e

    old = energy()
    for n in range(1, sweeps + 1):
        for x in range(grains):
            p, m, q = one(x)
            H = np.zeros((starts, 3, 3), complex)
            H[:, 1, 0], H[:, 2, 0], H[:, 0, 1], H[:, 0, 2] = p, m, np.conj(p), np.conj(m)
            H[:, 1, 1], H[:, 2, 2] = level + push * q, level - push * q
            v[:, x] = np.linalg.eigh(H)[1][:, :, 0]
        if n % 25 == 0:
            new = energy()
            if (old - new).max() < 1e-13:
                break
            old = new
    e = energy()
    s = int(np.argmin(e))
    return float(e[s]), v[s], int((e < e[s] + 1e-7).sum())


# ---------------------------------------------------------------- Q439

def exact(level, links, grains, phase, charge, push=0.0, want=1):
    """The lowest levels of a closed block with a given whole charge, all states kept."""
    digits = np.array(np.unravel_index(np.arange(3 ** grains), (3,) * grains)).T.astype(np.int8)
    total = (digits == 1).sum(1) - (digits == 2).sum(1)
    keep = np.flatnonzero(total == charge)
    digits = digits[keep]
    weight = 3 ** np.arange(grains - 1, -1, -1)
    rows, cols, vals = [], [], []

    def add(mask, x, new_x, y, new_y, amount):
        have = np.flatnonzero(mask)
        there = keep[have] + (new_x - digits[have, x].astype(int)) * weight[x] + (new_y - digits[have, y].astype(int)) * weight[y]
        rows.append(np.searchsorted(keep, there))
        cols.append(have)
        vals.append(np.full(len(have), amount, complex))

    spot = level * (digits > 0).sum(1).astype(float)
    sign = (digits == 1).astype(int) - (digits == 2).astype(int)
    for x, y, a in links:
        c = np.exp(1j * phase[a])
        X, Y = digits[:, x], digits[:, y]
        spot += push * sign[:, x] * sign[:, y]
        add((X == 1) & (Y == 0), x, 0, y, 1, -HOP * c)
        add((X == 0) & (Y == 1), x, 1, y, 0, -HOP * np.conj(c))
        add((X == 2) & (Y == 0), x, 0, y, 2, -HOP * np.conj(c))
        add((X == 0) & (Y == 2), x, 2, y, 0, -HOP * c)
        add((X == 0) & (Y == 0), x, 2, y, 1, -PAIR * c)
        add((X == 2) & (Y == 1), x, 0, y, 0, -PAIR * np.conj(c))
        add((X == 0) & (Y == 0), x, 1, y, 2, -PAIR * np.conj(c))
        add((X == 1) & (Y == 2), x, 0, y, 0, -PAIR * c)
    H = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), (len(keep),) * 2) + sp.diags(spot)
    assert abs(H - H.conj().T).max() < 1e-12
    e = eigsh(H, want, which="SA", v0=np.random.default_rng(5).normal(size=len(keep)) + 0j, tol=1e-11, return_eigenvectors=False)
    return np.sort(e), len(keep)


def quadratic(level, links, grains, phase):
    """Least energy of the block if ends did not push at all: the sum of its springs. Only where it is stable."""
    E, X = level * np.eye(grains, dtype=complex), np.zeros((grains, grains), complex)
    for x, y, a in links:
        c = np.exp(1j * phase[a])
        E[y, x] -= HOP * c
        E[x, y] -= HOP * np.conj(c)
        X[y, x] -= PAIR * c                                                                     # plus end at y, minus end at x
        X[x, y] -= PAIR * np.conj(c)
    form = np.block([[E, X], [X.conj().T, E]])                                                 # minus ends move with the conjugate of E, and read as places left empty with E again
    flip = np.kron(np.diag([1, -1]), np.eye(grains))
    w = np.linalg.eigvals(flip @ form)
    assert np.linalg.eigvalsh((form + form.conj().T) / 2)[0] > 0 and abs(form - form.conj().T).max() < 1e-12
    return float((abs(w.real).sum() - np.trace(form).real) / 2)


def run_block(folder):
    shape = (2, 2, 3)
    links, grains = links_of(shape)
    out = {"grains": shape, "links": len(links), "strengths of a link from the 24 ways, and the two lowest levels on the spot": reduced()}
    level_of = lambda K: K + 6 * HOP
    for name, K in list(plain_costs().items()) + [("cost of plus ten", 10.0)]:
        r = {"cost": K}
        for turned, angle in (("no turn", 0.0), ("half a turn", math.pi)):
            phase = (0, 0, angle / shape[2])
            e, n = exact(level_of(K), links, grains, phase, 0)
            m, v, same = three_state_mean_field(level_of(K), links, grains, phase, 0.0, 12, 439)
            r[turned] = {"exact": float(e[0]), "states": n, "mean field": m, "starts that reach it, of 12": same}
        r["half a turn costs, exact"] = r["half a turn"]["exact"] - r["no turn"]["exact"]
        r["half a turn costs, mean field"] = r["half a turn"]["mean field"] - r["no turn"]["mean field"]
        if r["half a turn costs, mean field"] > 1e-9:
            r["exact over mean field"] = r["half a turn costs, exact"] / r["half a turn costs, mean field"]
        r["lowest with charge one and two, above neutral"] = [float(exact(level_of(K), links, grains, (0, 0, 0), c)[0][0] - r["no turn"]["exact"]) for c in (1, 2)]
        if K > 3:
            r["half a turn costs, harmonic"] = quadratic(level_of(K), links, grains, (0, 0, math.pi / 3)) - quadratic(level_of(K), links, grains, (0, 0, 0))
        r["exact with the turn at the seam only"] = float(exact(level_of(K), [(x, y, 2 if a == 2 and x % shape[2] == shape[2] - 1 else 0) for x, y, a in links], grains, (0, 0, math.pi), 0)[0][0])
        out[name] = r
    out["cost of half a turn at plus ten over that on the cheap side"] = out["cost of plus ten"]["half a turn costs, exact"] / out["cheap side"]["half a turn costs, exact"]
    save(folder, "block", out)


def trembling(level, grids, shares=True):
    """Harmonic trembling about the uniform mean-field state, for the waves of a grid: the share of grains out of that state, the softest rate, the change of the energy a grain."""
    links, grains = links_of((2, 2, 2))
    _, v, _ = three_state_mean_field(level, links, grains, (0, 0, 0), 0.0, 6, 1)
    first = v[0] * np.exp(-1j * np.angle(v[0, 0]))
    back = np.exp(-0.5j * (np.angle(first[1]) - np.angle(first[2])))                             # the common phase of the medium is free; take it as nought
    first = np.array([abs(first[0]), first[1] * back, first[2] / back])
    basis = np.linalg.qr(np.c_[first, np.eye(3)])[0][:, :3]
    basis[:, 0] = first
    inside = lambda O: basis.conj().T @ O @ basis
    up, down = inside(UP), inside(DOWN)
    dag = lambda O: O.conj().T
    terms = [(-HOP, dag(up), up), (-HOP, up, dag(up)), (-HOP, dag(down), down), (-HOP, down, dag(down)),
             (-PAIR, dag(down), dag(up)), (-PAIR, down, up), (-PAIR, dag(up), dag(down)), (-PAIR, up, down)]
    spot = inside(np.diag([0, level, level])).astype(complex)
    for c, A, B in terms:                                                                        # each grain has three links on either side
        spot += 3 * c * (A * B[0, 0] + B * A[0, 0])
    assert abs(spot[1:, 0]).max() < 1e-5                                                         # the mean-field state is the lowest of its own field
    waves = np.exp(1j * np.array(list(itertools.product(*grids)))).sum(1)[:, None, None]         # all three directions are alike, so only this sum counts

    def blocks(s):
        hop, make = (spot[1:, 1:] - spot[0, 0] * np.eye(2))[None], np.zeros((1, 2, 2), complex)
        for c, A, B in terms:                                                                    # column 0 makes an excited grain, row 0 takes one away
            hop = hop + c * (s * np.outer(A[1:, 0], B[0, 1:]) + s.conj() * np.outer(B[1:, 0], A[0, 1:]))
            make = make + c * s * np.outer(A[1:, 0], B[1:, 0])
        return hop, make
    (h1, m1), (h2, m2) = blocks(waves), blocks(waves.conj())
    pair = m1 + m2.transpose(0, 2, 1)
    M = np.concatenate([np.concatenate([h1, pair], 2), np.concatenate([pair.conj().transpose(0, 2, 1), h2.transpose(0, 2, 1)], 2)], 1)
    assert abs(M - M.conj().transpose(0, 2, 1)).max() < 1e-9
    w, x = np.linalg.eig(np.array([1, 1, -1, -1])[None, :, None] * M)
    assert abs(w.imag).max() < 1e-5
    good = np.argsort(-w.real, 1)[:, :2]
    rate = np.take_along_axis(w.real, good, 1)
    out = {"change of the energy a grain": float((rate.sum(1) - np.trace(h1, axis1=1, axis2=2).real).mean() / 2)}
    if shares:                                                                                   # not at the wave without end, where the rate is nought
        size = np.take_along_axis(abs(x) ** 2, good[:, None, :], 2)
        away = size[:, 2:].sum(1)
        out.update({"share of grains out of their mean-field state": float((away / (size[:, :2].sum(1) - away)).sum(1).mean()), "softest rate met": float(rate.min()), "mean-field shares: none, plus, minus": (abs(first) ** 2).tolist()})
    return out


def run_tremble(points, folder):
    grid = (np.arange(points) + 0.5) * 2 * math.pi / points
    small = [np.arange(n) * 2 * math.pi / n for n in (2, 2, 3)]
    out = {"points a side": points}
    for side, K in plain_costs().items():
        out[side] = dict({"cost": K}, **trembling(K + 6 * HOP, [grid] * 3))
        links, grains = links_of((2, 2, 3))
        r = {"mean field": -(3 - K) ** 2 / 36, "exact": float(exact(K + 6 * HOP, links, grains, (0, 0, 0), 0)[0][0]) / grains}
        r["mean field with trembling"] = r["mean field"] + trembling(K + 6 * HOP, small, False)["change of the energy a grain"]
        out[side]["energy a grain of the block of 2 x 2 x 3, as a check"] = r
    save(folder, "tremble_%d" % points, out)


# ---------------------------------------------------------------- Q441

def run_net(m, folder):
    """Ends in the voxels only. In step, each grain's amplitude y = s c obeys y = f / (2 sqrt(e^2 + f^2)) with f three times the sum over its neighbors in the voxels."""
    s = grain_points(m)
    R, voxel = s.R, s.F > 1e-9                                                                   # the voxels' side, as in ../sides; a grain right on the surface counts as gap
    level = plain_costs()["cheap side"] + 6 * HOP
    P = sp.diags(voxel.astype(float))
    near = [(P @ t @ P).tocsr() for t in s.step]
    A = sum(t + t.T for t in near).tocsr()
    y = np.where(voxel, 0.4, 0.0)
    for n in range(20000):
        f = 3 * (A @ y)
        new = f / (2 * np.sqrt(level ** 2 + f ** 2))
        done = abs(new - y).max() < 1e-14
        y = new
        if done:
            break
    solid = math.sqrt(81 - level ** 2) / 18
    where = np.flatnonzero(voxel)
    pieces_, label = sp.csgraph.connected_components(A[where][:, where])
    J = [sp.diags(y) @ t @ sp.diags(y) * 3 for t in near]                                        # stiffness of every link, for each direction
    L = sum(j + j.T for j in J)
    L = (sp.diags(np.asarray(L.sum(1)).ravel()) - L).tocsr()
    main = where[label == np.argmax(np.bincount(label))]
    inner = main[1:]
    stiff = np.zeros((3, 3))
    drive = [np.asarray(j.sum(1)).ravel() - np.asarray(j.sum(0)).ravel() for j in J]             # what a phase that rises by one a step along axis a drives into each grain
    chi = np.zeros((3, s.N))
    for a in range(3):
        chi[a, inner] = spsolve(L[inner][:, inner].tocsc(), drive[a][inner])
        assert abs(L @ chi[a] - drive[a])[main].max() < 1e-8
    for a in range(3):
        for b in range(3):
            stiff[a, b] = J[a].sum() * (a == b) - drive[a] @ chi[b]
    stiff /= s.N
    J_eff, J_solid = float(np.trace(stiff) / 3), 3 * solid ** 2
    neck = 4 * R * J_eff                                                                         # four links from each voxel, length sqrt(3) R: energy of a long wave on both sides
    charging = ALPHA / R
    save(folder, "net_%d" % m, {"radius in grains": R, "share of grains in the voxels": float(voxel.mean()), "sweeps": n, "amplitude over that of a solid block, least and most": [float(y[main].min() / solid), float(y[main].max() / solid)],
                                "separate parts of the voxels' side in one repeat": int(pieces_), "stiffness, axis by axis, over that of a solid block": (stiff / J_solid).tolist(), "stiffness over that of a solid block": J_eff / J_solid,
                                "stiffness of a solid block": J_solid, "light's rest rate, solid block, c/a": math.sqrt(4 * math.pi * ALPHA * J_solid), "light's rest rate, c/a": math.sqrt(4 * math.pi * ALPHA * J_eff),
                                "coupling of two voxels through a neck": neck, "a voxel's charging energy, at most": charging, "neck over an eighth of it": neck / (charging / 8),
                                "ends to a grain, least and most": [float((0.5 - np.sign(level) * np.sqrt(np.maximum(0.25 - y[main] ** 2, 0))).min()), float((0.5 - np.sign(level) * np.sqrt(np.maximum(0.25 - y[main] ** 2, 0))).max())]})


# ---------------------------------------------------------------- Q442

def run_push(folder):
    links, grains = links_of((2, 2, 2))
    even = np.array([sum(p) % 2 == 0 for p in itertools.product(range(2), repeat=3)])
    out = {}
    for side, K in plain_costs().items():
        level = K + 6 * HOP

        def look_at(V):
            e, v, same = three_state_mean_field(level, links, grains, (0, 0, 0), V, 16, 442, 6000)
            q = abs(v[:, 1]) ** 2 - abs(v[:, 2]) ** 2
            a = np.sqrt(abs(v[:, 0]) ** 2 * (1 - abs(v[:, 0]) ** 2))
            r = {"push": V, "energy a grain": e / grains, "ends to a grain": float((1 - abs(v[:, 0]) ** 2).mean()), "amplitude, least": float(a.min()), "charge that takes turns": float(abs(q[even].mean() - q[~even].mean()) / 2),
                 "charge of every grain, size": [float(abs(q).min()), float(abs(q).max())], "starts that reach it, of 16": same}
            r["kind"] = "in step" if a.min() > 1e-3 and abs(q).max() < 1e-3 else "in step and taking turns" if a.min() > 1e-3 else "taking turns, whole charges" if abs(q).min() > 0.999 else "other"
            return r
        rows = [look_at(float(V)) for V in np.arange(0, 1.6001, 0.1).round(3)]
        edges = {}
        for a, b in zip(rows, rows[1:]):
            if a["kind"] != b["kind"]:
                lo, hi = a["push"], b["push"]
                for _ in range(12):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if look_at(mid)["kind"] == a["kind"] else (lo, mid)
                edges["%s -> %s" % (a["kind"], b["kind"])] = (lo + hi) / 2
        whole = level + (3 - K) ** 2 / 36                                                        # what taking turns has to win back, a grain
        out[side] = {"cost": K, "gives way at": edges, "by hand": whole / 3, "by hand, if the push falls as one over distance": whole / (ROCK_SALT / 2), "light's own push at one step": ALPHA, "rows": rows}
    save(folder, "push", out)


# ---------------------------------------------------------------- Q443

def run_ring(keep, points, longest, folder):
    """Half a turn of phase round a ring of L grains moves the waves along it by half a place. The sea is filled with the minus rule; energy for one grain of cross-section."""
    blocks = pieces(PLAIN, keep)
    n = len(blocks[(0, 0, 0)])
    grid = 2 * math.pi * (np.arange(points) + 0.5) / points
    half = grid[:points // 2]                                                                    # the levels are even in each of the two waves across
    across = [(x, y, 1 if x == y else 2) for i, x in enumerate(half) for y in half[:i + 1]]
    out = {"ways to stand": keep, "points across": points}
    for side, level in SIDES.items():
        cost = cost_for(PLAIN, level)
        C = cost * np.kron(np.diag([1, -1]), np.eye(n // 2))
        J = 3 * (3 - plain_costs()[side]) / 18 * (1 - (3 - plain_costs()[side]) / 18)
        r = {}
        for L in [l for l in (6, 12, 18, 24) if l <= longest]:
            e = []
            for turned in (0.0, 0.5):
                kz = 2 * math.pi * (np.arange(L) + turned) / L
                total = 0.0
                for x, y, times in across:
                    H = C + sum(B * np.exp(-1j * (x * d[0] + y * d[1]))[..., None, None] * np.exp(-1j * kz * d[2])[:, None, None] for d, B in blocks.items())
                    total += times * np.linalg.eigvalsh(H)[:, :n // 2].sum()
                e.append(total * 4 / points ** 2)
            plain = L * J * (1 - math.cos(math.pi / L))
            r[str(L)] = {"half a turn costs, with the minus": e[1] - e[0], "with the plain rule, mean field with the ends as at rest": plain, "ratio": abs(e[1] - e[0]) / plain}
        if "24" in r:
            r["falls from 12 to 24 by"] = abs(r["12"]["half a turn costs, with the minus"] / r["24"]["half a turn costs, with the minus"])
        out[side] = r
    save(folder, "ring_%s_%d_%d" % (keep, points, longest), out)


# ---------------------------------------------------------------- Q444

def run_pull(points, folder):
    """A pull U between two like ends on one grain. The half-full sea is on the point of pairing where 1/U is the largest eigenvalue of its answer to a pair field."""
    blocks = pieces(PLAIN, "short")
    pairs = [(a, b) for h in (0, 4) for a in range(h, h + 4) for b in range(a + 1, h + 4)]       # two different states of like ends; the states are counted as (spin, way in the body)
    spin = lambda a: (a % 4) // 2
    opposite = [i for i, (a, b) in enumerate(pairs) if spin(a) != spin(b)]
    waves = np.array(list(itertools.product(2 * math.pi * np.arange(points) / points, repeat=3)))
    out = {"points a side": points, "light's own push between ends one grain apart": ALPHA}
    for side, level in SIDES.items():
        C = cost_for(PLAIN, level) * np.kron(np.diag([1, -1]), np.eye(4))
        levels = lambda k: np.linalg.eigh(C + sum(B * np.exp(-1j * k @ np.array(d))[:, None, None] for d, B in blocks.items()))
        out[side] = {"cost without pair-making": cost_for(PLAIN, level) - bottom(PLAIN)}
        e, u = levels(waves)
        out[side]["gap between filled and empty"] = float((e[:, 4] - e[:, 3]).min())
        for name, whole in (("pairs at rest", (0, 0, 0)), ("pairs with one half wave", (1, 0, 0)), ("with two", (1, 1, 0)), ("with three", (1, 1, 1))):
            f, w = levels(math.pi * np.array(whole) - waves)
            chi = np.zeros((12, 12), complex)
            for m, n in itertools.product(range(8), repeat=2):
                if (m < 4) == (n < 4):                                                           # both filled or both empty: only these does the pair field join
                    a = np.array([u[:, i, m] * w[:, j, n] - u[:, j, m] * w[:, i, n] for i, j in pairs])
                    chi += (a / abs(e[:, m] + f[:, n])) @ a.conj().T
            chi /= 2 * len(waves)
            out[side][name] = {"least pull between like ends of opposite spin": float(1 / np.linalg.eigvalsh(chi[np.ix_(opposite, opposite)])[-1]), "least pull if any two like ends on a grain pull": float(1 / np.linalg.eigvalsh(chi)[-1])}
    save(folder, "pull_%d" % points, out)


def run_sea(points, folder):
    """Added after: how many ends stand on a grain with the minus, once they have filled up, against the plain rule."""
    blocks = pieces(PLAIN)
    waves = np.array(list(itertools.product(2 * math.pi * np.arange(points) / points, repeat=3)))
    out = {"points a side": points}
    for side, level in SIDES.items():
        C = cost_for(PLAIN, level) * np.kron(np.diag([1, -1]), np.eye(24))
        ends, gap, energy = 0.0, np.inf, 0.0
        for k in waves:
            H = C + sum(B * np.exp(-1j * np.dot(k, d)) for d, B in blocks.items())
            e, u = np.linalg.eigh(H)
            ends += (abs(u[:24, :24]) ** 2).sum() + (abs(u[24:, 24:]) ** 2).sum()                # minus ends in the filled levels, plus ends as places left empty
            gap = min(gap, float(e[24] - e[23]))
            energy += e[:24].sum() - np.trace(H[24:, 24:]).real
        K = plain_costs()[side]
        out[side] = {"ends to a grain with the minus, both kinds": ends / len(waves), "energy a grain with the minus": energy / len(waves), "gap": gap, "ends to a grain with the plain rule": (3 - K) / 18, "energy a grain with the plain rule": -(3 - K) ** 2 / 36}
    save(folder, "sea_%d" % points, out)


def save(folder, name, data):
    with open(os.path.join(folder, name + ".json"), "w") as f:
        json.dump(data, f, indent=1)
    print(name, json.dumps({k: v for k, v in data.items() if k != "rows"})[:3000])


if __name__ == "__main__":
    a = sys.argv[1:]
    number = lambda x: float(x) if "." in x else int(x) if x.lstrip("-").isdigit() else x
    known = {"one": run_one, "instep": run_instep, "block": run_block, "tremble": run_tremble, "random": run_random, "net": run_net, "push": run_push, "ring": run_ring, "pull": run_pull, "sea": run_sea}
    if len(a) < 2 or a[0] not in known:
        sys.exit(__doc__)
    known[a[0]](*[number(x) for x in a[1:-1]], a[-1])
