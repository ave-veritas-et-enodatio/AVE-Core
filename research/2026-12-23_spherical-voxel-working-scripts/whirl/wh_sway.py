"""Added after Q1746, with no line on it: does a foam in good order hold its pattern once all the known waves run on it?

wh_freeze.py moves one bubble among neighbors that lie still. Here all bubbles sway, wave by wave, in body-centered foams of 16 and of 54. For
each wave and each kind: the spring and the drag of the three ways to sway. Then all known kinds are added up, for several strengths of the tie.
A spring under nought says that the pattern runs away by itself.
Part 2. The levels of foams as they fell against the foam in good order, for the same sum of kinds. Writes out/sway.json."""
import itertools
import json
import os
import time

import wh_lib as wh
import mv_net as mv
import mv_swap as ms
import numpy as np

t0 = time.time()
RS = (0.3, 0.5, 0.6, 0.7, 1.0)
H0 = 0.01
out = {}


def levels(raw):
    e = [0.5 * wh.Light(raw).w.sum(), 0.5 * wh.Plain(raw).w.sum()]
    return np.array(e + [-0.5 * np.abs(np.linalg.eigvalsh(wh.Halves(raw, r).H)).sum() for r in RS])


def slope(sea, raw, d, h=1e-5):
    return (sea.table(wh.moved(raw, h * d)) - sea.table(wh.moved(raw, -h * d))) / (2 * h)


def waves(pts, side, m):
    """each wave of the box once, with its opposite; how many of the two there are"""
    rel, seen, ks = pts - pts[0], [], []
    for q in itertools.product(range(-m, m + 1), repeat=3):
        k = 2 * np.pi / side * np.array(q)
        ph = np.exp(1j * rel @ k)
        if abs(ph - 1).max() > 1e-6 and all(min(abs(ph - s).max(), abs(ph.conj() - s).max()) > 1e-6 for s in seen):
            seen.append(ph)
            ks.append(k)
    return [(k, ph, 2 if abs(ph.imag).max() > 1e-6 else 1) for k, ph in zip(ks, seen)]


# ------------------------------------------------------------------ part 1
for m in (2, 3):
    pts, side, raw = wh.good_order(m)
    n = len(pts)
    L, P, seas = wh.Light(raw), wh.Plain(raw), [wh.Halves(raw, r) for r in RS]
    e0 = levels(raw)
    Ks, Ms, count, where = [], [], [], []
    for k, ph, weight in waves(pts, side, m):
        K, M = np.zeros((len(e0), 3, 3)), np.zeros((len(e0), 3, 3))
        for f in ([ph.real, ph.imag] if weight == 2 else [ph.real]):
            ds = [np.outer(f, np.eye(3)[c]) for c in range(3)]
            E = {}
            for a in range(3):
                for b in range(a, 3):
                    d = ds[a] + ds[b] if a != b else ds[a]
                    E[a, b] = (levels(wh.moved(raw, H0 * d)) + levels(wh.moved(raw, -H0 * d)) - 2 * e0) / H0 ** 2
            for a in range(3):
                K[:, a, a] += E[a, a]
                for b in range(a + 1, 3):
                    c = (E[a, b] - E[a, a] - E[b, b]) / 2
                    K[:, a, b] += c
                    K[:, b, a] += c
            gs = [wh.by_way(raw, d) for d in ds]
            Ts = [wh.hand_on(raw, wh.swept(raw, d)[0]) for d in ds]
            M[0] += L.cost(*gs)
            M[1] += P.cost(*gs, T=Ts)
            for i, H in enumerate(seas):
                M[2 + i] += H.cost(*[H.turn(slope(H, raw, d), T) for d, T in zip(ds, Ts)])
        Ks.append(K / n)
        Ms.append(M / n)
        count.append(weight)
        where.append(k)
    assert sum(count) == n - 1
    Ks, Ms, count = np.array(Ks), np.array(Ms), np.array(count)

    def whole(num):
        """number of each kind -> how far a bubble strays, the softest spring over all waves and what it belongs to"""
        K, M = np.tensordot(Ks, num, (1, 0)), np.tensordot(Ms, num, (1, 0))
        u2, soft = 0.0, (np.inf, None, None)
        for kk, mm, c, k in zip(K, M, count, where):
            w, v = np.linalg.eigh(mm)
            half = v @ np.diag(w ** -0.5) @ v.T
            o2, q = np.linalg.eigh(half @ kk @ half)
            s, sv = np.linalg.eigh(kk)
            if s[0] < soft[0]:
                along = abs(sv[:, 0] @ k) / np.linalg.norm(k)
                soft = (s[0], (k * side / 2 / np.pi).round().astype(int).tolist(), float(along))
            u2 = u2 + c * 0.5 * np.trace(half @ q @ np.diag(o2 ** -0.5) @ q.T @ half) if o2[0] > 0 and u2 is not None else None
        return None if u2 is None else float(np.sqrt(u2 / n) / wh.NEAR), float(soft[0]), soft[1], soft[2]

    row = {}
    num = np.zeros(len(e0))
    num[0] = 1
    row["light alone"] = whole(num)
    for i, r in enumerate(RS):
        for s in (22.5, 24):
            num = np.zeros(len(e0))
            num[[0, 1, 2 + i]] = 12, 4, s
            row[f"tie {r}, {s} seas"] = whole(num)
    out[f"{n} bubbles"] = {k: dict(strays=v[0], softest_spring=v[1], of_wave=v[2], along_it=v[3]) for k, v in row.items()}
    print(f"{n} bubbles, {time.time()-t0:.0f} s; strays (None: some wave runs away), softest spring, its wave in steps of the box, share of the sway along it")
    for k, v in row.items():
        print(f"   {k:20s}", v, flush=True)

# ------------------------------------------------------------------ part 2
_, _, raw = wh.good_order(4)
good = levels(raw) / raw["n"]


def small_walls(raw):
    """what whole lines take off light's noise on walls under 0.2 wide, as in moving/mv_noise.py"""
    C, K, R = mv.light_parts(raw)
    R = R if R.shape[1] == len(C) else R.T
    around = np.asarray(abs(R).T @ K).ravel()
    width = np.sqrt(raw["dual_area"] * 4 / np.sqrt(3))
    return sum(ms.whole(around[k] / ms.E2, ms.E2 / C[k], 30) - 0.5 * np.sqrt(around[k] / C[k]) for k in np.nonzero(width < 0.2)[0])


fell = []
for seed in range(8):
    p, side = mv.throw(125, 400 + seed)
    raw = mv.settle(p, side)
    e = levels(raw)
    e[0] += small_walls(raw)
    fell.append(e / 125)
fell = np.array(fell)
tab = {}
print("levels a bubble, in beats: good order, as they fell (mean of 8), and what all known kinds together gain by falling into good order")
for i, r in enumerate(RS):
    for s in (22.5, 24):
        num = np.zeros(len(good))
        num[[0, 1, 2 + i]] = 12, 4, s
        g, f = good @ num, fell @ num
        tab[f"tie {r}, {s} seas"] = dict(good_order=float(g), as_they_fell=float(f.mean()), spread=float(f.std()), order_gains=float((f - g).mean()))
        print(f"   tie {r}, {s} seas: {g:8.2f} {f.mean():8.2f} +- {f.std():.2f}, order gains {(f-g).mean():7.2f}")
out["levels"] = dict(kinds=["light", "plain"] + [f"halves, tie {r}" for r in RS], good_order=good.tolist(), as_they_fell=fell.mean(0).tolist(), summed=tab)
json.dump(out, open(os.path.join(wh.OUT, "sway.json"), "w"), indent=1)
print(f"{time.time()-t0:.0f} s")
