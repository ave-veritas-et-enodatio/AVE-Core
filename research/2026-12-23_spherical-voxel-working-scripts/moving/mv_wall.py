"""Q1723, second half: the noise of light on one wall that closes, when lines come whole.

For each closing wall of mv_swap.py the wall is followed back from the moment it goes, up to 0.3 of the spacing of way. Its own store C and the
spring K of the lines around it give the level sqrt(K/C) and half of it as noise. With whole lines the same store and spring are those of a small
contact in the Coulomb blockade: EC n^2/2 + EJ (1 - cos), EC = e^2/C, EJ = K/e^2, e^2 = 4 pi/137. Writes out/wall.json."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mv_net as mv                                                                                           # noqa: E402
import mv_swap as ms                                                                                          # noqa: E402
import numpy as np                                                                                            # noqa: E402

rows = json.load(open(os.path.join(mv.OUT, "swap.json")))["rows"]
got = []
for r in rows:
    seed = r["seed"]
    rng = np.random.default_rng(50 + seed)
    pts, side = mv.throw(64, 200 + seed)
    way = rng.standard_normal((64, 3))
    way /= np.linalg.norm(way, axis=1)[:, None]
    sgn = 1 if r["closes"] else -1
    # the wall's name, from just inside
    p = pts + (r["at"] - sgn * 1e-6) * way
    q = pts + (r["at"] + sgn * 1e-6) * way
    name = list(set(mv.names(mv.settle(p, side), p)) - set(mv.names(mv.settle(q, side), q)))
    if len(name) != 1:
        continue
    line = []
    for d in np.geomspace(1e-5, 0.3, 48):
        p = pts + (r["at"] - sgn * d) * way
        raw = mv.settle(p, side)
        nm = mv.names(raw, p)
        if name[0] not in nm:
            break
        k = nm[name[0]]
        C, K, R = mv.light_parts(raw)
        Kk = float((abs(R).T @ K)[k]) if R.shape[0] == len(K) else float((abs(R) @ K)[k])
        width = float(np.sqrt(raw["dual_area"][k] * 4 / np.sqrt(3)))
        if line and width < line[-1]["width"]:                               # another swap has begun to eat into it
            break
        EJ, EC = Kk / ms.E2, ms.E2 / C[k]
        line.append(dict(way=float(d), width=width, plain=float(0.5 * np.sqrt(Kk / C[k])), whole=ms.whole(EJ, EC), EJ_over_EC=EJ / EC))
    got.append(dict(seed=seed, line=line))
tops = []
for g in got:
    w = [x["width"] for x in g["line"]]
    e = [x["whole"] for x in g["line"]]
    k = int(np.argmax(e))
    g["hump"] = dict(width=w[k], height=e[k], inside=0 < k < len(w) - 1, first=e[0], first_width=w[0], plain_at_first=g["line"][0]["plain"],
                     wide=[w[-1], e[-1]])
    tops.append(g["hump"])
ins = [t for t in tops if t["inside"]]
# the plain law through all walls: noise = c / sqrt(width) at small width; the hump of the mean wall, finely
cs = [g["line"][0]["plain"] * np.sqrt(g["line"][0]["width"]) for g in got]
kc = [[g["line"][0]["EJ_over_EC"] / g["line"][0]["width"] ** 3] for g in got]
fine = []
for g in got:
    x = g["line"][9]                                                         # at width small: K = a w, C = b w^2
    w = x["width"]
    om2 = (2 * x["plain"]) ** 2
    KC = x["EJ_over_EC"] * ms.E2 ** 2
    K, C = np.sqrt(om2 * KC), np.sqrt(KC / om2)
    a, b = K / w, C / w ** 2
    ww = np.geomspace(0.005, 0.8, 120)
    ee = np.array([ms.whole(a * v / ms.E2, ms.E2 / (b * v * v)) for v in ww])
    k = int(np.argmax(ee))
    fine.append((float(ww[k]), float(ee[k])))
fine = np.array(fine)
out = dict(walls=got, summary=dict(
    walls=len(got), humps_seen_inside=len(ins),
    height=[min(t["height"] for t in ins), float(np.median([t["height"] for t in ins])), max(t["height"] for t in ins)],
    width=[min(t["width"] for t in ins), float(np.median([t["width"] for t in ins])), max(t["width"] for t in ins)],
    whole_at_nearly_closed=[max(t["first"] for t in tops), max(t["first_width"] for t in tops), max(t["plain_at_first"] for t in tops)],
    by_law_of_small_walls=dict(width=[float(fine[:, 0].min()), float(np.median(fine[:, 0])), float(fine[:, 0].max())],
                               height=[float(fine[:, 1].min()), float(np.median(fine[:, 1])), float(fine[:, 1].max())]),
    plain_times_root_width=[float(min(cs)), float(np.median(cs)), float(max(cs))]))
print(json.dumps(out["summary"], indent=1))
json.dump(out, open(os.path.join(mv.OUT, "wall.json"), "w"), indent=1)
