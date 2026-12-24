"""The scalar wave held on the surface against the electron's top speed, on films made for several shares; and how light's speed changes with wave number on the matched film.
Usage: sp_shape.py shape <net> <share> <grid> | roll <grid> <near>"""
import sys, json, math, itertools, numpy as np, scipy.linalg as la
sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/film" if "/" in __file__ else "../film")
from fm_tests import Film, currents, head, PI
from scipy.sparse.linalg import eigsh
import scipy.sparse as sp
def shape(net, share, n):
    s = Film(net, float(share), n); f = s.f; q = sp.diags(1 / np.sqrt(f.mass)); rows = []; e0 = f.levels(np.zeros(3), 2)[0]
    for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
        d = np.array(d) / np.linalg.norm(d); v = []
        for kr in (.05, .1): k = kr / s.R * d; e = float(np.sort(eigsh((q @ s.flat(k) @ q).tocsc(), 2, sigma=-1e-3, return_eigenvectors=False))[0]); v.append((math.sqrt(e) * s.R / kr, math.sqrt(f.levels(k, 2)[0] - e0) * s.R / kr))
        rows.append(dict(scalar=(4 * v[0][0] - v[1][0]) / 3, electron=(4 * v[0][1] - v[1][1]) / 3, at_a_tenth=v[1]))
    return dict(head(s, net, n), rows=rows, ratio=[r["scalar"] / r["electron"] for r in rows])
def roll(n, near):
    """Light's two rates at several wave numbers: electric part on the surface, magnetic part threading everything."""
    s = Film("four", .5, n); f = s.f; pred = math.sqrt(1.5 * s.V / s.area / s.R); out = []; nr = 12
    for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
        for kr in (.1, .2, .3, .4, .6):
            k = kr / s.R * np.array(d) / np.linalg.norm(d); J, xc = currents(s, k, near); q = np.array(list(itertools.product(range(-nr, nr + 1), repeat=3))) @ s.B + k; l = np.linalg.norm(q, axis=1); rim = nr * 2 * PI / np.linalg.norm(s.A, axis=1).max(); res = []; E = 0; prev = 0
            for cap in (rim / 2, rim):
                Q = q[(l < cap) & (l >= prev)]
                for z in np.array_split(Q, max(1, len(Q) // 400)): P = np.exp(-1j * z @ xc.T) * f.A; h = np.einsum("gt,tiw->giw", P, J); E = E + np.einsum("giw,gix,g->wx", h.conj(), h, 1 / (z ** 2).sum(1)) / s.V
                prev = cap; res.append(E.copy())
            w = np.sort(1 / np.sqrt(np.clip(la.eigvalsh(2 * res[1] - res[0]), 1e-12, None)))[:2] * math.sqrt(s.R) / kr / pred; out.append(dict(direction=d, kR=kr, speeds=w.tolist()))
    return dict(head(s, "four", n), near=near, rows=out)
if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[(float(x) if "." in x else int(x)) if x.lstrip("-")[0].isdigit() else x for x in a[1:]]); json.dump(r, open("_".join(a) + ".json", "w"), indent=1); print("_".join(a), "points", r["points"]); print(json.dumps(r.get("ratio") or [(x["direction"], x["kR"], [round(y, 5) for y in x["speeds"]]) for x in r["rows"]])); print([(round(x["scalar"], 4), round(x["electron"], 4)) for x in r["rows"]] if "ratio" in r else "")
