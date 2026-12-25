"""What does it take to bring in one new voxel, from no size to full size? (added after, for the energy ledger)

The same way in as in cl_new.py. At each size: the electron's filled sea on the bare hop and with the second tie at strength 1, and light's noise (half a
rate for each of its waves, contacts and rings storing by area over gap). Each is the sum over the whole box less the same sum before the new corner came
in, in beats hbar c/s with s as it was before. Read as a foam (one bubble more) and as four-port voxels (six or so more).
Writes out/birth.json."""
import itertools
import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402
import cl_new as cn                                                                                           # noqa: E402


def light(pts, size, side):
    """light's rates on the same cut. They are the same for both readings: contacts of the one are rings of the other."""
    t, s, x = cn.cut(pts, size, side)
    w = size[t]
    a = x[:, 1:] - x[:, :1]
    cen = np.linalg.solve(a, 0.5 * ((a * a).sum(2) - (w[:, 1:] - w[:, :1]))[..., None])[..., 0] + x[:, 0]
    F, E = {}, {}
    for i in range(len(t)):
        for f in cn.FACES:
            far = ({0, 1, 2, 3} - set(f)).pop()
            p = x[i, list(f)]
            nrm = np.cross(p[1] - p[0], p[2] - p[0])
            two = np.linalg.norm(nrm)
            nrm = nrm / two
            nrm = nrm if (x[i, far] - p[0]) @ nrm < 0 else -nrm
            h = (p[0] - cen[i]) @ nrm
            foot = cen[i] + h * nrm
            key = tuple(t[i, list(f)]) + tuple((s[i, list(f)[1:]] - s[i, f[0]]).ravel())
            rec = F.setdefault(key, [two / 2, 0.0, []])
            rec[1] += h
            for u, v, sg in ((0, 1, 1), (1, 2, 1), (0, 2, -1)):
                q = 3 - u - v
                e = p[v] - p[u]
                L = np.linalg.norm(e)
                e = e / L
                inw = (p[q] - p[u]) - ((p[q] - p[u]) @ e) * e
                inw /= np.linalg.norm(inw)
                k = (t[i, f[u]], t[i, f[v]]) + tuple(s[i, f[v]] - s[i, f[u]])
                E.setdefault(k, [0.0, L])[0] += 0.5 * ((foot - p[u]) @ inw) * h
                if len(rec[2]) < 3:
                    rec[2].append((k, sg))
    num = {k: j for j, k in enumerate(E)}
    ce = np.array([q[0] / q[1] for q in E.values()])
    cf = np.array([q[0] / q[1] for q in F.values()])
    R = np.zeros((len(E), len(F)))
    for j, q in enumerate(F.values()):
        for k, sg in q[2]:
            R[num[k], j] = sg
    w = np.linalg.svd(R / np.sqrt(ce)[:, None] / np.sqrt(cf)[None, :], compute_uv=False)
    return w[w > 1e-7 * w.max()]


def seas(net, s):
    P = cl.bare(net).toarray()
    K = cl.slope(net).toarray()
    return [-np.abs(np.linalg.eigvalsh(P)).sum() * s, -np.linalg.svd(P + 0.5j * s * np.kron(K, np.eye(2)), compute_uv=False).sum() * s]


def main():
    out = []
    steps = [1e-3, 3e-3, 1e-2, 3e-2, 0.06, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    for n, seed in ((27, 1), (27, 2), (27, 3), (64, 4)):
        base = cl.fn.no_order(n, 1000 * n + seed)
        side = base["side"]
        pts0, _ = cl.fn.throw(n, 1000 * n + seed)
        x, c = base["x"], base["cen"]
        a = x[:, 1:] - x[:, :1]
        bary = np.linalg.solve(np.transpose(a, (0, 2, 1)), (c - x[:, 0])[..., None])[..., 0]
        v = int(np.argmax(np.minimum(bary.min(1), 1 - bary.sum(1))))
        rho2 = ((c[v] - x[v, 0]) ** 2).sum()
        pts = np.vstack([pts0, c[v] % side])
        before = np.append(np.zeros(n), -2 * rho2)
        p0, f0, _ = cn.nets(pts, before, side)
        l0 = 0.5 * light(pts, before, side).sum()
        s_p, s_f = p0["s"], f0["s"]
        S_p, S_f = seas(p0, s_p), seas(f0, s_f)
        # check: light's rates by this way and by the way of section 9EE's net
        raw = base
        cf, ce = raw["area"] / raw["dual_len"], raw["dual_area"] / raw["len"]
        X = raw["ring"].toarray() / np.sqrt(ce)[:, None] / np.sqrt(cf)[None, :]
        w = np.linalg.svd(X, compute_uv=False)
        off = abs(0.5 * w[w > 1e-7 * w.max()].sum() / l0 - 1)
        rows = []
        for f in steps:
            size = np.append(np.zeros(n), -rho2 * (1 - f))
            p, m, _ = cn.nets(pts, size, side)
            li = 0.5 * light(pts, size, side).sum() - l0
            room = m["room"][m["N"] - 1]
            A, B = seas(m, s_f), seas(p, s_p)
            rows.append(dict(f=f, width=float(room ** (1 / 3) / s_f), light_foam=float(li * s_f), light_ports=float(li * s_p),
                             foam=[A[0] - S_f[0], A[1] - S_f[1]], ports=[B[0] - S_p[0], B[1] - S_p[1]], more=p["N"] - p0["N"]))
        out.append(dict(n=n, seed=seed, check=float(off), rows=rows))
        print(f"n {n} seed {seed}: light's noise by two ways agrees to {off:.1e}")
        print("   width   light  | foam: bare hop, with tie | sums | four ports: light, bare hop, with tie")
        for r in rows:
            print(f"   {r['width']:.3f} {r['light_foam']:8.2f} | {r['foam'][0]:8.2f} {r['foam'][1]:9.2f} | {r['light_foam']+r['foam'][0]:8.2f} {r['light_foam']+r['foam'][1]:9.2f} |"
                  f" {r['light_ports']:8.2f} {r['ports'][0]:8.2f} {r['ports'][1]:10.1f}  ({r['more']:+d})")
    json.dump(out, open(os.path.join(HERE, "out", "birth.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
