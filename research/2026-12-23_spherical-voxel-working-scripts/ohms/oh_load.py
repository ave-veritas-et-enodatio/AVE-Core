"""Light's line loaded by the waves that a port passes. Lines Q915 to Q919 and Q921.

The row is the one of ../wound/bx_ports.py: N waves a port on the voxel's side and N on the gap's, on the four-port net. Every part of it that
carries a wave from one middle to another, over b, is passed through light's line and picks up its angle, the line's field along b taken over the
way. Light far slower than a hop then shifts all the filled levels a little. Per volume, in port lengths and hops, to second order in the field:
  electric  S_E(q) = 2/q^2 sum over filled v and empty c of |<c, k+q/2|v, k-q/2>|^2 / (E_c - E_v)
  magnetic  S_B(q) = -1/q^2 (sum over b of (a.b)^2 s_b^2 <T_b e^(ikb)> + 2 sum of |<c, k+q/2|J|v, k-q/2>|^2 / (E_c - E_v)), less the same at q = 0,
with the field along a, across q, s_b = sin(q.b/2) / (q.b/2) and J = i sum over b of (a.b) s_b T_b e^(ikb). The load of a wave with charge one on
one over light's strength is 4 pi v S_E and 4 pi S_B / v, with v the electron's own top speed.

check            the row against ../wound/bx_ports.py, and a finer covering of the wave numbers against the usual one.
one              Q915: a single light wave.
middle           Q916, Q917: a wave in the middle of an endless row, along three directions; the electric load a second way, in a steady field.
field            Q917: its magnetic load a second way, by the energy of the filled levels in a steady magnetic field.
row N            Q916, Q918: N waves a side.
dial NAME VALUE  Q919, Q921: six waves a side and the endless row with one setting changed. NAME is ports, wound, j, store or, added after the
                 lines were worked, tied: the part of a step through a port that ties the spin to its way, 1 in the trial.
strength S       added after: all steps along the row, and the crossing, made S times as strong together.
look             added after: light's speed on a line of loads alone, for 165 sets of four numbers.
settle MORE S R  added after: a line of loads alone that lets light run as fast as the electron. What `tied` has to be, how many waves it takes.
                 Steps of 0.9 S hop for the one hand and 0.9 S / R for the other, the larger part of them wound or through the ports (MORE).
older            added after: the load of the row of section 9AL (../hold/) and of the coat of section 9AM (../coat/).
Writes out/<task>.json. The step's numbers are drawn from these files by oh_ceiling.py."""
import itertools, json, math, os, sys, time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "wound")]
from bx_ports import ZX, rows                                # noqa: E402
from wo_strand import E4, SG, I2, X, Z, side                 # noqa: E402

E4 = np.array(E4)
CELL = np.array([E4[0] - E4[i] for i in (1, 2, 3)])          # the cell's edges; two voxels a cell, the second at a quarter of their sum
VOLUME = 16 / (3 * 3 ** .5)
B = 2 * math.pi * np.linalg.inv(CELL).T
WAYS = np.vstack([np.zeros(3), E4, -E4])
UP = np.array([[0, 1], [0, 0]])
LINE = 2 / (3 * math.pi)                                     # what one light wave adds per neper of light's wave number


def hop(e, tied=1.):
    """From voxel to voxel through a port along e; `tied` scales the part that ties the spin to the way."""
    return -(np.kron(Z, I2) - 1j * tied * np.kron(X, np.tensordot(e, SG, 1)))


def parts(N, ports=.1, wound=.5, j=1., store=4., tied=1., plain=0., gap=True):
    """The row as nine matrices T_b, so that H(k) is the sum of T_b exp(ikb). `ports` is a quarter of the step that goes through the ports. `plain`,
    a step that neither goes through a port nor turns the spin, is nought in the trial."""
    n, sides = 8 * N, ((0, 1), (1, -1)) if gap else ((0, 1),)
    T = np.zeros((9, len(sides) * n, len(sides) * n), complex)
    along, turn = np.eye(N) + ports * (np.eye(N, k=1) + np.eye(N, k=-1)), np.eye(N, k=1) - np.eye(N, k=-1)
    for a, sign in sides:
        s = slice(a * n, (a + 1) * n)
        # the wound step has the sign that puts the left half on the voxel's side
        T[0][s, s] = np.kron(store * np.eye(N) - plain * abs(turn), np.kron(I2, np.kron(Z, I2))) - sign * wound * np.kron(turn, np.kron(I2, np.kron(ZX, I2)))
        for i in range(4):
            h, (out, back) = hop(sign * E4[i], tied), ((1 + i, 5 + i) if sign > 0 else (5 + i, 1 + i))
            T[out][s, s], T[back][s, s] = np.kron(along, np.kron(UP, h)), np.kron(along, np.kron(UP.T, h.conj().T))
    for i, s in ((0, -1), (1, 1)) if gap else ():            # the gap lies at f = s e from the voxel, as in crossing() of bx_ports.py
        r, c = slice(2 * n - 8 + 4 * i, 2 * n - 4 + 4 * i), slice(n - 8 + 4 * i, n - 4 + 4 * i)
        for p in range(4):
            M = j / 4 * (np.kron(Z, I2) + 1j * np.kron(X, np.tensordot(s * E4[p], SG, 1)))
            T[(5 if s > 0 else 1) + p][r, c], T[(1 if s > 0 else 5) + p][c, r] = M, M.conj().T
    return T


def endless(t, ports=.1, wound=.5, store=4., tied=1., plain=0.):
    """The voxel's side as a row without ends: nine matrices for each angle t from one place to the next."""
    T = np.zeros((9, len(t), 8, 8), complex)
    along = (1 + 2 * ports * np.cos(t))[:, None, None]
    T[0] = (store - 2 * plain * np.cos(t))[:, None, None] * np.kron(I2, np.kron(Z, I2)) - 2j * wound * np.sin(t)[:, None, None] * np.kron(I2, np.kron(ZX, I2))
    for i in range(4):
        h = hop(E4[i], tied)
        T[1 + i], T[5 + i] = along * np.kron(UP, h), along * np.kron(UP.T, h.conj().T)
    return T


def at(T, k, weight=1.):
    return np.tensordot(np.exp(1j * WAYS @ k) * weight, T, 1)


def cells(m, q, fine):
    """Wave numbers and shares over the zone's cells, m a side, cut finer near nought until a cell is small beside its distance or the wave
    number q; eight places a cell, by Gauss's rule. With no `fine` the cells' middles alone, which is best where nothing light runs."""
    out, stack = [], [((np.array(x) + .5) / m - .5, 1 / m) for x in itertools.product(range(m), repeat=3)]
    if not fine:
        return [(x @ B, 2 * h ** 3) for x, h in stack if tuple(x @ B) > (0, 0, 0)]
    size = np.linalg.norm(B, axis=1).max()
    while stack:
        x, h = stack.pop()
        if h * size > fine * max(np.linalg.norm(x @ B), q / 2):
            stack += [(x + h / 4 * np.array(s), h / 2) for s in itertools.product((-1, 1), repeat=3)]
        else:
            out += [((x + h / 12 ** .5 * np.array(s)) @ B, h ** 3 / 8) for s in itertools.product((-1, 1), repeat=3)]
    return [(k, 2 * w) for k, w in out if tuple(k) > (0, 0, 0)]       # k and -k count alike


def filled(H):
    e, V = np.linalg.eigh(H)
    h = e.shape[-1] // 2
    return e[..., :h], e[..., h:], V[..., :h], V[..., h:]


def across(a, C, F, d, power=1):
    return np.sum(2 * abs(C.conj().swapaxes(-1, -2) @ a @ F) ** 2 / d ** power)


def share(T, qs, u, a, k):
    """What one wave number adds: the electric load in a steady field, what the magnetic sum has at q = 0, and both loads for each q."""
    lift = lambda c, v: c[..., :, None] - v[..., None, :]
    mean = lambda F, H: np.einsum("...ia,...ij,...ja->...", F.conj(), H, F).real.sum()
    v0, c0, F0, C0 = filled(at(T, k))
    d0, b = lift(c0, v0), WAYS @ a
    out = [across(at(T, k, 1j * WAYS @ u), C0, F0, d0, 3), across(at(T, k, 1j * b), C0, F0, d0) + mean(F0, at(T, k, b ** 2))]
    for q in qs:
        s = b * np.sinc(WAYS @ u * q / 2 / math.pi)
        v1, _, F1, _ = filled(at(T, k - q / 2 * u))
        _, c2, _, C2 = filled(at(T, k + q / 2 * u))
        d = lift(c2, v1)
        # the filled levels have the same mean over k -/+ q/2 as over k
        out += [across(np.eye(F1.shape[-2]), C2, F1, d) / q ** 2, -(across(at(T, k, 1j * s), C2, F1, d) + mean(F0, at(T, k, s ** 2)) - out[1]) / q ** 2]
    return np.array(out)


def _start(*a):
    global ALL
    ALL = a


def _one(job):
    return job[1] * share(*ALL, job[0])


def speed(T, h=.01):
    """The light wave's top speed, with its level at rest taken off, over three directions; and that level."""
    u = [np.array(x) / np.linalg.norm(x) for x in ([0, 0, 1.], [1, 1, 1.], [2, -1, .5])]
    rest = np.min(abs(np.linalg.eigvalsh(at(T, np.zeros(3)))))
    return float(np.mean([np.min(abs(np.linalg.eigvalsh(at(T, h * x)))) ** 2 - rest ** 2 for x in u]) ** .5 / h), float(rest)


def load(T, qs, v, m=6, fine=.7, u=(1, 0, 0), a=(0, 1, 0), workers=4):
    """Both loads in units of one over light's strength, for the electron's top speed v."""
    u, a, ks = np.array(u) / np.linalg.norm(u), np.array(a) / np.linalg.norm(a), cells(m, min(qs), fine)
    with Pool(workers, _start, (T, qs, u, a)) as p:
        S = sum(p.imap_unordered(_one, ks, chunksize=8)) / VOLUME / (T.shape[1] if T.ndim == 4 else 1)
    out = {"wave numbers": len(ks), "magnetic sum at q = 0": S[1]}
    if T.ndim == 4:                                          # a light wave has no answer to a steady field
        out["electric, steady field"] = 4 * math.pi * v * S[0]
    out |= {f"q = {q:g}": {"electric": 4 * math.pi * v * S[2 + 2 * i], "magnetic": 4 * math.pi * S[3 + 2 * i] / v} for i, q in enumerate(qs)}
    return out


def long(r, qs):
    """The two loads carried to q = 0, from two wave numbers one of which is twice the other."""
    a, b = (r[f"q = {q:g}"] for q in qs)
    return {s: b[s] + (b[s] - a[s]) / 3 for s in ("electric", "magnetic")}


def middle(v=4 / 3, ways=(((1, 0, 0), (0, 1, 0)), ((1, 1, 1), (1, -1, 0)), ((1, 1, 0), (0, 0, 1))), m=12, **kw):
    T, qs, out = endless(2 * math.pi * (np.arange(24) + .5) / 24, **kw), (.2, .1), {}
    for u, a in ways:
        r = load(T, qs, v, m, 0, u, a)
        w = long(r, qs)
        out[f"along {u}, field {a}"] = r | {"long waves": w, "light's speed on such a line": (w["magnetic"] / w["electric"]) ** .5}
    return out


def bare(ports=.1, wound=.5, store=4., tied=1.):
    """The two long-wave loads in the middle of an endless row. The store fixes the electron's top speed: store times tied over three."""
    r = middle(store * tied / 3, (((1, 0, 0), (0, 1, 0)),), 6, ports=ports, wound=wound, store=store, tied=tied)
    return list(r.values())[0]["long waves"]


def scaled(s, r=9., more="wound", tied=1.):
    """The row's settings, all steps and the crossing s times as strong as in the trial."""
    big, small = .45 * s * (1 + 1 / r), .45 * s * (1 - 1 / r)
    return {"ports": small / 4 if more == "wound" else big / 4, "wound": big if more == "wound" else small, "tied": tied, "j": s}


def whole(kw):
    """The load of one wave in the middle, and what the two ends of a row add. Weak steps leave the heavy waves light beside a hop, so light is
    taken longer and the covering is cut finer near nought."""
    q, v = .1 * min(kw["j"], 1), 4 * kw["tied"] / 3
    T = endless(2 * math.pi * (np.arange(24) + .5) / 24, **{k: x for k, x in kw.items() if k != "j"})
    r, six = load(T, (2 * q, q), v), load(parts(6, **kw), (2 * q, q), v)[f"q = {q:g}"]
    return {"one": long(r, (2 * q, q)), "ends": {s: six[s] - 12 * r[f"q = {q:g}"][s] - LINE * math.log(1 / q) for s in six}}


def look():
    out = []
    for c, w, s, x in itertools.product((.025, .05, .1, .2, .4), (.125, .25, .5, 1., 2.), (3.4, 4., 4.6), (.5, 1., 1.5)):
        if abs(s - 4) < 8 * c - 1e-9:                        # else the row has no light half at its end
            r = bare(c, w, s, x)
            out.append(((r["magnetic"] / r["electric"]) ** .5, c, w, s, x))
    return {"sets": len(out), "slowest": min(out), "fastest": max(out), "slower than the electron, by tied": {x: [sum(o[0] < 1 for o in out if o[4] == x), sum(o[4] == x for o in out)] for x in (.5, 1., 1.5)}}


def settle(more, s, r, line=110.98):
    from scipy.optimize import brentq

    def ahead(x):
        kw = scaled(s, r, more, x)
        q = .1 * min(s, 1)
        a = long(load(endless(2 * math.pi * (np.arange(24) + .5) / 24, **{k: y for k, y in kw.items() if k != "j"}), (2 * q, q), 4 * x / 3), (2 * q, q))
        return a["magnetic"] - a["electric"]
    x = brentq(ahead, 1., 2., xtol=3e-3)
    w = whole(scaled(s, r, more, x))
    n = {k: (line / 8 + 5 / (9 * math.pi) - w["ends"][k]) / (2 * w["one"][k]) for k in w["one"]}
    return w | {"tied": x, "waves a side": n, "nepers over the row": n["magnetic"] * math.log(r)}


def older():
    """The row of section 9AL and the coat of section 9AM of the living document. Each is one row on one side, with nothing in its middle."""
    out = {}
    for name, kw in (("row", {"ports": 0., "plain": .5, "store": 4.3}), ("coat", {"store": 4.2})):
        T, falls = parts(10, gap=False, **kw), [speed(parts(n, gap=False, **kw))[1] for n in (4, 8)]
        v, _ = speed(T)
        r, ten = load(endless(2 * math.pi * (np.arange(24) + .5) / 24, **kw), (.2, .1), v), load(T, (.2, .1), v)["q = 0.1"]
        out[name] = {"electron's top speed": v, "level at rest with 4 and 8 waves": falls, "one": long(r, (.2, .1)),
                     "ends": {s: ten[s] - 10 * r["q = 0.1"][s] - LINE * math.log(10) for s in ten}}
    return out


def _levels(job):
    """The filled levels' sum for the endless row in a steady magnetic field: L cells a side share `turns` whole turns of the angle."""
    T, L, turns, k = job
    phi, H = 2 * math.pi * turns / L, np.zeros((8 * L, 8 * L), complex)
    inner = np.linalg.inv(CELL.T)
    for i, b in enumerate(WAYS):
        x = np.rint(4 * inner @ b) / 4                       # the way in edges of the cell
        for r, c in ((0, 0), (1, 1)) if i == 0 else ((0, 1),) if i < 5 else ((1, 0),):
            block, step = T[i][4 * r:4 * r + 4, 4 * c:4 * c + 4], int(round(x[0] + (r - c) / 4))
            for n in range(L):
                to, wraps = (n + step) % L, (n + step) // L
                f = np.exp(1j * (k @ b + phi * (n + r / 4 + x[0] / 2) * x[1] - phi * L * wraps * c / 4))
                H[8 * n + 4 * r:8 * n + 4 * r + 4, 8 * to + 4 * c:8 * to + 4 * c + 4] += f * block
    assert np.max(abs(H - H.conj().T)) < 1e-12
    e = np.linalg.eigvalsh(H)
    assert e[4 * L] - e[4 * L - 1] > .5
    return e[:4 * L].sum() / L


def field(v=4 / 3, sizes=(12, 16, 24), m=6, nt=12):
    """The magnetic load from the energy: half of S_B times the square of the field, which lies along the cell's third edge."""
    T, out = endless(2 * math.pi * (np.arange(nt) + .5) / nt), {}
    with Pool(4) as p:
        for L in sizes:
            ks = [np.array([x[0] / L, x[1], x[2]]) @ B for x in itertools.product((.25, .75), (np.arange(m) + .5) / m, (np.arange(m) + .5) / m)]
            e = [np.mean(p.map(_levels, [(T[:, i], L, turns, k) for k in ks for i in range(nt)], chunksize=8)) / VOLUME for turns in (0, 1)]
            size = 2 * math.pi / L * np.linalg.norm(CELL[2]) / VOLUME
            out[L] = (size, 4 * math.pi / v * 2 * (e[1] - e[0]) / size ** 2)
    x, y = np.array(list(out.values())).T
    return {"field and load by size": out, "load carried to no field": float(np.polyfit(x ** 2, y, len(x) - 1)[-1])}


def check():
    """The nine matrices against bx_ports.rows at random wave numbers, and one side alone against wo_strand.side."""
    rng, worst = np.random.default_rng(915), 0.
    T, S = parts(3), parts(2, gap=False)
    for _ in range(20):
        k = rng.normal(size=3)
        worst = max(worst, np.max(abs(at(T, k) - rows(k, np.full(3, 4.), np.full(3, -.5)))), np.max(abs(at(S, k) - side(k, np.full(2, 4.), np.full(2, -.5), E4))))
    usual, finer = [load(parts(4), (.1,), 4 / 3, m, .7)["q = 0.1"] for m in (6, 8)]
    return {"largest difference": float(worst), "zone's volume times the cell's over (2 pi)^3": float(abs(np.linalg.det(B)) * VOLUME / (2 * math.pi) ** 3),
            "finer covering over the usual one, less 1": {s: finer[s] / usual[s] - 1 for s in usual}}


def row(N, qs=(.2, .1), **kw):
    T = parts(N, **kw)
    v, rest = speed(T)
    return {"electron's top speed": v, "level at rest": rest} | load(T, qs, v)


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    if task == "check":
        out = check()
    elif task == "one":
        out = load(parts(1, gap=False), (.4, .2, .1, .05, .025), 4 / 3, 8, .5)
    elif task == "middle":
        out = middle()
    elif task == "field":
        out = field()
    elif task == "strength":
        out = whole(scaled(float(sys.argv[2])))
    elif task == "look":
        out = look()
    elif task == "settle":
        out = settle(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif task == "older":
        out = older()
    elif task == "row":
        out = row(int(sys.argv[2]))
    elif task == "dial":
        kw = {sys.argv[2]: float(sys.argv[3])}
        out = {"six a side": row(6, **kw)}
        if "j" not in kw:
            out["middle"] = middle(out["six a side"]["electron's top speed"], (((1, 0, 0), (0, 1, 0)),), **kw)
    out["seconds"] = round(time.time() - start, 1)
    print("_".join(sys.argv[1:]), json.dumps(out, default=float))
    json.dump(out, open(os.path.join(HERE, "out", "_".join(sys.argv[1:]) + ".json"), "w"), indent=1, default=float)
