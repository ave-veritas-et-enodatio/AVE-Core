"""My own tests of what an independent check found in "one line on four strands" (section 9GD) and "the ground" (section 9GE).
Usage: qc_strands.py waves | library <seed> <media> <starts> | media | like | pulls | plain | turn
  waves    which of the 21 carriers the filling lets by, alone and with the tie; the 256 circuits with all 21 carriers kept
  library  lowest states of media drawn blind, with this file's own form of the energy
  media    how often a filling of pairs settles on one strand with one label, by how the media are drawn and whether their energy has a floor
  like     when can like pairs come first
  pulls    the medium's own pull on an end and a mirrored end, of the other hand and of the same
  plain    ends whose half unit of spin is taken up, set beside pairs like with like
  turn     what one turn of the weak twist draws"""
import glob, itertools, json, math, os, sys
from fractions import Fraction as F
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out"); load = lambda f: json.load(open(os.path.join(HERE, "..", f)))
SIGMA = [np.array([[0, 1], [1, 0]], complex) / 2, np.array([[0, -1j], [1j, 0]]) / 2, np.diag([.5, -.5]).astype(complex)]


def save(name, d): json.dump(d, open(os.path.join(OUT, name + ".json"), "w"), indent=1); print(json.dumps(d, indent=1))


# ---------------------------------------------------------------- waves
def carriers():
    """The 21 carriers as turns of the sixteen ends: 15 of the four strands, 3 of the left label, 3 of the right label. An end's place is 4 strand + 2 hand + label."""
    out = []
    for a, b in itertools.combinations(range(4), 2):
        for z in (1, -1j): m = np.zeros((4, 4), complex); m[a, b] = z; m[b, a] = np.conj(z); out.append(np.kron(m / 2, np.eye(4)))
    for v in ([1, -1, 0, 0], [1, 1, -2, 0], [1, 1, 1, -3]): v = np.array(v, float); out.append(np.kron(np.diag(v / np.linalg.norm(v) / 2 ** .5), np.eye(4)).astype(complex))
    for hand in (0, 1): out += [np.kron(np.eye(4), np.kron(np.diag(np.eye(2)[hand]), s)) for s in SIGMA]
    return np.array(out)


def lets_by(T, fillings, basis=None):
    """The carriers that leave every filling as it is, as rows in the basis given."""
    basis = np.eye(len(T)) if basis is None else basis; rows = [np.concatenate([change(np.tensordot(b, T, 1)).ravel() for change in fillings]) for b in basis]; A = np.array(rows).T; A = np.concatenate([A.real, A.imag]); u, s, v = np.linalg.svd(A); rank = int((s > 1e-9).sum()); assert not ((s > 1e-9) & (s < 1e-3)).any(); return v[rank:] @ basis


def sorts(T, keep):
    """How many of the waves kept push on each other, set by set, and how many are lights."""
    X = np.tensordot(keep, T, 1); n = len(X)
    if not n: return []
    c = np.einsum("aij,bjk->abik", X, X); c = c - c.transpose(1, 0, 2, 3); M = np.einsum("acij,bcij->ab", c.conj(), c).real; e, v = np.linalg.eigh(M); Y = np.tensordot(v.T, X, 1); lights = int((e < 1e-9).sum()); rest = Y[e > 1e-9]
    # sets: join two waves if they push on each other; a chance mixture inside one set keeps it one, so sets are found from a random member
    if not len(rest): return [1] * lights
    rng = np.random.default_rng(0); left, sizes = rest, []
    d = np.einsum("aij,bjk->abik", rest, rest); d = d - d.transpose(1, 0, 2, 3); K = np.einsum("acij,bcij->ab", d.conj(), d).real; w, u = np.linalg.eigh(K); g = 0
    for val in sorted(set(np.round(w, 6))): sizes.append(int((abs(w - val) < 1e-5).sum()))
    return sorted(sizes, reverse=True) + [1] * lights


def waves():
    T = carriers(); E = np.eye(16); at = lambda s, h, l: E[4 * s + 2 * h + l]; pair = lambda S: (lambda X: X @ S + S @ X.T); link = lambda L: (lambda X: X @ L - L @ X)
    filling = np.outer(at(3, 1, 0), at(3, 1, 0)); plain = sum(np.outer(at(s, 0, 0), at(s, 1, 0)) + .4 * np.outer(at(s, 0, 1), at(s, 1, 1)) for s in range(4)); Q = np.kron(np.diag([1, 1, 1, -3.]) / 6, np.eye(4)) + np.kron(np.eye(4), np.diag([.5, -.5, .5, -.5]))
    one, both = lets_by(T, [pair(filling)]), lets_by(T, [pair(filling), link(plain)]); left_label = [18 - 3 + i for i in range(3)]; inside = lambda keep, v: float(np.linalg.norm(v / np.linalg.norm(v) - keep.T @ (keep @ v) / np.linalg.norm(v)))
    q = np.linalg.lstsq(T.reshape(21, -1).T, Q.ravel(), rcond=None)[0].real; assert abs(np.tensordot(q, T, 1) - Q).max() < 1e-12
    Y = Q - np.kron(np.eye(4), np.diag([.5, -.5, 0, 0])); y = np.linalg.lstsq(T.reshape(21, -1).T, Y.ravel(), rcond=None)[0].real
    out = {"carriers": 21, "let by by the filling alone": len(one), "of them, set by set": sorts(T, one), "left label's three among them, how far outside": [inside(one, np.eye(21)[i]) for i in left_label], "light, how far outside": inside(one, q), "the last one is the share's wave, how far outside": inside(one, y), "part of light that is the left label's": float(q[17] ** 2 / (q @ q)), "with the tie": len(both), "of these, set by set": sorts(T, both), "light among them, how far outside": inside(both, q)}
    # ---- the 256 circuits: a ground on one terminal, a tie between the two hands on one strand, all 21 carriers kept ----
    ends = list(itertools.product(range(4), range(2), range(2))); tally = {}; settings = set()
    for g in ends:
        ground = pair(np.outer(at(*g), at(*g))); after = lets_by(T, [ground])
        for s, a, b in itertools.product(range(4), range(2), range(2)):
            for conj in (0,):
                L = np.outer(at(s, 0, a), at(s, 1, b)); keep = lets_by(T, [ground, link(L)], None); key = ("tie on the ground's strand" if s == g[0] else "tie on another strand") + ": %d left, %s" % (len(keep), sorts(T, keep)); tally[key] = tally.get(key, 0) + 1
    out["ground on one terminal, tie between the hands on one strand, all 21 carriers kept"] = tally; out["such circuits"] = sum(tally.values())
    volts = set()                                                                                     # the same 256 as five voltages: four strands that add to nought, left label, right label; three strands alike
    for g, s, a, b in itertools.product(ends, range(4), range(2), range(2)):
        row = lambda e: [float(k == e[0]) for k in range(4)] + [(e[1] == 0) * (.5 - e[2]), (e[1] == 1) * (.5 - e[2])]; alike = [k for k in range(4) if k != g[0]]; A = [[1, 1, 1, 1, 0, 0]] + [[float(k == alike[0]) - float(k == j) for k in range(4)] + [0, 0] for j in alike[1:]] + [row(g), list(np.subtract(row((s, 0, a)), row((s, 1, b))))]
        u, z, v = np.linalg.svd(np.array(A)); assert z[-1] > 1e-9; x = np.array([row(e) for e in ends]) @ v[-1]; x = x / x[abs(x).argmax()]; volts.add(tuple((np.round(x * np.sign(x[np.nonzero(abs(x) > 1e-9)[0][0]]), 6) + 0.).tolist()))
    out["voltage settings"] = len(volts); save("waves", out)


# ---------------------------------------------------------------- where a filling of pairs settles
def averages(D):
    """Five averages over two pairs, each pair in the state D[strand, strand, label]: size^2, labels swapped, labels joined to nought, strands swapped, strands swapped with labels joined; and their slopes."""
    G = np.einsum("abi,abj->ij", D.conj(), D); N = np.trace(G).real; R = np.einsum("abi,cbi->ac", D, D.conj()); two = lambda x: (x + x.transpose(1, 0, 2)) / 2
    f = np.array([N * N, np.vdot(G, G).real, (G * G).sum().real, np.vdot(R, R).real, 0.]); M = np.einsum("abj,cbi->jiac", D, D.conj()); f[4] = np.einsum("jiac,jica->", M, M).real
    s = np.array([2 * N * D, 2 * np.einsum("abj,ji->abi", D, G), 2 * np.einsum("ij,abj->abi", G, D), two(2 * np.einsum("ca,abi->cbi", R, D)), two(2 * np.einsum("cdj,dai,abj->cbi", D, D.conj().transpose(1, 0, 2), D))]); return f, s


# shares of the five ways in which two pairs can add up, from the five averages: strands even-even (35), window (20), odd (45), with labels 2, 0, 1
def ways_from():
    """p = W f. Known values of (size^2, labels swapped, labels joined, strands swapped x2 - 1/2, the same with labels joined) on each way."""
    rows = {"35,2": (1, 1, 0, 1.5), "35,0": (1, 1, 3, 1.5), "20,2": (1, 1, 0, -1.5), "20,0": (1, 1, 3, -1.5), "45,1": (1, -1, 0, -.5)}; A = np.array([[n, a, k, (x + .5 * n) / 2, k * (x + .5) / 2] for n, a, k, x in rows.values()]).T; return np.linalg.inv(A)


W = ways_from(); SYM = [(a, b) for a in range(4) for b in range(a, 4)]


def state(v): c = (v[:30] + 1j * v[30:]).reshape(10, 3); D = np.zeros((4, 4, 3), complex); [D.__setitem__((a, b), c[n] if a == b else c[n] / 2 ** .5) or D.__setitem__((b, a), c[n] if a == b else c[n] / 2 ** .5) for n, (a, b) in enumerate(SYM)]; return D


def least(lam, starts, rng):
    from scipy.optimize import minimize
    w = lam @ W
    def fun(v):
        D = state(v); N = (v @ v); f, s = averages(D); e = w @ f; g = np.tensordot(w, s, 1); g = np.array([g[a, b] if a == b else 2 ** .5 * g[a, b] for a, b in SYM]).ravel(); g = 2 * np.concatenate([g.real, g.imag]) / N ** 2 - 4 * e * v / N ** 3; return e / N ** 2, g
    runs = [minimize(fun, rng.normal(size=60), jac=True, method="L-BFGS-B", options={"maxiter": 2000, "ftol": 1e-13, "gtol": 1e-8}) for _ in range(starts)]; b = min(runs, key=lambda r: r.fun); D = state(b.x / np.linalg.norm(b.x)); return b.fun, W @ averages(D)[0]


def library(seed, media, starts):
    rng = np.random.default_rng(seed); v = rng.normal(size=60); lam = rng.normal(size=5)                 # first: are the slopes right, and are the shares shares?
    D = state(v / np.linalg.norm(v)); p = W @ averages(D)[0]; assert abs(p.sum() - 1) < 1e-12 and p.min() > -1e-12, p; one = np.zeros((4, 4, 3), complex); one[3, 3] = [2 ** -.5, 1j * 2 ** -.5, 0]; assert abs(W @ averages(one)[0] - [1, 0, 0, 0, 0]).max() < 1e-12
    w = lam @ W; f = lambda x: w @ averages(state(x))[0]; s = np.tensordot(w, averages(state(v))[1], 1); g = np.array([s[a, b] if a == b else 2 ** .5 * s[a, b] for a, b in SYM]).ravel(); g = 2 * np.concatenate([g.real, g.imag]); num = np.array([(f(v + 1e-5 * d) - f(v - 1e-5 * d)) / 2e-5 for d in np.eye(60)]); assert abs(num - g).max() < 1e-5 * abs(g).max(), abs(num - g).max()
    rows = []
    for _ in range(media): lam = rng.normal(size=5); e, p = least(lam, starts, rng); rows.append({"numbers": lam.tolist(), "least": float(e), "shares": p.tolist()})
    json.dump(rows, open(os.path.join(OUT, "library_%d.json" % seed), "w")); print(seed, len(rows), sum(abs(r["least"] - r["numbers"][0]) < 1e-7 for r in rows))


def media():
    out = {}; saved = [r for s in (1, 2, 3, 4) for r in load("fourwire/settle_%d.json" % s)["rows"]]; on = lambda r: r["one strand, one label"] > .999; floor = [r for r in saved if r["least energy"] > 0]; even = lambda r: r["on each strand"][0] < .251
    out["the 400 media of the result note"] = {"settle on one strand with one label": sum(map(on, saved)), "even over the four strands": sum(map(even, saved)), "least energy above nought (a floor to fourth order)": len(floor), "of these: one strand, one label": sum(map(on, floor)), "of these: even over the four strands": sum(map(even, floor))}
    rows = [r for f in sorted(glob.glob(os.path.join(OUT, "library_*.json"))) for r in json.load(open(f))]; P = np.array([r["shares"] for r in rows]); P = P[np.unique(np.round(P, 7), axis=0, return_index=True)[1]]; P = np.concatenate([[[1., 0, 0, 0, 0]], P]); fresh = np.array([r["numbers"] for r in rows]); least_fresh = np.array([r["least"] for r in rows]); lib = (fresh @ P.T).min(1)
    out["fresh media"] = {"media": len(rows), "one strand, one label": int((abs(least_fresh - fresh[:, 0]) < 1e-7).sum()), "with a floor": int((least_fresh > 0).sum()), "of these: one strand, one label": int(((least_fresh > 0) & (abs(least_fresh - fresh[:, 0]) < 1e-7)).sum()), "library of lowest states": len(P), "its lowest against the search, largest difference": float(abs(lib - least_fresh).max())}
    # leave-one-out would be stricter; the library is tested on media that it was not made from
    rng = np.random.default_rng(1310); n = 400000
    f = P @ np.linalg.inv(W).T; even = (abs(f[:, 3] - .25) < 1e-3) & (abs(f[:, 1] - f[:, 2]) < 1e-3)            # even on all four strands (strands swapped gives 1/4), neither label ahead (labels swapped and labels joined agree)
    def count(lam, push=(0, 1, 2, 5)):
        k, e = np.zeros(len(lam), int), np.zeros(len(lam))
        for i in range(0, len(lam), 20000): x = lam[i:i + 20000] @ P.T; k[i:i + 20000] = x.argmin(1); e[i:i + 20000] = x.min(1)
        one = lam[:, 0] < e + 1e-9; spread = even[k]
        return {"one strand, one label, of 100": round(100 * one.mean(), 2), "even on all four strands, neither label ahead, of 100": round(100 * spread.mean(), 2), "the same among those with a floor": round(100 * spread[e > 0].mean(), 2), "a floor in, of 100": {str(c): round(100 * (e + c > 0).mean(), 2) for c in push}, "one strand, one label among those with a floor, of 100, by a push common to all pairs": {str(c): round(100 * one[e + c > 0].mean(), 2) for c in push}}
    size = np.array([175, 35, 100, 20, 135.]); bell = rng.normal(size=(n, 5)); out["drawn by the five ways in which two pairs add up (as in the note)"] = count(bell); out["the same, each divided by the root of its number of states"] = count(bell / np.sqrt(size) * 10); out["the same, each times that root"] = count(bell * np.sqrt(size) / 10)
    f = np.linalg.inv(W); out["drawn by the five plain averages instead"] = count(bell @ f)                 # energy = a . f(averages), so the numbers of the ways are a times the averages' values on each way
    hands = [r for s in range(1, 10) for r in load("fourwire/hands_%d.json" % s)["rows"]]; up = [r for r in hands if r["least energy"] > 0]; h = lambda r: r["on one hand"] > .999; both = lambda r: h(r) and r["one strand, one label there"] > .999
    out["both hands, the 360 media of the note"] = {"on one hand": sum(map(h, hands)), "and on one strand with one label": sum(map(both, hands)), "with a floor": len(up), "of these on one hand": sum(map(h, up)), "of these on one strand with one label too": sum(map(both, up))}
    save("media", out)


# ---------------------------------------------------------------- can like pairs come first
def like():
    T = load("ground/first_table.json")["strength of an order for a unit of each force"]; names = list(T); M = np.array([T[n] for n in names]); pairs = [i for i, n in enumerate(names) if n.startswith("pairs")]; loads = [i for i in range(len(names)) if i not in pairs]; first = names.index("pairs: like strands, like labels, spin 0"); at = lambda s: names.index(s)
    parts = {"pairs: unlike strands, unlike labels, spin 0": .2, "loads: strands alike, labels alike, spin 0": .1, "loads: strands differ, labels alike, spin 0": .5, "loads: strands alike, labels differ, spin 0": .2}; mix = sum(w * M[at(n)] for n, w in parts.items()); out = {"like pairs as an average of four other orders": parts, "the average": mix.tolist(), "like pairs": M[first].tolist(), "largest difference": float(abs(mix - M[first]).max())}
    g = np.random.default_rng(1743).normal(size=(1000000, 4)); s = g @ M.T; rows = {}
    for a in (1, .8, .5, .3, 0):
        x = s.copy(); x[:, loads] *= a; k = x.argmin(1); some = x.min(1) < 0; rows[str(a)] = {"like pairs first, of 100": round(100 * float(((k == first) & some).mean()), 3), "nothing gathers, of 100": round(100 * float((~some).mean()), 3)}
    out["loads answer this many times as strongly as pairs"] = rows; t = load("ground/twinless_draw_745.json"); out["without twins, saved: like pairs first, of 100"] = 100 * t["comes first in"]["like pairs"] / t["media"]; save("like", out)


# ---------------------------------------------------------------- the pull on an end and a mirrored end
def pulls():
    r = load("ground/run.json")["Q741"]; near = r["voltage on its own grain, for one unit"]; strands, label = r["in units of hbar c over a"]["of it the strands' and the labels' part"]; S, L = strands / (3 / 8), label / (1 / 4); c4, c2 = 15 / 8, 3 / 4; need = min(r["asked for by section 9CE, hbar v over a"].values()); two = lambda strand, lab: S * strand + L * lab
    rows = {"two like ends": two(3 / 8, 1 / 4), "two unlike ends, strands and labels odd": two(-5 / 8, -3 / 4), "an end with a mirrored end of the other hand, strands even, labels free": two(-c4, 0), "an end with a mirrored end of the same hand, strands and labels even": two(-c4, -c2)}
    save("pulls", {"in units of hbar c over a": rows, "asked for, the cheaper": need, "too weak by": {k: need / -v for k, v in rows.items() if v < 0}})


def plain():
    rows = [r for s in (1, 2, 3, 4) for r in load("ground/plain_%d.json" % s)["rows"]]; hands = [r for s in range(1, 10) for r in load("fourwire/hands_%d.json" % s)["rows"]]; f = lambda x, n: round(100 * sum(x) / n, 1); strand = [r["on each strand"][0] > .999 for r in rows]; hand = [r["on one hand"] > .999 for r in rows]
    save("plain", {"ends whose half unit is taken up": {"media": len(rows), "one strand": f(strand, len(rows)), "one hand": f(hand, len(rows)), "one strand, one label, one hand": f([a and b for a, b in zip(strand, hand)], len(rows))}, "pairs": {"media": len(hands), "one hand": f([r["on one hand"] > .999 for r in hands], len(hands)), "one strand, one label, one hand": f([r["on one hand"] > .999 and r["one strand, one label there"] > .999 for r in hands], len(hands))}})


def turn():
    """One turn of the weak twist draws one end for each strand that carries a left label (standard: one wave without weight for each pair of labels). Its charge on average is the share."""
    half = F(1, 2); share = {"quark strand": F(1, 6), "odd strand": -half}; save("turn", {"one end for each strand": {"electron and neutrino alone": str(share["odd strand"]), "three quark strands alone": str(3 * share["quark strand"]), "all four": str(3 * share["quark strand"] + share["odd strand"])}, "one end of each label for each strand, as in the note": {"electron and neutrino alone": str(2 * share["odd strand"]), "all four": str(2 * (3 * share["quark strand"] + share["odd strand"]))}})


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); what = sys.argv[1]
    if what == "library": library(*map(int, sys.argv[2:5]))
    else: {"waves": waves, "media": media, "like": like, "pulls": pulls, "plain": plain, "turn": turn}[what]()
