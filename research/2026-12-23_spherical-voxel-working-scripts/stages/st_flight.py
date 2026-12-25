"""Q1430 and Q1435: the leak at rest on many nets, and in flight up to a tenth of a radian a voxel. Writes out/flight.json."""
import json
import os
import time
from multiprocessing import Pool

import st_lib as st
import numpy as np

cl = st.cl
ROW = st.Row(st.PLACES)
WAYS = np.array([[1, 0, 0], [0, 1, 1], [1, 1, 1], [0.48, 0.6, 0.64]], float)
WAYS /= np.linalg.norm(WAYS, axis=1)[:, None]
KS = (0.02, 0.05, 0.1, 0.2, 0.3)


def job(a):
    kind, n, seed, how, r = a
    net = cl.make(n, seed, kind)
    L0, _, off = st.leak(net, how, r, ROW, whole=True)
    fly = [[float(st.dB(st.leak(net, how, r, ROW, k=w * ks / net["s"]) / L0)) for w in WAYS] for ks in KS]
    return dict(kind=kind, how=how, N=net["N"], rest=float(L0 / ROW.still - 1), off=off, fly=fly)


if __name__ == "__main__":
    t = time.time()
    PLAN = [("foam", 64, 12), ("foam", 125, 6), ("ports", 27, 8)]
    jobs = [(kind, n, s, how, r) for kind, n, m in PLAN for how, r in (("area", st.R_AREA), ("gap", st.R_GAP)) for s in range(m)]
    with Pool(4) as p:
        got = p.map(job, jobs, chunksize=1)
    out = dict(ks=KS, still_dB=float(st.dB(ROW.still)), largest_at_rest=max(abs(x["rest"]) for x in got), nets=len(got), sets={})
    print(f"at rest the leak is that of the row alone, {out['still_dB']:.2f} dB, on {len(got)} nets, to {out['largest_at_rest']:.1e}")
    for kind in ("foam", "ports"):
        for how in ("area", "gap"):
            F = np.array([x["fly"] for x in got if x["kind"] == kind and x["how"] == how])
            out["sets"][f"{kind} {how}"] = dict(mean=F.mean((0, 2)).tolist(), least=F.min((0, 2)).tolist(), most=F.max((0, 2)).tolist())
            print(f"{kind:5s} tie by {how:4s}: change of the isolation in dB at ks =", {ks: [round(float(z), 3) for z in x] for ks, *x in zip(KS, F.min((0, 2)), F.mean((0, 2)), F.max((0, 2)))})
    # the motor view: forward over backward power of an electron, with a direct tie of strength 1 and with a row
    hc, m, s = 1.973269804e-7, 510998.95, 3.5e-29 * 2 / np.sqrt(3)
    k = np.geomspace(1e6, 1e17, 1101)
    front = lambda me: 10 * np.log10(((np.hypot(k, me) + k) / me) ** 2)
    a, b = front(m + 0.5 * s / hc * k ** 2), front(m)
    i = int(np.argmin(abs(k - 2.3e15)))
    out["motor"] = dict(k=k.tolist(), direct=a.tolist(), row=b.tolist(), best=[float(a.max()), float(k[a.argmax()])], at_2300TeV=[float(a[i]), float(b[i])], tie_there=float(0.5 * s / hc * 2.3e15 ** 2))
    print("front to back in dB: direct tie best", out["motor"]["best"], "at 2.3 PeV direct and row", out["motor"]["at_2300TeV"], "the tie there", out["motor"]["tie_there"], "eV")
    json.dump(out, open(os.path.join(st.OUT, "flight.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
