"""Q1721 to Q1723: one swap of neighbors at a time.

Foams of 64 bubbles whose middles go straight ways at random. The first change of neighbors on the way is found by halving, to 1e-10 of the way or closer.
Just before it and just after it: the area of the wall that goes, the levels of the electron on the bubbles and on the four-port voxels with the
bare hop and with the second tie, what the filled levels add up to, how much of a long wave the best fixed rule misplaces when two four-port
voxels become three or three two, and light's level that sits on the closing wall. Writes out/swap.json."""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mv_net as mv                                                                                           # noqa: E402
import numpy as np                                                                                            # noqa: E402

E2 = 4 * np.pi / 137.036                                                     # one line's square, in units of Planck's constant times c


def whole(EJ, EC, top=60):
    """lowest level of one contact whose lines come whole: EC n^2/2 + EJ (1 - cos)"""
    n = np.arange(-top, top + 1)
    H = np.diag(0.5 * EC * n ** 2 + EJ) - 0.5 * EJ * (np.eye(2 * top + 1, k=1) + np.eye(2 * top + 1, k=-1))
    return float(np.linalg.eigvalsh(H)[0])


def blocks_of(raw):
    """the four-port voxels, each by its four bubbles"""
    return sorted(tuple(sorted(t)) for t in raw["t"].tolist())


def misplaced(raw0, raw1):
    """the voxels that differ on the two sides, their rooms and middles; the best fixed rule's miss, over (k s)^2 and over what was there"""
    from collections import Counter
    c0, c1 = Counter(blocks_of(raw0)), Counter(blocks_of(raw1))
    d0, d1 = c0 - c1, c1 - c0
    side = raw0["side"]

    def pick(raw, d):
        got = []
        for k, t in enumerate(raw["t"].tolist()):
            if tuple(sorted(t)) in d:
                got.append(k)
        return got
    p0, p1 = pick(raw0, d0), pick(raw1, d1)
    if {len(p0), len(p1)} != {2, 3}:
        return None
    m0 = np.array([raw0["x"][k].mean(0) for k in p0])
    m1 = np.array([raw1["x"][k].mean(0) for k in p1])
    v0, v1 = raw0["vol"][p0], raw1["vol"][p1]
    for m in (m0, m1):                                                       # bring all to the image next to the first
        m -= side * np.rint((m - m0[0]) / side)
    V = v0.sum()
    if abs(v1.sum() / V - 1) > 1e-5:
        return None
    c = (v0[:, None] * m0).sum(0) / V
    B0, B1 = np.sqrt(v0)[:, None] * (m0 - c), np.sqrt(v1)[:, None] * (m1 - c)
    nuc = np.linalg.svd(B1 @ B0.T, compute_uv=False).sum()
    miss = ((B0 ** 2).sum() + (B1 ** 2).sum() - 2 * nuc) / (3 * V)
    three = B0 if len(p0) == 3 else B1
    e = np.sqrt(v0 if len(p0) == 3 else v1)
    e = e / np.linalg.norm(e)
    q = np.linalg.svd(np.eye(3) - np.outer(e, e))[0][:, :2]                  # the two uneven patterns on three voxels
    lost = np.linalg.eigvalsh(q.T @ three @ three.T @ q)[0] / (3 * V)        # three into two: one of them has no place
    return dict(two_to_three=len(p0) == 2, room=float(V), misplaced=float(miss), lost_at_least=float(lost))


def first_swap(pts, side, way, s0, step=0.004):
    """the next change of neighbors after s0 on the way pts + s way"""
    def state(s):
        raw = mv.settle(pts + s * way, side)
        return raw, set(mv.names(raw, pts + s * way))
    raw, old = state(s0)
    lo, hi = s0, s0
    while True:
        hi = lo + step
        _, now = state(hi)
        if now != old:
            break
        lo = hi
    for _ in range(40):
        mid = (lo + hi) / 2
        try:
            _, now = state(mid)
        except AssertionError:                                               # so near that rounding cuts two images of one place unlike
            break
        if now == old:
            lo = mid
        else:
            hi = mid
        if hi - lo < 1e-12:
            break
    return lo, hi, old, state(hi)[1]


if __name__ == "__main__":
    t0 = time.time()
    rows = []
    for seed in range(12):
        rng = np.random.default_rng(50 + seed)
        pts, side = mv.throw(64, 200 + seed)
        way = rng.standard_normal((64, 3))
        way /= np.linalg.norm(way, axis=1)[:, None]
        s = 0.01
        for _ in range(3):
            lo, hi, old, new = first_swap(pts, side, way, s)
            s = hi + 2e-4
            gone, came = old - new, new - old
            if len(gone) + len(came) != 1 or hi - lo > 1e-10:
                continue
            row = dict(seed=seed, at=hi, closes=len(gone) == 1)
            sgn = 1 if row["closes"] else -1                                 # the side on which the wall exists
            name = list(gone or came)[0]
            star = (lo + hi) / 2
            near = {}
            for side_, d in (("with", 1e-8), ("without", -1e-8)):
                p = pts + (star - sgn * d) * way
                raw = mv.settle(p, side)
                near[side_] = raw
            fo = {k: mv.on(r, "foam") for k, r in near.items()}
            po = {k: mv.on(r, "ports") for k, r in near.items()}
            row["bubbles"] = [fo["with"]["N"], fo["without"]["N"]]
            row["voxels"] = [po["with"]["N"], po["without"]["N"]]
            row["contacts"] = [near["with"]["ne"], near["without"]["ne"]]
            h = {k: mv.half(fo[k]) for k in fo}
            t = {k: mv.two(fo[k]) for k in fo}
            row["bubble_jump_bare"] = float(abs(h["with"] - h["without"]).max())
            row["bubble_jump_tied"] = float(abs(t["with"] - t["without"]).max())
            row["bubble_sea_jump"] = [float(abs(np.abs(h["with"]).sum() - np.abs(h["without"]).sum())), float(abs(t["with"].sum() - t["without"].sum()))]
            h = {k: mv.half(po[k]) for k in po}
            t = {k: np.sort(mv.two(po[k], s=po["with"]["s"])) for k in po}
            row["port_sea_jump_bare"] = float(-np.abs(h["without"]).sum() + np.abs(h["with"]).sum())  # E(without) - E(with)
            row["port_low_jump_bare"] = float(abs(np.sort(abs(h["with"]))[:60] - np.sort(abs(h["without"]))[:60]).max())
            m = 2 * min(po["with"]["N"], po["without"]["N"]) - 2                 # all but those that run away as the gap closes
            row["port_jump_tied"] = float(abs(t["with"][:m] - t["without"][:m]).max())
            row["port_jump_tied_low"] = float(abs(t["with"][:m // 2] - t["without"][:m // 2]).max())
            row["port_sea_tied"] = [float(-t["with"].sum()), float(-t["without"].sum())]
            row["port_top_tied"] = [float(t["with"][-1]), float(t["without"][-1])]
            row["share"] = misplaced(near["with"], near["without"])
            # the wall that goes: area, and light's level on it, on the way in
            ds = np.array([1e-5, 3e-5, 1e-4, 3e-4, 1e-3])
            area, level, local = [], [], []
            for d in ds:
                p = pts + (star - sgn * d) * way
                raw = mv.settle(p, side)
                nm = mv.names(raw, p)
                if name not in nm:
                    break
                k = nm[name]
                C, K, R = mv.light_parts(raw)
                area.append(raw["dual_area"][k])
                w, u, vh = mv.noise(raw, vectors=True)
                R2 = abs(R).tocsr()
                Kk = float(np.asarray(R2.T @ K).ravel()[k]) if R.shape[0] == len(K) else float((abs(R) @ K)[k])
                sit = (u ** 2 if u.shape[0] == raw["ne"] else (vh.T) ** 2)[k]
                level.append(float(w[np.argmax(sit)]))
                local.append(float(np.sqrt(Kk / C[k])))
            if len(area) == len(ds):
                row["area_power"] = float(np.polyfit(np.log(ds), np.log(area), 1)[0])
                width = np.sqrt(np.array(area) * 4 / np.sqrt(3))
                row["width"] = width.tolist()
                row["level"] = level
                row["local"] = local
                row["level_power"] = float(np.polyfit(np.log(width), np.log(level), 1)[0])
            rows.append(row)
        print(seed, len(rows), f"{time.time()-t0:.0f} s", flush=True)
    good = [r for r in rows if "area_power" in r]
    sh = [r["share"] for r in rows if r["share"]]
    out = dict(rows=rows, summary=dict(
        swaps=len(rows), closing=sum(r["closes"] for r in rows),
        area_power=[min(r["area_power"] for r in good), max(r["area_power"] for r in good)],
        bubble_jump=[max(r["bubble_jump_bare"] for r in rows), max(r["bubble_jump_tied"] for r in rows)],
        bubble_sea_jump=[max(r["bubble_sea_jump"][k] for r in rows) for k in (0, 1)],
        port_sea_jump_bare=[min(abs(r["port_sea_jump_bare"]) for r in rows), float(np.median([abs(r["port_sea_jump_bare"]) for r in rows])),
                            max(abs(r["port_sea_jump_bare"]) for r in rows)],
        port_low_jump_bare=[float(np.median([r["port_low_jump_bare"] for r in rows])), max(r["port_low_jump_bare"] for r in rows)],
        port_jump_tied=[max(r["port_jump_tied"] for r in rows), max(r["port_jump_tied_low"] for r in rows)],
        misplaced=[min(s["misplaced"] for s in sh), float(np.mean([s["misplaced"] for s in sh])), max(s["misplaced"] for s in sh)],
        lost=[min(s["lost_at_least"] for s in sh), float(np.mean([s["lost_at_least"] for s in sh])), max(s["lost_at_least"] for s in sh)],
        level_power=[min(r["level_power"] for r in good), max(r["level_power"] for r in good)],
        level_over_local=[float(min(r["level"][k] / r["local"][k] for r in good for k in range(5))),
                          float(max(r["level"][k] / r["local"][k] for r in good for k in range(5)))]))
    print(json.dumps(out["summary"], indent=1))
    json.dump(out, open(os.path.join(mv.OUT, "swap.json"), "w"), indent=1)
