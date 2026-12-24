"""Checks of bo_medium.py by other means: all even waves at once in place of a search, the textbook formula for one state everywhere, the rule of the medium itself, and the arithmetic of bo_paper.py in other units.
Usage: bo_check.py          (a quarter of a minute; needs setting_10_0.json and paper.json). Writes check.json here."""
import json, math, os
import numpy as np, scipy.sparse as sp
from bo_medium import Turned, start

HERE = os.path.dirname(os.path.abspath(__file__)); out = {}


def everything():
    s = Turned(10); e = np.linalg.eigvalsh(s.even(start(10)).toarray()) * s.R; o = np.argsort(abs(e)); return {"even waves": len(e), "levels nearest nought, v/R": e[o][:4].tolist()}


def formula():
    """One state everywhere: the levels are the square root of sin^2 + (M + w)^2 + strength^2, twice each way for every wave that fits the repeat."""
    m = 8; s = Turned(m); M = -.1; g = np.arange(2 * m); A = m * np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.]]); P = math.pi * np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) / m; p = P[np.all(abs(np.exp(1j * P @ A.T) - 1) < 1e-9, 1)]; assert len(p) == s.N
    E = np.sqrt((np.sin(p) ** 2).sum(1) + (M + 3 - np.cos(p).sum(1)) ** 2 + .25); f = np.sort(np.r_[E, E, -E, -E]); worst = 0
    for c in (-5., 5.): assert np.ptp(s.side(c)) == 0; worst = max(worst, float(abs(np.linalg.eigvalsh(s.whole(M, c).toarray()) - f).max()))
    return worst


def rule():
    """Half a repeat, with time run backward on spin and the two halves of the wave exchanged."""
    s = Turned(10); half = s.index(s.n + np.array([10, 0, 0])); assert abs(s.side(0.)[half] + s.side(0.)).max() < 1e-12
    U = sp.kron([[0., 1], [1, 0]], sp.kron(sp.csr_matrix((np.ones(s.N), (np.arange(s.N), half)), (s.N, s.N)), [[0., 1], [-1, 0]])).tocsr(); return {str(x): float(abs(U @ H.conj() @ U.T - H).max()) for x, H in ((.5, s.whole(-.0846)), (.45, s.whole(-.0846, s.at_share(.45))))}


def units():
    """Energies in MeV and lengths in meters, with other rounding of the constants."""
    hc, me = 197.3269804e-15, .51099895; paper = json.load(open(os.path.join(HERE, "paper.json"))); worst = 0
    for d, row in paper["by spacing"].items():
        R = float(d) / math.sqrt(3) if d != "1.62e-35" else 1.616255e-35 / math.sqrt(3); level = hc / R; off = me / (1.75 * 1.5 * level); pull = 67.4e3 / 3.0857e22 * hc / 299792458
        mine = [off, math.log(off) / math.log(pull / level), math.log(level / me), math.log(1.5 * level / me)]; theirs = [row["share off by"], row["pile: power of the rate of expansion"], *row["whole turns: exponent asked for, from c/R and from the surface speed over R"]]
        worst = max(worst, max(abs(a / b - 1) for a, b in zip(mine, theirs)))
    return worst


out = {"all even waves at once, 5 grains, at the setting": everything(), "one state everywhere, largest miss from the textbook formula": formula(), "half a repeat with time run backward changes the medium by, at a share of": rule(), "arithmetic in other units, largest difference": units()}
json.dump(out, open(os.path.join(HERE, "check.json"), "w"), indent=1); print(json.dumps(out, indent=1))
