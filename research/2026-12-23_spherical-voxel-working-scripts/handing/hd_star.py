"""A star at rest (Q1777, Q1780): the pace from the rule's equation, whether a second now fits, and a free ball of voxels.

Usage: python hd_star.py   (a few seconds)
"""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

from hd_common import EARTH, G, math, save

out = {}


def star(squeeze, tol=1e-12):
    """Even density, M = 1, radius R = 2/squeeze. The room is given by law 1, the matter stands by its own pressure.
    Law 3 (keeping the count) is run outward from the middle, the central pressure is set so that it ends at the skin."""
    R = 2 / squeeze
    rho = 3 / (4 * math.pi * R**3)
    h = lambda r: math.sqrt(1 - 2 * r * r / R**3)

    def run(pc, dense=False):
        def f(r, y):
            N, q, P, k, kq = y                                       # q = r^2 h N'; k is a second solution of the same equation, for the next now
            dN = q / (r * r * h(r))
            src = 4 * math.pi * (rho + 3 * P) * r * r / h(r)
            return [dN, src * N, -(rho + P) * dN / N, kq / (r * r * h(r)), src * k]
        e = 1e-6 * R
        q0 = 4 * math.pi * (rho + 3 * pc) * e**3 / 3
        return solve_ivp(f, (e, R), [1, q0, pc, 0.37, 0.37 * q0], rtol=tol, atol=1e-16, dense_output=dense, method="DOP853")
    # the pressure falls to nought at the skin: bracket it
    top = rho * (1 - math.sqrt(1 - squeeze)) / (3 * math.sqrt(1 - squeeze) - 1)
    pc = brentq(lambda p: run(p).y[2, -1], 0.5 * top, 1.5 * top, xtol=1e-18, rtol=1e-14)
    s = run(pc, True)
    N, q, P, k, kq = s.y[:, -1]
    # outside: (r^2 h N')' = 0, so N = N_skin + q * int dr/(r^2 h)
    far = lambda q, N: N + q * quad(lambda x: 1 / math.sqrt(1 - 2 * x), 0, 1 / R, epsabs=1e-14)[0]
    scale = far(q, N)
    kscale = far(kq, k)
    book = lambda r: 1.5 * math.sqrt(1 - 2 / R) - 0.5 * math.sqrt(1 - 2 * r * r / R**3)
    rs = np.linspace(1e-3, 1, 200) * R
    got = s.sol(rs)[0] / scale
    miss = max(abs(got / np.array([book(r) for r in rs]) - 1))
    return dict(squeeze=squeeze, miss=miss, middle=got[0], skin=N / scale, pull=q / scale, pc_ratio=pc / top, second_now=float(max(abs(s.sol(rs)[3] / kscale / got - 1))))


rows = [star(q) for q in (1e-3, 0.1, 0.3, 0.5, 0.8, 0.88)]
for w in rows:
    print("star of even density, 2GM/Rc^2 = %.3f: pace in the middle %.6f, at the skin %.6f; off the textbook's by %.1e; pull %.9f of GM; a neighboring now is the same one shifted, to %.1e"
          % (w["squeeze"], w["middle"], w["skin"], w["miss"], w["pull"], w["second_now"]))
out["stars"] = rows

# ------------------------------------------------- a free ball of voxels at rest in the Earth's rock, one pace for all
g4 = 4 * math.pi * G * EARTH["density"]
rough = math.sqrt(2 * 0.01 / g4)
# the whole way: a ball of free dust, a = cos^2(e/2)..., room a^3
H = math.sqrt(8 * math.pi * G * EARTH["density"] / 3)
t_of = lambda a: (math.acos(math.sqrt(a)) + math.sqrt(a * (1 - a))) / H
exact = t_of(0.99 ** (1 / 3))
print("a free ball of voxels at rest in the Earth's rock loses 1 per cent of its room in %.2f s (first order), %.2f s (whole way); a second later the loss runs at %.2e a second" % (rough, exact, g4 * 1.0))
out["free ball"] = dict(first_order=rough, whole_way=exact, rate=g4)

# ------------------------------------------------- the push that holds the count (Q1778)
# D_i(N^2 D^i p) = 0. Through any sphere r^2 W N^2 p' = k. Its cost is the same integral: int N^2 p'^2 dV = k (p_far - p_middle)
# run from the middle of the star at 0.5: the middle can not feed a flux, so k = 0. With a k by hand p has no end there:
R = 4.0
h = lambda r: math.sqrt(1 - 2 * r * r / R**3)
Nb = lambda r: 1.5 * math.sqrt(1 - 2 / R) - 0.5 * h(r)
grow = [quad(lambda r: 1 / (r * r * h(r) * Nb(r) ** 2), e, 1, limit=200)[0] for e in (1e-1, 1e-2, 1e-3, 1e-4)]
print("a push that is not even grows without end toward the middle of a star: ", ["%.3g" % g for g in grow])
neck = []
for eps in (1e-1, 1e-2, 1e-3):
    W = lambda r: math.sqrt(max(1 - 2 / r + 27 / 16 / r**4, 1e-300))
    neck.append(quad(lambda r: 1 / (r * r * W(r) ** 3), 1.5 + eps, 50, limit=500)[0])
print("  and toward the choke of a hole:", ["%.3g" % g for g in neck])
out["push"] = dict(middle=grow, choke=neck)
save("star.json", out)
