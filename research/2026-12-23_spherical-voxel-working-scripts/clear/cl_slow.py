"""Q1416 and Q1428: does a net with no order have slow states of its own, on the bare hop and with the second tie?

Every level of one half on rule 1, and of the two halves on rule 2, on nets of 125 and 343 corners. Counts a voxel within a tenth of a beat of
nought, for each half; the half's own long waves have 2 (4 pi/3)(0.1)^3/(2 pi)^3 = 3.4e-5 there. Boxes are wrapped with a random turn of phase
(a "twist") so that the count does not hang on where the few long waves of a small box happen to lie. Writes out/slow.json."""
import json
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np                                                                                            # noqa: E402
import scipy.linalg as sla                                                                                    # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402

OWN = 2 * (4 * np.pi / 3) * 0.1 ** 3 / (2 * np.pi) ** 3
E = np.linspace(0, 3, 61)
out = dict(own=OWN, grid=E.tolist())
for kind, sizes in (("ports", {125: 6, 343: 2}), ("foam", {125: 12, 343: 6, 729: 3})):
    for n, seeds in sizes.items():
        t = time.time()
        one, two, hist1, hist2, N = [], [], [], [], []
        for seed in range(seeds):
            net = cl.make(n, seed, kind)
            beat = 1 / net["s"]
            P = cl.bare(net).toarray()
            w = sla.eigvalsh(P, driver="evd") / beat
            one.append(np.sum(np.abs(w) < 0.1) / net["N"])
            hist1.append([np.sum(np.abs(w) < e) / net["N"] for e in E])
            Q = P + 1j * np.kron(cl.tie(net, 1.0).toarray(), np.eye(2))
            sv = sla.svdvals(Q) / beat                                  # two halves: levels +- these
            two.append(2 * np.sum(sv < 0.1) / net["N"] / 2)             # for each half, like the line above
            hist2.append([np.sum(sv < e) / net["N"] for e in E])
            N.append(net["N"])
        out[f"{kind}{n}"] = dict(voxels=float(np.mean(N)), seeds=seeds, rule1=float(np.mean(one)), rule1_pm=float(np.std(one)),
                                 rule2=float(np.mean(two)), rule2_even_wave_alone=float(np.mean([2 / x for x in N])),
                                 count1=np.mean(hist1, 0).tolist(), count2=np.mean(hist2, 0).tolist())
        o = out[f"{kind}{n}"]
        print(f"{kind} {n} corners, {o['voxels']:.0f} voxels, {seeds} nets: rule 1 {o['rule1']:.4f} +- {o['rule1_pm']:.4f} levels a voxel and half"
              f" within 0.1 beats = {o['rule1']/OWN:.0f} times the half's own; rule 2 {o['rule2']:.5f} (even wave alone"
              f" {o['rule2_even_wave_alone']:.5f}); {time.time()-t:.0f} s", flush=True)
json.dump(out, open(os.path.join(HERE, "out", "slow.json"), "w"), indent=1)
