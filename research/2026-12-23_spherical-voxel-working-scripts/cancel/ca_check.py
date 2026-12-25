"""Second ways. Each line: first way, second way. Writes out/check.json. The small net's second way (the closed lowest state) is in ca_small.py itself."""
import json, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ca_digits as cd, ca_drift as cr, ca_net as cn, ca_small as cs
from ca_net import S, PORTS

read = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json"))); out = {}; PI = math.pi

# 1 the small net: the matrix built in another way, wave functions on points of space instead of oscillators, no partner in; and the lowest state of the oscillator basis against exp(-W)
def on_points(g, r, n, L):
    N = cs.Net(g, r, 2, (1., 1., 1., 1.)); x = np.linspace(-L, L, n); h = x[1] - x[0]; i = np.arange(n); d = i[:, None] - i; T = np.where(d == 0, PI ** 2 / 3, 2. * (-1.) ** d / np.where(d == 0, 1, d) ** 2) / (2 * h * h)
    G = np.meshgrid(x, x, x, x, indexing="ij", sparse=True); val = lambda P: sum(u * G[0] ** p[0] * G[1] ** p[1] * G[2] ** p[2] * G[3] ** p[3] for p, u in P.items()); f = np.exp(-val(N.W)); f /= np.linalg.norm(f)
    g_ = (val(N.V) - val(N.L)) * f + sum(np.moveaxis(np.tensordot(T, f, (1, k)), 0, k) for k in range(4)); return [float((f * g_).sum()), float(np.linalg.norm(g_ - (f * g_).sum() * f))]


out["small net on points of space: mean energy of exp(-W), and how far it is from a level"] = {f"push {g:g}, hop ratio {r:g}": on_points(g, r, n, L) for g, r, n, L in ((4., 1., 35, 5.2), (4., 2., 43, 7.), (4., .5, 35, 4.8))}

# 2 the noise on four ports: two grids; and the partner's beats as the electron's own
B = read("net_bias"); out["push of one wave on the bias, per voxel, over h^2, by grid"] = {k: [v["the same on the first grid"]["push"], v["push of one electron-like wave on the bias, per voxel, over h^2"]] for k, v in B.items()}
rng = np.random.default_rng(7); k = rng.uniform(-PI, PI, (4000, 3)) @ np.linalg.inv(cn.PRIM).T; H8 = cn.full(k); w = np.linalg.eigvalsh(H8)[:, 4:]; s = np.sort(np.linalg.svd(cn.block(k), compute_uv=False), 1); out["beats of electron and partner at 4,000 random waves: largest difference"] = float(np.abs(w - s).max())
C = np.kron(np.eye(2), np.kron(S[1], np.eye(2))); out["the fixed matrix turns the electron's hop round: largest miss"] = float(np.abs(C @ H8 @ C + H8).max())

# 3 the capacitor: a coarser cut of the zone; the smooth vacuum's number
e = np.array([1., 0, 0]); a, b = [sum(cn.loads(q * e, 1., 24, 8)) for q in (.05, .0125)], [sum(cn.loads(q * e, 1., 36, 12)) for q in (.05, .0125)]
out["capacitor for each neper and unit charge, over e^2: two cuts, smooth vacuum"] = [(a[1] - a[0]) / math.log(4), (b[1] - b[0]) / math.log(4), 1 / (4 * PI ** 2)]

# 4 light's coil in a smooth vacuum, for the picture: an electron with two plain partners loads both alike (standard)
out["smooth vacuum, coil and capacitor for each neper and unit charge, over e^2"] = [1 / (4 * PI ** 2)] * 2

# 5 the growth law with partners: where do the three strengths meet? (in print near 2e16 GeV, at 1/24 to 1/26)
z = cd.strengths(1300.) + [0.] * 5; t = np.linspace(math.log(1e15), math.log(1e17), 400); q = solve_ivp(cd.law, (math.log(1300.), t[-1]), z, t_eval=t, rtol=1e-10, method="LSODA").y; j = int(np.argmin(abs(q[0] - q[1])))
out["with partners from 1.3 TeV: the first two strengths meet at, GeV; one over the strength; the third there"] = [math.exp(t[j]), 4 * PI / q[0, j], 4 * PI / q[2, j]]
# 6 a short stretch: law in steps against the closed formula
out["short stretch, 1.3 to 3 TeV: what comes back, steps and formula"] = {"no mixing": [cd.top(1300, 3000), cd.top_short(1300, 3000)], "strongest mixing": [cd.top(1300, 3000, 6 ** .5), cd.top_short(1300, 3000, 6 ** .5)]}; out["short stretch, gluon's partner, 2.4 to 5 TeV"] = [cd.gluon(2400, 5000)[0], cd.gluon_short(2400, 5000)]

# 7 the electron's self-push: far slower than light it has to give the known growth of the speed in a solid with cones in three directions, e^2/(6 pi^2 c) for each neper
out["self-push of an electron at 1/100 and 1/1000 of light's speed, times 6 pi^2 c"] = [cr.self_push(c, 1.)[0] * 6 * PI ** 2 * c for c in (.01, .001)]
# 8 the drift by a plain formula: rate 2.25 or 2 for the electron's part, 1.5 x 8 or 8 for light's, one strength of the push held at its middle value
D = read("drift")
for w_, L_ in (("3.5e-29 m", cd.LEVEL["3.5e-29 m"]), ("Planck length", cd.LEVEL["Planck length"])):
    zz = cd.sg.up(math.sqrt(L_ * 1e3)); e2 = .6 * zz[0] * zz[1] / (.6 * zz[0] + zz[1]); out["mismatch left, charge alone, known kinds, " + w_ + ": in steps, plain formula"] = [D[w_]["charge alone, known kinds"], math.exp(-(2 + 8) * e2 / (6 * PI ** 2) * math.log(L_ / 1e3))]
# 9 the Z into electron pairs from the plain formula, MeV: G M^3/(6 sqrt 2 pi) (v^2 + a^2)
sw, GF, MZ = .23153, 1.1663788e-5, 91.188; P = read("paper")["Z into electron pairs"]; width = lambda l, r: GF * MZ ** 3 / (3 * 2 ** .5 * PI) * (l * l + r * r) * 1e3; out["Z into electron pairs, MeV: measured hands (83.91 measured), both halves in light's family"] = [width(-.5 + sw, sw), width(-1 + sw, -1 + sw), P["MeV"]]
json.dump(out, open(os.path.join(HERE, "out", "check.json"), "w"), indent=1); print(json.dumps(out, indent=1))
