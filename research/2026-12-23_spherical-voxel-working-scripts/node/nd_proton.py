"""Does the barrier that keeps the electron light keep the proton safe from the node as well? Line Q949.

A node's four-wave tie at the inner ends holds the light halves by their tails there. With the pointer's six numbers that carry color as go-between, T, the
node ties (O1 + O2^+) to its own mirror image, one of each at most:
  O1 = QQ/2 + UE,   O2 = QL + UD    (all as left halves, U, D, E turned round; families joined by matrices of chance numbers of mean square one)
Four of the products end a proton: QQQL, UUDE, QQ(UE)^+ and QL(UD)^+. Each half brings its tail K of ../barrier/br_mix.py, a matrix over the three
families; the coat's joints of the same tails give the weights and so say which mixture is an up quark, a down quark, an electron.
  life = 1 / (m_p / 32 pi (1 - m^2/m_p^2)^2 sum over the lepton's hands |sum of W C|^2),  C = 3 (d / hbar c)^2 x the four joined tails.
W: Yoo et al., arXiv:2111.01608. 3: what the known forces add on the way down from the voxel's level, rounded (put in). Limits: Super-Kamiokande.

nd_proton.py COUNT      draws for each pattern.      Writes out/proton.json."""
import json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "barrier")]
from br_mix import SORTS, barrier, chance, inner             # noqa: E402

HBAR_C, HBAR, YEAR, PROTON = 1.973269804e-16, 6.582119569e-25, 3.15576e7, .938272      # GeV m, GeV s, s, GeV
PORT, FINER, GROWTH = 3.5e-29, 1e-31, 3.
KAON, PION = .4976, .1396
# measured lower limits in years (90 per cent)
LIMIT = {"positron and pion": 2.4e34, "antimuon and pion": 1.6e34, "neutrino and charged kaon": 5.9e33, "neutrino and charged pion": 3.9e32, "antimuon and kaon": 3.6e33, "positron and kaon": 1.3e33}
# matrix elements in GeV^2: quark pair of the lepton's own hand, and of the other hand
W = {"pi0": (.107, -.112), "pi+": (.151, -.159), "K0": (.0430, .0854), "K+ us d": (.0284, -.0398), "K+ ud s": (.1006, -.109), "K+ ds u": (-.0717, -.0443)}
PATTERNS = {"all five sorts": ("QUDLE", 1.492, .6), "Q, U and E": ("QUE", 1.649, .85)}


def tails(rng, n, have, r, g, F=8):
    blind = inner(barrier(rng, n, F, 0.), r)
    return {s: inner(barrier(rng, n, F, g), r) if s in have else blind for s in SORTS}


def both(a, m, b):
    return a.swapaxes(1, 2) @ m @ b


def lives(rng, n, K, d, growth=GROWTH):
    """Life over the measured limit for each way to decay, and the weights of the same draws, in units of the coat."""
    turned = lambda M: (lambda u, s, v: (u[:, :, ::-1].conj(), s[:, ::-1], v.conj().swapaxes(1, 2)[:, :, ::-1]))(*np.linalg.svd(M))       # M = u s v, lightest first
    J = [chance(rng, n) for _ in range(3)]
    (a_u, up, a_uc), (a_d, down, a_dc), (a_e, lepton, a_ec) = [turned(both(K[a], j, K[b])) for j, (a, b) in zip(J, ("QU", "QD", "LE"))]
    s = chance(rng, n)
    QQ = both(a_u, both(K["Q"], (s + s.swapaxes(1, 2)) / 2 ** .5, K["Q"]), a_d)
    UE = both(a_uc, both(K["U"], chance(rng, n), K["E"]), a_ec)
    ql, UD = both(K["Q"], chance(rng, n), K["L"]), both(a_uc, both(K["U"], chance(rng, n), K["D"]), a_dc)
    QLu, QLd = both(a_u, ql, a_e), -(a_d.swapaxes(1, 2) @ ql)                  # with an electron, with a neutrino (any three of them)
    c = growth * (d / HBAR_C) ** 2
    out = {}
    rate = lambda m, *amp: PROTON / (32 * math.pi) * (1 - m * m / PROTON ** 2) ** 2 * sum(abs(c * a) ** 2 for a in amp)
    for name, lep, q, m, w in (("positron and pion", 0, 0, PION, W["pi0"]), ("antimuon and pion", 1, 0, PION, W["pi0"]), ("positron and kaon", 0, 1, KAON, W["K0"]), ("antimuon and kaon", 1, 1, KAON, W["K0"])):
        left = w[0] * QQ[:, 0, q] * QLu[:, 0, lep] + w[1] * UD[:, 0, q].conj() * QLu[:, 0, lep]
        right = w[0] * UE[:, 0, lep] * UD[:, 0, q] + w[1] * QQ[:, 0, q].conj() * UE[:, 0, lep]
        out[name] = rate(m, left, right)
    w = W["pi+"]
    out["neutrino and charged pion"] = rate(PION, *[(w[0] * QQ[:, 0, 0] + w[1] * UD[:, 0, 0].conj()) * QLd[:, 0, l] for l in range(3)])
    a, b = W["K+ us d"], W["K+ ud s"]
    out["neutrino and charged kaon"] = rate(KAON, *[(a[0] * QQ[:, 0, 1] + a[1] * UD[:, 0, 1].conj()) * QLd[:, 0, l] + (b[0] * QQ[:, 0, 0] + b[1] * UD[:, 0, 0].conj()) * QLd[:, 1, l] for l in range(3)])
    return {k: HBAR / v / YEAR / LIMIT[k] for k, v in out.items()}, {"up": up[:, 0], "down": down[:, 0], "electron": lepton[:, 0]}


def summed(x):
    worst = np.min(np.array(list(x.values())), axis=0)
    say = lambda v: dict(zip(("one in a hundred below", "one in twenty below", "middle"), np.quantile(v, (.01, .05, .5)).tolist()))
    return {k: say(v) for k, v in x.items()} | {"the shortest of all six": say(worst), "share of draws a thousand times over every limit": float((worst > 1e3).mean()), "share of draws over every limit": float((worst > 1).mean())}, worst


if __name__ == "__main__":
    n, begin, out = int(sys.argv[1]), time.time(), {"draws": sys.argv[1], "voxel's level at 3.5e-29 m, GeV": HBAR_C / PORT, "limits in years": LIMIT}
    for i, (name, (have, r, g)) in enumerate(PATTERNS.items()):
        rng = np.random.default_rng([949, i])
        K = tails(rng, n, have, r, g)
        x, m = lives(rng, n, K, PORT)
        s, worst = summed(x)
        like = np.all([abs(np.log(m[k] / v)) < math.log(3) for k, v in (("up", 3.40e-6), ("down", 7.55e-6), ("electron", 2.80e-6))], axis=0)
        s |= {"weights of the draws, middle, over the coat": {k: float(np.median(v)) for k, v in m.items()},
              "draws whose three lightest weights are within three times nature's": {"share": float(like.mean()), "one in twenty below": float(np.quantile(worst[like], .05)), "middle": float(np.median(worst[like]))}}
        # a life goes as the fourth power of one over the spacing
        s["largest spacing with 95 in 100 draws a thousand times over, m"] = PORT * (s["the shortest of all six"]["one in twenty below"] / 1e3) ** .25
        s["the shortest of all six at 1e-31 m, one in twenty below"] = s["the shortest of all six"]["one in twenty below"] * (PORT / FINER) ** 4
        s["if the node ties twenty times as strongly, one in twenty below"] = s["the shortest of all six"]["one in twenty below"] / 400
        out[name] = s
        print(json.dumps({name: s}, indent=1), flush=True)
    rng = np.random.default_rng([949, 9])
    one = {s: np.broadcast_to(np.eye(3, dtype=complex), (n, 3, 3)) for s in SORTS}
    s, _ = summed(lives(rng, n, one, PORT)[0])
    out["no barrier at all"] = s["the shortest of all six"] | {"spacing at which the middle draw meets the limits, m": PORT * s["the shortest of all six"]["middle"] ** .25}
    print(out["no barrier at all"])
    out["seconds"] = round(time.time() - begin, 1)
    json.dump(out, open(os.path.join(HERE, "out", "proton.json"), "w"), indent=1)
