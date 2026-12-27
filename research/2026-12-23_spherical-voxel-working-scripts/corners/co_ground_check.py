"""Points of the blind check of section 9MA, tried again (27 December 2026: P2, P3, P4; no line fixed beforehand)

A corner with four seams sits the same with one set of its seams lit and with just the others lit, up to a full turn. So "all seams of the net changed over, dark to lit and lit to dark,
ends and bodies left alone" changes no level, whatever holds the corners, as long as a lit seam costs nothing: the swap. With three seams at a corner it can't be had.

Usage: co_ground_check.py kept net                       does the swap commute with everything? On a state drawn by lot
       co_ground_check.py way net T how price most share ...     the last corner comes in little by little, its seams at so much of their strength, each corner tied to the voxels, law cos, a
                                                         full turn costs T. how: none, a lit seam costs nothing; stays, every lit seam costs the price for good; goes, a lit seam of the new
                                                         corner costs the price at first and nothing at the end. The next level is looked for from a new start each time, so a twin of the
                                                         lowest can't hide. most: never more ends at once than that, 0 for all
       co_ground_check.py halves net T most share ...    a lit seam costs nothing: the lowest level of each half by itself, states that stay as they are and states that change their sign
                                                         when all seams are changed over
       co_ground_check.py seam cubes                     what one seam of the wrong sign costs in a wide Kelvin foam, so many cubes along each edge, all ends, positrons alike and other
Unit: a pair, 1,769 J at the widest voxel. One kind of particle and its opposite, step 0.75, price 3.
"""
import sys

import numpy as np

from co_common import save
from co_ground import pieces
from co_settle import even, exclude
from co_twist import Wound
from co_twist_check import wide


class Priced(Wound):
    def __init__(self, net, *rest, most=None):
        super().__init__(net, *rest, most=most)
        m, many = self.ends * net.n, [len(x) for x in self.at]
        self.lamps = self.states >> m
        self.free = self.still
        same = [np.sign((b.sits * b.sits[::-1]).sum(1)) for b in self.body]                     # the other half of its seams lit: the same place, or a full turn from it
        self.back = np.searchsorted(self.states, self.states ^ (1 << m + len(net.seams)) - (1 << m))
        turned = sum((same[c][self.lit[c]] < 0).astype(np.int64) << c for c in range(net.n))
        assert all(k == 4 for k in many) and all(np.allclose(abs((b.sits * b.sits[::-1]).sum(1)), 1) for b in self.body)
        self.over = self.sign[turned]

    def charge(self, price, new=False):
        """So much for each lit seam, of all of them or of the last corner's alone."""
        seams = self.at[-1] if new else range(len(self.net.seams))
        self.still = self.free + price * sum((self.lamps >> e & 1).astype(float) for e in seams)

    def swap(self, psi):
        out = np.empty_like(psi)
        out[self.back] = psi * self.over
        return out


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "kept":
        w = Priced(*pieces(arg[0]))
        rng, out = np.random.default_rng(1), {}
        v = rng.normal(size=w.shape) + 1j * rng.normal(size=w.shape)
        v /= np.linalg.norm(v)
        for T, price in ((0, 0), (.25, 0), (.25, .25)):
            w.wind(T, "cos"), w.charge(price)
            a, b = w.swap(w.times(v).reshape(w.shape)), w.times(w.swap(v)).reshape(w.shape)
            out[f"{T:g} {price:g}"] = float(np.linalg.norm(a - b))
            print(f"{arg[0]}, a full turn against the voxels costs {T:g}, a lit seam {price:g}: the swap first or last differs by {np.linalg.norm(a - b):.1e} of {np.linalg.norm(a):.2f}; twice is once more all as it was: {np.linalg.norm(w.swap(w.swap(v)) - v):.0e}", flush=True)
        save(f"ground_check_kept_{arg[0]}.json", out)
    elif what == "way":
        name, T, how, price, most, shares = arg[0], float(arg[1]), arg[2], float(arg[3]), int(arg[4]), [float(x) for x in arg[5:]]
        rows, psi = [], None
        for k, share in enumerate(shares):
            w = Priced(*pieces(name, share), most=most or None)
            w.wind(T, "cos"), w.charge(price * (1 - share) if how == "goes" else price if how == "stays" else 0, how == "goes")
            E, psi, miss = w.lowest(psi, close=1e-9)
            w.push = lambda v: 30 * psi * np.vdot(psi, v)                                          # the lowest state out of the way
            nxt, other, off = w.lowest(close=1e-9, seed=1 + k)
            two = [psi, other]
            C = np.array([[np.vdot(a, w.swap(b)) for b in two] for a in two])
            rows.append(dict(share=share, level=E, next=nxt, miss=[miss, off], swap=[float(C[0, 0].real), float(C[1, 1].real)], both=np.linalg.eigvalsh(C).tolist(), sort=[w.two(v, w.n - 1) for v in two]))
            print(f"{name}, {f'at most {most}' if most else 'all'} ends, tie {T:g}, a lit seam costs {how} {price:g}, the last corner's seams at {share:g}: level {E:.6f}, the next one lies {nxt - E:.6f} higher (they miss by {miss:.0e}, {off:.0e}); "
                  f"the swap reads {C[0, 0].real:+.4f} and {C[1, 1].real:+.4f}, on the two together {np.round(rows[-1]['both'], 4)}; the new corner of the second sort {np.round(rows[-1]['sort'], 4)}", flush=True)
            save(f"ground_check_way_{name}_{T:g}_{how}_{price:g}_{most}.json", rows)
    elif what == "halves":
        name, T, most, rows = arg[0], float(arg[1]), int(arg[2]), []
        for share in map(float, arg[3:]):
            w = Priced(*pieces(name, share), most=most or None)
            w.wind(T, "cos")
            row = dict(share=share, level={}, sort={})
            for half in (1, -1):
                w.push = lambda v: 3 * (v - half * w.swap(v))                                      # the other half six pairs up
                E, psi, miss = w.lowest(close=1e-9)
                row["level"][half], row["sort"][half] = E, w.two(psi, w.n - 1)
            rows.append(row)
            print(f"{name}, {f'at most {most}' if most else 'all'} ends, tie {T:g}, the last corner's seams at {share:g}: lowest that stays {row['level'][1]:.6f}, lowest that changes its sign {row['level'][-1]:.6f}, "
                  f"higher by {row['level'][-1] - row['level'][1]:+.6f}; the new corner of the second sort {row['sort'][1]:.4f} and {row['sort'][-1]:.4f}", flush=True)
            save(f"ground_check_halves_{name}_{T:g}_{most}.json", rows)
    elif what == "seam":
        net, once = wide("kelvin", int(arg[0]))
        step, pair, _ = even(net, .75)
        one, rows = np.where(np.arange(len(once)) == 0, -1, 1) * once, []
        for mirror in (1, -1):
            right, wrong = (exclude(net, s, step, pair, np.full(net.n, 3.), mirror)[0] for s in (once, one))
            rows.append(dict(corners=net.n, mirror=mirror, level=right, seam=(wrong - right) * net.n))
            print(f"Kelvin's foam, {net.n} corners, positrons {mirror:+d}: {right:.5f} a corner; one seam of the wrong sign costs {rows[-1]['seam']:.4f} pairs in all, {1769 * rows[-1]['seam']:.0f} J", flush=True)
            save(f"ground_check_seam_{arg[0]}.json", rows)
