"""Q644, Q647, Q648: light on nets of four-port voxels with no order.

For nets of 64 to 1,000 corners, with contacts true to their place and with like contacts:
the 36 lowest rates squared, in units of the value that the box's own steady stores give; how
many waves have no rate; how much the lowest twelve spread; and how much one wave of the twelve
is turned into each other one, by angle. Writes light.json. About a minute on four cores.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.linalg as la

import fn_common as fn

NETS = {64: 32, 125: 28, 216: 24, 343: 16, 512: 10, 1000: 6}


def turned(net, M, vals, vecs):
    """The twelve as a matrix between plane waves: mean square of its entries, in units of the
    mean rate squared, for a wave sent on, sent back and sent sideways."""
    side = net["side"]
    mid = np.zeros((net["nf"], 3))
    drive = np.zeros((net["nf"], 3))
    x = net["x"]
    for c, f in enumerate(net["ftrip"]):
        p = x[:, list(f)]
        mid[net["f_of_t"][:, c]] = p.mean(1)
        nrm = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
        drive[net["f_of_t"][:, c]] = nrm
    # the sign of a contact goes with the voxel that counts it as plus
    port = net["port"].tocsc()
    out = np.zeros(net["nf"])
    for c, f in enumerate(net["ftrip"]):
        far = ({0, 1, 2, 3} - set(f)).pop()
        fc = net["f_of_t"][:, c]
        s = np.asarray(port[fc, np.arange(net["nt"])]).ravel()
        nrm = np.cross(x[:, f[1]] - x[:, f[0]], x[:, f[2]] - x[:, f[0]])
        up = np.sign(((x[:, f[0]] - x[:, far]) * nrm).sum(1))
        out[fc] = s * up
    drive *= out[:, None]
    drive *= (net["dual_len"] / np.linalg.norm(drive, axis=1))[:, None]
    k = 2 * np.pi / side
    P = []
    for d in range(3):
        for sgn in (1, -1):
            for e in range(3):
                if e != d:
                    P.append(drive[:, e] * np.exp(1j * sgn * k * mid[:, d]))
    P = np.array(P).T
    O = vecs[:, :12].T @ (M @ P)
    u, sv, vh = np.linalg.svd(O)
    U = u @ vh
    W = U.conj().T @ np.diag(vals[:12] / vals[:12].mean()) @ U
    W = W - np.eye(12)
    d = np.repeat([0, 0, 1, 1, 2, 2], 2)
    s = np.repeat([1, -1, 1, -1, 1, -1], 2)
    same = d[:, None] == d[None]
    on = same & (s[:, None] == s[None])
    back = same & ~on
    return [float((abs(W[c]) ** 2).mean()) for c in (on, back, ~same)] + [float(sv.min() / sv.max())]


def one(job):
    n, seed = job
    net = fn.no_order(n, 1000 * n + seed)
    k2 = (2 * np.pi / net["side"]) ** 2
    out = dict(n=n, seed=seed, voxels=net["nt"])
    for name, true in (("true", True), ("like", False)):
        K, M, eps, mu = fn.light(net, true)
        c2 = 9 / np.trace(eps) / np.trace(mu)
        w, v = fn.light_lowest(net, true, k2 * c2)
        out[name] = dict(rate2=(w / k2).tolist(), c2_box=c2, eps=eps.tolist(), mu=mu.tolist(),
                         turned=turned(net, M, w, v))
        if n == 64 and seed < 4:
            s = 1 / np.sqrt(M.diagonal())
            e = la.eigvalsh((K.toarray() * s).T * s)
            out[name]["no_rate"] = int((abs(e) < 1e-7 * k2 * c2).sum())
            out[name]["first_rate"] = float(e[e > 1e-7 * k2 * c2].min() / k2)
    return out


def summary(rows):
    res = {}
    for name in ("true", "like"):
        table = []
        for n in NETS:
            r = [q for q in rows if q["n"] == n]
            w = np.array([q[name]["rate2"] for q in r])
            nv = np.array([q["voxels"] for q in r])
            first, second = w[:, :12], w[:, 12:36]
            own = first / first.mean(1, keepdims=True) - 1
            allm = first / first.mean() - 1
            t = np.array([q[name]["turned"] for q in r])
            table.append(dict(
                corners=n, nets=len(r), voxels=float(nv.mean()),
                ratio=float((np.sqrt(second).mean(1) / np.sqrt(first).mean(1)).mean()),
                ratio_low=float((np.sqrt(second).mean(1) / np.sqrt(first).mean(1)).min()),
                ratio_high=float((np.sqrt(second).mean(1) / np.sqrt(first).mean(1)).max()),
                clear=int((second.min(1) > first.max(1)).sum()),
                rate2=float(first.mean()), box=float(np.mean([q[name]["c2_box"] for q in r])),
                spread=float(np.sqrt((own ** 2).mean())),
                spread_all=float(np.sqrt((allm ** 2).mean())),
                g=float((nv[:, None] * own ** 2).mean() / 4),
                g_err=float((nv[:, None] * own ** 2).mean(1).std() / np.sqrt(len(r)) / 4),
                g_all=float((nv[:, None] * allm ** 2).mean() / 4),
                on=float((nv * t[:, 0]).mean()), back=float((nv * t[:, 1]).mean()),
                sideways=float((nv * t[:, 2]).mean()), overlap=float(t[:, 3].min()),
                eps_spread=float(np.sqrt(np.mean([((np.array(q[name]["eps"]) / np.trace(q[name]["eps"]) * 3
                                                    - np.eye(3)) ** 2).sum() for q in r]))),
                mu_spread=float(np.sqrt(np.mean([((np.array(q[name]["mu"]) / np.trace(q[name]["mu"]) * 3
                                                   - np.eye(3)) ** 2).sum() for q in r]))),
                eps_mean=float(np.mean([np.trace(q[name]["eps"]) / 3 for q in r])),
                mu_mean=float(np.mean([np.trace(q[name]["mu"]) / 3 for q in r]))))
        x = np.log([a["corners"] ** (1 / 3) for a in table])
        y = np.log([a["spread"] for a in table])
        w = np.sqrt([a["nets"] for a in table])
        big = [i for i, a in enumerate(table) if a["corners"] >= 125]
        p, cov = np.polyfit(x, y, 1, w=w, cov=True)
        pb = np.polyfit(x[big], y[big], 1, w=w[big])
        res[name] = dict(table=table, power=float(p[0]), power_err=float(np.sqrt(cov[0, 0])),
                         power_from_125=float(pb[0]))
    small = [q for q in rows if "no_rate" in q["true"]]
    res["no_rate"] = [dict(voxels=q["voxels"], true=q["true"]["no_rate"], like=q["like"]["no_rate"])
                      for q in small]
    return res


if __name__ == "__main__":
    jobs = [(n, s) for n in sorted(NETS, reverse=True) for s in range(NETS[n])]
    with ProcessPoolExecutor(4) as pool:
        rows = list(pool.map(one, jobs))
    res = summary(rows)
    res["nets"] = [dict(n=q["n"], voxels=q["voxels"], true=np.round(q["true"]["rate2"], 6).tolist(),
                        like=np.round(q["like"]["rate2"], 6).tolist()) for q in rows]
    fn.save("light.json", res)
    for name in ("true", "like"):
        print(name, "power %.2f +- %.2f, from 125 corners up %.2f" % (
            res[name]["power"], res[name]["power_err"], res[name]["power_from_125"]))
        for a in res[name]["table"]:
            print("  %(corners)5d corners %(voxels)6.0f voxels %(nets)3d nets  ratio %(ratio).4f "
                  "(%(ratio_low).4f..%(ratio_high).4f) clear %(clear)d  rate2 %(rate2).4f box %(box).4f  "
                  "spread %(spread).5f  g %(g).4f+-%(g_err).4f all %(g_all).4f | N*turned on %(on).3f "
                  "back %(back).3f side %(sideways).3f ov %(overlap).3f | eps %(eps_spread).1e mu "
                  "%(mu_spread).1e" % a)
    print("waves of no rate:", res["no_rate"])
    sys.exit(0)
