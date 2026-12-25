"""The loads of light's line under a hard, steady drive at the voxel's level. Lines Q1313 to Q1316, on the four-port net.

port       Q1313, Q1314, Q1316: ONE port of the endless net is turned by an angle theta, all others stay at nought. Only the eight numbers on the two voxels of
           that port are touched, so the cost of the filled levels is exact for the endless net:
             cost(theta) = - integral d omega / 2 pi  Re ln det [ 1 - G(i omega) D(theta) ],
           G: the answer of the undisturbed net between the two voxels, D: what the turned step adds.
all        Q1315: the same flux f through every ring of two of the four kinds, as a steady magnet makes it. The angles are theta_2 = f n_1 (port 2, place n_1
           along the first edge of a cell) and nought elsewhere. For f = 2 pi p / q the pattern repeats after q cells.
check      the cost of one turned port in a block of 3 by 3 by 3 cells, worked with the levels of the block (tr_settle.py), against `port`.

Everything is per wave, in hops. Writes out/drive_<task>.json."""
import json, math, os, sys, time

os.environ.setdefault("OMP_NUM_THREADS", "1")
from multiprocessing import Pool                             # noqa: E402

import numpy as np                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_net as net                                         # noqa: E402

DEG = np.arange(0, 181, 1.)
KINDS = {"row, tied part 1": (False, {}), "row, tied part 1.39": (False, dict(tied=1.39)), "single light wave": (True, {}), "single light wave, tied part 1.39": (True, dict(tied=1.39))}
MIX = ((1, 1.), (3, 2 / 3), (3, 1 / 3))                      # one family: how many waves of which charge


def one_port(waves, k, share, port=0, beats=48, scale=2., theta=np.radians(DEG)):
    """The cost of turning one port, for each angle, and the largest turning of the phase of the determinant, which has to stay small if no level crosses."""
    x, w = np.polynomial.legendre.leggauss(beats)
    t = (x + 1) / 2
    beat, weight = scale * np.tan(math.pi * t / 2), scale * math.pi / 4 * w / np.cos(math.pi * t / 2) ** 2          # the positive half of the beats
    cost, phase = np.zeros(len(theta)), 0.
    for wave, part in waves:
        e, V = wave.levels(k)
        go = np.exp(-1j * k @ net.E[port])
        U = V.copy()
        U[:, 4:] *= go.conj()[:, None, None]                 # brings the second voxel to the far side of the port
        G = np.array([np.einsum("k,kiv,kv,kjv->ij", share, U, 1 / (1j * o - e), U.conj(), optimize=True) for o in beat])
        D = np.zeros((len(theta), 8, 8), complex)
        D[:, :4, 4:] = (np.exp(1j * theta) - 1)[:, None, None] * wave.step[port]
        D[:, 4:, :4] = D[:, :4, 4:].conj().swapaxes(-1, -2)
        for o, g, u in zip(beat, G, weight):
            sign, log = np.linalg.slogdet(np.eye(8) - g @ D)
            cost -= part * 2 * u / (2 * math.pi) * log
            phase = max(phase, float(abs(np.angle(sign)).max()))
    return cost, phase


def shape(cost, most=6):
    """The curve as a sum of cosines: cost = sum a_n (1 - cos n theta)."""
    th = np.radians(DEG)
    M = np.array([1 - np.cos(n * th) for n in range(1, most + 1)]).T
    a, *_ = np.linalg.lstsq(M, cost, rcond=None)
    return a, float(abs(M @ a - cost).max())


def curves(a, mix=((1, 1.),), th=None):
    """Cost, current and slope of a sum of waves of unlike charge."""
    th = np.radians(np.arange(0, 180.05, .1)) if th is None else th
    n = np.arange(1, len(a) + 1)
    c = i = s = 0.
    for many, q in mix:
        x = np.outer(q * th, n)
        c, i, s = c + many * (1 - np.cos(x)) @ a, i + many * q * np.sin(x) @ (n * a), s + many * q * q * np.cos(x) @ (n * n * a)
    return th, c, i, s


def ceiling(a, mix=((1, 1.),), upto=.95):
    """The largest current and where it lies, and how far the slope is from the kernel at the same current, up to `upto` of the ceiling."""
    top = math.pi / min(q for _, q in mix)
    th = np.linspace(0, top, 20001)
    _, c, i, s = curves(a, mix, th)
    j = int(np.argmax(i[1:-1] < i[2:])) if False else next(j for j in range(1, len(i) - 1) if i[j] >= i[j + 1])       # the first ceiling
    use = i[:j + 1] <= upto * i[j]
    off = s[:j + 1] / s[0] - np.sqrt(1 - np.minimum(i[:j + 1] / i[j], 1) ** 2)
    k = int(np.argmax(abs(off) * use))
    grows = bool((np.diff(s[:j + 1]) <= 1e-12 * s[0]).all())
    return {"slope at rest": float(s[0]), "ceiling at, degrees": math.degrees(th[j]), "largest current": float(i[j]), "largest current over slope at rest": float(i[j] / s[0]),
            "ways off the kernel, largest": float(off[k]), "there the current over its ceiling": float(i[k] / i[j]), "gives way all the way": grows,
            "slope over slope at rest at 0.5, 0.8, 0.95 of the ceiling": [float(np.interp(x, i[:j + 1] / i[j], s[:j + 1] / s[0])) for x in (.5, .8, .95)], "kernel there": [math.sqrt(1 - x * x) for x in (.5, .8, .95)]}


def _port(job):
    name, n, m, port, beats, scale = job
    single, how = KINDS[name]
    k, w = net.grid(n, 3 if single else 1)
    waves = [(net.Wave(**how), 1.)] if single else net.row(m, **how)
    return one_port(waves, k, w, port, beats, scale)


def port():
    out = {}
    jobs = [("row, tied part 1", 14, 12, 0, 48, 2.), ("row, tied part 1.39", 14, 12, 0, 48, 2.), ("single light wave", 32, 1, 0, 64, 1.), ("single light wave, tied part 1.39", 32, 1, 0, 64, 1.),
            # the same again with a coarser grid, another port, other beats
            ("row, tied part 1", 10, 8, 2, 40, 3.), ("row, tied part 1.39", 10, 8, 2, 40, 3.), ("single light wave", 24, 1, 2, 48, 2.), ("single light wave, tied part 1.39", 24, 1, 2, 48, 2.)]
    with Pool(4) as pool:
        got = pool.map(_port, jobs, chunksize=1)
    for i, name in enumerate(KINDS):
        (c, ph), (c2, _) = got[i], got[i + 4]
        a, off = shape(c)
        rises = int(np.sum(np.diff(c) > 0))
        out[name] = {"cost, every degree from 0 to 180": c.tolist(), "cosines": a.tolist(), "largest left over": off, "one hill, at half a turn": bool(rises == len(c) - 1), "cost at half a turn": float(c[-1]),
                     "phase of the determinant, largest": ph, "coarser grid and another port, largest difference over the hill": float(abs(c2 - c).max() / c[-1]),
                     "charge one": ceiling(a), "one family of known charges": ceiling(a, MIX)}
    # Q1316: 15 waves a side, three families: 90 rows' waves of each family. Light's speed is the wave's top speed, so a hop is hbar c over (speed times spacing).
    speed = {"row, tied part 1": json.load(open(os.path.join(HERE, "out", "tool.json")))["speed at the end of a row of 12"], "row, tied part 1.39": json.load(open(os.path.join(HERE, "out", "tied.json")))["top speed"]}
    for name, v in speed.items():
        x = out[name]
        x["electron charges in a hop time, 15 waves a side, all known kinds"] = 90 * x["one family of known charges"]["largest current"] / v
        x["the same, one wave of charge one"] = x["charge one"]["largest current"] / v
    save("port", out)
    show = lambda d: {k: v for k, v in d.items() if not k.startswith("cost, every")}
    print(json.dumps({k: show(v) for k, v in out.items()}, indent=1))


def _sheet(job):
    """The filled levels' energy for one cell, with 2 pi p / q through each ring of two kinds."""
    p, q, t, m, how, single, n1, n2 = job
    wave = net.Wave(**how) if single else net.Wave(2 * math.pi * (t + .5) / m, **how)
    f = 2 * math.pi * p / q
    own = np.kron(np.eye(q), wave.own)
    e, many = 0., 0
    for x1 in (np.arange(n1) + .5) / n1 * 2 * math.pi:       # over the whole pattern of q cells
        for x2 in (np.arange(n2) + .5) / n2 * 2 * math.pi:
            for x3 in (np.arange(n2) + .5) / n2 * 2 * math.pi:
                up = np.zeros((q, q, 4, 4), complex)
                for c in range(q):
                    up[c, c] += wave.step[0]                 # port 0 stays in the cell, port b goes to the cell one back along edge b
                    up[c, (c - 1) % q] += wave.step[1] * (np.exp(-1j * x1) if c == 0 else 1)
                    up[c, c] += wave.step[2] * np.exp(1j * (f * c - x2)) + wave.step[3] * np.exp(-1j * x3)
                u = up.transpose(0, 2, 1, 3).reshape(4 * q, 4 * q)
                lev = np.linalg.eigvalsh(np.block([[own, u], [u.conj().T, own]]))
                e, many = e + lev[:4 * q].sum() / q, many + 1
                if many == 1 or lev[4 * q] - lev[4 * q - 1] < gap:
                    gap = lev[4 * q] - lev[4 * q - 1]
    return e / many, gap


FLUXES = [(1, 16), (1, 12), (1, 10), (1, 8), (1, 7), (1, 6), (1, 5), (2, 9), (1, 4), (2, 7), (3, 10), (1, 3), (3, 8), (2, 5), (3, 7), (1, 2)]


def every():
    out = {}
    m = 8
    for name in ("row, tied part 1", "row, tied part 1.39"):
        how = KINDS[name][1]
        # t and one full turn minus t give the same energy, so half of them will do
        jobs = [(p, q, t, m, how, False, max(1, round(10 / q)), 10) for p, q in [(0, 5)] + FLUXES for t in range(m // 2)]
        with Pool(4) as pool:
            got = pool.map(_sheet, jobs, chunksize=1)
        e = np.array([x[0] for x in got]).reshape(-1, m // 2).mean(1)
        gap = np.array([x[1] for x in got]).reshape(-1, m // 2).min(1)
        f = np.array([2 * math.pi * p / q for p, q in FLUXES])
        cost = e[1:] - e[0]
        order = np.argsort(f)
        f, cost = f[order], cost[order]
        M = np.array([1 - np.cos(n * f) for n in range(1, 7)]).T
        a, *_ = np.linalg.lstsq(M / cost[:, None], np.ones(len(f)), rcond=None)
        s0 = float((np.arange(1, 7) ** 2) @ a)
        out[name] = {"flux through a ring, degrees": np.degrees(f).tolist(), "cost for one cell": cost.tolist(), "cosines": a.tolist(), "largest left over, as a part": float(abs(M @ a / cost - 1).max()),
                     "cost over that of a cosine with the same slope at rest": (cost / (s0 * (1 - np.cos(f)))).tolist(), "least gap": float(gap.min()), "gap without flux": float(gap[0]),
                     "charge one": ceiling(a), "one family of known charges": ceiling(a, MIX), "slope at rest over two rings' small-signal stiffness": s0 / (2 * json.load(open(os.path.join(HERE, "out", "stiff.json" if not how else "stiff_tied.json")))["ring stiffness, long light"])}
    save("all", out)
    print(json.dumps(out, indent=1))


def check():
    """One port of the block turned, and so one port in every 27 cells. The block's own light ring and its pictures spoil it a little."""
    import tr_settle as ts
    fine = np.stack(np.meshgrid(*[2 * math.pi * (np.arange(2) + .5) / 2] * 3, indexing="ij"), -1).reshape(-1, 3)
    waves = net.row(4)
    quiet = ts.sea(np.zeros(len(ts.A)), waves, fine)[0]
    k, w = net.grid(12)
    straight, _ = one_port(waves, k, w, theta=np.radians([60., 120., 180.]))
    out = {}
    for d, s in zip((60, 120, 180), straight):
        theta = np.zeros(len(ts.A))
        theta[4 * 13] = math.radians(d)                      # port 0 of the middle cell
        out["%d degrees" % d] = {"in the block": float((ts.sea(theta, waves, fine)[0] - quiet) * ts.N), "endless net": float(s)}
    save("check", out)
    print(json.dumps(out, indent=1))


def save(name, out):
    json.dump(out, open(os.path.join(HERE, "out", "drive_%s.json" % name), "w"), indent=1)


if __name__ == "__main__":
    clock = time.time()
    {"port": port, "all": every, "check": check}[sys.argv[1]]()
    print("%.0f s" % (time.time() - clock))
