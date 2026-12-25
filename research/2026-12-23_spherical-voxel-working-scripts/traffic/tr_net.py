"""A line of light that has nothing of its own, only the charged waves that run through the ports. Lines Q1300 to Q1304, on the four-port net.

Written anew, without ../ohms/. There a field that is the same all along a direction was laid on the net. Here each of the four contacts of a cell has
an angle of its own, theta_b, so that every pattern of angles can be looked at, also one as short as a contact. The filled levels answer with
    K_bb'(q)  what a pattern that stands still costs, half K theta^2, and
    C_bb'(q)  what a pattern that changes slowly carries, half C (d theta / dt)^2,
both to second order in theta and exact for the net. Two of the four patterns are no patterns: a voxel's own angle can be turned at will. So K has to
have two zeros at every q, which checks the script, and two more values, light's.

A wave: four numbers on each voxel, a store, and a step through each port. The row's waves have the numbers of section 9DL, taken from the notes: port
part 0.1 a port, wound part 0.5, store 4. An endless row is worked by the angle t from one place to the next.

tool     Q1300: the load of a wave of the endless row, and of one light wave.     count    Q1301: all steps stronger together.
stiff    Q1302: the two values of K over the whole zone.                            least    Q1304: the jitter of light's own waves through a ring.
settle   Q1303: which pattern of angles lies lowest, from random starts.            mark     added after: the freezing mark worked as the jitter is.
tied     added after: loads, stiffness and jitter with the tied part of a step at 1.39, where light on loads alone is as fast as the electron.
fast     added after: the jitter of a ring's flux at every beat, with a small store of the line's own.
Writes out/<task>.json, and for `count` out/scaled.json."""
import itertools, json, math, os, sys, time

os.environ.setdefault("OMP_NUM_THREADS", "1")
from multiprocessing import Pool                             # noqa: E402

import numpy as np                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
E = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 3 ** .5            # from a voxel of the one kind to its four neighbors
CELL = E[0] - E[1:]
VOLUME = abs(np.linalg.det(CELL))
G = 2 * math.pi * np.linalg.inv(CELL).T
S0, SX, SY, SZ = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])
SPIN = np.array([SX, SY, SZ])
ONE = 2 / (3 * math.pi)                                      # what one light wave adds for each factor e in scale
OCTAVE = ONE * math.log(2)
MARK = 1 / (2 * 1.011)                                       # the jitter at which the plain line of the cubic net freezes, to first order


def steps(tied=1.):
    """The step through each of the four ports, from the one kind of voxel to the other."""
    return np.array([-(np.kron(SZ, S0) - 1j * tied * np.kron(SX, np.tensordot(e, SPIN, 1))) for e in E])


class Wave:
    """One wave, as a store of its own and a step through each port. `t` is None for the single light wave at the balance."""

    def __init__(self, t=None, store=4., ports=.1, wound=.5, tied=1., strong=1.):
        self.step = steps(tied) * strong * (1. if t is None else 1 + 2 * ports * math.cos(t))
        self.own = strong * (store * np.kron(SZ, S0) + (0 if t is None else 2 * wound * math.sin(t)) * np.kron(SY, S0))

    def out(self, k):
        return np.exp(1j * k @ E.T)[..., None, None] * self.step                          # (..., port, 4, 4)

    def levels(self, k):
        H = np.zeros(k.shape[:-1] + (8, 8), complex)
        H[..., :4, :4] = H[..., 4:, 4:] = self.own
        up = self.out(k).sum(-3)
        H[..., :4, 4:], H[..., 4:, :4] = up, up.conj().swapaxes(-1, -2)
        return np.linalg.eigh(H)

    def push(self, k):
        """What a small angle at each port adds to the levels' matrix, and minus what its square adds, twice over."""
        a = self.out(k)
        J, A = np.zeros(a.shape[:-2] + (8, 8), complex), np.zeros(a.shape[:-2] + (8, 8), complex)
        J[..., :4, 4:], J[..., 4:, :4] = 1j * a, (1j * a).conj().swapaxes(-1, -2)
        A[..., :4, 4:], A[..., 4:, :4] = a, a.conj().swapaxes(-1, -2)
        return J, A


def row(n, **how):
    return [(Wave(2 * math.pi * (i + .5) / n, **how), 1 / n) for i in range(n)]


def grid(n, squeeze=1):
    """Wave numbers over the zone and their shares. With `squeeze` 3 they crowd round nought, where a light wave runs."""
    if squeeze == 1:
        x = (np.arange(n) + .5) / n - .5
        w = np.full(n, 1 / n)
    else:
        u, w = np.polynomial.legendre.leggauss(n)
        x, w = u ** squeeze / 2, w * squeeze * u ** (squeeze - 1) / 2
    X = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
    return X @ G, np.einsum("i,j,k->ijk", w, w, w).ravel()


def answer(waves, q, k, share, block=20000):
    """K and C at wave number q, as 4 by 4 matrices, for one cell."""
    K, C = np.zeros((4, 4), complex), np.zeros((4, 4), complex)
    for wave, weight in waves:
        for s in range(0, len(k), block):
            kk, w = k[s:s + block], weight * share[s:s + block]
            (e0, V0), (e1, V1) = wave.levels(kk - q / 2), wave.levels(kk + q / 2)
            J, _ = wave.push(kk)
            for V, kq in ((V0, kk - q / 2), (V1, kk + q / 2)):
                F = V[..., :4]
                _, A = wave.push(kq)
                K -= np.diag(np.einsum("k,kia,kbij,kja->b", w, F.conj(), A, F).real) / 2
            for (eF, F, eC, D, turn) in ((e0, V0, e1, V1, False), (e1, V1, e0, V0, True)):
                m = np.einsum("kic,kbij,kjv->kbcv", D[..., 4:].conj(), J, F[..., :4], optimize=True)
                gap = eC[..., 4:][:, :, None] - eF[..., :4][:, None, :]
                m = m.conj() if turn else m
                for P, sign, power in ((K, -1, 1), (C, 1, 3)):
                    P += sign * np.einsum("k,kbcv,kdcv,kcv->bd", w, m.conj(), m, gap ** -power, optimize=True)
    return K, C


def rings(q):
    """The flux through each of the four rings of six voxels of a cell, as weights on the four angles."""
    out = []
    for b, c, d in itertools.combinations(range(4), 3):
        w = np.zeros(4, complex)
        w[b] = np.exp(1j * q @ E[b] / 2) - np.exp(1j * q @ (E[d] - E[c] + E[b] / 2))
        w[c] = -np.exp(1j * q @ (E[b] - E[c] / 2)) + np.exp(1j * q @ (E[d] - E[c] / 2))
        w[d] = np.exp(1j * q @ (E[b] - E[c] + E[d] / 2)) - np.exp(1j * q @ E[d] / 2)
        out.append(w)
    return np.array(out)


def idle(q):
    """The two patterns that are no patterns: the angle of the one voxel of a cell or of the other turned."""
    return np.array([np.exp(-1j * E @ q / 2), np.exp(1j * E @ q / 2)])


def light(K, C, q):
    """The two light waves: stiffness against that of the rings, beats, and the jitter of the flux through a ring."""
    N = idle(q).conj()                                       # K takes theta* K theta, so its zeros are the conjugates of the row vectors
    zero = max(np.linalg.norm(K @ n) / np.linalg.norm(n) for n in idle(q))
    Q = np.linalg.svd(N)[2][2:].conj().T                     # what is across to the idle patterns
    W = rings(q)
    R = (W.conj().T @ W)
    a, B = np.linalg.eigh(Q.conj().T @ R @ Q)
    S = B / np.sqrt(a)
    ring = np.linalg.eigvalsh(S.conj().T @ (Q.conj().T @ K @ Q) @ S)
    # beats: K v = w^2 C v among all four, the two idle ones at nought
    L = np.linalg.inv(np.linalg.cholesky(C))
    w2, V = np.linalg.eigh(L @ K @ L.conj().T)
    V, w = L.conj().T @ V[:, 2:], np.sqrt(np.maximum(w2[2:], 0))
    jitter = [float(np.sum(abs(W[i] @ V) ** 2 / (2 * w))) for i in range(4)]
    return dict(zero=float(zero), ring=ring.tolist(), beat=w.tolist(), idle=float(abs(w2[:2]).max()), jitter=jitter)


def sides(waves, u, a, q, k, share, speed):
    """The load on both sides for light of wave number q along u with its field along a, in one over light's strength."""
    K, C = answer(waves, q * u, k, share)
    lean = 2j * np.sin(q * E @ u / 2)
    turn = E @ a * np.sinc(q * E @ u / 2 / math.pi)
    electric = (lean.conj() @ C @ lean).real / q ** 2 / VOLUME
    magnetic = (turn.conj() @ K @ turn).real / q ** 2 / VOLUME
    return 4 * math.pi * speed * electric, 4 * math.pi * magnetic / speed


def edge(N, **how):
    """The top speed of the light wave at the end of a row of N places, from the row's own matrix with two open ends."""
    o = dict(store=4., ports=.1, wound=.5, tied=1.)
    o.update(how)
    along = np.eye(N) + o["ports"] * (np.eye(N, k=1) + np.eye(N, k=-1))
    turn = np.eye(N, k=1) - np.eye(N, k=-1)

    def lowest(k):
        own = np.kron(np.eye(N), o["store"] * np.kron(SZ, S0)) - 1j * o["wound"] * np.kron(turn, np.kron(SY, S0))
        up = np.kron(along, (np.exp(1j * E @ k)[:, None, None] * steps(o["tied"])).sum(0))
        return np.min(abs(np.linalg.eigvalsh(np.block([[own, up], [up.conj().T, own]]))))
    rest = lowest(np.zeros(3))
    return float(np.sqrt(np.mean([lowest(.01 * d / np.linalg.norm(d)) ** 2 - rest ** 2 for d in np.array([[0, 0, 1.], [1, 1, 1.], [2, -1, .5]])])) / .01)


def save(name, out):
    json.dump(out, open(os.path.join(HERE, "out", name + ".json"), "w"), indent=1)


UP, SIDE = np.array([0, 0, 1.]), np.array([1., 0, 0])


def _single(job):
    n, q = job
    k, w = grid(n, 3)
    return sides([(Wave(), 1.)], UP, SIDE, q, k, w, 4 / 3)


def tool():
    out = {"speed of a single light wave": 4 / 3, "speed at the end of a row of 12": edge(12)}
    k, w = grid(14)
    for name, u, a in (("edge", UP, SIDE), ("diagonal", np.ones(3) / 3 ** .5, np.array([1, -1, 0]) / 2 ** .5)):
        x = {q: sides(row(14), u, a, q, k, w, out["speed at the end of a row of 12"]) for q in (.2, .1)}
        out["endless row, " + name] = {"q = %g" % q: x[q] for q in x}
        out["endless row, " + name]["long light"] = [(4 * x[.1][i] - x[.2][i]) / 3 for i in (0, 1)]
    k, w = grid(18)
    out["endless row, edge, finer"] = {"q = 0.1": sides(row(18), UP, SIDE, .1, k, w, out["speed at the end of a row of 12"])}
    jobs = [(n, q) for n in (40, 52, 64) for q in (.4, .2, .1, .05, .025)]
    with Pool(4) as pool:
        got = dict(zip(jobs, pool.map(_single, jobs[::-1], chunksize=1)[::-1]))
    for n in (40, 52, 64):
        x = [got[n, q] for q in (.4, .2, .1, .05, .025)]
        out["light wave, %d" % n] = {"load": x, "added by each octave": [[x[i + 1][s] - x[i][s] for i in range(4)] for s in (0, 1)]}
    out["one octave, open space"] = OCTAVE
    save("tool", out)
    print(json.dumps(out, indent=1))


def count():
    k, w = grid(12)
    out = {}
    for s in (.5, 1., 2.):
        K, C = answer(row(12, strong=s), .3 * np.array([.3, .5, .8]), k, w)
        x = light(K, C, .3 * np.array([.3, .5, .8]))
        out["%g" % s] = {"beats of the two light waves": x["beat"], "C, sum": np.trace(C).real, "K, sum": np.trace(K).real, "ohms, as the root of 1/(KC)": 1 / math.sqrt(np.trace(K).real * np.trace(C).real)}
    save("scaled", out)
    print(json.dumps(out, indent=1))


def _look(job):
    q, n, m, how, single = job
    if single:
        k, w = grid(n)
        K, C = answer([(Wave(**how), 1.)], q, k, w)
    else:
        k, w = grid(n)
        K, C = answer(row(m, **how), q, k, w)
    return light(K, C, q)


def zone(n):
    x = (np.arange(n) + .5) / n - .5
    q = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3) @ G
    return np.array([p for p in q if tuple(p) > (0, 0, 0)])


POINTS = {"middle of the hexagon": np.array([.5, 0, 0]) @ G, "middle of the square": np.array([.5, .5, 0]) @ G, "corner": np.array([.5, .75, .25]) @ G, "middle of an edge": np.array([.375, .75, .375]) @ G}


def stiff(n=6, how=None, name="stiff"):
    how = how or {}
    qs = list(zone(n))
    special = list(POINTS.values())
    ladder = [s * np.array([1, .4, -.2]) / np.linalg.norm([1, .4, -.2]) for s in (.1, .2, .4, .8, 1.2, 1.6, 2.)]
    with Pool(4) as pool:
        got = pool.map(_look, [(q, 10, 8, how, False) for q in qs + special + ladder], chunksize=4)
    a, b, c = got[:len(qs)], got[len(qs):len(qs) + len(special)], got[-len(ladder):]
    long = (4 * np.mean(c[0]["ring"]) - np.mean(c[1]["ring"])) / 3
    out = {"wave numbers": len(got), "largest of what should be nought": max(x["zero"] for x in got), "ring stiffness, long light": long,
           "least over the zone": min(min(x["ring"]) for x in got), "most over the zone": max(max(x["ring"]) for x in got),
           "least against long light": min(min(x["ring"]) for x in got) / long,
           "special": {k: {"ring against long light": [r / long for r in x["ring"]], "beat": x["beat"]} for k, x in zip(POINTS, b)},
           "along one way": {"%g" % s: {"ring against long light": [r / long for r in x["ring"]], "beat": x["beat"]} for s, x in zip((.1, .2, .4, .8, 1.2, 1.6, 2.), c)}}
    save(name, out)
    print(json.dumps(out, indent=1))


def least(n=6, how=None, name="least"):
    how, out = how or {}, {"mark": MARK}
    for label, single, nk, sizes in (("a wave of the endless row", False, 10, (n - 2, n, n + 2)), ("a single light wave", True, 20, (n - 2, n))):
        r = {}
        for m in sizes:
            qs = list(zone(m))
            with Pool(4) as pool:
                got = pool.map(_look, [(q, nk, 8, how, single) for q in qs], chunksize=2)
            r["%d a side" % m] = {"jitter of one wave": float(np.mean([x["jitter"] for x in got])), "least ring stiffness": min(min(x["ring"]) for x in got), "largest nought": max(x["zero"] for x in got), "mean beat": float(np.mean([x["beat"] for x in got]))}
        r["waves of unit charge at the mark"] = r["%d a side" % sizes[-1]]["jitter of one wave"] / MARK
        out[label] = r
    save(name, out)
    print(json.dumps(out, indent=1))


def mark(n=48):
    """The plain line of the cubic net with time running on without steps: H = g^2 E^2 / 2 + flux^2 / (2 g^2). Half of the waves' energy at rest is in the
    flux, so the flux through a square swings by g^2 <w> / 3, with w the beat of a light wave. The step in time of the space-time net leaves half of it."""
    x = 2 * math.pi * (np.arange(n) + .5) / n
    w = np.sqrt(sum(4 * np.sin(a / 2) ** 2 for a in np.meshgrid(x, x, x))).mean()
    row_, single = (json.load(open(os.path.join(HERE, "out", "least.json")))[k]["6 a side"]["jitter of one wave"] for k in ("a wave of the endless row", "a single light wave"))
    a, b = json.load(open(os.path.join(HERE, "out", "tool.json")))["endless row, edge"]["long light"]
    out = {"mean beat": w, "jitter at the freezing point, time without steps": w / 3 / 1.0111, "the mark fixed beforehand": MARK,
           "waves at the mark": {"row": row_ / MARK, "single": single / MARK}, "waves, worked alike": {"row": row_ / (w / 3 / 1.0111), "single": single / (w / 3 / 1.0111)},
           "one over light's strength from one wave, both sides together": math.sqrt(a * b), "waves for a strength of 0.2": 5 / math.sqrt(a * b)}
    save("mark", out)
    print(json.dumps(out, indent=1))


def tied():
    how, out = dict(tied=1.39), {}
    k, w = grid(14)
    v = edge(12, **how)
    x = {q: sides(row(14, **how), UP, SIDE, q, k, w, v) for q in (.2, .1)}
    e, m = [(4 * x[.1][i] - x[.2][i]) / 3 for i in (0, 1)]
    save("tied", {"top speed": v, "load of one wave, electric and magnetic": [e, m], "light over electron": math.sqrt(m / e)})
    print(json.load(open(os.path.join(HERE, "out", "tied.json"))))
    stiff(6, how, "stiff_tied")
    least(4, how, "least_tied")


BEATS = np.polynomial.legendre.leggauss(28)


def _every(job):
    """The jitter of the flux through a ring by one wave of the row, over all beats, at one wave number: for each store of the line's own, and as a check
    with the answer to slow patterns put in at every beat, which has to give what `least` gives."""
    q, how, owns = job
    k, share = grid(10)
    t = (BEATS[0] + 1) / 2
    beat = np.append(4 * np.tan(math.pi * t / 2), 0)         # the last one is for patterns that stand still
    weight = BEATS[1] / np.cos(math.pi * t / 2) ** 2         # d omega / pi over the positive beats
    P, C = np.zeros((len(beat), 4, 4), complex), np.zeros((4, 4), complex)
    for wave, part in row(8, **how):
        w = part * share
        (e0, V0), (e1, V1) = wave.levels(k - q / 2), wave.levels(k + q / 2)
        J, _ = wave.push(k)
        for V, kq in ((V0, k - q / 2), (V1, k + q / 2)):
            F = V[..., :4]
            P -= np.diag(np.einsum("k,kia,kbij,kja->b", w, F.conj(), wave.push(kq)[1], F).real) / 2
        for eF, F, eC, D, turn in ((e0, V0, e1, V1, False), (e1, V1, e0, V0, True)):
            m = np.einsum("kic,kbij,kjv->kbcv", D[..., 4:].conj(), J, F[..., :4], optimize=True)
            gap = eC[..., 4:][:, :, None] - eF[..., :4][:, None, :]
            m = (m.conj() if turn else m).transpose(1, 0, 2, 3).reshape(4, -1)
            g, each = gap.ravel(), np.repeat(w, 16)
            C += (m.conj() * (each / g ** 3)) @ m.T
            for i, o in enumerate(beat):
                P[i] -= (m.conj() * (each * g / (g * g + o * o))) @ m.T
    W, K, store = rings(q), P[-1], np.trace(C).real / 4
    at = lambda M: float(np.mean(np.einsum("ri,ij,rj->r", W, np.linalg.inv(M), W.conj()).real))
    return [sum(u * at(P[i] + own * store * o * o * np.eye(4)) for i, (u, o) in enumerate(zip(weight, beat))) for own in owns], sum(u * at(K + o * o * C) for u, o in zip(weight, beat)), light(K, C, q)["jitter"]


def fast():
    owns = (.0003, .001, .003, .01, .03, .1)
    out = {"own store, as a part of what the waves bring": owns}
    for name, how in (("tied part 1", {}), ("tied part 1.39", dict(tied=1.39))):
        with Pool(4) as pool:
            got = pool.map(_every, [(q, how, owns) for q in zone(4)], chunksize=2)
        J = np.mean([x[0] for x in got], 0)
        out[name] = {"jitter of one wave, all beats": J.tolist(), "with 240 waves of unit charge": (J / 240).tolist(), "waves of unit charge at the mark": (J / MARK).tolist(),
                     "check, slow answer at every beat": [float(np.mean([x[1] for x in got])), float(np.mean([x[2] for x in got]))]}
    save("fast", out)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    clock = time.time()
    task = sys.argv[1]
    if task == "settle":
        import tr_settle
        tr_settle.main(*sys.argv[2:])
    else:
        {"tool": tool, "count": count, "stiff": stiff, "least": least, "mark": mark, "tied": tied, "fast": fast}[task]()
    print("%.0f s" % (time.time() - clock))
