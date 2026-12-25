"""Does a coat of plain ends stay on one hand? The trembling of the carriers (Q750) and of the twisted ends (Q751) about a right-hand coat on the neutral.
Usage: ga_hand.py     Units: hbar, c and the grain are one. v is the strength of the coat.
A carrier of weight M costs 3/2 (sqrt(w^2 + M^2) - w) at each wave of the net, w^2 = 4 sum sin^2(k/2). A twisted end that turns into a plain end and a bare twist with strength y gets the weight y v and
costs -2 sqrt(w^2 + y^2 v^2). What is blind to strand, label and hand drops out of the weight squared of a left-hand plain end: slope with a left-hand filling less slope with the right-hand one."""
import json, math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ive

from ga_count import PAULI, turns

S = json.load(open("../cable/strengths.json"))["Q725"]["and at the second"]
G4, G2 = math.sqrt(4 * math.pi / S[2]), math.sqrt(4 * math.pi / S[1])
T4 = turns(4)
GEN = np.array([np.kron(t, np.eye(4)) for t in T4] + [np.kron(np.eye(4), np.kron(np.diag(h), p)) for h in ([1., 0], [0, 1.]) for p in PAULI])
KIND = lambda strand, hand, label: np.eye(16, dtype=complex)[4 * strand + 2 * hand + label]


def scaled(z):
    """e^-z I0(z), also for very large z."""
    return ive(0, z) if z < 300 else (1 + 1 / (8 * z) + 9 / (128 * z * z) + 225 / (3072 * z ** 3)) / math.sqrt(2 * math.pi * z)


def mean(x):
    """<1/sqrt(w^2 + x)> over all waves of an endless net, as one integral over e^-t with t = u^2: each direction gives e^-2t I0(2t)."""
    f = lambda u: 2 * math.exp(-x * u * u) * scaled(2 * u * u) ** 3 / math.sqrt(math.pi)
    far = np.inf if x == 0 else max(3., math.sqrt(60 / x))
    marks = [0, 1, 3, 10, 40, 200, 2000]
    marks = [m for m in marks if m < far] + [far]
    return sum(quad(f, a, b, epsabs=1e-12, epsrel=1e-12, limit=200)[0] for a, b in zip(marks[:-1], marks[1:]))


REST = mean(0)
phi = lambda x: REST - mean(x)                                                                             # how much the slope of a trembling falls when the thing that trembles gets the weight squared x


def weights(f, strengths):
    """Table of the carriers' weights squared for a filling f."""
    w = np.array([g * (t @ f) for g, t in zip(strengths, GEN)])
    return 2 * (w.conj() @ w.T).real


def stay_out(v, direction, strengths, y=0., mirror=False):
    """Weight squared of a plain end of the given kind above the right-hand coat on the neutral."""
    coat = KIND(3, 1, 0)
    e, u = np.linalg.eigh(weights(v * coat, strengths))
    e = np.maximum(e, 0); e[e < 1e-12] = 0
    fall = np.array([.75 * phi(x) if x else 0. for x in e])
    change = weights(coat, strengths) - weights(direction, strengths)
    carriers = float(np.einsum("ia,ij,ja,a->", u, change, u, fall))
    ends = 0. if mirror else -y * y * phi((y * v) ** 2)
    return carriers + ends


def split_cost(v, share, strengths, y=0.):
    """Trembling per grain with the part `share` of the coat's strength squared on the left hand, both on the neutral's upper terminal, less that with none."""
    def cost(a):
        f = v * (math.sqrt(1 - a) * KIND(3, 1, 0) + math.sqrt(a) * KIND(3, 0, 0))
        e = np.maximum(np.linalg.eigvalsh(weights(f, strengths)), 0)
        root = lambda x: grow(x)
        return 1.5 * sum(root(x) for x in e) - 2 * (root(y * y * v * v * (1 - a)) + root(y * y * v * v * a))
    return cost(share) - cost(0)


def grow(x):
    """<sqrt(w^2 + x) - w>, from its slope phi: x REST/2 - half the integral of phi."""
    if x < 1e-14:
        return 0.
    return x * REST / 2 - quad(lambda z: phi(z * z) * z, 0, math.sqrt(x), epsabs=1e-9, epsrel=1e-9)[0]


if __name__ == "__main__":
    strengths = np.array([G4] * 15 + [G2] * 6)
    rows = {}
    for v in (.1, .3, .5, 1., 1.5, 2., 3., 5.):
        MX = G4 * v / math.sqrt(2)
        m2 = {name: stay_out(v, KIND(*k), strengths) for name, k in (("neutral, up", (3, 0, 0)), ("neutral, down", (3, 0, 1)), ("phase, up", (0, 0, 0)), ("phase, down", (1, 0, 1)))}
        limit = brentq(lambda y: stay_out(v, KIND(3, 0, 0), strengths, y), .3 * G4, 3 * G4)
        half = brentq(lambda y: split_cost(v, .5, strengths, y), .3 * G4, 3 * G4)
        rows[v] = {"M_X": MX, "weight over M_X": {k: math.sqrt(x) / MX if x > 0 else -math.sqrt(-x) / MX for k, x in m2.items()}, "y over the strands' strength where the left hand comes in": limit / G4, "y over the strands' strength where equal shares cost the same as one hand": half / G4, "own mirror image, y = 3 times": math.sqrt(stay_out(v, KIND(3, 0, 0), strengths, 3 * G4, True)) / MX, "cost of equal shares, no twist": split_cost(v, .5, strengths)}
    out = {"strengths": {"strands": G4, "labels": G2, "ratio squared": (G2 / G4) ** 2}, "a wave at rest, <1/w>": REST, "coats": rows}
    fourth = lambda f: float((np.linalg.eigvalsh(weights(f, strengths)) ** 2).sum()) / G4 ** 4
    one, two = fourth(KIND(3, 1, 0)), fourth((KIND(3, 1, 0) + KIND(3, 0, 0)) / math.sqrt(2))
    out["sum of the carriers' fourth powers, one hand and two"] = [one, two]
    out["limit from the fourth powers alone"] = (3 * (one - two) / 4 / .5) ** .25
    pairs = {r: {v: {"neutral": math.sqrt(max(stay_out(v, KIND(3, 0, 0), np.array([G4] * 15 + [G4 * math.sqrt(r)] * 6)), 0)) / (G4 * v / math.sqrt(2)), "phase": math.sqrt(max(stay_out(v, KIND(0, 0, 0), np.array([G4] * 15 + [G4 * math.sqrt(r)] * 6)), 0)) / (G4 * v / math.sqrt(2))} for v in (.3, 1., 3.)} for r in (0., .3, .9, 1., 1.1, 3.)}
    out["added after: other strengths of the labels, squared, over that of the strands"] = pairs
    json.dump(out, open("hand.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
