"""A second way to the fog of the longest waves: does a wave really turn back with the strength that C_ij gives? (added after)

Two boxes that differ by one corner's place, A and B, are strung into a long rod A A .. A B B .. B that repeats. A wave with half a turn of phase
over the rod is turned into the one that runs the other way by the difference between A and B alone, so its levels part. By cl_long's rule they
part by the 4 x 4 matrix  -k_i k_j (C_A + C_B)_ij/2  on each way and  -k'_i k_j (C_A - C_B)_ij c1  between the ways, c1 = 1/pi for a rod of two
even halves. Here the levels of the rod itself, for longer and longer rods, beside that. Writes out/twoboxes.json."""
import itertools
import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np                                                                                            # noqa: E402
from scipy.spatial import Delaunay                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_long as lo                                                                                          # noqa: E402
import cl_net as cl                                                                                           # noqa: E402

FACES = [(1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)]


def rod(pts, box):
    """four-port voxels of a box with unlike sides"""
    n = len(pts)
    img, tag, shf = [], [], []
    for s in itertools.product((-1, 0, 1), repeat=3):
        p = pts + box * np.array(s)
        keep = np.all((p > -3.0) & (p < box + 3.0), axis=1)
        img.append(p[keep]), tag.append(np.nonzero(keep)[0]), shf.append(np.tile(s, (keep.sum(), 1)))
    img, tag, shf = np.vstack(img), np.concatenate(tag), np.vstack(shf)
    simp = Delaunay(img).simplices
    simp = np.take_along_axis(simp, np.argsort(tag[simp], axis=1, kind="stable"), axis=1)
    simp = simp[np.all(shf[simp[:, 0]] == 0, axis=1)]
    t, s, x = tag[simp], shf[simp], img[simp]
    a = x[:, 1:] - x[:, :1]
    vol = np.abs(np.linalg.det(a)) / 6
    cen = np.linalg.solve(a, 0.5 * (a * a).sum(2)[..., None])[..., 0] + x[:, 0]
    assert abs(vol.sum() / box.prod() - 1) < 1e-9
    seen, rows = {}, []
    for i in range(len(t)):
        for f in FACES:
            far = ({0, 1, 2, 3} - set(f)).pop()
            p = x[i, list(f)]
            nrm = np.cross(p[1] - p[0], p[2] - p[0])
            two = np.linalg.norm(nrm)
            nrm = nrm / two if (x[i, far] - p[0]) @ nrm < 0 else -nrm / two
            h = (p[0] - cen[i]) @ nrm
            key = tuple(t[i, list(f)]) + tuple((s[i, list(f)[1:]] - s[i, f[0]]).ravel())
            if key in seen:
                j, hj, nj = seen.pop(key)
                rows.append((j, i, two / 2, nj, h + hj))
            else:
                seen[key] = (i, h, nrm)
    assert not seen
    return dict(kind="ports", N=len(t), a=np.array([r[0] for r in rows]), b=np.array([r[1] for r in rows]), area=np.array([r[2] for r in rows]),
                dir=np.array([r[3] for r in rows]), gap=np.array([r[4] for r in rows]), room=vol, side=box.prod() ** (1 / 3))


out = []
for seed, corner, push in ((1, 5, (0.25, 0.1, -0.15)), (2, 11, (-0.2, 0.2, 0.1))):
    A, side = cl.fn.throw(27, 27000 + seed)
    order = np.argsort(np.linalg.norm(A - side / 2, axis=1))
    B = A.copy()
    B[order[0]] += push                                                  # the corner nearest to the middle moves
    box = np.full(3, side)
    na, nb = rod(A, box), rod(B, box)
    s = side / na["N"] ** (1 / 3)
    for q in (na, nb):
        q["s"] = s                                                       # one length in the tie, for both
    CA, CB = lo.second(na, 1.0), lo.second(nb, 1.0)
    for m in (2, 6, 18):
        X = np.vstack([A + np.array([i * side, 0, 0]) for i in range(m)] + [B + np.array([(m + i) * side, 0, 0]) for i in range(m)])
        long = np.array([2 * m * side, side, side])
        X = X % long
        net = rod(X, long)
        net["s"] = s
        for tilt in (0.0, 1.0):                                          # with a part of the wave across the rod: ways at 90 degrees
            k = np.array([np.pi / long[0], 0, tilt * np.pi / long[0]])
            kk = np.linalg.norm(k)
            Q, lu = lo.factor(net, 1.0, k=k)
            rng = np.random.default_rng(5)
            V = rng.standard_normal((2 * net["N"], 8)) + 0j
            for _ in range(60):
                V = np.linalg.qr(lu.solve(lu.solve(V, trans="H")))[0]
            w = np.sqrt(np.linalg.eigvalsh((Q @ V).conj().T @ (Q @ V))[:4]) / kk - 1
            ways = np.array([k, k - np.array([2 * np.pi / long[0], 0, 0])])
            c = lo.waves(ways / kk)
            M = np.zeros((4, 4), complex)
            x0 = 0.0
            for i, j in itertools.product((0, 1), repeat=2):
                q = ways[i] - ways[j]
                if i == j:
                    C = (CA + CB) / 2
                else:
                    f = lambda u, v: (np.exp(-1j * q[0] * v) - np.exp(-1j * q[0] * u)) / (-1j * q[0] * long[0])
                    C = CA * f(0, long[0] / 2) + CB * f(long[0] / 2, long[0])
                M[2 * i:2 * i + 2, 2 * j:2 * j + 2] = -np.einsum("i,j,xs,ijst,yt->xy", ways[i] / kk, ways[j] / kk, c[i].conj(), C, c[j]) * kk * s
            want = np.linalg.eigvalsh((M + M.conj().T) / 2)
            flat = np.linalg.eigvalsh(np.block([[M[:2, :2], np.zeros((2, 2))], [np.zeros((2, 2)), M[2:, 2:]]]))
            have = np.sort(w - w.mean())
            rec = dict(seed=seed, m=m, tilt=tilt, ks=float(kk * s), voxels=net["N"], levels=(have / (kk * s)).tolist(), rule=((want - want.mean()) / (kk * s)).tolist(),
                       without_turning_back=((flat - flat.mean()) / (kk * s)).tolist())
            out.append(rec)
            print(f"seed {seed} m {m} tilt {tilt:.0f} ks {kk*s:.4f} voxels {net['N']}: parted/(ks) " + " ".join(f"{q:+.5f}" for q in rec["levels"])
                  + " | by the rule " + " ".join(f"{q:+.5f}" for q in rec["rule"]) + " | forward part alone " + " ".join(f"{q:+.5f}" for q in rec["without_turning_back"]), flush=True)
json.dump(out, open(os.path.join(HERE, "out", "twoboxes.json"), "w"), indent=1)
