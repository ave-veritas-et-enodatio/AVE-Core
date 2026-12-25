"""Q1425, Q1429 and the last clause of Q1426: one new voxel that swells in.

The cut of a box into voxels is made with a size put on each corner (the ball round a corner may be larger or smaller; middles become the points
from which the tangents to the four balls are alike, and areas, gaps and directions stay at right angles). A new corner is put at the middle of
one voxel's ball with so small a size that it shows nowhere, and its size is raised until it is like all others.
  read with four-port voxels: at first the voxel falls into four with no gap between them, then neighbors change (two voxels into three or back)
  read as a foam: a bubble comes up from nothing where four others meet
For each change of neighbors the levels are worked just before and just after it, closer and closer. Writes out/new.json."""
import itertools
import json
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np                                                                                            # noqa: E402
from scipy.spatial import ConvexHull                                                                          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402

FACES = [(1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)]                  # face f is the one across from corner f


def cut(pts, size, side):
    """the voxels (four corners each, first corner in the box) and their places"""
    n = len(pts)
    img, tag, shf = [], [], []
    for s in itertools.product((-1, 0, 1), repeat=3):
        img.append(pts + side * np.array(s)), tag.append(np.arange(n)), shf.append(np.tile(s, (n, 1)))
    img, tag, shf = np.vstack(img), np.concatenate(tag), np.vstack(shf)
    keep = np.all((img > -3.0) & (img < side + 3.0), axis=1)
    img, tag, shf = img[keep], tag[keep], shf[keep]
    mid = img - side / 2
    hull = ConvexHull(np.column_stack([mid, (mid ** 2).sum(1) - size[tag]]))
    simp = hull.simplices[hull.equations[:, 3] < -1e-12]
    simp = np.take_along_axis(simp, np.argsort(tag[simp], axis=1), axis=1)
    simp = simp[np.all(shf[simp[:, 0]] == 0, axis=1)]
    return tag[simp], shf[simp], img[simp]


def names(t, s):
    return {tuple(t[i]) + tuple((s[i, 1:] - s[i, :1]).ravel()) for i in range(len(t))}


def nets(pts, size, side):
    """the same cut read both ways, in the form that cl_net's rules take"""
    t, s, x = cut(pts, size, side)
    a = x[:, 1:] - x[:, :1]
    w = size[t]
    vol = np.abs(np.linalg.det(a)) / 6
    cen = np.linalg.solve(a, 0.5 * ((a * a).sum(2) - (w[:, 1:] - w[:, :1]))[..., None])[..., 0] + x[:, 0]
    assert abs(vol.sum() / side ** 3 - 1) < 1e-9, "the cut does not fill the box"
    seen, rows = {}, []
    bub = {}
    for i in range(len(t)):
        for f in FACES:
            far = ({0, 1, 2, 3} - set(f)).pop()
            p = x[i, list(f)]
            nrm = np.cross(p[1] - p[0], p[2] - p[0])
            two = np.linalg.norm(nrm)
            nrm = nrm / two
            nrm = nrm if (x[i, far] - p[0]) @ nrm < 0 else -nrm                        # out of the voxel
            h = (p[0] - cen[i]) @ nrm                                                 # from the middle out to the face
            key = tuple(t[i, list(f)]) + tuple((s[i, list(f)[1:]] - s[i, f[0]]).ravel())
            if key in seen:
                j, hj, nj = seen.pop(key)
                rows.append((j, i, two / 2, nj, h + hj))
            else:
                seen[key] = (i, h, nrm)
            foot = cen[i] + h * nrm
            for u, v in itertools.combinations(range(3), 2):
                q = 3 - u - v
                e = p[v] - p[u]
                L = np.linalg.norm(e)
                e = e / L
                inw = (p[q] - p[u]) - ((p[q] - p[u]) @ e) * e
                inw /= np.linalg.norm(inw)
                d = (foot - p[u]) @ inw
                fu, fv = f[u], f[v]
                k = (t[i, fu], t[i, fv]) + tuple(s[i, fv] - s[i, fu])
                bub.setdefault(k, [0.0, e, L])
                bub[k][0] += 0.5 * d * h
    assert not seen
    ports = dict(kind="ports", N=len(t), a=np.array([r[0] for r in rows]), b=np.array([r[1] for r in rows]), area=np.array([r[2] for r in rows]),
                 dir=np.array([r[3] for r in rows]), gap=np.array([r[4] for r in rows]), room=vol, side=side)
    k = list(bub)
    ea, eb = np.array([q[0] for q in k]), np.array([q[1] for q in k])
    area, dirn, L = np.array([bub[q][0] for q in k]), np.array([bub[q][1] for q in k]), np.array([bub[q][2] for q in k])
    room = np.zeros(len(pts))
    np.add.at(room, ea, area * (L ** 2 + size[ea] - size[eb]) / (6 * L))
    np.add.at(room, eb, area * (L ** 2 + size[eb] - size[ea]) / (6 * L))
    shown = np.zeros(len(pts), bool)
    shown[ea] = shown[eb] = True
    new = np.cumsum(shown) - 1
    foam = dict(kind="foam", N=int(shown.sum()), a=new[ea], b=new[eb], area=area, dir=dirn, gap=L, room=room[shown], side=side)
    for q in (ports, foam):
        q["s"] = (side ** 3 / q["N"]) ** (1 / 3)
        assert abs(q["room"].sum() / side ** 3 - 1) < 1e-7
    return ports, foam, names(t, s)


def levels(net, r, s):
    """rule 1 (r = 0): all levels of one half. Rule 2: the levels of the two halves above nought. s is held fixed along the way."""
    P = cl.bare(net).toarray()
    if r == 0:
        return np.linalg.eigvalsh(P)
    W = 0.5 * r * s * cl.slope(net).toarray()
    return np.sort(np.linalg.svd(P + 1j * np.kron(W, np.eye(2)), compute_uv=False))


def beside(a, b, top):
    """largest shift of a level within `top` of nought, counted up and down from nought, the even wave's own two (at nought) left out"""
    a, b = (np.delete(q, np.argsort(np.abs(q))[:2]) for q in (a, b))
    d = 0.0
    for sg in (1, -1):
        u, v = np.sort(sg * a[sg * a > 0]), np.sort(sg * b[sg * b > 0])
        m = min(np.sum(u < top), np.sum(v < top))
        if m:
            d = max(d, np.abs(u[:m] - v[:m]).max())
    return float(d)


def main():
    t0 = time.time()
    out = dict(ways=[])
    for n, seed in ((27, 1), (27, 2), (27, 3), (64, 4)):
        base = cl.fn.no_order(n, 1000 * n + seed)
        side = base["side"]
        pts0, _ = cl.fn.throw(n, 1000 * n + seed)
        # a voxel whose ball's middle lies well inside it
        x, c = base["x"], base["cen"]
        a = x[:, 1:] - x[:, :1]
        bary = np.linalg.solve(np.transpose(a, (0, 2, 1)), (c - x[:, 0])[..., None])[..., 0]
        inside = np.minimum(bary.min(1), 1 - bary.sum(1))
        v = int(np.argmax(inside))
        rho2 = ((c[v] - x[v, 0]) ** 2).sum()
        pts = np.vstack([pts0, c[v] % side])

        def at(size):
            return nets(pts, np.append(np.zeros(n), size), side)
        old = at(-2 * rho2)
        s_ports, s_foam = old[0]["s"], old[1]["s"]
        # every change of neighbors on the way from -rho^2 to 0
        grid = -rho2 * (1 - np.linspace(-0.02, 1, 60))
        sets = [at(g)[2] for g in grid]
        marks = []

        def split(lo, hi, A, B):
            if A == B:
                return
            if hi - lo < 1e-9 * rho2:
                marks.append((lo, hi, A, B))
                return
            m = 0.5 * (lo + hi)
            M = at(m)[2]
            split(lo, m, A, M), split(m, hi, M, B)
        for lo, hi, A, B in zip(grid[:-1], grid[1:], sets[:-1], sets[1:]):
            split(lo, hi, A, B)
        way = dict(n=n, seed=seed, voxels_before=old[0]["N"], voxels_after=at(0.0)[0]["N"], rho2=float(rho2), changes=[])
        for lo, hi, A, B in marks:
            rec = dict(at=float(1 + hi / rho2), gone=len(A - B), come=len(B - A), step=[], rule2=[], rule1=[], rule2_foam=[], rule1_foam=[], gap=[], sea=[])
            near = min([abs(lo - m[0]) for m in marks if m[0] != lo] + [0.02 * rho2])
            for f in (0.3, 0.03, 0.003, 0.0003):
                h = f * near
                (p0, f0, _), (p1, f1, _) = at(lo - h), at(hi + h)
                rec["step"].append(h / rho2)
                l0, l1 = levels(p0, 1.0, s_ports), levels(p1, 1.0, s_ports)
                rec["rule2"].append(float(np.abs(l0[:16] - l1[:16]).max() * s_ports))
                rec["rule1"].append(beside(levels(p0, 0, s_ports), levels(p1, 0, s_ports), 0.5 / s_ports) * s_ports)
                m0, m1 = levels(f0, 1.0, s_foam), levels(f1, 1.0, s_foam)
                rec["rule2_foam"].append(float(np.abs(m0[:16] - m1[:16]).max() * s_foam))
                rec["rule1_foam"].append(beside(levels(f0, 0, s_foam), levels(f1, 0, s_foam), 0.5 / s_foam) * s_foam)
                rec["gap"].append([float(p0["gap"].min() / s_ports), float(p1["gap"].min() / s_ports)])
                rec["sea"].append([float(-l0.sum() * s_ports), float(-l1.sum() * s_ports)])
            rec["power"] = float(np.polyfit(np.log(rec["step"][1:]), np.log(np.maximum(rec["rule2"][1:], 1e-14)), 1)[0])
            way["changes"].append(rec)
            print(f"n {n} seed {seed} change at {rec['at']:.4f}: {rec['gone']} voxels into {rec['come']}; rule 2 apart {rec['rule2'][0]:.1e} to {rec['rule2'][-1]:.1e}"
                  f" beats, power {rec['power']:.2f}; rule 1 {rec['rule1'][0]:.4f} to {rec['rule1'][-1]:.4f}; foam rule 2 {rec['rule2_foam'][-1]:.1e} rule 1 {rec['rule1_foam'][-1]:.1e}", flush=True)
        # the new bubble's own levels, close to its birth
        lone = []
        for f in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2):
            g = -rho2 * (1 - f)
            foam = at(g)[1]
            k = foam["N"] - 1
            P = cl.bare(foam).toarray()
            w, vec = np.linalg.eigh(P)
            own = (np.abs(vec[2 * k:2 * k + 2]) ** 2).sum(0)
            top = np.argsort(-own)[:2]
            L = levels(foam, 1.0, s_foam)
            lone.append(dict(step=f, width=float(foam["room"][k] ** (1 / 3) / s_foam), rule1=float(np.sqrt((w[top] ** 2 * own[top]).sum() / own[top].sum()) * s_foam),
                             rule1_share=float(own[top].mean()), rule2=float(L[-1] * s_foam)))
        W = np.log([q["width"] for q in lone])
        way["lone"] = lone
        way["lone_power"] = [float(np.polyfit(W[:4], np.log([q[z] for q in lone[:4]]), 1)[0]) for z in ("rule1", "rule2")]
        print("   new bubble:", [(round(q["width"], 4), round(q["rule1"], 4), round(q["rule1_share"], 3), round(q["rule2"], 1)) for q in lone], "powers", np.round(way["lone_power"], 3))
        out["ways"].append(way)
    json.dump(out, open(os.path.join(HERE, "out", "new.json"), "w"), indent=1)
    print(f"{time.time()-t0:.0f} s")


if __name__ == "__main__":
    main()
