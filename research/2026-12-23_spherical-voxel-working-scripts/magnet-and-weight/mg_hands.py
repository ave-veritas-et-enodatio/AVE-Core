"""Added after the lines were worked: two sorts of hand. One that plus and minus ends share, as a foam's shape has it, and one that is
opposite for the two, as the weak force has it (it grips the left half of an electron and the right half of a positron).

A foam that is its own image gets a pattern on the steps from place to place that turns its sign in the image. In the first run plus and
minus ends feel the same pattern, in the second the opposite one. The image together with a trade of plus and minus keeps the second
table as it is. By hand that forbids an offset there. It allows something else, that the pattern points somewhere, as a built-in electric
field would. So what is left of the four levels is taken apart into its part along the hand, the offset, and the rest.
Usage: mg_hands.py <voxels> <seed>. Writes hands_own_<voxels>_<seed>.json"""
import sys

import numpy as np

import mg_common as mg
from mg_unlike import nearest

PART = .1


def pattern(foam, end):
    """A number for each step, the same there and back and in both wires, and opposite for the step's image: some long waves of chance."""
    t, n = end.t, end.n
    middle = foam.pts[end.pl.voxel[t.C % n]] + t.D / 2                          # the foam's image point is the origin
    rng = np.random.default_rng(7)
    x = sum(rng.normal() * np.sin(mg.TURN * (middle @ np.array(m)) / foam.side)
            for m in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1), (1, -1, 0), (0, 1, -1), (-1, 0, 1)))
    return x / abs(x).max()


def look(n, seed):
    foam = mg.foam("own", n, seed)
    end = mg.End(foam)
    f = mg.balance(end)
    x = pattern(foam, end)
    kr, kc = end.t.R // end.n, end.t.C // end.n
    plus, minus = (kr < 2) & (kc < 2), (kr > 1) & (kc > 1)
    out = {"voxels": foam.n, "balance": f.price, "strongest change of a step": PART}
    for tag, sign in (("the same for plus and minus", 1), ("opposite for plus and minus", -1)):
        price, near, P, H0 = f.price, 0., f.P, end.H0
        for part in np.linspace(0, PART, 6)[1:]:
            new = mg.End(foam)
            new.t.V = new.t.V * (1 + part * x * (plus * 1. + sign * minus))
            new.H0 = new.t.at(dense=False).tocsc()
            assert abs(new.H0 - new.H0.getH()).max() < 1e-12
            near += float(np.trace(mg.inside(P, new.H0 - H0)).real / 4)
            H0 = new.H0
            price, near, P, h = nearest(new, price, near)
        v = [mg.inside(P, new.t.at(along=a, dense=False)) for a in range(3)]
        X = -1j * v[0] @ v[1] @ v[2]
        e, u = np.linalg.eigh((X + X.conj().T) / 2)
        hand = u @ np.diag(np.sign(e)) @ u.conj().T                             # plus one on one half, minus one on the other
        offset = float(np.trace(hand @ h).real / 4)
        out[tag] = {"price where the four levels are nearest": price, "their distances from the middle": np.sort(np.linalg.eigvalsh(h)), "hand of the four states": e / abs(e).max(),
                    "offset": offset, "what is left without it": float(np.linalg.norm(h - offset * hand) / 2)}
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    out = look(int(a[0]), int(a[1]))
    mg.save("hands_own_%s_%s.json" % tuple(a[:2]), out)
    for k, v in out.items():
        print(k, "|", v)
