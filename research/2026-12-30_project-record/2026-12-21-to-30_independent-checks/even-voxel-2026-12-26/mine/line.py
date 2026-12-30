"""How the cost goes with the number of wrong seams, from few to many: random sets of walls turned over with a small chance, no climbing. Fit cost = a x wrong seams. Least cost a wrong seam ever seen, all samples."""
import sys
from vor import *
for kind, size, rule in (("kel", 3, "alike"), ("kel", 3, "area"), ("vor", 60, "alike"), ("vor", 60, "area")):
    if kind == "kel": net = kelvin(size); A = np.where(np.abs(net.nv).max(1) < .9, 3 * np.sqrt(3) / 2, 1.); area = A / A.mean()
    else: net = foam(size, 7); area = net.t
    r = .85 if rule == "alike" else .849; net.t = area if rule == "area" else np.ones(len(area)); E = price(net, r)[0] if kind == "vor" else r * 2 * net.t.sum() / net.n
    ph = [np.array([.5, .5, .5]) * np.pi]; one = np.ones(len(net.t)); e0 = net.level(one, r, E, ph); rng = np.random.default_rng(5); X = []
    for f in (.003, .01, .03, .1, .2, .3, .4, .5):
        for _ in range(12):
            s = np.where(rng.random(len(one)) < f, -1., 1.); w = net.wrong(s).sum()
            if w: X.append((w, (net.level(s, r, E, ph) - e0) * net.n))
    X = np.array(X); q = X[:, 1] / X[:, 0]
    print(kind, rule, "price %.3f, all plus %.4f a voxel, seams %d: cost a wrong seam: few (<20) %.4f to %.4f, many (>200) %.4f to %.4f; least of all %.4f" % (E, e0, len(net.seams), q[X[:, 0] < 20].min(), q[X[:, 0] < 20].max(), q[X[:, 0] > 200].min(), q[X[:, 0] > 200].max(), q.min()), flush=True)
