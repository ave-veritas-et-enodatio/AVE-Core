"""Q1816: a line's end on the four voxels round a corner that holds a partner's end.

At every corner of Kelvin's foam, of Weaire and Phelan's and of ten foams without order: the split of the two lowest
levels, how the corner's half turns count, and the phase that a pull gathers when it is turned through all directions.
Usage: te_corner.py <Kelvin, Weaire-Phelan or the number of a foam without order>. Writes out/corner_<foam>.json."""
import itertools
import sys

import numpy as np

import te_common as te


def half_turns(H):
    """The three half turns that swap the voxels two and two: do they leave the levels' table as it is once each voxel
    may take a phase, and how do two of them count in the two orders?"""
    moves, U = ((1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)), []
    for p in moves:
        ph = np.angle(H[0, 1:]) - np.angle(H[p[0], list(p[1:])])
        q = np.exp(1j * np.r_[0, ph])                           # phase of the voxel it comes from
        M = np.zeros((4, 4), complex)
        M[list(p), range(4)] = q
        if np.abs(M @ H @ M.conj().T - H).max() > 1e-9:
            return None
        U.append(M)
    return [float(np.trace(a @ b @ a.conj().T @ b.conj().T).real / 4) for a, b in itertools.combinations(U, 2)]


def gathered(foam, turn, t, strength, which, rows=24):
    """Whole turns of phase that the lowest state gathers when a pull of the given strength is turned through all
    directions. Exact as a whole number once the steps are fine enough (Fukui, Hatsugai, Suzuki)."""
    th = (np.arange(rows) + .5) * np.pi / rows
    ph = np.arange(2 * rows) * np.pi / rows
    way = np.stack([np.sin(th)[:, None] * np.cos(ph), np.sin(th)[:, None] * np.sin(ph), np.repeat(np.cos(th)[:, None], len(ph), 1)], -1)
    state = lambda w: te.corner_levels(foam, turn[which], t, np.broadcast_to(strength * w, (len(which), 3)), which)[2][:, :, 0]
    s = np.array([[state(w) for w in row] for row in way])      # rows, columns, corners, voxels
    link = lambda a, b: (a.conj() * b).sum(-1)
    down, right = link(s[:-1], s[1:]), link(s, np.roll(s, -1, 1))
    loops = np.angle(right[:-1] * np.roll(down, -1, 1) * right[1:].conj() * down.conj())
    caps = [np.angle(np.prod(right[0], 0).conj()), np.angle(np.prod(right[-1], 0))]
    # the two caps: small loops round the poles, run the other way round
    total = loops.sum((0, 1)) + caps[0] + caps[1]
    return total / te.TURN


def look(points, pulls=(0.05, 1000.0, 1e6)):
    foam = te.Foam(*points)
    turn, sign = te.shares(foam)
    out = {"voxels": foam.n, "corners": foam.nc, "walls each": foam.nw / foam.n, "seams each": foam.ns / foam.n,
           "whole turn at each corner, off by at most": float(np.abs((turn * sign).sum(1) / te.TURN - 1).max()),
           "a seam's share of the turn, least and most": [float((turn * sign).min() / te.TURN), float((turn * sign).max() / te.TURN)],
           "corners where one seam takes more than half": int(((turn * sign).max(1) > np.pi).sum())}
    for by_area in (False, True):
        t = foam.crossing(by_area)
        H, e, _ = te.corner_levels(foam, turn, t)
        gap = e[:, 1] - e[:, 0]
        free = np.linalg.eigvalsh(-np.abs(H))[:, 0]
        counts = [half_turns(h) for h in H]
        row = {"two lowest alike to 1e-10 at": int((gap < 1e-10).sum()), "split, least, middle, mean, most": [float(x) for x in (gap.min(), np.median(gap), gap.mean(), gap.max())],
               "lowest level, middle": float(np.median(e[:, 0])), "without the partner's end, middle": float(np.median(free)),
               "corners with three half turns": sum(c is not None for c in counts),
               "their count in the two orders, least and most": [min(min(c) for c in counts if c), max(max(c) for c in counts if c)] if any(counts) else None}
        which = np.arange(foam.nc) if foam.nc <= 400 else np.random.default_rng(1).choice(foam.nc, 400, replace=False)
        for pull in pulls:
            g = gathered(foam, turn, t, pull, which)
            whole = np.rint(g).astype(int)
            row["pull %g hops a distance: whole turns gathered" % pull] = {str(k): int((whole == k).sum()) for k in np.unique(whole)}
            row["pull %g: off a whole number by at most" % pull] = float(np.abs(g - whole).max())
        most = np.sum(np.where(turn * sign > np.pi, turn * sign - te.TURN, turn * sign), 1)[which] / te.TURN
        row["same as told by the seams' shares at"] = [int((np.rint(most) == whole).sum()), len(which)]
        out["crossings by wall area" if by_area else "crossings alike"] = row
    return out


if __name__ == "__main__":
    name = sys.argv[1]
    d = look({"Kelvin": lambda: te.kelvin(5), "Weaire-Phelan": lambda: te.weaire_phelan(2)}.get(name, lambda: te.evened(200, int(name)))())
    te.save("corner_%s.json" % name, d)
    print(name, "corners", d["corners"], "| a seam's share of the turn", ["%.4f" % x for x in d["a seam's share of the turn, least and most"]], "over half at", d["corners where one seam takes more than half"])
    for k in ("crossings alike", "crossings by wall area"):
        r = d[k]
        print("  ", k, "| twofold", r["two lowest alike to 1e-10 at"], "| split", ["%.3g" % x for x in r["split, least, middle, mean, most"]], "| lowest %.4f, alone %.4f" % (r["lowest level, middle"], r["without the partner's end, middle"]),
              "| half turns", r["corners with three half turns"], r["their count in the two orders, least and most"], "|", "; ".join("%s %s" % (a.split(" hops")[0], b) for a, b in r.items() if a.endswith("gathered")), "| at the last as told by the shares", r["same as told by the seams' shares at"])
