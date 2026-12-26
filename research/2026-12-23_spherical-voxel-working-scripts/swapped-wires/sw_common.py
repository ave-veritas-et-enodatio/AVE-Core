"""A net whose own steps swap the two wires of a line: tables, balances and speeds at a balance.

Used by the other sw_ scripts. Places, steps and cuts are those of section 9PG (joint/jo_common.py). An end is a line's end and its partner's
end at one place; its whirl is the sense in which the one runs round the other. Two sorts of swap are worked.
  plain:   the whirl stays. The net is then two copies of one table, one for each whirl (one_whirl).
  turning: the whirl turns over, which no swap or transformer does and a gyrator can (turning). It is put in by hand, with a sign for minus ends.
Strengths are in steps, lengths in mean distances of neighbors. A balance is a price at which a level of the table lies at nought.
"""
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path.insert(0, str(ROOT / "lopsided"))
os.environ.setdefault("LP_OUT", os.environ.get("SW_OUT", str(HERE / "out")))
import lp_common as lp          # noqa: E402

jo, te, save = lp.jo, lp.te, lp.save
phase, over, other = jo.phase, jo.over, jo.other
NETS = {"walls": (1, 0), "seams": (0, 1), "every step": (1, 1)}
HOP = 452.                       # J, at 3.5e-29 m


def one_whirl(pl, price, step=1):
    """Ends of one whirl in a plainly swapped net. Even in the two wires: each step counts +1; odd: -1. A cut is two steps and counts +1."""
    return pl.table(price, walk=(step, step), tie=(0., 0.), cut=1., wires=(1,))


def two_ways(pl, trade, s):
    """The two ways to make a pair whose minus end stays in wire s: the line goes first, or the partner line. Each a pure phase."""
    lean = [pl.z, other(pl.z)]
    q, (a, b, g, h) = (s + sum(trade)) % 2, pl.cut.T
    ua, ug, ub, uh = lean[q][a], lean[(s + trade[0]) % 2][g], lean[(s + trade[1]) % 2][b], lean[s][h]
    return (phase(over(ua, ub)) * phase(over(ub, other(ug))) * phase(over(uh, ug)),
            -phase(over(ua, ug)) * phase(over(ug, other(ub))) * phase(over(uh, ub)))


def turning(pl, price, sign, trade, wall=1., seam=1., cut=1., ways=(1., 1.)):
    """The table of a net whose walls (trade[0]) and seams (trade[1]) swap the wires and turn the whirl over.

    Plus ends in wire 1 and 2, then holes of minus ends in wire 1 and 2. sign: minus ends swap as plus ends do (1) or with an extra minus (-1).
    ways: how much each of the two ways to make a pair weighs. They are alike only if the line and its partner line are equally stiff.
    A film run backwards twice counts minus for each end: that is put in."""
    n, i, nil = pl.n, np.arange(pl.n), np.zeros((pl.n, 3))
    R, C, V, D = [], [], [], []

    def put(r, c, v, d):
        R.append(r), C.append(c), V.append(v), D.append(d)

    lean = [pl.z, other(pl.z)]
    for s in (0, 1):
        put(s * n + i, s * n + i, np.full(n, price, complex), nil)
        put((2 + s) * n + i, (2 + s) * n + i, np.full(n, -price, complex), nil)
        for t, f, to, d, much in ((trade[0], pl.wf, pl.wt, pl.wd, wall), (trade[1], pl.sf, pl.st, np.zeros((len(pl.sf), 3)), seam)):
            q, extra = (1 - s, sign) if t else (s, 1)
            w = -much * phase(over(lean[q][to], lean[s][f]))
            put(q * n + to, s * n + f, w, d)
            put((2 + q) * n + to, (2 + s) * n + f, -extra * w.conj(), d)
        q, a, h = (s + sum(trade)) % 2, pl.cut[:, 0], pl.cut[:, 3]
        v = cut * sum(w * t for w, t in zip(ways, two_ways(pl, trade, s))) / 2
        put(q * n + a, (2 + s) * n + h, v, pl.cd)
        put((2 + s) * n + h, q * n + a, v.conj(), -pl.cd)
    return jo.Table(*map(np.concatenate, (R, C, V, D)), 4 * n)


def signs(H):
    """+1 for plus ends, -1 for holes."""
    half = len(H) // 2
    return np.r_[np.ones(half), -np.ones(half)]


def balances(H):
    """All prices from nought up at which a level of H + price * signs lies at nought, and how many levels lie there."""
    D = signs(H)
    w = np.linalg.eigvals(-(D[:, None] * H))
    r = np.sort(w[np.abs(w.imag) < 1e-5].real)
    r = r[r > -1e-6]
    return [(g.mean(), len(g)) for g in np.split(r, np.nonzero(np.diff(r) > 1e-5)[0] + 1)] if len(r) else []


WAYS = [np.array(d) / np.linalg.norm(d) for d in ((1, 0, 0), (1, 1, 0), (.3, .5, -.8))]


def speeds(f, k, price):
    """Levels at nought at a balance, and how fast they leave nought with the wave number: least and most over three directions."""
    H = f.at(k) + price * np.diag(signs(f.at(k)))
    e, v = np.linalg.eigh(H)
    Z = v[:, np.abs(e) < 1e-5]
    s = [np.abs(np.linalg.eigvalsh(Z.conj().T @ (f.at(k + 1e-4 * d) - f.at(k - 1e-4 * d)) @ Z)) / 2e-4 for d in WAYS]
    return Z.shape[1], min(x.min() for x in s), max(x.max() for x in s)


def special(pl):
    """The waves of Kelvin's foam that a film run backwards or a mirror sends to themselves or to their opposite."""
    g = 2 * np.pi / np.abs(pl.wd).max()
    return {k: g * np.array(v, float) for k, v in {"rest": (0, 0, 0), "H": (1, 0, 0), "N": (.5, .5, 0), "P": (.5, .5, .5)}.items()}
