"""Q2011, Q2012. A bubble that swells in at a corner of the foam, and one that is split by a wall.

swell   four small walls to the four bubbles that meet at the corner: three free phases, exactly
split   one bubble's middle becomes two at a small distance: light's rest noise of the whole foam
"""
import itertools
import sys
import time

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

import ho_common as h

t0 = time.time()
PAIRS = list(itertools.combinations(range(4), 2))


def corner(p):
    """Costs for a small bubble in the middle of the ball through four bubbles: lines alpha_i / s^2,
    rings beta_ij s, with s the side of the equal-sided block of the same volume. None if the
    middle lies outside the four."""
    c = h.center(p)
    lam = np.linalg.solve(np.vstack([p.T, np.ones(4)]), np.append(c, 1))
    if lam.min() < 0.02:
        return None
    u = p - c
    R = np.linalg.norm(u[0])
    e = u / R
    # the bubble: all x with x . e_i <= 1, a block with four faces; its corners
    v = np.array([np.linalg.solve(e[[j for j in range(4) if j != i]], np.ones(3)) for i in range(4)])
    vol = abs(np.linalg.det(v[1:] - v[0])) / 6
    s1 = (vol * 6 * np.sqrt(2)) ** (1 / 3)                          # its side if it were regular
    area = np.array([h.tri_area(v[[j for j in range(4) if j != i]]) for i in range(4)]) / s1**2
    seam = np.array([np.linalg.norm(v[[k for k in range(4) if k not in ij][0]] - v[[k for k in range(4) if k not in ij][1]])
                     for ij in PAIRS]) / s1
    ring = np.array([h.tri_area(np.array([c, p[i], p[j]])) for i, j in PAIRS])
    return 0.5 * h.G * R / area, seam / ring / h.G


def swell(al, be, s, want=2):
    ec, k = al / s**2, be * s
    n2 = 0.5 * np.sqrt(4 * k.mean() / (2 * ec.mean()))
    N = max(1, min(int(4.5 * np.sqrt(n2)) + 3, int(np.sqrt(900 / ec.min())) + 1))
    ax = np.arange(-N, N + 1)
    n = np.stack(np.meshgrid(ax, ax, ax, indexing="ij"), -1).reshape(-1, 3)
    n = np.column_stack([n, -n.sum(1)])
    keep = abs(n[:, 3]) <= N
    pos = -np.ones(len(n), int)
    pos[keep] = np.arange(keep.sum())
    n = n[keep]
    w = 2 * N + 1
    where = lambda m: pos[((m[:, 0] + N) * w + m[:, 1] + N) * w + m[:, 2] + N]          # noqa: E731
    H = sp.diags(n**2 @ ec + k.sum())
    for (i, j), kk in zip(PAIRS, k):
        m = n.copy()
        m[:, i] += 1
        m[:, j] -= 1
        ok = np.all(abs(m) <= N, axis=1)
        to, fr = where(m[ok]), np.nonzero(ok)[0]
        T = sp.csr_matrix((np.full(len(to), 0.5 * kk), (to, fr)), shape=(len(n),) * 2)
        H = H - T - T.T
    r = np.random.default_rng(3).normal(size=len(n))
    v0 = np.exp(-(n**2).sum(1) / (4 * n2 + 0.3))
    e, v = spla.eigsh(H.tocsr(), k=want, which="SA", v0=v0 / np.linalg.norm(v0) + 0.05 * r / np.linalg.norm(r), tol=1e-8,
                      ncv=min(30, len(n) - 1))
    o = np.argsort(e)
    g = v[:, o[0]]
    cos = []
    for i, j in PAIRS:
        m = n.copy()
        m[:, i] += 1
        m[:, j] -= 1
        ok = np.all(abs(m) <= N, axis=1)
        cos.append((g[where(m[ok])] * g[ok]).sum())
    return e[o[0]], e[o[1]] - e[o[0]], np.mean(cos), 1 - g[np.all(n == 0, axis=1)][0] ** 2


def main():
    out = {}
    reg = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)
    al, be = corner(reg)
    Es, ss = (al.mean() * be.mean() ** 2) ** (1 / 3), (al.mean() / be.mean()) ** (1 / 3)
    print(f"regular corner: alpha {al.mean():.4f}, beta {be.mean():.2f}, E* {Es:.3f}, s* {ss:.4f}")
    print("Q2011  side, level, gap, mean cosine of the six rings, chance of any line")
    rows = []
    for s in (0.01, 0.02, 0.03, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.12, 0.15, 0.2, 0.3, 0.4, 0.5):
        rows.append((s, *swell(al, be, s)))
        print("  " + "  ".join(f"{x:9.4g}" for x in rows[-1]), flush=True)
    r = np.array(rows)
    print(f"  hump {r[:, 1].max():.2f} beats; mean cosine one half at a side of {np.interp(0.5, r[:, 3], r[:, 0]):.4f}")
    out["regular"] = rows

    humps = []
    for seed in (1, 2):
        pts, side = h.fn.throw(200, seed)
        net = h.foam(pts, side)
        pick = np.random.default_rng(seed).permutation(net["nt"])
        got = 0
        for i in pick:
            c = corner(net["x"][i])
            if c is None:
                continue
            a, b = c
            sc = (a.mean() / b.mean()) ** (1 / 3)
            lev = [swell(a, b, x * sc, 2) for x in (0.65, 0.8, 0.95, 1.15)]
            humps.append((max(z[0] for z in lev), min(z[1] for z in lev)))
            got += 1
            if got == 20:
                break
    hh = np.array(humps)
    print(f"corners of random foams that lie inside their own four: {len(hh)}; hump at 5, 50, 95 of 100: "
          f"{np.quantile(hh[:, 0], [.05, .5, .95]).round(1)}; between 12 and 45: {np.mean((hh[:, 0] > 12) & (hh[:, 0] < 45)):.2f}; "
          f"least gap {hh[:, 1].min():.2f}; {time.time() - t0:.0f} s", flush=True)
    out["random"] = humps

    print("\nQ2012  distance of the two middles, light's rest noise less that before the split (beats)")
    for seed in (1, 2, 3):
        pts, side = h.fn.throw(60, 50 + seed)
        base = h.modes(h.foam(pts, side))[0].sum() / 2
        rng = np.random.default_rng(seed)
        e = rng.normal(size=3)
        e /= np.linalg.norm(e)
        row = []
        for d in (3e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3):
            two = np.vstack([pts, pts[0] + 0.5 * d * e])
            two[0] = pts[0] - 0.5 * d * e
            net = h.foam(two, side)
            w, u, ec, k = h.modes(net)
            row.append((d, w.sum() / 2 - base))
        a = np.array(row)
        pw = np.log(a[1, 1] / a[0, 1]) / np.log(a[1, 0] / a[0, 0])
        c1 = np.polyfit(a[:4, 0] ** -0.5, a[:4, 1], 1)
        print(f"  foam {seed}: " + "  ".join(f"{d:g}: {x:.1f}" for d, x in row) + f"   power {pw:.3f}, "
              f"{c1[0]:.2f} beats times d^-1/2 plus {c1[1]:.1f}", flush=True)
        out.setdefault("split", []).append(dict(rows=row, power=pw, fit=c1))
    # whole lines in one such ring: grip k = c / d, lines at a fixed cost
    print("  one ring of the split with whole lines, over a plain spring: ", end="")
    for d in (1e-3, 1e-2, 1e-1):
        ec, k = 2 * 0.5 * h.G / 0.2, 2 * 0.7 / (h.G * d)
        print(f"{d:g}: {h.lowest(ec, k) / (0.5 * np.sqrt(2 * ec * k)):.4f}", end="  ")
    print(f"\n{time.time() - t0:.0f} s")
    h.save("ho_added.json", out)


if __name__ == "__main__":
    main()
