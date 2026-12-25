"""Added after the lines were worked: does the next order of a sheet's resistance to bending hold an ordered net straight?

At rest the mean bend is nought, and every box near the straight one has a sheet at rest, so bending costs nothing to lowest order.
The next order is the square of the product of the two bends (Gauss's bend), summed over the sheet. This works its second change
when the box is stretched along a cube's side and along its long diagonal, the space kept, for four, six and three ports. The
sheet stays the one at rest, as it does if the next order is weak. Above nought for both: the net is held straight.
Gauss's bend is taken in two ways: from the angles that are missing round each corner, and from the patch of directions that each
triangle covers. Writes straight.json. A minute on one core.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

import up_common as up
from up_ordered import LONG, SIDE, stretched


def squares(s, t, A):
    """Sum over the sheet of Gauss's bend squared, both ways, and the sum of Gauss's bend itself over 2 pi (corners less edges plus faces)."""
    e, u, ar = up.faces(s, t, A)
    ang = np.stack([np.arccos(np.clip(-(e[:, (c + 1) % 3] * e[:, (c + 2) % 3]).sum(1) /
                                      np.linalg.norm(e[:, (c + 1) % 3], axis=1) / np.linalg.norm(e[:, (c + 2) % 3], axis=1), -1, 1)) for c in range(3)], 1)
    miss = 2 * np.pi - np.bincount(t.ravel(), ang.ravel(), len(s))
    # areas that go with the corners: each triangle shared out by its middle points (Voronoi), as is fit for sharp triangles
    l2 = (e ** 2).sum(2)
    cot = 1 / np.tan(ang)
    a = np.zeros(len(s))
    for c in range(3):
        i, j = (c + 1) % 3, (c + 2) % 3
        np.add.at(a, t[:, c], (l2[:, i] * cot[:, i] + l2[:, j] * cot[:, j]) / 8)
    N = up.corner_normals(s, t, A)
    p, q, r = N[t[:, 0]], N[t[:, 1]], N[t[:, 2]]
    patch = 2 * np.arctan2((p * np.cross(q, r)).sum(1), 1 + (p * q).sum(1) + (q * r).sum(1) + (r * p).sum(1))
    return float((miss ** 2 / a).sum()), float((patch ** 2 / ar).sum()), float(miss.sum() / 2 / np.pi)


if __name__ == "__main__":
    out = []
    for kind, grids in (("four", (24, 34)), ("six", (30, 42)), ("three", (28, 38))):
        for m in grids:
            f = up.ordered_film(kind).moved((.0123, .0271, .0377))
            s, t = up.mesh_of(f.on_grid(m))
            s = f.onto(s)
            t = up.turn_edges(s, t, f.A)
            s, _ = up.to_rest(s, t, f.A)
            at0 = np.array(squares(s, t, f.A))
            S0 = up.faces(s, t, f.A)[2].sum()
            spread = at0[:2] * S0 / (2 * np.pi * at0[2]) ** 2 - 1                         # published: 0.219 for all three
            for name, d in (("side", SIDE), ("diagonal", LONG)):
                bys = (.992, .996, 1.004, 1.008) if (kind, name) == ("six", "side") else (.98, .99, 1.01, 1.02)
                x, y = [0.0], [at0[:2]]
                for sign in (1, -1):
                    z = s
                    for by in sorted((b for b in bys if (b - 1) * sign > 0), key=lambda b: abs(b - 1)):
                        A = stretched(f.A, d, by)
                        z, _ = up.to_rest(z, t, A, rounds=8, slide=0)
                        x.append(np.log(by))
                        y.append(np.array(squares(z, t, A)[:2]))
                p = np.polyfit(x, np.array(y) / at0[:2], 3)
                out.append(dict(kind=kind, grid=m, direction=name, first=p[2], second=2 * p[1], spread=spread, corners_less_edges_plus_faces=at0[2]))
                print(kind, "ports, mesh", m, "along the", name, ": first change", np.round(p[2], 3), "second", np.round(2 * p[1], 2), "spread", np.round(spread, 3), flush=True)
    up.save("straight.json", out)
