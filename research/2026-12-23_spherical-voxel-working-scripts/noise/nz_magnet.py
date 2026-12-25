"""Q863 to Q867, read line by line: what the own field weighs, how it pulls the top speed, and which of light's waves make the magnet's excess. Needs out/net_keeps.json and out/net_turns.json. Writes out/magnet.json."""
import json, math, os
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from nz_core import shell, read, add
from nz_closed import share

HERE = os.path.dirname(os.path.abspath(__file__)); AL = 1 / 137.035999; E2 = 4 * math.pi * AL; A0 = AL / 2 / math.pi; LAM = 3.8615926744e-13; HC = 1.973269804e-16                  # m; GeV m


def bands(lo=-17., hi=17., per=40):
    """Smooth vacuum, electron's own wave number 1: added per unit of ln k, midpoints, all in units of alpha/2 pi."""
    n = int(round((hi - lo) * per / math.log(10))); h = (hi - lo) / n; l = lo + (np.arange(n) + .5) * h; rows = [read(add(shell(math.exp(x), 1., "F", 4)), 1.) for x in l]
    return l, h, {q: np.array([r[q] for r in rows]) * E2 / A0 for q in rows[0]}


if __name__ == "__main__":
    net = {w: json.load(open(os.path.join(HERE, "out", "net_%s.json" % w))) for w in ("keeps", "turns")}; out = {}; pick = lambda w, m, way="C": next(v for q, v in net[w].items() if q.startswith("m=%g way=%s" % (m, way)))
    ms = [m for m in (.4, .2, .1, .05, .025, .02, .01, .005, .002, .001, 1e-4) if any(q.startswith("m=%g way=C" % m) for q in net["keeps"])]; mt = [m for m in (.4, .2, .1, .05, .025, .02, .01, .005, .002, .001, 1e-4) if any(q.startswith("m=%g way=C" % m) for q in net["turns"])]
    # the two ways of splitting light's field
    gap = max(abs(pick(w, m)[q] / pick(w, m, "F")[q] - 1) for w, r in (("keeps", ms), ("turns", mt)) for m in r for q in ("excess over alpha/2pi", "speed squared less one", "energy at rest added, in units 1/hop")); out["largest difference between the two ways"] = gap
    # weight
    a, b = ms[-1], ms[-2]; R = lambda m: pick("keeps", m)["the same over m"]; P = lambda m, q: pick("keeps", m)["parts of the energy at rest over m"][q]; L = math.log(b / a)
    sl = (R(a) - R(b)) / L; st = (P(a, "steady") - P(b, "steady")) / L; mv = (P(a, "moving") - P(b, "moving")) / L; unit = 3 * AL / 2 / math.pi
    w = {"added per factor e over 3 alpha/2 pi, finest pair": sl / unit, "the same between 20 and 40 hops": (R(.025) - R(.05)) / math.log(2) / unit, "steady part of it": st / sl, "moving part of it": mv / sl}
    for d in (5e-28, 3.5e-29): w["added in all at %g m" % d] = R(a) + sl * math.log(a * LAM / d); w["by the logarithm alone at %g m" % d] = unit * math.log(LAM / d)
    c = pick("turns", mt[-1])["energy at rest added, in units 1/hop"]; w["net that turns the halves: weight of its own, in 1/hop"] = c; w["over e^2"] = c / E2; w["the same in electrons at 5e-28 m"] = c * LAM / 5e-28; out["weight"] = w
    # speed
    out["speed"] = {x: {"electron over light, less one": math.sqrt(1 + pick(x, r[-1])["speed squared less one"]) - 1, "row": {str(m): pick(x, m)["speed squared less one"] for m in r}} for x, r in (("keeps", ms), ("turns", mt))}
    v = [out["speed"][x]["electron over light, less one"] for x in ("keeps", "turns")]; out["speed"]["difference over the larger"] = abs(v[0] - v[1]) / max(map(abs, v))
    # magnet on the nets
    o = {}
    for x, r in (("keeps", ms), ("turns", mt)):
        dev = {m: pick(x, m)["excess over alpha/2pi"] - 1 for m in r}; o[x] = {"excess over alpha/2 pi, less one": {"%g hops" % (1 / m): dev[m] for m in r}, "power between": {"%g and %g hops" % (1 / p, 1 / q): math.log(dev[p] / dev[q]) / math.log(p / q) for p, q in zip(r, r[1:]) if dev[p] * dev[q] > 0}}
    p, q = mt[-2], mt[-1]; f = lambda m: o["turns"]["excess over alpha/2 pi, less one"]["%g hops" % (1 / m)] / m; A = (f(q) - f(p)) / math.log(p / q); B = f(q) - A * math.log(1 / q); x = 5e-28 / LAM
    o["turns"]["leftover = m (A ln 1/m + B), A and B"] = [A, B]; o["at 5e-28 m, change of the magnet: the net's own miss, and the own field's"] = [-x, A0 * x * (A * math.log(1 / x) + B)]; o["ceiling on the spacing from the measured magnet, 1.3e-13, on a net that turns the halves, m"] = 1.3e-13 * LAM
    out["magnet on the nets"] = o
    # bands
    l, h, d = bands(); edge = np.concatenate([[l[0] - h / 2], l + h / 2]); s = {q: np.concatenate([[0.], np.cumsum(x) * h]) for q, x in d.items()}
    Q = np.arange(-3., 3., .25) * math.log(10); C = {z: PchipInterpolator(edge, y) for z, y in s.items()}; qb = {z: C[z](Q + .25 * math.log(10)) - C[z](Q) for z in C}
    v = brentq(lambda v: 1 / (1 + v) ** 2 + 3 - 6 * v * v, .5, 1); turn = v / math.sqrt(1 - v * v); at = lambda y: brentq(lambda x: share(x) - y, 1e-6, turn)             # from the closed form of nz_closed.py, with the sum over bands beside it
    out["bands"] = {"sum over all": s["excess"][-1], "largest difference of the running sum from the closed form": float(np.abs(share(np.exp(edge)) - s["excess"]).max()), "half reached at": at(.5), "nine tenths reached at": at(.9), "the whole first reached at": at(1.),
                    "largest running sum, and where": [float(share(turn)), turn], "running sum at the own wave number": float(share(1.)), "back within a tenth of the whole beyond": brentq(lambda x: share(x) - 1.1, turn, 50), "the waves above the own wave number add": 1 - float(share(1.)),
                    "within 1 part in 1e9 beyond, own wave numbers": math.sqrt(11 / 12 * 1e9), "the same, GeV": math.sqrt(11 / 12 * 1e9) * .51099895e-3,
                    "bands of a quarter of a power of ten, from 1e-3 to 1e3": {"from": np.exp(Q).tolist(), **{z: y.tolist() for z, y in qb.items()}}, "smallest inertia, largest moment among them": [float(qb["inertia"].min()), float(qb["moment"].max())], "bands in which the orbit gains less than the spin loses": [float(np.exp(z)) for z, y in zip(Q, qb["excess"]) if y < 0]}
    slow = read(add(shell(1e-4, 1., "F")), 1.); fast = read(add(shell(1e4, 1., "F")), 1.); out["bands"]["slow waves: inertia per k over 4 alpha/3 pi"] = slow["inertia"] * E2 / 1e-4 / (4 * AL / 3 / math.pi); out["bands"]["fast waves: inertia and moment per factor e over 3 alpha/2 pi"] = [fast[z] * E2 / unit for z in ("inertia", "moment")]
    for D in (5e-28, 3.5e-29): out["bands"]["inertia and moment in all down to %g m, by the smooth sum" % D] = [float(C[z](min(edge[-1], math.log(LAM / D))) + max(0., math.log(LAM / D) - edge[-1]) * d[z][-1]) * A0 for z in ("inertia", "moment")]
    out["curve"] = {"k": np.exp(edge[1:]).tolist(), "running sum": s["excess"][1:].tolist(), "inertia per ln k": d["inertia"].tolist(), "moment per ln k": d["moment"].tolist(), "excess per ln k": d["excess"].tolist(), "k mid": np.exp(l).tolist()}
    print(json.dumps({k: v for k, v in out.items() if k != "curve"}, indent=1)); json.dump(out, open(os.path.join(HERE, "out", "magnet.json"), "w"), indent=1)
