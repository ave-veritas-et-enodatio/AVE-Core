"""Q755. Two cubic nets of contacts, tied to each other at every node. Half a unit is fed into each at one node. A meter on the first net cannot tell the second net and its tie from a set of current
sources, one at every node (Norton): the currents that would run over the tie if the first net were held at nought. Those currents are the cloud.
Usage: ap_nets.py     Contacts of the second net and the tie: K and G; the second net by itself leaks into the tie over sqrt(K/G) contacts."""
import json, math, time
import numpy as np
from scipy import fft, sparse
from scipy.sparse.linalg import splu

start = time.time(); r = {}

# ---- even nets, an endless one as a large ring of N voxels a side ----
def cloud(N, reach):
    """Current out of the second net into the tie at every node, for one unit fed in at one, with the first net at nought."""
    k = 2 - 2 * np.cos(2 * np.pi * np.arange(N) / N); half = k[:N // 2 + 1]
    q = fft.irfftn(1 / (1 + reach ** 2 * (k[:, None, None] + k[None, :, None] + half[None, None, :])), (N, N, N), workers=4)
    x = np.minimum(np.arange(N), N - np.arange(N)); d2 = (x * x)[:, None, None] + (x * x)[None, :, None] + (x * x)[None, None, :]
    return q, d2


law = lambda x: 1 - (1 + x) * np.exp(-x)
for N, reach in ((256, 5), (256, 10), (256, 20), (320, 30)):
    q, d2 = cloud(N, reach)
    inside = np.cumsum(np.bincount(d2.ravel(), weights=q.ravel()))                                          # within the root of the place in the list
    at = np.arange(1, int(min(N / 2, 8 * reach))); got = inside[at * at]
    r["%d contacts" % reach] = {"voxels a side": N, "all of the cloud": float(q.sum()), "largest miss from the law, units of what was fed in": float(np.abs(got - law(at / reach)).max()),
                                "where, contacts": int(at[np.abs(got - law(at / reach)).argmax()]), "within one reach: net and law": [float(inside[reach * reach]), float(law(1.))]}
    del q, d2

# ---- uneven nets: every contact and every tie its own, up to ten to one ----
def uneven(n, seed, spread=10.):
    rng = np.random.default_rng(seed); draw = lambda m: spread ** rng.random(m)
    node = np.arange(n ** 3).reshape(n, n, n); pairs = np.concatenate([np.stack([node.take(range(n - 1), a).ravel(), node.take(range(1, n), a).ravel()], 1) for a in range(3)])
    def net():
        g = draw(len(pairs)); i, j = pairs.T; off = sparse.coo_matrix((-g, (i, j)), (n ** 3, n ** 3)); off = off + off.T
        return off - sparse.diags(np.asarray(off.sum(1)).ravel())
    A, B, G = net(), net(), sparse.diags(draw(n ** 3))
    edge = np.zeros((n, n, n), bool); edge[[0, -1]] = edge[:, [0, -1]] = edge[:, :, [0, -1]] = True         # the first net is held at nought on the outer faces
    free = np.flatnonzero(~edge.ravel()); c = int(node[n // 2, n // 2, n // 2])
    both = sparse.bmat([[(A + G)[free][:, free], -G.tocsr()[free]], [-G.tocsr()[:, free], B + G]]).tocsc(); lu = splu(both)
    def volts(i1, i2):
        s = np.zeros(len(free) + n ** 3); s[np.flatnonzero(free == c)[0]] = i1; s[len(free) + c] = i2; return lu.solve(s)[:len(free)]
    feed = np.zeros(n ** 3); feed[c] = 1.; short = G @ splu((B + G).tocsc()).solve(feed)                    # what runs over each tie with the first net at nought
    s = np.zeros(len(free) + n ** 3); s[:len(free)] = short[free]; stand_in = lu.solve(s)[:len(free)]
    out1, out2 = A.tocsr()[np.flatnonzero(edge.ravel())][:, free], None
    leaves = lambda v: float(-(out1 @ v).sum())
    real, alone = volts(.5, .5), volts(1., 0.)
    d = np.sqrt(((np.stack(np.unravel_index(free, (n, n, n)), 1) - n // 2) ** 2).sum(1))
    far = d > n // 2 - 2
    return {"all of the cloud less one": float(short.sum() - 1), "half a unit into each net: volts over those of one unit into the first alone, far out, least and most": [float((real / alone)[far].min()), float((real / alone)[far].max())],
            "at the node itself": float(real[d == 0][0] / alone[d == 0][0]), "sources in place of the second net's feed, largest difference in volts": float(np.abs(stand_in[~edge.ravel()[free]] - volts(0., 1.)).max() / np.abs(volts(0., 1.)).max())}


r["uneven nets, 15 voxels a side"] = {seed: uneven(15, seed) for seed in (1, 2, 3)}
good = all(r["%d contacts" % n]["largest miss from the law, units of what was fed in"] < .01 for n in (20, 30)) and all(abs(x["all of the cloud less one"]) < 1e-9 for x in r["uneven nets, 15 voxels a side"].values())
r["Q755 holds"] = bool(good); r["seconds"] = round(time.time() - start, 1)
json.dump(r, open("nets.json", "w"), indent=1); print(json.dumps(r, indent=1))
