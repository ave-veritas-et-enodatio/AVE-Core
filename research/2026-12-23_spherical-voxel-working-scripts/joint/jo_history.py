"""Q2067, second half: is the rule for cuts right? Closed histories, worked with all four ends at once.

A pair is made at one wall of a foam, its two ends are carried far apart, turned about in any way, brought together and closed at another
wall. The line's end of each feels the partner's end of both, so four pointers sweep solid angles. The rule keeps only the pointers of the
two ends themselves and puts the rest into the phase of the cut. Printed: how far the two phases are apart, in whole turns."""
import numpy as np

import jo_common as jo

te = jo.te
rng = np.random.default_rng(2067)


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def sweep(path):
    """Half the solid angle that a pointer sweeps along a path of small steps, as a phase between its two ends' own spinors."""
    z = jo.spinor(unit(path))
    return np.prod(jo.phase(jo.over(z[1:], z[:-1])))


def line(a, b, n=400):
    s = np.linspace(0, 1, n)[:, None]
    return a + s * (b - a)


def arc(a, b, via=None, n=400):
    """From one direction to another round the ball, by way of a third."""
    pts = [a] + ([via] if via is not None else []) + [b]
    out = []
    for p, q in zip(pts[:-1], pts[1:]):
        p0, q0 = unit(p), unit(q)
        w = np.arccos(np.clip(p0 @ q0, -1, 1))
        s = np.linspace(0, 1, n)[:, None]
        r = np.linalg.norm(p) * (1 - s) + np.linalg.norm(q) * s
        out.append((np.sin((1 - s) * w) * p0 + np.sin(s * w) * q0) / max(np.sin(w), 1e-12) * r)
    return np.concatenate(out)


def history(pl, i, j, far=60.):
    """Make a pair by cut i, close it by cut j. Returns the phase of all four ends and that of the rule."""
    pt = pl.x * pl.far[:, None]
    ends = []
    for c in (i, j):
        a, b, g, h = pl.cut[c]
        # with the minus end's voxel in the middle: places of the four ends
        way = pt[h] - pt[g]                                     # from the voxel of the minus end to that of the plus end
        ends.append(dict(a=pt[a], h=pt[h], way=way, names=(a, b, g, h)))
    one, two = CUTS
    # relative places through the history: plus line, plus partner, minus line, minus partner
    s, e = ends
    mid = lambda d: d["way"] + (d["a"] - d["h"]) / 2            # from the middle of the minus end to that of the plus end
    A0, H0, A1, H1 = s["a"], s["h"], e["a"], e["h"]
    m0, m1 = mid(s), mid(e)
    out = far * unit(unit(m0) + 0.5 * rng.normal(size=3) / np.sqrt(3))
    back = far * unit(unit(m1) + 0.5 * rng.normal(size=3) / np.sqrt(3))
    legs = [(line(m0, out), np.repeat(A0[None], 400, 0), np.repeat(H0[None], 400, 0))]
    turn = arc(out, back, via=far * unit(rng.normal(size=3)))
    pa = arc(A0, A1, via=np.linalg.norm(A0) * unit(rng.normal(size=3)))
    ph = arc(H0, H1, via=np.linalg.norm(H0) * unit(rng.normal(size=3)))
    legs.append((turn, pa, ph))
    legs.append((line(back, m1), np.repeat(A1[None], 400, 0), np.repeat(H1[None], 400, 0)))
    M, P, Q = (np.concatenate([l[k] for l in legs]) for k in range(3))
    # pointers: of the plus end P, of the minus end Q; middles of the two ends M apart
    plus_line, plus_partner = M - P / 2, M + P / 2
    minus_line, minus_partner = -Q / 2, Q / 2
    own = sweep(plus_partner - plus_line) * sweep(minus_partner - minus_line)
    cross = np.conj(sweep(minus_partner - plus_line) * sweep(plus_partner - minus_line))
    z = pl.z
    # the pair at its making, partner line first and line first, with all four pointers in the spinors of their own directions
    def full(c):
        a, b, g, h = c["names"]
        x1 = jo.phase(jo.over(z[a], z[b])) * np.conj(jo.phase(jo.over(z[g], z[h])))
        x2 = jo.phase(jo.over(z[a], z[g])) * np.conj(jo.phase(jo.over(z[b], z[h])))
        return (x1 + x2) / 2
    # the spinors along the path start and end in the same gauge as those of the places, since both use the same formula
    a0, b0, g0, h0 = s["names"]
    a1, b1, g1, h1 = e["names"]
    assert np.abs(unit(plus_partner[0] - minus_line[0]) - pl.x[b0]).max() < 1e-9 and np.abs(unit(minus_partner[-1] - plus_line[-1]) - pl.x[g1]).max() < 1e-9
    all_four = np.conj(full(e)) * own * cross * full(s)
    rule = np.conj((one[j] + two[j]) / 2) * own * (one[i] + two[i]) / 2
    near = min(np.linalg.norm(minus_partner - plus_line, axis=1).min(), np.linalg.norm(plus_partner - minus_line, axis=1).min())
    return all_four, rule, near


def some(pl, n):
    off, near, wrong = [], [], []
    for _ in range(n):
        i, j = rng.integers(0, len(pl.cut), 2)
        f, r, d = history(pl, i, j)
        off.append(abs(np.angle(f * np.conj(r)) / te.TURN))
        near.append(d)
        wrong.append(abs(abs(f) - abs(r)))
    return np.array(off), np.array(near), max(wrong)


if __name__ == "__main__":
    out = {}
    for name, foam in (("Kelvin", te.Foam(*te.kelvin(3))), ("without order", te.Foam(*te.evened(200, 0)))):
        pl = jo.Places(foam)
        CUTS = pl.cuts()
        off, near, wrong = some(pl, 200)
        out[name] = {"histories": 200, "off by, in whole turns: mean, 90 in 100, worst": [off.mean(), np.percentile(off, 90), off.max()],
                     "nearer to the other sign": int((off > 0.25).sum()), "sizes differ by at most": wrong}
        # added after: many more, sorted by how close one end's partner comes to the other's line end on the way
        off, near, _ = some(pl, 3000)
        cut = 0.5
        out[name]["3,000 more"] = {"nearer to the other sign": int((off > 0.25).sum()), "off by more than a tenth": int((off > 0.1).sum()),
                                   "of these the closest pass, least and most": [near[off > 0.1].min(), near[off > 0.1].max()] if (off > 0.1).any() else None,
                                   "closest pass of all histories, 10, 50, 90 in 100": [float(x) for x in np.percentile(near, (10, 50, 90))],
                                   "with no pass closer than %.1f: worst" % cut: off[near >= cut].max(), "how many": int((near >= cut).sum())}
    jo.save("history.json", out)
    for k, v in out.items():
        print(k, v)
