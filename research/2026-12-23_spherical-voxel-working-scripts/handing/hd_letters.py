"""By letters: what the rule says for slow masses, for loops round a turning mass, for a hole that turns, and for the push.

Usage: python hd_letters.py   (about half a minute; needs sympy)
"""
import random

import sympy as s

from hd_common import EARTH, G, SPACING, SPEED, YEAR, c, math, save

out = {}

# ---------------------------------------------------------------- 1. a mass under way (Q1781)
x = s.Matrix(s.symbols("x y z", real=True))
v = s.Matrix(s.symbols("vx vy vz", real=True))
a, b, M = s.symbols("a b M")
r = s.sqrt(x.dot(x))
u = M / r
V = u * (a * v + b * x * v.dot(x) / r**2)                            # the only shape a single mass allows at this order
D = lambda f, i: s.diff(f, x[i])
div = sum(D(V[i], i) for i in range(3))
# voxels: 3u more of them per far cubic meter, the crowd goes with the mass. In equals out: d(3u)/dt + div V = 0
count = s.simplify((div - sum(v[i] * D(3 * u, i) for i in range(3))) * r**3 / M)
# sliding: outside the mass its divergence is nought
S_ = s.Matrix(3, 3, lambda i, j: (D(V[i], j) + D(V[j], i)) / 2 - (div / 3 if i == j else 0))
slide = s.simplify(sum(D(S_[0, j], j) for j in range(3)) * r**5 / M)
eqs = s.Poly(count, *x, *v).coeffs() + s.Poly(slide, *x, *v).coeffs()
sol = s.solve(eqs, [a, b], dict=True)
# and the source: the flux of the sliding through a sphere against 8 pi times the momentum M v
n = x / r
th, ph = s.symbols("theta phi")
S1 = S_.subs(sol[0])
flux = []
for i in range(3):
    f = sum(S1[i, j] * n[j] for j in range(3)) * r**2
    f = f.subs({x[0]: s.sin(th) * s.cos(ph), x[1]: s.sin(th) * s.sin(ph), x[2]: s.cos(th)})
    flux.append(s.simplify(s.integrate(s.integrate(s.expand(s.simplify(f)) * s.sin(th), (ph, 0, 2 * s.pi)), (th, 0, s.pi))))
out["under way"] = {"solution": str(sol), "flux of sliding": [str(f) for f in flux]}
print("a mass under way: drift u (a v + b n (n.v)) with", sol, " beside it a =", sol[0][a], ", before and behind a + b =", sol[0][a] + sol[0][b])
print("  flux of the sliding through a sphere:", flux, " (8 pi M v up to sign: the same mass that brings the crowd)")
u0 = EARTH["GM"] / EARTH["R"] / c**2
out["under way"].update(sag_ground=u0, beside_mm_s=float(sol[0][a]) * u0 * SPEED * 1e3, ahead_mm_s=float(sol[0][a] + sol[0][b]) * u0 * SPEED * 1e3)
print("  the Earth at %.0f km/s: %.3f mm/s beside, %.3f before and behind, sag %.3e" % (SPEED / 1e3, out["under way"]["beside_mm_s"], out["under way"]["ahead_mm_s"], u0))

# ---------------------------------------------------------------- 2. beats round a loop (Q1782)
R, J = EARTH["R_equator"], EARTH["J"]
whirl = 2 * G * J / c**2 / R**2                                      # m/s at the equator
miss = 2 * math.pi * R * whirl / c**2                                # s once round, for voxels that stand still
beat = SPACING / c
# with a rate Om of the voxels round the axis the miss is 2 pi R^2 (Om - whirl/R)/c^2
turning = 2 * math.pi * R**2 * (7.292115e-5 - whirl / R) / c**2
print("the Earth: whirl %.4e m/s at the equator; voxels standing still miss by %.3e s once round, %.2e beats; turning with the ground by %.1f ns"
      % (whirl, miss, miss / beat, turning * 1e9))
# the drag on a gyroscope: half the curl of the drift, mean over a polar orbit, seen toward a star 16.84 degrees off the plane of the equator
orb = 7027.4e3
mas = math.degrees(G * J / (2 * c**2 * orb**3) * YEAR) * 3600e3
print("  Gravity Probe B: %.1f, toward its star %.1f thousandths of a second of arc a year (measured 37.2 +- 7.2)" % (mas, mas * math.cos(math.radians(16.84))))
out["loop"] = dict(whirl=whirl, miss_s=miss, miss_beats=miss / beat, with_ground_ns=turning * 1e9, gpb=mas * math.cos(math.radians(16.84)))

# ---------------------------------------------------------------- 3. drain and whirl together in Einstein's equation (Q1783)
T, rr, C, j = s.symbols("T r C j", positive=True)
W2 = 1 - 2 / rr + C**2 / rr**4
W = s.sqrt(W2)
om = 2 * j / rr**3
beta = W * C / rr**2
X = (T, rr, th, ph)
g = s.zeros(4)
g[0, 0] = -W2 + beta**2 / W2 + rr**2 * s.sin(th) ** 2 * om**2
g[0, 1] = g[1, 0] = beta / W2
g[1, 1] = 1 / W2
g[2, 2] = rr**2
g[3, 3] = rr**2 * s.sin(th) ** 2
g[0, 3] = g[3, 0] = -(rr**2) * s.sin(th) ** 2 * om
gi = s.simplify(g.inv())
Gam = [[[sum(gi[l, k] * (s.diff(g[k, mu], X[nu]) + s.diff(g[k, nu], X[mu]) - s.diff(g[mu, nu], X[k])) for k in range(4)) / 2
         for nu in range(4)] for mu in range(4)] for l in range(4)]


def ricci(mu, nu):
    e = 0
    for l in range(4):
        e += s.diff(Gam[l][mu][nu], X[l]) - s.diff(Gam[l][mu][l], X[nu])
        for k in range(4):
            e += Gam[l][l][k] * Gam[k][mu][nu] - Gam[l][nu][k] * Gam[k][mu][l]
    return e


comp = [(p, q) for p in range(4) for q in range(p, 4)]
Rf = {pq: s.lambdify((rr, th, C, j), ricci(*pq), "mpmath") for pq in comp}
import mpmath as mp                                                   # noqa: E402
mp.mp.dps = 40
random.seed(3)
rows = []
while len(rows) < 6:
    rv, tv, cv = mp.mpf(random.uniform(1.5, 9)), mp.mpf(random.uniform(0.3, 2.8)), mp.mpf(random.uniform(0.2, 1.299))
    if 1 - 2 / rv + cv**2 / rv**4 < 0.01:
        continue                                                      # no now reaches there with this strength
    worst = [max(abs(Rf[pq](rv, tv, cv, mp.mpf(jj))) for pq in comp) for jj in ("0", "1e-3", "1e-4")]
    rows.append([float(rv), float(tv), float(cv)] + [float(w) for w in worst])
    print("  r %.3f  angle %.2f  C %.3f: what Einstein's equation leaves over at turns 0, 1e-3, 1e-4: %.1e  %.3e  %.3e  (ratio %.1f)" % (*rows[-1], worst[1] / worst[2]))
out["hole that turns"] = rows
# the voxels' own swelling K on this shape, by letters
detg = s.sqrt(rr**4 * s.sin(th) ** 2 / W2)                            # room factor of a now
K = s.simplify(s.diff(detg * beta, rr) / (detg * W))
print("  swelling of the voxels' lines, drain and whirl together:", K)
out["swelling"] = str(K)

# ---------------------------------------------------------------- 4. the push that holds the count (Q1778)
# T enters the push term p * div(n) only through n; its equation is D_i(N^2 D^i p) = 0. In round shapes: (r^2 W N^2 p')' = 0
p1 = s.symbols("p1")
flat = p1 / (rr**2)                                                  # W = N = 1, inside a shell: p' = p1/r^2
print("the push: p' = k/(r^2 W N^2). Inside a star the middle asks for k = 0 (else p' = k/r^2 there); at a hole N = W and p = k * int dr/(r^2 W^3) has no end at the choke")

# ---------------------------------------------------------------- 5. the crowd of a star at rest (*added after the lines were fixed*)
# a shell of mass m shrinks slowly from R0 to R. Room inside the sphere rho: flat inside the shell, dl = (1 + m/x) dx outside.
m, R0, R1, rho, xx = s.symbols("m R0 R1 rho x", positive=True)
inside = lambda Rs: 4 * s.pi / 3 * Rs**3 + s.integrate(4 * s.pi * xx**2 * (1 + m / xx), (xx, Rs, rho))
crowd = s.factor(s.simplify(inside(R1) - inside(R0)))
brought = s.factor(s.integrate(4 * s.pi * m * xx, (xx, R1, R0)))       # flux 4 pi C with C = m R v, over the time v dt = -dR
print("a shell of mass m that shrinks from R0 to R1: more room inside a sphere far out by", crowd, "; the drain has brought", brought, "; difference", s.simplify(crowd - brought))
mE = EARTH["GM"] / c**2
print("  the Earth, gathered from twice as far out: %.2e m^3" % (2 * math.pi * mE * 3 * EARTH["R"] ** 2))
out["crowd"] = dict(crowd=str(crowd), brought=str(brought), difference=str(s.simplify(crowd - brought)), earth_m3=2 * math.pi * mE * 3 * EARTH["R"] ** 2)
save("letters.json", out)
