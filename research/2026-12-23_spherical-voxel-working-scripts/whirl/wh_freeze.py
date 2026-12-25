"""Q1745 and Q1746: what every kind of wave that runs on the voxels adds to a bubble's spring and to its inertia, and whether the foam freezes.

Kinds: like light (contacts store by area over gap); plain (a voxel stores by its room); two halves (a filled sea on the hop, second tie r).
Part 1. One bubble of a body-centered foam: spring, drag; with the hand-on rule of section 9WB as seen from the box, and without it.
Part 2. All known kinds at once: twelve like light, four plain, 22.5 or 24 kinds of two halves. How far a bubble strays among still neighbors.
Part 3 (not among the fixed lines). What the other waves add to the cost of sliding. Writes out/freeze.json. All bubbles swaying together: wh_sway.py."""
import json
import os
import time

import numpy as np
import wh_lib as wh

t0 = time.time()
RS = (0.1, 0.3, 1.0, 1.2, 1.4, 3.0)
out = {}


def levels(raw, rs, light=True):
    """light's noise, a plain wave's noise, and the filled seas"""
    e = [0.5 * wh.Light(raw).w.sum() if light else 0.0, 0.5 * wh.Plain(raw).w.sum()]
    return np.array(e + [-0.5 * np.abs(np.linalg.eigvalsh(wh.Halves(raw, r).H)).sum() for r in rs])


def slope(sea, raw, d, how=wh.moved, h=1e-5):
    return (sea.table(how(raw, h * d)) - sea.table(how(raw, -h * d))) / (2 * h) if how is wh.moved else \
        (sea.table(wh.bent(raw, d, h)) - sea.table(wh.bent(raw, d, -h))) / (2 * h)


# ------------------------------------------------------------------ part 1
for m in (3, 4, 5):
    pts, side, raw = wh.good_order(m)
    n = len(pts)
    e0 = levels(raw, RS)
    spring = []
    for way in ((1, 0, 0), (1, 1, 0), (1, 1, 1)):
        d = np.zeros((n, 3))
        d[0] = np.array(way) / np.linalg.norm(way)
        spring.append((levels(wh.moved(raw, 0.02 * d), RS) + levels(wh.moved(raw, -0.02 * d), RS) - 2 * e0) / 0.02 ** 2)
    spring = np.array(spring)
    d = np.zeros((n, 3))
    d[0] = [0.48, 0.6, 0.64]
    g = wh.by_way(raw, d)
    T = wh.hand_on(raw, wh.swept(raw, d)[0])
    drag = [[wh.Light(raw).cost(g)[0, 0]] * 2]
    P = wh.Plain(raw)
    drag.append([P.cost(g, T=[T])[0, 0], P.cost(g)[0, 0]])
    for r in RS:
        H = wh.Halves(raw, r)
        x = slope(H, raw, d)
        drag.append(np.diag(H.cost(H.turn(x, T), H.turn(x))).tolist())
    names = ["light", "plain"] + [f"halves, tie {r}" for r in RS]
    row = {k: dict(level_a_bubble=float(e0[i] / n), spring=float(spring[:, i].mean()), spring_unlike=float(np.ptp(spring[:, i])),
                   drag_handed_on=float(drag[i][0]), drag_not_handed_on=float(drag[i][1])) for i, k in enumerate(names)}
    out[f"{n} bubbles"] = row
    print(f"{n} bubbles, {time.time()-t0:.0f} s")
    for k, v in row.items():
        print(f"   {k:17s} level {v['level_a_bubble']:8.3f}, spring {v['spring']:8.3f}, drag {v['drag_handed_on']:.4f} handed on, {v['drag_not_handed_on']:.4f} not", flush=True)

# ------------------------------------------------------------------ part 2
last = row


def stray(K, M):
    return float(np.sqrt(1.5 / np.sqrt(K * M)) / wh.NEAR) if K > 0 else None


def summed(r, seas, light=12, plain=4, how="drag_handed_on"):
    h = last[f"halves, tie {r}"]
    K = light * last["light"]["spring"] + plain * last["plain"]["spring"] + seas * h["spring"]
    M = light * last["light"]["drag_handed_on"] + plain * last["plain"][how] + seas * h[how]
    return K, M


rows = []
for r in RS:
    for seas in (22.5, 24):
        for how in ("drag_handed_on", "drag_not_handed_on"):
            K, M = summed(r, seas, how=how)
            rows.append(dict(tie=r, seas=seas, how=how, spring=K, drag=M, strays=stray(K, M), sways_at=float(np.sqrt(K / M)) if K > 0 else None))
            print(rows[-1])
alone = stray(last["light"]["spring"], last["light"]["drag_handed_on"])
KL, ML = last["light"]["spring"], last["light"]["drag_handed_on"]
melts = {}
for g in (0.26, 0.29, 0.30):
    KM = (1.5 / (g * wh.NEAR) ** 2) ** 2                                      # a bubble strays by g if spring times drag is this
    M = summed(1.0, 24)[1]
    melts[str(g)] = dict(springs_must_cancel_to=float(KM / M / (12 * KL + 4 * last["plain"]["spring"])), most_kinds_like_light=float(np.sqrt(KM / (KL * ML))))
out["all known kinds"] = dict(rows=rows, light_alone=alone, melts_at=melts)
print("light alone strays by", alone, "; helium-like melting:", json.dumps(melts))
# the tie at which the springs of 24 seas take away those of all the others
rs = np.array(RS[2:])
ks = np.array([last[f"halves, tie {r}"]["spring"] for r in RS[2:]])
need = -(12 * KL + 4 * last["plain"]["spring"]) / 24
out["tie at which the springs cancel"] = float(np.interp(-need, -ks, rs))
print("springs cancel at a tie of", out["tie at which the springs cancel"], flush=True)

# ------------------------------------------------------------------ part 3
S = {"along the cube": np.diag([0.5, -0.5, 0]), "slant": np.array([[0, 0.5, 0], [0.5, 0, 0], [0, 0, 0]]), "swelling": np.eye(3)}
slide = {}
for m in (3, 4, 5):
    pts, side, raw = wh.good_order(m)
    n = len(pts)
    gs = [wh.by_strain(raw, G) for G in S.values()]
    P = wh.Plain(raw)
    row = dict(light=(np.diag(wh.Light(raw).cost(*gs)) / n).tolist(), plain=(np.diag(P.cost(*gs)) / n).tolist())
    for r in RS:
        H = wh.Halves(raw, r)
        row[f"halves, tie {r}"] = (np.diag(H.cost(*[H.turn(slope(H, raw, G, how=wh.bent)) for G in S.values()])) / n).tolist()
    slide[f"{n} bubbles"] = row
    print(f"sliding along, slant, and swelling, {n} bubbles:", {k: np.round(v, 5).tolist() for k, v in row.items()}, f"{time.time()-t0:.0f} s", flush=True)
tot = [12 * row["light"][i] + 4 * row["plain"][i] + 24 * row["halves, tie 1.0"][i] for i in range(2)]
slide["all known kinds, along and slant"] = tot
slide["as large as gravity's own at, Planck lengths"] = [float(np.sqrt(16 * np.pi * t)) for t in tot]
print("all known kinds:", tot, "as large as gravity's own at", slide["as large as gravity's own at, Planck lengths"], "Planck lengths")
out["sliding"] = slide
json.dump(out, open(os.path.join(wh.OUT, "freeze.json"), "w"), indent=1)
print(f"{time.time()-t0:.0f} s")
