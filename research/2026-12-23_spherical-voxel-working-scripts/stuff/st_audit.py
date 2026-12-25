"""Added on 2026-12-25 after an independent check of this step had found faults in what its note says. Each finding is tested again here with my own code.

 pairs of unknown parts   the top quark's pull at its published value (0.933) in place of the one that its weight gives at the lowest order (0.991), more strands, and the strands' own share in the growth of the weak push
 hands on four ports      the sum again with points crowded where light has no energy: is there a sharp ripple at all?
 second unit              a thing of fixed length: what its self-push is for every cost of a second unit
 turning and noise        does the noise of the coat change how fast the halves are turned?
 noise at one voxel       in dB for other spacings, and the width of a plain box in place of a bell curve
 between here and there   how much one unknown thing would have to add; the top quark's weight; who else trembles
 spacing and energy       which energy of the usual bookkeeping goes with the spacing of the four-port net, and how far that moves the ripple
 worked as one whole      a boundless self-push on grids that others have worked with nothing left to averages, against my growth"""
import json, math, os
import numpy as np
from scipy.optimize import brentq
from scipy.special import ive
import st_growth as g, st_pairs as p, st_unknown as u, st_voxel as v

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); F, V, HC = g.F, g.V, g.HC
DOUBLETS = 1 / 3                                                                          # what one strand with the weak label adds to the growth of the weak push


# ---------------------------------------------------------------- pairs of unknown parts
def slope(w, N, feed):
    d = u.slope(w, N); d[1] = d[1] + feed * 2 * N * DOUBLETS * w[1] ** 2 / F
    return d


def weak_push(mu, N):
    """The weak push squared at mu with N more strands that carry the label; None if it is boundless before."""
    x = 1 / g.start()[1] - 2 * (-19 / 6 + N * DOUBLETS) * math.log(mu / g.MT) / F
    return 1 / x if x > 0 else None


def down(mu, N, q, feed, n=6000):
    """As by_hand in st_unknown.py, with the strands' share in the weak push if feed = 1."""
    s = g.go(g.start(), g.MT, mu, 1); one = np.ones_like(q); b = weak_push(mu, N) if feed else s[1]
    z = np.array([s[0] * one, b * one, s[2] * one, 1e-3 * one, one, q]); f = lambda w: np.array(slope(w, N, feed))
    t = -math.log(mu / u.LOW) * np.linspace(0, 1, n + 1) ** 2; out = [z]
    for h in np.diff(t):
        a = f(z); b = f(z + h / 2 * a); c = f(z + h / 2 * b); d = f(z + h * c); z = z + h / 6 * (a + 2 * b + 2 * c + d); out.append(z)
    return mu * np.exp(t), np.array(out)


def ring(mu, N, pull, feed=0):
    """Weight of the parts and of the ripple, for a top quark whose pull at 172.57 GeV is `pull`."""
    qs = np.geomspace(1e-3, 1e5, 129)
    with np.errstate(all="ignore"):
        m, o = down(mu, N, qs, feed)
        at = np.array([np.interp(-math.log(g.MT), -np.log(m), np.sqrt(o[:, 5, j] / o[:, 3, j])) for j in range(len(qs))])
        w = np.array([u.weights(m, *o[:, 3:, j].T) for j in range(len(qs))])
    k = np.flatnonzero((at[:-1] - pull) * (at[1:] - pull) < 0)[0]; part = (pull - at[k]) / (at[k + 1] - at[k]); r = w[k] + part * (w[k + 1] - w[k])
    return [None if math.isnan(r[0]) else float(r[0]), float(r[2])]


# ---------------------------------------------------------------- hands on four ports
INV = np.linalg.inv(p.PRIM).T


def crowded(n, power):
    """Midpoints on each axis, pushed together towards the place where light has no energy."""
    x = (np.arange(n) + .5) / n * 2 - 1; q = np.sign(x) * np.abs(x) ** power / 2; w = power * np.abs(x) ** (power - 1) / n
    return q, w


def spread(axis, gaps, chunk=20000):
    """Sums over all waves: how far the sea leans, and energies and sizes of all pairs that a push can break."""
    q, w = axis; Q = np.stack(np.meshgrid(q, q, q, indexing="ij"), -1).reshape(-1, 3); W = np.einsum("i,j,k->ijk", w, w, w).ravel()
    none, lean, up, size = 0., {a: 0. for a in gaps}, {a: [] for a in gaps}, {a: [] for a in gaps}
    for s in range(0, len(Q), chunk):
        c = W[s:s + chunk]; H, O = p.with_pairs(Q[s:s + chunk] * 2 * np.pi @ INV, "four-port", "hands")
        for a in (0.,) + tuple(gaps):
            e, U = np.linalg.eigh(H - a * O); A = np.einsum("kia,ij,kjb->kab", U.conj(), O, U); l = (np.real(np.einsum("kaa->ka", A))[:, :4].sum(1) * c).sum()
            if a == 0.:
                none += l; continue
            lean[a] += l; d = (e[:, 4:, None] - e[:, None, :4]).ravel(); z = (np.abs(A[:, 4:, :4]) ** 2 * c[:, None, None]).ravel(); k = z > 1e-22
            up[a].append(d[k]); size[a].append(z[k])
    return {a: (a / (lean[a] - none), np.concatenate(up[a]), np.concatenate(size[a])) for a in gaps}, float(W.sum())


def look(pull, up, size, gap):
    """Is there a sharp ripple, and if not, where do the loose pairs answer most?"""
    two = 2 * abs(gap); f = lambda r: 1 - pull * float((size * 2 * up / (up ** 2 - r * r)).sum()); edge = up.min(); top = edge * (1 - 1e-9)
    root = brentq(f, 0, top) / two if f(0.) * f(top) < 0 else None
    edges = np.geomspace(two * .9999, up.max() * 1.0001, 5000); i = np.searchsorted(edges, up); s = np.bincount(i, size, 5001); e = np.bincount(i, size * up, 5001); k = s > 0; s, e = s[k], e[k] / s[k]
    peak = []
    for blur in (.05, .1):
        w = np.linspace(.6, 8, 1500) * two; x = w * (1 + .5j * blur); chi = np.array([(s * 2 * e / (e * e - a * a)).sum() for a in x]); r = (chi / (1 - pull * chi)).imag; peak.append(float(w[np.argmax(r)] / two))
    return {"lowest loose pair over twice the gap": float(edge / two), "sharp ripple over twice the gap": root, "1 - pull x answer just under twice the gap": f(two * (1 - 1e-6)) if edge > two * (1 - 1e-7) else None, "the loose pairs answer most at, over twice the gap (blurred by 5 and by 10 per cent)": peak}


# ---------------------------------------------------------------- one voxel
def fixed_length(second):
    """A thing with four numbers whose length is fixed: matrix elements 1/2 and 1/2. The first unit costs 3, the second `second` times that. By the formula and by a push that is really there."""
    lv, st = [0, 3, 3 + 3 * second], [.5, .5]; chi, a, time = v.answer(lv, st); chi2, b = v.by_push(lv, st, h=3e-3)
    return [v.push(chi, a, time), v.push(chi2, b, time)]


def turned(level, noise, pull=.3, n=400):
    """One place, two halves, one swing of the coat with its noise. The coat turns the halves: pull x (level + noise x (a + a+)). Difference of the two lowest levels over 2 x pull x level."""
    i = np.arange(1, n); X = np.zeros((n, n)); X[i, i - 1] = X[i - 1, i] = np.sqrt(i); low = []
    for s in (1, -1):                                                                       # the sum and the difference of the halves do not mix
        low.append(np.linalg.eigvalsh(np.diag(np.arange(n) * 1.) + s * pull * (level * np.eye(n) + noise * X))[0])
    return (low[0] - low[1]) / (2 * pull * level)


def box(dims, n=200000, seed=5):
    """A light wave's noise averaged over a plain box, in units of (hbar c / side)^2: the mean of 1/(4 pi^2 r^2) over pairs of places in it. dims = 3 at one moment, 4 in space and time alike."""
    r = np.random.default_rng(seed); draws = []
    for _ in range(40):                                                                     # distance along each axis has the density 2(1-x); sampled evenly in the direction and in r^(dims-3) by weights
        x = r.random((n, dims)); d = 1 - np.sqrt(1 - x); draws.append((1 / (d ** 2).sum(1)).mean())
    m = float(np.mean(draws)); return m / (4 * math.pi ** 2), float(np.std(draws) / math.sqrt(40)) / (4 * math.pi ** 2)


# ---------------------------------------------------------------- spacing and energy
def net_scale(low=.02, n=180, power=4):
    """The energy, in hbar c over the spacing, at which the usual bookkeeping (minimal subtraction) has the same first-order sum over two waves of the coat, 8 pi^2 x the sum of 1/(w^2 + E^2 + low^2)^2, as the four-port net."""
    q, w = crowded(n, power); s = 0.
    for x, c in zip(q, w):
        k = np.stack(np.meshgrid([x], q, q, indexing="ij"), -1).reshape(-1, 3) * 2 * np.pi @ INV; f = np.abs(np.exp(1j * k @ v.PORTS.T).sum(1))
        s += c * sum((np.outer(w, w).ravel() * (1.5 * (4 - x * f) + low ** 2) ** -1.5).sum() for x in (1, -1)) / 8
    return low * math.exp(8 * math.pi ** 2 * s / w.sum() ** 3 / v.OMEGA)


def grid_scale(low=.01):
    """The same for a plain grid in four dimensions, with steps in time as in space. The sum over waves as one over the time a walk takes."""
    x = np.linspace(-20, math.log(60 / low ** 2), 40001); t = np.exp(x)
    return low * math.exp(8 * math.pi ** 2 * np.trapezoid(t * t * np.exp(-low ** 2 * t) * ive(0, 2 * t) ** 4, x))


if __name__ == "__main__":
    out = {}
    low, pub = g.MT * math.sqrt(2) / V, math.sqrt(g.start()[3])
    d = out["pairs of unknown parts, with the top quark in the same coat"] = {"the top quark's pull: from its weight at the lowest order, and as published": [low, pub]}
    many = (1, 2, 3, 4, 5, 6, 8, 10, 18, 27, 50, 80, 90, 100, 120, 200)
    for w, mu in g.SPACINGS.items():
        most = max(N for N in range(1, 60) if weak_push(mu, N)); e = d[w] = {"strands, GeV of the parts and of the ripple": {N: ring(mu, N, pub) for N in many}, "as in the note, 80 strands": ring(mu, 80, low), "most strands before the weak push is boundless": most}
        r = e["strands, GeV of the parts and of the ripple"]; e["least ripple with parts over 100.8 GeV"] = min((x[1], N) for N, x in r.items() if x[0] and x[0] > 100.8)
        feed = {N: ring(mu, N, pub, 1) for N in sorted({1, 6, 12, 18, 21, 24, 27, 30, most} & set(range(most + 1)))}; e["with their share in the weak push"] = feed; e["least of these"] = min((x[1], N) for N, x in feed.items())
        print(w, json.dumps(e), flush=True)
    gaps = (-1., -.3, -.1, -.03); h = out["pairs of the two hands on four ports"] = {}
    for name, axis in {"even net, 24 points each way (as in the note)": crowded(24, 1), "even, 48": crowded(48, 1), "even, 72": crowded(72, 1), "crowded, 32": crowded(32, 4), "crowded, 48": crowded(48, 4), "crowded, 64": crowded(64, 4)}.items():
        r, total = spread(axis, gaps); h[name] = {"weights add up to": total, **{a: look(*r[a], a) for a in gaps}}; print(name, json.dumps(h[name]), flush=True)
    s = out["a thing of fixed length: cost of the second unit over the first, and its self-push by formula, by a real push and as 22.6 r/(1+r)"] = {r: fixed_length(r) + [16 * math.sqrt(2) * r / (1 + r)] for r in (0., .01, .5, 1., 5 / 3, 10.)}
    print(json.dumps(s), flush=True)
    c = out["the coat's self-push and the cost of a second unit, for a store that stiffens a little: the first over the second"] = v.store_with_field(1e-3) / v.store(1e-3)["second unit over the first, less 1"]
    out["a thing of fixed length with equal costs would ring at, GeV"] = g.ripple_with_push(g.SPACINGS["5e-28 m"], 16 * math.sqrt(2) / 2, steps=1)
    out["fixed length: the second unit may cost at the most, over the first, for a ripple 15 GeV too high"] = .054 / (16 * math.sqrt(2) - .054)
    out["turning over 2 x pull x level, for a noise of 0.1, 1, 10 and 30 times the level"] = [turned(1., x) for x in (.1, 1., 10., 30.)]
    x2 = json.load(open(os.path.join(OUT, "voxel.json")))["trembling of one number at one voxel, mean square in (hbar c/d)^2"]["endless net"]
    long = HC / 510.99895e-6; b3, b4 = box(3), box(4)
    out["noise over level at one voxel, dB"] = {w: 20 * math.log10(math.sqrt(x2) * mu / V) for w, mu in g.SPACINGS.items()}
    out["the electron's own length in voxels"] = {w: long * mu / HC for w, mu in g.SPACINGS.items()}
    out["width at which level and noise are equal, in millions of voxels of 5e-28 m"] = {"bell curve in space and time": HC / (4 * math.pi * V) / 5e-28 / 1e6, "bell curve in space at one moment": HC / (math.sqrt(8) * math.pi * V) / 5e-28 / 1e6,
        "plain box in space at one moment, side": math.sqrt(b3[0]) * HC / V / 5e-28 / 1e6, "plain box in space and time, side": math.sqrt(b4[0]) * HC / V / 5e-28 / 1e6, "error of the two draws, parts": [b3[1] / b3[0] / 2, b4[1] / b4[0] / 2]}
    t = out["what one unknown thing would have to take off the self-push near 174 GeV"] = {str(m) + " GeV to 125": (m * m - 125.13 ** 2) / 2 / V ** 2 for m in (203.3, 195.5, 172.6)}
    top = lambda mu, a: brentq(lambda m: g.up(mu, mt=m, a3=a)[4], 165, 178, xtol=1e-7)
    q = out["top quark that leaves the coat without a push on itself there, GeV"] = {w: [top(mu, a) for a in (.1180, .1171, .1189)] for w, mu in g.SPACINGS.items()}
    q["10^14.5 GeV"] = [top(10 ** 14.5, a) for a in (.1180, .1171, .1189)]
    q["how well the strong push has to be known for 0.1 GeV"] = .0009 * .1 / ((q["5e-28 m"][2] - q["5e-28 m"][1]) / 2)
    r = out["share of the coat's stiffness at the top quark's weight that comes from trembling in between: top quark alone; with the W and the Z in Landau's gauge; in Feynman's"] = {}
    for w, mu in g.SPACINGS.items():
        sol = g.go(g.start(), g.MT, mu, dense=True).sol; z = np.linspace(math.log(g.MT), math.log(mu), 4001); a, b, _, y, _ = sol(z)
        r[w] = [float(1 - math.exp(-np.trapezoid(6 * y - k * (4.5 * b + .9 * a), z) / F)) for k in (0., 1., 2 / 3)]
    c = out["energy that goes with the four-port net's spacing, in hbar c over the spacing"] = net_scale()
    out["with it in place of 1: ripple of a linear coat, of a boundless self-push, and top quark asked for, GeV"] = {w: [[g.ripple_without_push(x * mu), g.ripple_with_push(x * mu, None), top(x * mu, .1180)] for x in (1, c)] for w, mu in g.SPACINGS.items()}
    stiff = lambda m: 2 * V ** 2 / m ** 2                                                    # one over the self-push, from the ripple's weight
    k = grid_scale(); mine = g.ripple_with_push(1500 * k, None); more = stiff(630) - stiff(mine)
    out["boundless self-push on a grid in four dimensions, 1500 GeV fine, worked as one whole (published: about 630 GeV), by my growth, GeV"] = {"energy that goes with the spacing": k, "ripple": mine}
    out["if the difference is carried over to 5e-28 m: ripple with hbar c over the spacing, and with the four-port net's own energy, GeV"] = [math.sqrt(2 * V ** 2 / (stiff(g.ripple_with_push(x * g.SPACINGS["5e-28 m"], None)) + more)) for x in (1, c)]
    json.dump(out, open(os.path.join(OUT, "audit.json"), "w"), indent=1)
    print(json.dumps({k: x for k, x in out.items() if not k.startswith("pairs")}, indent=1))
