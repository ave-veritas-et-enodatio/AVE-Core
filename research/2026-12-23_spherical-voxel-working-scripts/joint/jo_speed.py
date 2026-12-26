"""Added after the lines were fixed: the strengths are not free. The light electron has to run as fast as light.

At the balance its energy goes up in proportion to the wave number. Light's own figure is 2 hops times d, since a hop is hbar c / 2d.
All strengths grow together until the electron has that speed. Printed: the price that is then balanced, and the strengths."""
import numpy as np

import jo_common as jo
from jo_light import balances

te = jo.te
foam = te.Foam(*te.kelvin(3))
pl = jo.Places(foam)
_, name = jo.one_voxel(foam, pl)


def one(walk, tie, cut):
    def small(price):
        return jo.fold(pl.table(price, walk=walk, tie=tie, cut=cut), name, 24, foam.n)
    b = balances(small(0.))
    if not b or b[0][1] != 4:
        return None
    top = b[0][0]
    e = np.sort(np.abs(np.linalg.eigvalsh(small(top).at((1e-3, 0, 0)))))[:4] / 1e-3
    s = 2 / e.mean()
    return dict(balance=top, speed_of_light_share=e.mean() / 2, grow_by=s, price_then=top * s, second=b[1][0] * s if len(b) > 1 else None)


out = {}
rows = []
for t in (0., .5, 1., 2.):
    for u in (.85, 1., 1.5, 2., 3.):
        r = one((t, t), (u, u), 1.)
        rows.append([t, u, r])
        print("walking %.2f tie %.2f cut 1:" % (t, u), r and {k: v if v is None else round(v, 3) for k, v in r.items()})
out["steps of both ends alike: walking, tie, cut one"] = rows
rows = []
for p in (0., 1 / 3, .5, 2., 3.):
    r = one((1., p), (1., p), 1.)
    rows.append([p, r])
    print("partner's end steps %.2f times as strongly:" % p, r and {k: v if v is None else round(v, 3) for k, v in r.items()})
out["partner's end steps weaker or stronger than the line's end"] = rows
jo.save("speed.json", out)
