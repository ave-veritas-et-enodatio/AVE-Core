"""One material, drag and one beat: closed forms, integrals and a flow equation. Nothing is stepped in time; the flow is in length.
Usage: sp_paper.py <folder of the film outputs>"""
import sys, json, math, numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
PI = math.pi; F = sys.argv[1]; out = {}
AL = 1 / 137.035999; ELL = 3.8615926796e-13; ROOM = math.log(ELL / 5e-28)
# one material
q = json.load(open(F + "/level_four_0.5_45.json")); SV = q["area over space, times radius"]; ratio = lambda t: 1.5 * math.sqrt(1.5 / (SV * t)); out["one material"] = dict(area_over_space=SV, thin={str(t): ratio(t) for t in (.02, .05, .1, .2)}, least=1.5, thickness_where_thin_formula_reaches_least=1.5 / SV)
# drag: the pull on the electron's speed u (light's speed is 1), from the light it swaps with itself, for each factor e in length, over the charge strength
def pull(u):
    D = lambda t: math.cos(t) ** 2 + u * u * math.sin(t) ** 2; A0 = (1 - 3 * u * u) * quad(lambda t: math.sin(t) ** 2 * (u * u * math.sin(t) ** 2 - math.cos(t) ** 2) / D(t) ** 2, 0, PI, points=[PI / 2], limit=400)[0]; Ai = -(1 + u * u) * quad(lambda t: math.sin(t) ** 2 * (1 / D(t) - 2 / 3 * u * u * math.sin(t) ** 2 / D(t) ** 2), 0, PI, points=[PI / 2], limit=400)[0]; return 4 * PI * (A0 - Ai) * 4 * PI / (2 * PI) ** 4
def load(u): return .5 * 2 / (3 * PI) * (u - 1 / u)                                              # on light's speed, for each kind of charge
h = 1e-4; out["pulls"] = dict(at_equal=pull(1.), electron_slope=-(pull(1 + h) - pull(1 - h)) / (2 * h), expected_electron=4 / (3 * PI), light_slope=(load(1 + h) - load(1 - h)) / (2 * h), expected_light=2 / (3 * PI), slow_electron=pull(.02) * .02, expected_slow=2 / (3 * PI))
us = np.linspace(.3, 1.6, 131); pu = np.array([pull(u) for u in us]); P = lambda u: float(np.interp(u, us, pu))
def run(r0, a0, N, room=ROOM):
    """r0 is light's speed over the electron's at the voxel, a0 the charge strength there. Back come the same two at the electron's length."""
    f = lambda l, y: [y[1] * (N * load(1 / math.exp(y[0])) - P(math.exp(-y[0]))), y[1] * (-.5 * N * 2 / (3 * PI) * y[1] * (math.exp(y[0]) + math.exp(-y[0])) - y[1] * 0)]
    g = lambda l, y: [y[1] * (N * load(math.exp(-y[0])) - P(math.exp(-y[0]))), -.5 * N * 2 / (3 * PI) * y[1] ** 2 * (math.exp(y[0]) + math.exp(-y[0]))]
    s = solve_ivp(g, (0, room), [math.log(r0), a0], rtol=1e-10, atol=1e-14, method="LSODA"); return math.exp(s.y[0, -1]), s.y[1, -1]
res = []
for r0 in (1.5, 1.2247449, 1.01):
    for N in (1, 3, 8, 16):
        a0 = brentq(lambda a: run(r0, a, N)[1] - AL, 1e-3, .5); r1 = run(r0, a0, N)[0]; res.append(dict(start=r0, kinds=N, strength_at_voxel_inverse=1 / a0, end=r1, left=(r1 - 1) / (r0 - 1)))
out["drag, measured charge"] = res
big = []
for a0 in (.1, 1., 10., 100., 1e4):
    r1, a1 = run(1.5, a0, 1); big.append(dict(strength_at_voxel=a0, end_inverse=1 / a1, shrinks_by=.5 / max(r1 - 1, 1e-300)))
out["drag, strong at the voxel"] = big; out["room, factors of e"] = ROOM; out["needed, factors of e"] = math.log(.5 / 2.5e-20); out["pull needed all the way"] = math.log(.5 / 2.5e-20) / ROOM
# the law by head: the difference falls as the inverse strength to the power 1 + 2/N
chk = [math.log(run(1.001, 1., N)[0] - 1) - math.log(.001) for N in (1, 4, 20)]; inv = [math.log(1 / run(1.001, 1., N)[1]) for N in (1, 4, 20)]; out["power of the inverse strength"] = [dict(kinds=N, power=-c / i, by_head=1 + 2 / N) for N, c, i in zip((1, 4, 20), chk, inv)]
# one beat: the walk on the body-centred net
def rate(k, hand): x = np.asarray(k) / math.sqrt(3); return math.acos(np.clip(np.prod(np.cos(x)) - hand * np.prod(np.sin(x)), -1, 1))
dirs = [np.array(d) / np.linalg.norm(d) for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3], [-1, 1, 1], [3, 1, 2])]; k = 1e-3
import mpmath as mp; mp.mp.dps = 40
def ratem(k, d, hand): x = [mp.mpf(k) * mp.mpf(float(a)) / mp.sqrt(3) for a in d]; return mp.acos(mp.cos(x[0]) * mp.cos(x[1]) * mp.cos(x[2]) - hand * mp.sin(x[0]) * mp.sin(x[1]) * mp.sin(x[2]))
rows = []
for d in dirs:
    n = [float(a) for a in d]; l = float(mp.sqrt(sum(mp.mpf(a) ** 2 for a in n))); e = [float((ratem(mp.mpf(10) ** -9, n, h) / mp.mpf(10) ** -9) * mp.sqrt(3) / l) for h in (1, -1)]; li = [float(2 * ratem(mp.mpf(10) ** -9 / 2, n, h) / mp.mpf(10) ** -9 * mp.sqrt(3) / l) for h in (1, -1)]; kk = mp.mpf(10) ** -6; nx = [float(((ratem(kk, n, h) / kk) * mp.sqrt(3) / l - 1) / (kk / mp.sqrt(3))) for h in (1, -1)]; rows.append(dict(direction=[round(a, 4) for a in n], electron=e, light=li, next_order=nx))
out["one beat"] = dict(rows=rows, axis_exact=max(abs(rate([x, 0, 0], 1) - x / math.sqrt(3)) for x in np.linspace(.1, 5, 30)), largest_next=1 / math.sqrt(27))
json.dump(out, open("paper.json", "w"), indent=1); print(json.dumps(out, indent=0)[:6000])
