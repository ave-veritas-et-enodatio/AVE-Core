"""Q633: what a flow alone can carry. Algebra by machine.

A flow with even clocks and even rulers is the measure -c^2 dt^2 + (dx + v dt)^2: three numbers v at
each place. Part 1 works its curvature to first order in v. Part 2 asks whether the rulers can stay
even in empty space when the medium falls freely toward two equal masses at rest.
Usage: python ri_flow.py   (a few seconds; needs sympy, numpy, scipy)
"""
import json

import numpy as np
import sympy as s

from ri_common import HERE

t, x, y, z, eps = s.symbols("t x y z epsilon")
X = (t, x, y, z)


def curvature(h):
    """First-order curvature R_abcd of a small change h_ab of the flat measure."""
    d = lambda f, a, b: s.diff(f, X[a], X[b])
    return lambda a, b, m, n: s.simplify((d(h[a, n], b, m) + d(h[b, m], a, n) - d(h[a, m], b, n) - d(h[b, n], a, m)) / 2)


# ---------------------------------------------------------------- 1. first order
v = [s.Function(f"v{i}")(*X) for i in range(3)]
flow = s.zeros(4)
for i in range(3):
    flow[0, i + 1] = flow[i + 1, 0] = v[i]
R = curvature(flow)
pairs = [(1, 2), (1, 3), (2, 3)]
in_space_flow = {f"{p}{q}": str(R(*p, *q)) for p in pairs for q in pairs}
f = s.Function("f")(t - z)
wave = s.zeros(4)
wave[1, 1], wave[2, 2] = f, -f
Rw = curvature(wave)
in_space_wave = {f"{p}{q}": str(Rw(*p, *q)) for p in pairs for q in pairs}

# ---------------------------------------------------------------- 2. free fall toward one mass and toward two
# speed potential T with |grad T|^2 = 2 x (pull's potential); rulers stay even in empty space only if (div)^2 = (sum of all squares)
r, a, b0, th = s.symbols("r a b0 theta", positive=True)              # b0^2 = 4GM: speed squared b0^2/r far out, for the pair
P2 = (3 * s.cos(th) ** 2 - 1) / 2


def uneven(T, order):
    """(div v)^2 - sum of squares of all slopes of v, for v = grad T(r, theta), to the given order in a."""
    Tr, Th = s.diff(T, r), s.diff(T, th)
    e_rr = s.diff(T, r, 2)
    e_tt = s.diff(T, th, 2) / r**2 + Tr / r
    e_pp = Tr / r + Th * s.cot(th) / r**2
    e_rt = s.diff(Th / r, r)
    q = (e_rr + e_tt + e_pp) ** 2 - e_rr**2 - e_tt**2 - e_pp**2 - 2 * e_rt**2
    q = s.expand(q)
    return sum(s.simplify(q.coeff(a, i)) * a**i for i in range(order + 1))


T_one = 2 * b0 * s.sqrt(r)                                           # slope b0 / sqrt(r)
one = uneven(T_one, 0)
k = s.symbols("k")
T_two = T_one + k * b0 * a**2 * r ** s.Rational(-3, 2) * P2
speed2 = s.expand(s.diff(T_two, r) ** 2 + (s.diff(T_two, th) / r) ** 2)
want = b0**2 / r * (1 + a**2 / r**2 * P2)                            # two equal masses at distance a from the middle
k_is = s.solve(s.simplify((speed2 - s.expand(want)).coeff(a, 2) * r**3 / b0**2), k)[0]
two = s.simplify(uneven(T_two.subs(k, k_is), 2))
coefficient = s.simplify(s.expand(two).coeff(a, 2) * r**5 / b0**2 / P2)
# the pair's own difference from one mass, as a tidal pull: second slopes of b0^2/2 a^2 P2 / r^3
own = s.simplify(s.diff(b0**2 / 2 * a**2 / r**3, r, 2) * r**5 / (b0**2 * a**2))


# the same with numbers: the free fall itself followed from far out, no series
def by_numbers(r_at=30.0, half=1.0):
    """Falls parcels from rest far away toward two unit masses at z = +-half and takes the slopes of their speed from neighbors."""
    from scipy.integrate import solve_ivp
    pot = lambda q: 1 / np.hypot(q[0], q[1] - half) + 1 / np.hypot(q[0], q[1] + half)

    def pull(q):
        out = np.zeros(2)
        for zc in (half, -half):
            d = np.array([q[0], q[1] - zc]); out -= d / (d @ d) ** 1.5
        return out
    far = 3e5

    def speed_at(target):
        # aim: shoot from far out along the series' direction, correct the start until the parcel passes through the target
        ang0 = np.arctan2(target[0], target[1])

        def run(ang):
            q0 = far * np.array([np.sin(ang), np.cos(ang)])
            v0 = -np.sqrt(2 * pot(q0)) * q0 / far
            stop = lambda tt, u: np.hypot(u[0], u[1]) - np.hypot(*target)
            stop.terminal = True
            so = solve_ivp(lambda tt, u: np.concatenate([u[2:], pull(u[:2])]), (0, 1e9), np.concatenate([q0, v0]), events=stop, rtol=1e-12, atol=1e-13)
            return so.y[:, -1]
        g = ang0
        for _ in range(6):
            u = run(g); miss = np.arctan2(u[0], u[1]) - ang0
            u2 = run(g + 1e-5); slope = (np.arctan2(u2[0], u2[1]) - np.arctan2(u[0], u[1])) / 1e-5
            g -= miss / slope
        return run(g)[2:]
    th0 = 0.5
    p0 = r_at * np.array([np.sin(th0), np.cos(th0)])
    h = 0.03 * r_at
    J = np.zeros((2, 2))
    for i in range(2):
        dq = np.zeros(2); dq[i] = h
        J[:, i] = (-speed_at(p0 + 2 * dq) + 8 * speed_at(p0 + dq) - 8 * speed_at(p0 - dq) + speed_at(p0 - 2 * dq)) / (12 * h)
    round_ = speed_at(p0)[0] / p0[0]
    q = (J[0, 0] + J[1, 1] + round_) ** 2 - J[0, 0] ** 2 - J[1, 1] ** 2 - round_**2 - 2 * ((J[0, 1] + J[1, 0]) / 2) ** 2
    p2 = (3 * np.cos(th0) ** 2 - 1) / 2
    return q * r_at**5 / (4.0 * half**2 * p2), J[0, 1] - J[1, 0]         # 4GM = 4 for the pair of unit masses


num, turning = by_numbers()
out = dict(flow_in_space_parts=in_space_flow, wave_in_space_parts=in_space_wave, one_mass_uneven=str(one), series_k=str(k_is), two_masses_uneven=str(two),
           coefficient=str(coefficient), pairs_own_tidal_pull_same_units=str(own), coefficient_by_numbers_at_30=num, turning=turning)
ok = all(q == "0" for q in in_space_flow.values()) and any(q != "0" for q in in_space_wave.values()) and one == 0 and coefficient != 0
out["Q633"] = dict(holds=bool(ok), text=f"flow: all nine parts in space nought; wave: {sum(q != '0' for q in in_space_wave.values())} not; one mass {one}; two masses {coefficient} (by numbers at 30 half-distances {num:.3f}) against the pair's own {own}")
(HERE / "flow.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
print("Q633", "HOLDS" if ok else "FAILS", out["Q633"]["text"])
