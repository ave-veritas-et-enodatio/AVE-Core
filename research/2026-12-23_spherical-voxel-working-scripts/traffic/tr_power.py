"""The loads of light's line read as an electrical lab would: harmonics, third order, and the spectrum of the power they take. Lines Q1311, Q1312, Q1319 to
Q1322.

known    Q1311, Q1312, Q1319: the known loads at the electron's level. Their share of the bend in a weak steady field (the constants of a spin-0, a spin-1/2
         and the W wave are from arXiv:1112.1197), the line in a strong magnet (Heisenberg and Euler 1936, one loop), and both orders as sums over the power
         spectrum (arXiv:1008.1088; pairs from two photons with their fields along or across each other, first order, Breit and Wheeler 1934).
band     Q1320: which beats of long light the waves of the row take power from, and what each brings to the store.
swing    Q1321: one port swung slowly as A cos(w t); its current is read off its own curve (out/drive_port.json) and the harmonics by the project's own reader,
         ../signal_tools/record_reader.py.
jitter   Q1322: the beats at which the flux through a ring jitters.
Writes out/power_<task>.json."""
import json, math, os, sys, time

os.environ.setdefault("OMP_NUM_THREADS", "1")
from multiprocessing import Pool                             # noqa: E402

import numpy as np                                           # noqa: E402
from scipy.integrate import quad                             # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "signal_tools")]
import tr_net as net                                         # noqa: E402

ME, HBARC, REST, B_E, E_E = .51099895e-3, 1.973269804e-16, 137.035999, 4.4140052e9, 1.3232855e18       # GeV, GeV m, 1, tesla, V/m
CHANNEL = 2.                                                 # one channel in one over light's strength
read = lambda *n: json.load(open(os.path.join(HERE, "out", *n)))


def save(name, out):
    json.dump(out, open(os.path.join(HERE, "out", "power_%s.json" % name), "w"), indent=1)
    print(json.dumps(out, indent=1))


def _log_pairs(b):
    return math.log((1 + b) / (1 - b))


def pairs(s4, across):
    """Pairs of charge one made by two photons, in units of pi alpha^2 / m^2, at s = 4 m^2 s4. `across`: their fields stand across each other."""
    b2 = 1 - 1 / s4
    b = math.sqrt(b2)
    if across:
        return (1 - b2) / 2 * ((7 - 2 * b2 - b2 * b2) / 2 * _log_pairs(b) - 3 * b + b ** 3)
    return (1 - b2) / 2 * ((5 + 2 * b2 - 3 * b2 * b2) / 2 * _log_pairs(b) - 5 * b + 3 * b ** 3)


def magnet(b):
    """What a steady magnet takes off the electron's stiffness of light's line, in one over light's strength: (field energy with the load - without) as a slope.
    b: field over 4.41e9 T. Energy per volume = B^2 / 2 (1 / e^2) - L, L = -(1 / 8 pi^2) int ds / s^3 exp(-s) [ s b coth(s b) - 1 - (s b)^2 / 3 ] in units of the
    electron's weight; the field here is charge times field."""
    def f(s):
        x = s * b
        y = x / math.tanh(x) - 1 - x * x / 3 if x > .05 else -x ** 4 / 45 + 2 * x ** 6 / 945
        return y * math.exp(-s) / s ** 3
    # split where s b is one, so that both ends are taken well
    cut = 1 / b
    L = -(quad(f, 0, cut, limit=200, epsabs=0, epsrel=1e-11)[0] + quad(f, cut, max(60, 60 * cut), limit=400, epsabs=0, epsrel=1e-11)[0]) / (8 * math.pi ** 2)
    return L


def taken(b, d=.02):
    """Secant (H over B) and slope (dH/dB) of the loads' stiffness, given as what is gone in one over light's strength. 1/alpha = 4 pi / e^2."""
    L = {h: magnet(b * (1 + h)) for h in (-d, 0, d)}
    first = (L[d] - L[-d]) / (2 * d * b)
    second = (L[d] - 2 * L[0] + L[-d]) / (d * b) ** 2
    return 4 * math.pi * first / b, 4 * math.pi * second


def known():
    out = {}
    # weak field: E^2 - B^2 part and E.B part. Constants over alpha^2 / weight^4: spin 0, spin 1/2, W
    PART = {"0": (7 / 1440, 1 / 1440), "1/2": (1 / 90, 7 / 360), "W": (29 / 160, 27 / 160)}
    kinds = {"electron": (ME, "1/2", 1, 1.), "muon": (.1056583755, "1/2", 1, 1.), "charged pion": (.13957039, "0", 1, 1.), "charged kaon": (.493677, "0", 1, 1.), "tau": (1.77693, "1/2", 1, 1.),
             "charm": (1.67, "1/2", 3, 2 / 3), "bottom": (4.78, "1/2", 3, 1 / 3), "W": (80.3692, "W", 1, 1.), "top": (172.57, "1/2", 3, 2 / 3)}
    bend = {n: [many * q ** 4 * PART[s][i] / m ** 4 for i in (0, 1)] for n, (m, s, many, q) in kinds.items()}
    total = [sum(b[i] for b in bend.values()) for i in (0, 1)]
    out["share of the bend"] = {n: [b[i] / total[i] for i in (0, 1)] for n, b in bend.items()}
    out["all but the electron"] = [sum(b[i] for n, b in bend.items() if n != "electron") / total[i] for i in (0, 1)]
    octaves = {n: math.log2(HBARC / ME / d) for n, d in (("3.5e-29 m", 3.5e-29), ("Planck's length", 1.616255e-35))}
    out["the electron's channels"] = {n: o * net.OCTAVE / CHANNEL for n, o in octaves.items()}
    # light that crosses a steady electric field of the books' yield level, by the loads: index less one for light's own field along and across it
    f = (1.13e17 / E_E) ** 2 / REST
    out["index less one in 1.13e17 V/m, by the loads"] = {"light's field along": 4 / (90 * math.pi) * f, "light's field across": 7 / (90 * math.pi) * f, "the same by the measured-style constant 1.32e-24 per T^2": [x * 1.32e-24 * (1.13e17 / 299792458) ** 2 for x in (4, 7)]}
    # strong magnet
    rows = {}
    for tesla in (1e8, 1e9, B_E, 1e10, 3e10, 1e11, 1e12, 1e13, 1e15):
        s, d = taken(tesla / B_E)
        rows["%.3g T" % tesla] = {"channels gone, H over B": s / CHANNEL, "channels gone, slope": d / CHANNEL}
    out["steady magnet"] = rows
    out["each factor ten more takes, channels"] = math.log(10) / (3 * math.pi) / CHANNEL
    # where the magnet's grip reaches the voxel: one flux quantum over 2 pi spacing^2
    out["field at which all the electron's octaves are gone, T"] = {n: 6.582119569e-16 / d ** 2 for n, d in (("3.5e-29 m", 3.5e-29), ("Planck's length", 1.616255e-35))}
    # both orders over the power spectrum
    c = [quad(lambda x: pairs(1 / x, a), 0, 1, limit=400, epsabs=0, epsrel=1e-11)[0] / (8 * math.pi) * math.pi / 4 for a in (False, True)]
    # with s = 4 m^2 / x: ds / s^2 = dx / (4 m^2); sigma in pi alpha^2 / m^2
    out["third order from the two-photon spectrum, over alpha^2 / m^4"] = {"along": c[0], "across": c[1], "known": [1 / 90, 7 / 360], "off": [c[0] * 90 - 1, c[1] * 360 / 7 - 1]}
    share = {}
    for up in (1.5, 2., 3., 4., 8.):                         # level over the threshold
        w = [quad(lambda x: pairs(1 / x, a), up ** -2, 1, limit=400, epsabs=0, epsrel=1e-11)[0] / quad(lambda x: pairs(1 / x, a), 0, 1, limit=400, epsabs=0, epsrel=1e-11)[0] for a in (False, True)]
        share["pairs up to %.3g MeV" % (2 * ME * 1e3 * up)] = w
    out["share of the third-order load"] = share
    R = lambda x: (1 + x / 2) * math.sqrt(1 - x)             # pairs from one photon over the high-level value, x = 4 m^2 / s
    first = lambda up: quad(lambda u: R(math.exp(-2 * u)), 0, math.log(up), epsabs=0, epsrel=1e-11)[0] / (3 * math.pi)
    out["first-order load of the electron, channels"] = {"pairs up to %.3g MeV" % (2 * ME * 1e3 * u): first(u) for u in (2., 4., 8., 16., 1e3, 1e6)}
    out["first-order load by each octave above the threshold, channels"] = [first(2. ** (i + 1)) - (first(2. ** i) if i else 0) for i in range(6)]
    # the area: 68.5 channels are 3 pi times that in nepers of level
    out["area under the spectrum for 68.5 channels, nepers"] = 3 * math.pi * REST / 2
    out["mean height it needs, in charge squared"] = {n: 3 * math.pi * REST / 2 / (o * math.log(2) - math.log(2)) for n, o in octaves.items()}
    # third order far above the thresholds: pairs of photons at 5 to 30 GeV
    out["sum of fourth powers of the charges, e mu tau u d s c b"] = 3 + 3 * (2 * (2 / 3) ** 4 + 3 * (1 / 3) ** 4)
    out["measured over expected, light bending light in lead on lead"] = {"rate": 115 / 78.5, "uncertainty": math.hypot(19 / 78.5, 115 / 78.5 * .1), "as a sum of fourth powers": math.sqrt(115 / 78.5)}
    save("known", out)


def _band(job):
    q, t, how, n = job
    k, share = net.grid(n)
    wave = net.Wave(t, **how)
    u, a = net.UP, net.SIDE
    lean = 2j * np.sin(q * net.E @ u / 2)
    turn = net.E @ a * np.sinc(q * net.E @ u / 2 / math.pi)
    (e0, V0), (e1, V1) = wave.levels(k - q / 2 * u), wave.levels(k + q / 2 * u)
    J, _ = wave.push(k)
    out = []
    for eF, F, eC, D, flip in ((e0, V0, e1, V1, False), (e1, V1, e0, V0, True)):
        m = np.einsum("kic,kbij,kjv->kbcv", D[..., 4:].conj(), J, F[..., :4], optimize=True)
        m = m.conj() if flip else m
        gap = eC[..., 4:][:, :, None] - eF[..., :4][:, None, :]
        for v in (lean, turn):
            p = abs(np.einsum("b,kbcv->kcv", v, m)) ** 2 * share[:, None, None]
            out.append((gap.ravel(), p.ravel()))
    return out


def band():
    """The power that long light loses to one wave of the row at beat w is, for a field of given strength, w times sum |m|^2 delta(w - gap); the store is 2 sum |m|^2 / gap^3."""
    q, out = .1, {}
    edges = np.append(np.arange(0, 24.01, .25), 40)
    for name, how in (("tied part 1", {}), ("tied part 1.39", dict(tied=1.39))):
        jobs = [(q, 2 * math.pi * (i + .5) / 14, how, 14) for i in range(14)]
        with Pool(4) as pool:
            got = pool.map(_band, jobs, chunksize=1)
        g = np.concatenate([x[i][0] for x in got for i in (0, 2)])
        p = np.concatenate([x[i][1] for x in got for i in (0, 2)]) / 14
        store = p / g ** 3
        order = np.argsort(g)
        run = np.cumsum(store[order]) / store.sum()
        at = lambda x: float(g[order][np.searchsorted(run, x)])
        hist, _ = np.histogram(g, edges, weights=store)
        lost, _ = np.histogram(g, edges, weights=p / g ** 2)                # what R is to a kind with weight: dC / d ln w = R / const
        speed = read("tool.json")["speed at the end of a row of 12"] if not how else read("tied.json")["top speed"]
        load = 4 * math.pi * speed * store.sum() / q ** 2 / net.VOLUME
        want = net.sides(net.row(14, **how), net.UP, net.SIDE, q, *net.grid(14), speed)[0]
        out[name] = {"least beat that takes power, hops": float(g[p > 1e-14 * p.max()].min()), "greatest": float(g[p > 1e-14 * p.max()].max()), "beats below which a tenth, half and nine tenths of the store come": [at(x) for x in (.1, .5, .9)],
                     "store from beats up to 8 hops": float(np.interp(8, g[order], run)), "store from the spectrum, as a load": load, "store from the levels": want,
                     "edges of the bins": edges.tolist(), "load from each bin": (4 * math.pi * speed * hist / q ** 2 / net.VOLUME).tolist(),
                     # what a wave of charge one with a weight gives for each neper of level is 2/(3 pi)
                     "height of the spectrum, in units of a wave of charge one far above its threshold": (4 * math.pi * speed * hist / q ** 2 / net.VOLUME / np.diff(np.log(np.maximum(edges, .125))) / net.ONE).tolist()}
    save("band", out)


def swing():
    import record_reader as reader
    out = {}
    curves = read("drive_port.json")
    mix = ((1, 1.), (3, 2 / 3), (3, 1 / 3))
    for name, c in curves.items():
        a = np.array(c["cosines"])
        n = np.arange(1, len(a) + 1)
        for label, waves, key in (("charge one", ((1, 1.),), "charge one"), ("known charges", mix, "one family of known charges")):
            top = math.radians(c[key]["ceiling at, degrees"])
            current = lambda th: sum(m * Q * np.sin(np.multiply.outer(Q * th, n)) @ (n * a) for m, Q in waves)
            rest = sum(m * Q * Q for m, Q in waves) * (n * n) @ a
            third = -sum(m * Q ** 4 for m, Q in waves) * (n ** 4) @ a / 6
            f0, dt = 1 / 64, 1.                              # one swing in 64 points, 64 swings
            t = np.arange(64 * 64) * dt
            r = {"cosines over the first": (a / a[0]).tolist(), "third-order over first-order part, and a pure sine's": [float(third / rest), -1 / 6 * sum(m * Q ** 4 for m, Q in waves) / sum(m * Q * Q for m, Q in waves)],
                 "third-order intercept, radians": math.sqrt(4 / 3 * abs(rest / third))}
            h = reader.harmonics(current(top * np.cos(2 * math.pi * f0 * t)), dt, f0)
            r["harmonics at the ceiling"] = h if not isinstance(h, np.ndarray) else h.tolist()
            # by hand as well, over one swing
            th = 2 * math.pi * (np.arange(256) + .5) / 256
            y = current(top * np.cos(th))
            amp = [float(2 * np.mean(y * np.cos(j * th))) for j in range(1, 8)]
            r["the same by hand, 1 to 7"], r["third over first"] = amp, amp[2] / amp[0]
            # the swing at which the first harmonic falls short of the straight line by 1 dB
            A = np.linspace(.01, 3, 600)
            one = np.array([2 * np.mean(current(x * np.cos(th)) * np.cos(th)) for x in A]) / (rest * A)
            r["swing at one decibel short, radians"] = float(np.interp(-10 ** (-1 / 20), -one, A))
            out.setdefault(name, {})[label] = r
    save("swing", out)


def _shake(job):
    """The jitter of a ring's flux by one wave of the row, up to given beats."""
    q, how, owns, cuts = job
    k, share = net.grid(9)
    x, w = np.polynomial.legendre.leggauss(16)
    edges = np.append(0, cuts)
    beat = np.concatenate([(a + b) / 2 + (b - a) / 2 * x for a, b in zip(edges[:-1], edges[1:])])
    weight = np.concatenate([(b - a) / 2 * w for a, b in zip(edges[:-1], edges[1:])]) / math.pi
    P, C = np.zeros((len(beat), 4, 4), complex), 0.
    for wave, part in net.row(8, **how):
        v = part * share
        (e0, V0), (e1, V1) = wave.levels(k - q / 2), wave.levels(k + q / 2)
        J, _ = wave.push(k)
        for V, kq in ((V0, k - q / 2), (V1, k + q / 2)):
            F = V[..., :4]
            P -= np.diag(np.einsum("k,kia,kbij,kja->b", v, F.conj(), wave.push(kq)[1], F).real) / 2
        for eF, F, eC, D, turn in ((e0, V0, e1, V1, False), (e1, V1, e0, V0, True)):
            m = np.einsum("kic,kbij,kjv->kbcv", D[..., 4:].conj(), J, F[..., :4], optimize=True)
            gap = eC[..., 4:][:, :, None] - eF[..., :4][:, None, :]
            m = (m.conj() if turn else m).transpose(1, 0, 2, 3).reshape(4, -1)
            g, each = gap.ravel(), np.repeat(v, 16)
            C += float(np.einsum("bi,i,bi->", m.conj(), each / g ** 3, m).real) / 4
            for i, o in enumerate(beat):
                P[i] -= (m.conj() * (each * g / (g * g + o * o))) @ m.T
    W = net.rings(q)
    return [[sum(weight[i] * float(np.mean(np.einsum("ri,ij,rj->r", W, np.linalg.inv(P[i] + own * C * beat[i] ** 2 * np.eye(4)), W.conj()).real)) for i in range(16 * j, 16 * j + 16)) for j in range(len(cuts))] for own in owns]


def jitter():
    """Along imaginary beats, where the sum is smooth. A tone at w spreads there as 2 w^2 / (w^2 + o^2) over o, so a cut at o parts the tones below it from those above only softly."""
    owns, cuts, out = (.03, .1), np.array([.5, 1., 1.75, 3., 5., 8., 12., 20., 40., 100., 400.]), {}
    for name, how in (("tied part 1", {}), ("tied part 1.39", dict(tied=1.39))):
        with Pool(4) as pool:
            got = pool.map(_shake, [(q, how, owns, cuts) for q in net.zone(4)], chunksize=2)
        J = np.mean(got, 0)
        out[name] = {"own store %g" % own: {"up to these beats": cuts.tolist(), "jitter of one wave, sum up to there": np.cumsum(J[i]).tolist(), "share above 1.75 hops": float(J[i][3:].sum() / J[i].sum())} for i, own in enumerate(owns)}
    save("jitter", out)


if __name__ == "__main__":
    clock = time.time()
    {"known": known, "band": band, "swing": swing, "jitter": jitter}[sys.argv[1]]()
    print("%.0f s" % (time.time() - clock))
