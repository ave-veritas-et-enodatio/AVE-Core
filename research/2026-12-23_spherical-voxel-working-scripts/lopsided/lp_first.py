"""Q2075: how hard does a shared part have to pull, and which filling comes first?

Usage: lp_first.py kelvin | <seed of a foam without order with 16 voxels> [voxel | corner | quarter | whole]"""
import sys
import time

import numpy as np

import lp_common as lp

PARTS = {"voxel": ("one voxel", "voxel", None), "corner": ("one corner", "corner", None), "quarter": ("fading over a quarter", "fading", .25), "whole": ("fading over a whole distance", "fading", 1.)}


def main():
    which = sys.argv[1]
    net = lp.Net(which)
    one = np.eye(2 * net.n)[None]
    out = {"places": net.n, "voxels": net.voxels, "waves": net.nk}
    t0 = time.time()
    for key in sys.argv[2:] or PARTS:
        part, kind, reach = PARTS[key]
        K = net.shared(kind, reach)
        out["pull of " + part + ", least weight of the table over its largest"] = min(np.linalg.eigvalsh(K[i])[0] / np.linalg.eigvalsh(K[i])[-1] for i in range(net.nk))
        for price in (2.5, 4., 6.5):
            g, Y = net.first(price, K)
            kept, _ = net.first(price, K, keep=1)
            Y = Y * abs(np.trace(Y[0])) / np.trace(Y[0])
            size = np.linalg.norm(Y)
            on = np.einsum("kii->ki", Y).mean(0)                          # the part that sits on the spot
            row = {"least pull": g, "least pull for a filling that the film keeps": kept, "more, parts in 100": 100 * (kept / g - 1),
                   "turned into its opposite by the film, miss": np.linalg.norm(net.film(Y) + Y) / size,
                   "least weight over the largest": min(np.linalg.eigvalsh((y + y.conj().T) / 2)[0] for y in Y) / np.linalg.norm(Y, axis=(1, 2)).max(),
                   "share on the spot": float(np.sqrt(net.nk * (np.abs(on) ** 2).sum()) / size), "least and largest strength on the spot": [on.real.min() / on.real.mean(), on.real.max() / on.real.mean()]}
            out["%s, price %.1f" % (part, price)] = row
            print(which, part, price, {q: (np.round(v, 6) if not isinstance(v, list) else np.round(v, 3).tolist()) for q, v in row.items()}, "%.0f s" % (time.time() - t0), flush=True)
    lp.save("first_%s.json" % "_".join(sys.argv[1:]), out)


if __name__ == "__main__":
    main()
