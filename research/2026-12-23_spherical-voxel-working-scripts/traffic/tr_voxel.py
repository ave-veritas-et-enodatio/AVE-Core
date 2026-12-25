"""Charge pushed onto one voxel of a line that is made of loads only. Lines Q1324 to Q1333, on the four-port net.

one        Q1324 to Q1327, Q1332: ONE voxel of the endless net is held at a voltage V, all others at nought. Only the four numbers on that voxel are touched, so
           the cost of the filled levels is exact for the endless net:
             cost(V) = - integral d omega / 2 pi  Re ln det [ 1 - V g(i omega) ],   charge = - d cost / d V,
           with g the answer of the undisturbed net on the voxel. Taken along imaginary beats this fills every level below nought and none above.
           A level of the voxel crosses nought where 1 = V times the largest value of g at rest. There the charge jumps.
gate       Q1331: the same, and one of the voxel's ports turned by an angle as well.
alternate  Q1330: the two kinds of voxel at +V/2 and -V/2, and the light wave at the end of a row under that voltage.
soft       the net's small-signal answer to voltages at every wave number, and from it what a small outside charge does with every other voxel neutral;
           Q1333: the jitter of a voxel's charge.
cage W C   Q1328, Q1329: an outside charge on one voxel, the 34 nearest voxels neutral, all beyond at nought. W: 0 or 1 for the tied part 1 or 1.39,
           C: one or mix. Worked at a warmth of a twentieth of a hop, which rounds the jump off.
edge W C   Q1328, Q1329: the ceiling in the cage, cold. Added after the lines were fixed: the same with every other voxel of the net neutral.
check      one voxel under voltage in a block of 3 by 3 by 3 cells, by the block's own levels, against `one`.
turned     the same block with one port turned too, against `gate`.
size W C.. the cage with other numbers of voxels, C, or C/n/m/T with other sets of waves and another warmth.
soft N M W the noise with N beats and a finer zone M, for one kind W.

Everything is per wave, in hops, and counted from rest. A positive voltage drives the loads' charges off. Writes out/voxel_<task>.json."""
import json, math, os, sys, time

os.environ.setdefault("OMP_NUM_THREADS", "1")
from multiprocessing import Pool                             # noqa: E402

import numpy as np                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_net as net                                         # noqa: E402

KINDS = {"row, tied part 1": (False, {}), "row, tied part 1.39": (False, dict(tied=1.39)), "single light wave": (True, {}), "single light wave, tied part 1.39": (True, dict(tied=1.39))}
MIX = ((1, 1.), (3, 2 / 3), (3, 1 / 3))                      # one family: how many waves of which charge
PER_FAMILY = 90                                              # 15 waves a side, three families
ROOM = 2.                                                    # charges for one wave of charge one


def speeds():
    get = lambda f, k: json.load(open(os.path.join(HERE, "out", f + ".json")))[k]
    return {"row, tied part 1": get("tool", "speed at the end of a row of 12"), "row, tied part 1.39": get("tied", "top speed")}


def save(name, out):
    json.dump(out, open(os.path.join(HERE, "out", "voxel_%s.json" % name), "w"), indent=1)


# ---------------------------------------------------------------------------------------------------------------- one voxel, all others at nought
def beats(low=-14., high=12., step=.06):
    """Imaginary beats, evenly spaced in their logarithm, and their weights over the positive half."""
    u = np.arange(low, high + step / 2, step)
    return np.exp(u), np.exp(u) * step


def local(wave, k, share, beat, sites=1, port=0):
    """The undisturbed answer on one voxel (4 by 4), or on the two voxels of a port (8 by 8, the second brought to the far side of the port)."""
    e, V = wave.levels(k)
    U = V[:, :4] if sites == 1 else np.concatenate([V[:, :4], V[:, 4:] * np.exp(1j * k @ net.E[port])[:, None, None]], 1)
    n = U.shape[1]
    outer = np.einsum("k,kiv,kjv->kvij", share, U, U.conj(), optimize=True).reshape(-1, n * n)
    e = e.ravel()
    out = np.array([(1 / (1j * o - e)) @ outer for o in beat]).reshape(-1, n, n)
    rest = ((-1 / e) @ outer).reshape(n, n)
    return out, rest


def pushed(g, beat, weight, V):
    """Cost, charge and store of one voxel at each voltage, for one wave."""
    one, cost, charge, store = np.eye(g.shape[-1]), [], [], []
    for v in V:
        A = one - v * g
        x = np.linalg.solve(A, g)
        cost.append(-weight @ np.linalg.slogdet(A)[1] / math.pi)
        charge.append(-weight @ np.trace(x, axis1=1, axis2=2).real / math.pi)
        store.append(-weight @ np.trace(x @ x, axis1=1, axis2=2).real / math.pi)
    return np.array([cost, charge, store])


VOLTS = np.concatenate([np.arange(0, 12, .05), np.arange(12, 40, .5), np.arange(40, 201, 10.)])


def _one(job):
    name, n, i, m, port = job
    single, how = KINDS[name]
    k, w = net.grid(n, 3 if single else 1)
    wave = net.Wave(**how) if single else net.Wave(2 * math.pi * (i + .5) / m, **how)
    o, u = beats()
    g, rest = local(wave, k, w, o)
    ceiling = 1 / np.abs(np.linalg.eigvalsh(rest)).max()
    near = pushed(g, o, u, ceiling * np.array([.9, .95, 1 - 1e-3, 1 + 1e-3, 3]))
    return pushed(g, o, u, VOLTS), ceiling, near


def one():
    out, speed = {}, speeds()
    whole = {name: r["ceiling, least and most"] for name, r in json.load(open(os.path.join(HERE, "out", "voxel_check.json"))).items()}
    sizes = {"row": (14, 12), "single": (32, 1)}
    jobs, where = [], {}
    for name in KINDS:
        n, m = sizes["single" if KINDS[name][0] else "row"]
        for fine in (0, 1):
            nn = n + (4 if fine else 0)
            half = 1 if KINDS[name][0] else m // 2           # t and one full turn less t give the same
            where[name, fine] = range(len(jobs), len(jobs) + half)
            jobs += [(name, nn, i, m, 0) for i in range(half)]
    with Pool(4) as pool:
        got = pool.map(_one, jobs, chunksize=1)
    for name in KINDS:
        x = [got[i] for i in where[name, 0]]
        y = np.mean([a[0] for a in x], 0)
        finer = np.mean([got[i][0] for i in where[name, 1]], 0)
        cost, charge, store = y
        ceil = np.array([a[1] for a in x])
        c, most = whole.get(name, [float(ceil.min()), float(ceil.max())])               # over the whole row, not only at the places worked here
        jump = [float((a[2][1][3] - a[2][1][2]) / ROOM) for a in x]
        before = VOLTS < c
        law = store[0] * VOLTS[before] / np.sqrt(1 - (VOLTS[before] / c) ** 2)
        at = lambda v, z: float(np.interp(v, VOLTS, z))
        use = (VOLTS[before] <= .95 * c) & (VOLTS[before] > 0)
        fill = VOLTS * charge + cost
        r = {"store at rest, charges a hop": float(store[0]), "ceiling, least along the row": c, "ceiling, most along the row": most,
             "store over store at rest, just before the first ceiling": [float(a[2][2][2] / a[2][2][2] * at(.999 * c, store) / store[0]) for a in x[:1]][0],
             "store grows all the way to the first ceiling": bool((np.diff(store[before]) > 0).all()), "store at half the ceiling over store at rest": at(c / 2, store) / float(store[0]),
             "share of the room in the jump, along the row": jump, "share of the room taken just before the first ceiling": at(.999 * c, charge) / ROOM, "share of the room taken just after the last": at(1.001 * most + .05, charge) / ROOM,
             "share of the room left at three ceilings": 1 - at(3 * c, charge) / ROOM, "the books' charge over the loads', at nine tenths of the ceiling": at(.9 * c, np.append(law, law[-1:].repeat(len(VOLTS) - len(law)))) / at(.9 * c, charge),
             "the books' charge against the loads', largest part it is off by, up to 0.95": float(np.abs(law[use] / charge[before][use] - 1).max()),
             "the books' charge is within a tenth up to, share of the ceiling": float(VOLTS[before][use][np.argmax(np.abs(law[use] / charge[before][use] - 1) > .1)] / c),
             "energy to fill": float(fill[-1]), "energy to fill, at 150 and 200 hops": [at(150, fill), at(200, fill)], "energy taken up to the first ceiling": at(c, fill),
             "finer set of waves, largest change of the charge, as a share of the room": float(np.abs(finer[1] - charge)[np.abs(VOLTS - ceil.mean()) > np.ptp(ceil) + .2].max() / ROOM),
             "volts": VOLTS.tolist(), "charge": charge.tolist(), "store": store.tolist(), "cost": cost.tolist()}
        if name in speed:
            r["ceiling over the books' formula for this spacing"] = c / speed[name]
            mixed = lambda z, power: sum(many * q ** power * np.interp(q * VOLTS, VOLTS, z) for many, q in MIX)
            room = ROOM * sum(many * q for many, q in MIX)
            r["known mix, share of the room"] = (mixed(charge, 1) / room).tolist()
            r["known mix, 15 waves a side: store at rest, electron charges a hop"] = PER_FAMILY * float(mixed(store, 2)[0])
            r["known mix, 15 waves a side: electron charges at the first ceiling"] = PER_FAMILY * at(.999 * c, mixed(charge, 1))
            r["known mix, 15 waves a side: energy to fill, hops"] = PER_FAMILY * 7 * r["energy to fill"]
        out[name] = r
    save("one", out)
    print(json.dumps({k: {a: b for a, b in v.items() if not isinstance(b, list) or len(b) < 20} for k, v in out.items()}, indent=1))


def _block(job):
    """One voxel of a closed block of 27 cells under each voltage: the filled levels' energy, less two charges times the voltage, which is what the voxel has at rest."""
    import tr_settle as ts
    t, spot, volts, how, turn = job
    wave = net.Wave(t, **how)
    up = np.zeros((ts.N, ts.N, 4, 4), complex)
    turned = np.exp(1j * turn * ((ts.A == 0) & (ts.PORT == 0)))                         # port 0 of the voxel under voltage
    np.add.at(up, (ts.A, ts.B), (turned * np.exp(1j * (ts.OVER @ spot)))[:, None, None] * wave.step[ts.PORT])
    up = up.transpose(0, 2, 1, 3).reshape(4 * ts.N, 4 * ts.N)
    own = np.kron(np.eye(ts.N), wave.own)
    H = np.block([[own, up], [up.conj().T, own]])
    out = []
    for v in volts:
        M = H.copy()
        M[range(4), range(4)] += v
        e = np.linalg.eigvalsh(M)
        out.append(e[e < 0].sum() - 2 * v)
    return np.array(out) if turn else np.array(out) - out[0]


def check():
    """The voltage on one voxel of a closed block of 27 cells, by the block's own levels, on both sides of the ceiling, against the endless net."""
    m, volts, out = 4, (0., 1., 2., 3., 4., 8., 12.), {}
    x = 2 * math.pi * (np.arange(2) + .5) / 2
    spots = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
    o, u = beats()
    k, w = net.grid(14)
    for name in list(KINDS)[:2]:
        how = KINDS[name][1]
        places = [2 * math.pi * (i + .5) / m for i in range(m)]
        straight = np.mean([pushed(local(net.Wave(t, **how), k, w, o)[0], o, u, volts)[0] for t in places], 0)
        with Pool(4) as pool:
            block = np.mean(pool.map(_block, [(t, s, volts, how, 0) for t in places for s in spots], chunksize=1), 0)
        out[name] = {"volts": volts, "endless net": straight.tolist(), "in the block": block.tolist(), "largest difference, hops": float(abs(block - straight).max())}
    # the ceiling along the whole row, from its answer at rest
    for name in list(KINDS)[:2]:
        t = np.radians(np.arange(0, 181, 5.))
        c = [1 / np.abs(np.linalg.eigvalsh(local(net.Wave(a, **KINDS[name][1]), k, w, [1.])[1])).max() for a in t]
        out[name]["ceiling along the row, every 5 degrees"] = [float(z) for z in c]
        out[name]["ceiling, least and most"] = [float(min(c)), float(max(c))]
    save("check", out)
    print(json.dumps(out, indent=1))


def turned():
    """Is the reversed port real? The same port turned by a quarter and by half a turn, with the voxel at rest and far past its ceiling: closed block of 27 cells against `gate`'s way."""
    volts, out, m = (0., 3., 8.), {}, 4
    x = 2 * math.pi * (np.arange(2) + .5) / 2
    spots = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
    places = [2 * math.pi * (i + .5) / m for i in range(m)]
    for name in list(KINDS)[:2]:
        how = KINDS[name][1]
        with Pool(4) as pool:
            # a turn of a millionth stands for none, so that the levels come back uncounted from rest
            got = [np.mean(pool.map(_block, [(t, s, volts, how, a) for t in places for s in spots], chunksize=1), 0) for a in (1e-6, math.pi / 2, math.pi)]
            line = np.mean([a[0] for a in pool.map(_gate, [(name, 10, i, m, volts) for i in range(m // 2)], chunksize=1)], 0)
        line = line - line[:, :1]
        out[name] = {"volts": volts, "cost of a quarter turn, block": (got[1] - got[0]).tolist(), "cost of a quarter turn, endless net": line[:, 18].tolist(),
                     "cost of half a turn, block": (got[2] - got[0]).tolist(), "cost of half a turn, endless net": line[:, 36].tolist()}
    save("turned", out)
    print(json.dumps(out, indent=1))


# ---------------------------------------------------------------------------------------------------------------- the voltage as a gate
ANGLES = np.radians(np.arange(0, 181, 5.))


def _gate(job):
    """Cost and current of one port for each voltage on its one voxel and each angle, for one wave."""
    name, n, i, m, volts = job
    _, how = KINDS[name]
    k, w = net.grid(n)
    wave = net.Wave(2 * math.pi * (i + .5) / m, **how)
    o, u = beats(-11., 9., .1)
    g, _ = local(wave, k, w, o, 2)
    cost, flow = np.zeros((2, len(volts), len(ANGLES)))
    D, turn = np.zeros((2, len(ANGLES), 8, 8), complex)
    D[:, :4, 4:] = (np.exp(1j * ANGLES) - 1)[:, None, None] * wave.step[0]
    D[:, 4:, :4] = D[:, :4, 4:].conj().swapaxes(-1, -2)
    turn[:, :4, 4:] = (1j * np.exp(1j * ANGLES))[:, None, None] * wave.step[0]
    turn[:, 4:, :4] = turn[:, :4, 4:].conj().swapaxes(-1, -2)
    for a, v in enumerate(volts):
        M = D + v * np.diag([1.] * 4 + [0.] * 4)
        for gg, uu in zip(g, u):
            A = np.eye(8) - gg @ M
            cost[a] -= uu / math.pi * np.linalg.slogdet(A)[1]
            flow[a] += uu / math.pi * np.einsum("aij,aji->a", np.linalg.solve(A, np.broadcast_to(gg, A.shape)), turn).real
    return cost, flow


def gate():
    out = {}
    first = [json.load(open(os.path.join(HERE, "out", "voxel_check.json")))[name]["ceiling, least and most"][0] for name in list(KINDS)[:2]]
    every = [np.sort(np.concatenate([[0, 1, 2, 3, 3.5, 5, 5.5, 6, 6.5, 7, 8, 10, 13, 16, 20, 30.], c * np.array([.88, .9, .92, .94, .96, .98, .99, .999])])) for c in first]
    m = 8
    jobs = [(name, 10, i, m, volts) for name, volts in zip(KINDS, every) for i in range(m // 2)]
    with Pool(4) as pool:
        got = pool.map(_gate, jobs, chunksize=1)
    for j, name in enumerate(list(KINDS)[:2]):
        volts = every[j]
        cost, flow = np.mean(got[j * m // 2:(j + 1) * m // 2], 0)
        size, up = abs(flow).max(1), volts < first[j]
        slope = np.gradient(cost, ANGLES, axis=1)
        out[name] = {"first ceiling": first[j], "most that the largest current grows up to the first ceiling": float((size / size[0])[up].max()), "at, share of the ceiling": float(volts[up][size[up].argmax()] / first[j]),
                     "volts": volts.tolist(), "largest current over that at rest": (size / size[0]).tolist(), "largest current at, degrees": np.degrees(ANGLES[abs(flow).argmax(1)]).tolist(),
                     "sign of the largest current": np.sign(flow[range(len(volts)), abs(flow).argmax(1)]).tolist(), "cost of half a turn": (cost[:, -1] - cost[:, 0]).tolist(),
                     "stiffness at a turn of 5 degrees, over that at rest": (flow[:, 1] / flow[0, 1]).tolist(),
                     "largest current at rest": float(size[0]), "current against the slope of the cost, largest difference below 0.9 of the ceiling": float(abs(slope - flow)[volts < .9 * first[j]][:, 1:-1].max())}
    save("gate", out)
    print(json.dumps(out, indent=1))


# ---------------------------------------------------------------------------------------------------------------- every port under the same voltage
def _alternate(job):
    name, n, i, m, volts = job
    single, how = KINDS[name]
    k, w = net.grid(n, 3 if single else 1)
    wave = net.Wave(**how) if single else net.Wave(2 * math.pi * (i + .5) / m, **how)
    up = wave.out(k).sum(-3)
    H = np.zeros((len(k), 8, 8), complex)
    H[:, :4, :4] = H[:, 4:, 4:] = wave.own
    H[:, :4, 4:], H[:, 4:, :4] = up, up.conj().swapaxes(-1, -2)
    P = np.diag([1.] * 4 + [-1.] * 4) / 2
    charge, store, gap = [], [], []
    for v in volts:
        e, V = np.linalg.eigh(H + v * P)
        M = np.einsum("kic,ij,kjv->kcv", V[..., 4:].conj(), P, V[..., :4], optimize=True)
        charge.append(-float(np.einsum("k,kiv,ij,kjv->", w, V[..., :4].conj(), P, V[..., :4], optimize=True).real))
        store.append(float(2 * np.einsum("k,kcv,kcv->", w, abs(M) ** 2, 1 / (e[:, 4:, None] - e[:, None, :4]))))
        gap.append(float((e[:, 4] - e[:, 3]).min()))
    return charge, store, gap


def alternate():
    out = {}
    volts = np.concatenate([np.arange(0, 16, .25), np.arange(16, 41, 2.)])
    jobs, where = [], {}
    for name in KINDS:
        single = KINDS[name][0]
        m = 1 if single else 12
        for fine in (0, 1):
            where[name, fine] = range(len(jobs), len(jobs) + max(1, m // 2))
            jobs += [(name, (28 if single else 12) + 4 * fine, i, m, volts) for i in range(max(1, m // 2))]
    with Pool(4) as pool:
        got = pool.map(_alternate, jobs, chunksize=1)
    for name in KINDS:
        charge, store, _ = np.mean([got[i] for i in where[name, 0]], 0)
        _, store2, _ = np.mean([got[i] for i in where[name, 1]], 0)
        j = int(np.argmax(store))
        out[name] = {"store at rest": float(store[0]), "largest store over that at rest": float(store[j] / store[0]), "at, hops a port": float(volts[j]), "share of the room there": float(charge[j] / ROOM),
                     "grows up to there": bool((np.diff(store[:j + 1]) > 0).all()), "falls after": bool((np.diff(store[j:]) < 0).all()), "finer set of waves, largest change of the store, as a part": float(np.abs(store2 / store - 1).max()),
                     "share of the room at 40 hops": float(charge[-1] / ROOM), "volts": volts.tolist(), "charge": charge.tolist(), "store": store.tolist()}
    # the light wave at the end of a row: the row's own matrix at k = 0 with two open ends
    for tied in (1., 1.39):
        res = {}
        for N in (12, 24, 48):
            along = np.eye(N) + .1 * (np.eye(N, k=1) + np.eye(N, k=-1))
            turn = np.eye(N, k=1) - np.eye(N, k=-1)
            own = np.kron(np.eye(N), 4 * np.kron(net.SZ, net.S0)) - 1j * .5 * np.kron(turn, np.kron(net.SY, net.S0))
            hop = np.kron(along, net.steps(tied).sum(0))
            one_ = np.eye(4 * N)
            res["%d places" % N] = {"%g" % v: float(np.min(abs(np.linalg.eigvalsh(np.block([[own + v / 2 * one_, hop], [hop.conj().T, own - v / 2 * one_]]))))) for v in (0, 2, 4, 4.4, 4.6, 4.8, 5, 5.2, 5.6, 6, 8)}
        out["least level of a row at k = 0, tied part %g" % tied] = res
    save("alternate", out)
    print(json.dumps({k: {a: b for a, b in v.items() if not isinstance(b, list)} for k, v in out.items()}, indent=1))


# ---------------------------------------------------------------------------------------------------------------- small signals at every wave number
def answer(waves, q, k, share, beat=(0.,)):
    """What charge a voltage of wave number q moves on the two kinds of voxel, for each imaginary beat: 2 by 2 matrices."""
    beat = np.asarray(beat, float)
    out = np.zeros((len(beat), 2, 2), complex)
    for wave, part in waves:
        w = share * part
        (e0, V0), (e1, V1) = wave.levels(k - q / 2), wave.levels(k + q / 2)
        for eF, F, eC, C, turn in ((e0, V0, e1, V1, False), (e1, V1, e0, V0, True)):
            m = np.stack([np.einsum("kic,kiv->kcv", C[:, s, 4:].conj(), F[:, s, :4]) for s in (slice(0, 4), slice(4, 8))])
            m = (m.conj() if turn else m).reshape(2, -1)
            gap = (eC[:, 4:, None] - eF[:, None, :4]).ravel()
            each = np.repeat(w, 16)
            for i, o in enumerate(beat):
                out[i] += (m.conj() * (each * gap / (gap * gap + o * o))) @ m.T
    return out


def _soft(job):
    q, how, n, m, nodes = job
    k, w = net.grid(n)
    t = (np.polynomial.legendre.leggauss(nodes)[0] + 1) / 2
    beat = np.append(0., 6 * np.tan(math.pi * t / 2))
    return answer(net.row(m, **how), q, k, w, beat)


def zone(n):
    """Wave numbers over the zone that crowd round nought, and their shares; q and -q count once."""
    q, w = net.grid(n, 3)
    keep = np.array([tuple(p) > (0, 0, 0) for p in q])
    return q[keep], 2 * w[keep]


def soft(nodes=24, mesh=8, only=None):
    """With `nodes` or `mesh` given: a finer working of the same, for one of the two kinds."""
    out, nodes, finer = {}, int(nodes), only is not None
    at, share_ = np.polynomial.legendre.leggauss(nodes)
    t = (at + 1) / 2
    weight = 6 * math.pi / 4 * share_ / np.cos(math.pi * t / 2) ** 2                    # over the positive beats
    for name in list(KINDS)[:2] if not finer else [list(KINDS)[int(only)]]:
        how = KINDS[name][1]
        qs, share = zone(int(mesh))
        with Pool(2 if finer else 4) as pool:
            P = np.array(pool.map(_soft, [(q, how, 8, 6, nodes) for q in qs], chunksize=4))
        self_ = float(share @ P[:, 0, 0, 0].real)            # all others at nought
        alone = float(share @ np.linalg.inv(P[:, 0])[:, 0, 0].real)                      # every other voxel neutral: voltage for one charge
        # the store of light for a long wave, by the same answer: charge over voltage goes as q^2
        small = min(range(len(qs)), key=lambda i: np.linalg.norm(qs[i]))
        near = [np.linalg.norm(qs[small]), float(1 / (np.ones(2) @ np.linalg.inv(P[small, 0]) @ np.ones(2) / 4).real)]
        res = {"store with all others at nought, charges a hop": self_, "voltage of a small charge, every other voxel neutral, over that with all others at nought": alone * self_, "store with every other voxel neutral": 1 / alone,
               "long light: wave number, and twice the charge of a cell over voltage and wave number squared": [float(near[0]), near[1] / near[0] ** 2 / net.VOLUME]}
        # the jitter of a voxel's charge, with N waves of charge one and a store of the line's own on every contact
        s = np.array([net.E @ q for q in qs])
        f = np.exp(1j * s).sum(1)
        L = np.array([[[4, -x], [-np.conj(x), 4]] for x in f])                          # net of equal capacitors on the contacts
        load = json.load(open(os.path.join(HERE, "out", "tied.json" if how else "tool.json")))
        electric = load["load of one wave, electric and magnetic"][0] if how else load["endless row, edge"]["long light"][0]
        contact = electric / (4 * math.pi * speeds()[name]) * net.VOLUME * 3 / 4        # what one wave brings, as a capacitor on each contact
        for part in (.03, .1):
            N = 240
            q2 = 0.
            for i in range(len(weight)):
                M = np.linalg.inv(np.linalg.inv(N * P[:, 1 + i]) + np.linalg.inv(part * N * contact * L))
                q2 += weight[i] / math.pi * float(share @ M[:, 0, 0].real)
            res["own store of %g: jitter of a voxel's charge, electron charges" % part] = math.sqrt(q2)
        res["capacitor on each contact for one wave, by long light"] = contact
        out[name] = res
    save("soft_%s_%s_%s" % (only, nodes, mesh) if finer else "soft", out)
    print(json.dumps(out, indent=1))


# ---------------------------------------------------------------------------------------------------------------- an outside charge in a cage of neutral voxels
def shells(most=35):
    """The voxels nearest to one of them: places, kinds, and shells."""
    r = np.arange(-3, 4)
    cells = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3) @ net.CELL
    place = np.concatenate([cells, cells + net.E[0]])
    kind = np.repeat([0, 1], len(cells))
    far = np.round(np.linalg.norm(place, axis=1), 6)
    order = np.argsort(far, kind="stable")[:most]
    _, shell = np.unique(far[order], return_inverse=True)
    return place[order], kind[order], shell


def warm(T=.05, straight=24, tail=10):
    """Beats at a warmth T: the first ones one by one, the rest as an integral. The sum over both signs is twice the real part. With T = 0 an integral all through."""
    if T == 0:
        o, u = beats(-9., 12., .6)
        return o, u / math.pi
    n = np.arange(straight)
    x, w = np.polynomial.legendre.leggauss(tail)
    s = (x + 1) / 2                                          # from the cut to endless, in the cut over the beat
    cut = 2 * math.pi * T * straight
    return np.concatenate([(2 * n + 1) * math.pi * T, cut / s]), np.concatenate([np.full(straight, 2 * T), w / 2 * cut / s ** 2 / math.pi])


class Cage:
    def __init__(self, how, n=12, m=12, T=.05, straight=24, lift=0., most=35):
        """`lift`: a voltage that all voxels have alike, the far ones too, as the tail of an outside charge gives it. `most`: how many voxels, whole shells only."""
        self.place, self.kind, self.shell = shells(most)
        self.beat, self.weight = warm(T, straight)
        k, w = net.grid(n)
        N = len(self.place)
        d = np.round(self.place[:, None] - self.place[None], 6).reshape(-1, 3)
        R, back = np.unique(d, axis=0, return_inverse=True)
        back = back.reshape(N, N)
        phase = np.exp(1j * R @ k.T) * w                     # (steps, wave numbers)
        ab = self.kind[:, None] * 2 + self.kind[None]
        half = m // 2                                        # t and one full turn less t give the same

        def reach(t, at):
            """The undisturbed answer between all voxels of the cage, for each beat in `at`."""
            e, V = net.Wave(t, **how).levels(k)
            out = []
            for z in at:
                G = np.einsum("kiv,kv,kjv->kij", V, 1 / (z - lift - e), V.conj(), optimize=True)
                blocks = np.empty((4, len(R), 4, 4), complex)
                for a in (0, 1):
                    for b in (0, 1):
                        blocks[2 * a + b] = (phase @ G[:, 4 * a:4 * a + 4, 4 * b:4 * b + 4].reshape(len(k), 16)).reshape(-1, 4, 4)
                out.append(blocks[ab, back].transpose(0, 2, 1, 3).reshape(4 * N, 4 * N))
            return out
        self.g = np.array([g for i in range(half) for g in reach(2 * math.pi * (i + .5) / m, 1j * self.beat)])
        self.rest = np.array([reach(t, [0.])[0] for t in [2 * math.pi * (i + .5) / m for i in range(half)] + [math.pi]])
        self.w = np.tile(self.weight, half) / half
        self.N, self.S = N, self.shell.max() + 1
        self.member = np.array([self.shell == s for s in range(self.S)], float)

    def charge(self, volts):
        """The loads' charge on each voxel of a shell, for one wave of charge one, and how it changes with each shell's voltage."""
        v = np.repeat(volts[self.shell], 4)
        X = np.linalg.solve(np.eye(4 * self.N) - self.g * v[None, None, :], self.g)     # (1 - g v)^-1 g
        q = -np.einsum("n,nii->i", self.w, X, optimize=True).real.reshape(self.N, 4).sum(1)
        Y = np.einsum("n,nij,nji->ij", self.w, X, X, optimize=True).real.reshape(self.N, 4, self.N, 4).sum((1, 3))
        count = self.member.sum(1)
        return self.member @ q / count, -(self.member @ Y @ self.member.T) / count[:, None]

    def energy(self, volts, mix):
        """What the loads hold when only the middle voxel is charged: the cost of the filled levels, and what the voltage has moved."""
        cost = 0.
        for many, Q in mix:
            v = Q * np.repeat(volts[self.shell], 4)
            cost -= many * self.w @ np.linalg.slogdet(np.eye(4 * self.N) - self.g * v[None, None, :])[1]
        return cost + volts[0] * self.mixed(volts, mix)[0][0]

    def mixed(self, volts, mix):
        q, J = 0., 0.
        for many, Q in mix:
            a, b = self.charge(Q * volts)
            q, J = q + many * Q * a, J + many * Q * Q * b
        return q, J

    def crossing(self, volts, charge=1.):
        """How near the first level of the voxel is to nought, as the largest value of voltage times answer at rest: at 1 it crosses. Last place: the end of the row."""
        root = np.sqrt(np.maximum(np.repeat(charge * volts[self.shell], 4), 0))
        return [float(np.linalg.eigvalsh(root[:, None] * g * root[None])[-1]) for g in self.rest]

    def solve(self, v0, guess, mix):
        """The voltages of the other shells that leave them neutral, with the middle voxel at v0."""
        volts = np.append(v0, guess)
        q, J = self.mixed(volts, mix)
        for turn in range(40):
            step = -np.linalg.solve(J[1:, 1:], q[1:])
            size = min(1., .6 / max(abs(step).max(), 1e-12))
            for _ in range(6):
                new = np.append(v0, volts[1:] + size * step)
                q2, J2 = self.mixed(new, mix)
                if abs(q2[1:] * self.member.sum(1)[1:]).max() < abs(q[1:] * self.member.sum(1)[1:]).max() or size < .05:
                    break
                size /= 2
            volts, q, J = new, q2, J2
            if abs(q[1:]).max() < 1e-7:
                break
        return volts, q, turn


def cage(which, load):
    name = list(KINDS)[int(which)]
    mix = MIX if load == "mix" else ((1, 1.),)
    c = Cage(KINDS[name][1]) if load == "one" else Cage(KINDS[name][1], 10, 8)
    volts = np.concatenate([[.02], np.arange(.25, 8.01, .25), np.arange(8.5, 14.1, .5)]) if load == "one" else np.concatenate([[.02], np.arange(.5, 3.1, .5), np.arange(3.25, 8.1, .25), np.arange(8.5, 18.1, .5)])
    guess, rows, last = np.zeros(c.S - 1), [], None
    for v in volts:
        x, q, turns = c.solve(v, guess, mix)
        rows.append([v] + x[1:].tolist() + [q[0], float(abs(q[1:]).max()), turns])
        guess = x[1:] if last is None else x[1:] + (x[1:] - last[1]) * .5
        last = (v, x[1:])
    many = sum(a * b for a, b in mix)
    out = {"kind": name, "load": load, "shells": [int(s) for s in c.member.sum(1)], "distance of the shells": [float(np.linalg.norm(c.place[c.shell == s][0])) for s in range(c.S)], "room": ROOM * many,
           "columns": ["voltage", "voltages of the shells", "charge on the voxel", "largest charge elsewhere", "turns"], "rows": rows}
    save("cage_%s_%s" % (which, load), out)
    print(name, load)
    for r in rows:
        print("  ".join("%8.4f" % z for z in r[:-2]), "  %.0e %d" % (r[-2], r[-1]))


def ceiling_in(c, mix, start, guess):
    """The voltage at which the first level of the voxel crosses nought with the cage neutral, and the charge there."""
    v, x, seen = start, guess, []
    for _ in range(12):
        x, q, _ = c.solve(v, x, mix)
        near = max(c.crossing(x))
        seen.append((v, near, float(q[0]), x.tolist()))
        if abs(near - 1) < 5e-4:
            break
        a = 1. if len(seen) == 1 else math.log(seen[-1][0] / seen[-2][0]) / math.log(seen[-1][1] / seen[-2][1])
        new = v / near ** a
        new -= .1 * max(new - v, 0)                          # from below, so that no other wave of the row has crossed yet
        x, v = x[1:] * new / v, new
    return seen[-1]


def size(which, *most):
    """How the cage's own size, its warmth and its set of waves tell: the voltage of a small charge and the ceiling, for waves of charge one."""
    name = list(KINDS)[int(which)]
    how, mix = KINDS[name][1], ((1, 1.),)
    far = json.load(open(os.path.join(HERE, "out", "voxel_soft.json")))[name]["store with all others at nought, charges a hop"]
    out = {}
    for case in most:
        many, n, m, T = case.split("/") if "/" in case else (case, 8, 8, 0)
        c = Cage(how, n=int(n), m=int(m), T=float(T), straight=int(round(.84 / float(T))) if float(T) else 0, most=int(many))
        x, q, _ = c.solve(.02, np.zeros(c.S - 1), mix)
        v, near, charge, volts = ceiling_in(c, mix, 3.4, x[1:] * 3.4 / .02)
        out[case] = {"voxels": c.N, "waves": [int(n), int(m)], "warmth": float(T), "one over the last shell's distance": float(1 / np.linalg.norm(c.place[-1])),
                     "voltage of a small charge over that with all others at nought": .02 / q[0] * far, "ceiling": v, "crossing met to": near - 1, "charge there": charge}
    save("size_%s_%s" % (which, most[0].split("/")[0]), out)
    print(name, json.dumps(out, indent=1))


def edge(which, load):
    """The ceiling in the cage, cold, and with every other voxel of the net neutral. For the last the far voltage of the charge is taken as alike everywhere outside the cage
    too. That is more than there is, so this ceiling is too low, and the cage's own is too high."""
    name = list(KINDS)[int(which)]
    how, mix = KINDS[name][1], MIX if load == "mix" else ((1, 1.),)
    far = json.load(open(os.path.join(HERE, "out", "voxel_soft.json")))[name]
    cold = dict(n=8, m=8, T=0)
    c = Cage(how, **cold)
    squares, many = sum(a * b * b for a, b in mix), sum(a * b for a, b in mix)
    x, q, _ = c.solve(.02, np.zeros(c.S - 1), mix)
    small = .02 / q[0] * squares                             # voltage of a small charge in the cage, for one wave of charge one
    v, near, charge, volts = ceiling_in(c, mix, 3.4, x[1:] * 3.4 / .02)
    r = {"voltage of a small charge in the cage over that with all others at nought": small * far["store with all others at nought, charges a hop"], "store in the cage, charges a hop": 1 / small,
         "ceiling in the cage": v, "crossing met to": near - 1, "voltages of the shells there": volts[1:], "charge there, share of the room": charge / ROOM / many, "charge there over a straight line": charge * small / squares / v,
         "energy up to there, hops": float(c.energy(np.array(volts), mix)) * (PER_FAMILY if load == "mix" else 1)}
    # the whole net neutral: the voltage that the far voxels keep is the charge times what is missing in the cage
    tail = 1 / far["store with every other voxel neutral"] - small
    lift, seen, v1, x1 = .7 * tail * charge / squares, [], v, np.array(volts[1:])
    for _ in range(4):
        d = Cage(how, lift=lift, **cold)
        a = ceiling_in(d, mix, .92 * v1, .92 * x1)
        v1, x1 = a[0], np.array(a[3][1:])
        new = tail * a[2] / squares
        seen.append((lift, a[0], a[2], new))
        if abs(new - lift) < 3e-3:
            break
        lift = lift + (new - lift) / (1.3 if len(seen) == 1 else 1 - (seen[-1][3] - seen[-2][3]) / (seen[-1][0] - seen[-2][0]))
    r["every other voxel neutral"] = {"far voltage": seen[-1][0], "ceiling": seen[-1][1] + seen[-1][0], "charge there, share of the room": seen[-1][2] / ROOM / many, "left over": seen[-1][3] - seen[-1][0],
                                      "energy up to there, hops": float(d.energy(np.array(a[3]), mix) + seen[-1][0] * a[2] / 2) * (PER_FAMILY if load == "mix" else 1)}
    if load == "mix":
        r["electron charges at the ceiling, 15 waves a side"] = {"in the cage": PER_FAMILY * charge, "every other voxel neutral": PER_FAMILY * seen[-1][2]}
        one_ = small / (PER_FAMILY * squares)
        r["voltage of one electron charge, share of the ceiling, 15 waves a side"] = {"in the cage": one_ / v, "every other voxel neutral": (small + tail) / (PER_FAMILY * squares) / (seen[-1][1] + seen[-1][0])}
        a, b = c.solve(one_, x[1:] * one_ / .02, mix)[1][0], c.solve(one_ / 8, x[1:] * one_ / .16, mix)[1][0]
        r["one electron charge: how far from a straight line"] = float(a / b / 8 - 1)
    save("edge_%s_%s" % (which, load), r)
    print(name, load, json.dumps(r, indent=1))


if __name__ == "__main__":
    clock = time.time()
    task = sys.argv[1]
    {"one": one, "check": check, "gate": gate, "alternate": alternate, "soft": soft, "cage": cage, "edge": edge, "size": size, "turned": turned}[task](*sys.argv[2:])
    print("%.0f s" % (time.time() - clock))
