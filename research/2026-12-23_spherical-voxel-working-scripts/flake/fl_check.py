"""Second working of the flake's numbers by other ways. Writes check.json here.
1. The corners of six flakes of 12 steps among surroundings without order, from all levels worked at once, and with a window half as soft again. 2. The charge at the tip of a cone, by counting voxels and gaps one by one. 3. How sure the two powers are, by drawing the draws again. 4. The strong push followed up in first order only.
Usage: fl_check.py"""
import json, math, multiprocessing, os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import fl_flake as F, fl_pairs as P

HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda name: json.load(open(os.path.join(HERE, name)))


def again(job):
    where, seed = job; stored = next(x for x in read("%s_12_24.json" % where)["each"] if x["draw"] == seed); (H1, H0), fixed, place, c, turn, box = F.matrices(where, 12, 1000 * seed + stored["draws passed over"]); full = []
    for H in (H1, H0): e, u = np.linalg.eigh(H.toarray()); full.append((abs(u[:, e < 0]) ** 2).sum(1))
    d = full[1] - full[0]; window = lambda soft: (lambda w: np.where(w.sum(1)[:, None] > 1e-3, w / np.maximum(w.sum(1), 1e-3)[:, None], 0))(F.th.weights(place, c, turn, 12, soft))
    return {"where": where, "draw": seed, "against the stored charges": float(abs(d @ window(.8) - np.array(stored["charges"])).max()), "charges": stored["charges"], "charges with a window half as soft again": (d @ window(1.2)).tolist()}


def cones(n=9):
    """Flakes round one gap, with m alike sectors, m from 3 to 9. In each sector a gap stands at (i, j) with i from 1 and j from 0, i + j at most n, and the voxels a third of the way in. Every voxel's own +1 is counted once and every gap's two units. Each corner turns by a sixth and holds a third short of nothing, as on the flat layer."""
    out = {}
    for m in range(3, 10):
        gaps = 1 + m * sum(1 for i in range(1, n + 1) for j in range(n) if i + j <= n)
        voxels = m * sum(1 for i in range(n + 1) for j in range(n + 1) for f in (1 / 3, 2 / 3) if i + j + 2 * f <= n + 1 / 3 + 1e-9)      # voxels of the sector between two rows of gaps that meet at sixty degrees, out to a third of a row past the edge
        total = voxels - 2 * gaps; tip = total + m / 3; rule = 2 * (6 - m) / 3; out[m] = {"voxels": voxels, "gaps": gaps, "total": total, "left for the tip": tip, "off the rule": abs((tip - rule) - round(tip - rule))}
    return out


def powers(rounds=4000):
    r = np.random.default_rng(5); out = {}
    for where in ("outside", "everywhere"):
        sets = [(n, np.array([x["off a third"] for x in read("%s_%d_%d.json" % (where, n, d))["each"]])) for n, d in ((12, 24), (24, 24), (48, 16))]; slope = lambda v: float(np.polyfit(np.log([n for n, _ in v]), np.log([math.sqrt((o ** 2).mean()) for _, o in v]), 1)[0])
        many = [slope([(n, o[r.integers(0, len(o), len(o))]) for n, o in sets]) for _ in range(rounds)]; out[where] = {"root mean square miss": {n: math.sqrt((o ** 2).mean()) for n, o in sets}, "largest": {n: float(abs(o).max()) for n, o in sets}, "power": slope(sets), "spread of the power": float(np.std(many))}
    return out


def first_order(l=5e-28):
    up = 1.973269804e-7 / l; b = lambda k: (33 - 2 * k) / 12 / math.pi; one = 1 / .118 + 2 * b(5) * math.log(172.6e9 / 91.1876e9) + 2 * b(6) * math.log(up / 172.6e9); return {"strength at the voxel's scale": 1 / one, "one per cent moves the proton's weight by": .01 * one / (2 * b(3))}


if __name__ == "__main__":
    with multiprocessing.Pool(4) as p: a = p.map(again, [(w, s) for w in ("outside", "everywhere") for s in (1, 2, 3)], 1)
    r = {"corners again": a, "cones": cones(), "powers": powers(), "the strong push in first order": first_order()}; json.dump(r, open(os.path.join(HERE, "check.json"), "w"), indent=1); print(json.dumps(r, indent=1)[:6000])
