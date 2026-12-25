"""What filled levels choose on one foam without order.

Usage: bl_foam.py seed voxels part seconds      part: random, field, signs, quarters, turns, longsigns, longquarters
Writes the best pattern of the part to out/ and prints its energy as evenness (mean level over the width).
"""
import sys
import time

import bl_common as bl
import numpy as np


def main(seed, n, part, seconds):
    began = time.time()
    net = bl.foam(n, seed)
    places = net_places(net, n, seed)
    rng = np.random.default_rng(1000 * seed + len(part))
    vals, best, keep = [], np.inf, None
    k = 0
    while time.time() - began < seconds or k == 0:
        if part == "random":
            x, _ = bl.settle_phases(net, rng.random(len(net.hop)) * 2 * np.pi)
            v = bl.energy(net, np.exp(1j * x))
        elif part == "field":
            # an even field of a random direction and of a strength up to one turn for each squared distance
            m = np.rint(rng.normal(size=3) * rng.uniform(0.15, 0.6) * net.side**2)
            x = bl.even_field(net, m, places)
            if k == 0:                                           # the start must be an even field
                f = net.loops @ x / (2 * np.pi) - loop_area(net) @ m / net.side**2
                assert np.abs(f - np.round(f)).max() < 1e-9
            x, _ = bl.settle_phases(net, x + 1e-3 * rng.normal(size=len(x)))
            v = bl.energy(net, np.exp(1j * x))
        elif part.endswith("signs") or part.endswith("quarters"):
            unit = 1 if part.endswith("signs") else 1j
            slow = 10 if part.startswith("long") else 1          # cooled ten times slower
            s, v = bl.cool(net, unit, rng, tries=int(3000 * 64 / n) * slow)
            x = np.angle(unit * s.astype(complex))
        elif part == "turns":
            q, _ = bl.settle_rotations(net, rng.normal(size=(len(net.hop), 4)))
            v, x = bl.energy(net, bl.rotation(q)), q
        vals.append(v)
        if v < best:
            best, keep = v, x
        k += 1
    vals = np.sort(vals)
    out = bl.HERE / "out"
    out.mkdir(exist_ok=True)
    np.savez(out / ("%s_%d.npz" % (part, seed)), x=keep, value=best, all=vals, n=n)
    print("foam %d, %3d voxels, %-8s %3d starts: evenness of the best %.4f, of the next %s, of the middle one %.4f" %
          (seed, n, part, len(vals), bl.evenness(net, vals[0]), "%.4f" % bl.evenness(net, vals[1]) if len(vals) > 1 else "-", bl.evenness(net, np.median(vals))), flush=True)


def net_places(net, n, seed):
    pts, side = bl.te.evened(n, seed)
    return pts / side * net.side


def loop_area(net):
    """The area of each loop of three as a vector, seen the way the loop runs."""
    out = np.zeros((net.loops.shape[0], 3))
    L = net.loops.tocsr()
    for r in range(L.shape[0]):
        w, sg = L.indices[L.indptr[r]:L.indptr[r + 1]], L.data[L.indptr[r]:L.indptr[r + 1]]
        steps, ends = sg[:, None] * net.way[w], np.where(sg[:, None] > 0, net.ends[w], net.ends[w][:, ::-1])
        order = [0]
        while len(order) < 3:
            order.append(next(k for k in range(3) if k not in order and ends[k, 0] == ends[order[-1], 1]))
        out[r] = np.cross(steps[order[0]], steps[order[1]]) / 2
    return out


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]))
