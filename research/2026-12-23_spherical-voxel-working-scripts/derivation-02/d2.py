"""Derivation 2: first nonlinearity of the provisional gear medium (srs, centres held, twist and roll free) from contact geometry.
Algebra and small least-squares problems only. Units: d = 1, k_t = 1. Imports the nets of derivation 1 (d1.py)."""
import numpy as np, itertools
from math import sqrt, pi, gamma
from d1 import net, bonds
np.set_printoptions(precision=8, suppress=True, linewidth=200)
rng = np.random.default_rng(11)

def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
def rot(v):
    t = np.linalg.norm(v)
    if t < 1e-300: return np.eye(3)
    K = skew(v/t); return np.eye(3) + np.sin(t)*K + (1 - np.cos(t))*(K @ K)

# ---------------------------------------------------------------- (a) G0: the kinematic identity
def check_identity(trials=200, h=1e-5):
    n = np.array([0.3, -0.5, 0.81]); n /= np.linalg.norm(n); worst = 0.0
    for _ in range(trials):
        # smooth random finite rotation histories R_i(t) = rot(a_i t) rot(b_i sin t) and likewise for j, evaluated at a random time
        ai, bi, aj, bj = (rng.normal(size=3)*2 for _ in range(4)); t = rng.uniform(0.5, 3.0)
        Ri = lambda t: rot(ai*t) @ rot(bi*np.sin(t)); Rj = lambda t: rot(aj*t) @ rot(bj*np.sin(t))
        def omega(R):   # angular velocity in the space frame from dR/dt R^T
            W = (R(t + h) - R(t - h))/(2*h) @ R(t).T; return np.array([W[2, 1], W[0, 2], W[1, 0]])
        # body points that sit at the contact at time t, and their space velocities
        Xi = Ri(t).T @ (0.5*n); Xj = Rj(t).T @ (-0.5*n)
        vi = (Ri(t + h) @ Xi - Ri(t - h) @ Xi)/(2*h); vj = (Rj(t + h) @ Xj - Rj(t - h) @ Xj)/(2*h)
        rel = vi - vj; pred = 0.5*np.cross(omega(Ri) + omega(Rj), n)
        worst = max(worst, np.linalg.norm(rel - pred)/max(np.linalg.norm(pred), 1e-12))
    return worst

# ---------------------------------------------------------------- (b) G1 on the eight-sphere cubic cell
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8)
con = [(a, b, v) for (a, b, v) in bl if a < b]          # each contact once
assert len(con) == 12 and len({(a, b) for a, b, v in con}) == 12
eps = {0: 1}; stack = [0]
while stack:
    s = stack.pop()
    for (a, b, v) in bl:
        if a == s and b not in eps: eps[b] = -eps[s]; stack.append(b)
eps = np.array([eps[i] for i in range(N)], float)
# rotations other than the uniform alternating turn: orthonormal basis Q of the complement of the three uniform alternating patterns
U = np.zeros((3*N, 3))
for i in range(N): U[3*i:3*i + 3, :] = eps[i]*np.eye(3)/sqrt(N)
Q = np.linalg.svd(np.eye(3*N) - U @ U.T)[0][:, :3*N - 3]

def e4_second_order(phi_hat, form):
    """fourth-order energy per sphere / phi^4 for a uniform alternating turn about phi_hat, relaxed at second order (least squares)"""
    p = np.array(phi_hat, float); p /= np.linalg.norm(p)
    rows_, rhs = [], []
    for (i, j, n) in con:
        s2 = 0.5*(n - (p @ n)*p)                         # second-order stretch of the marked-point spring, in units d phi^2
        P = np.eye(3) - np.outer(n, n) if form == 'a' else np.eye(3)
        Mi = np.zeros((3, 3*N)); Mi[:, 3*i:3*i + 3] = 0.5*skew(n); Mi[:, 3*j:3*j + 3] = 0.5*skew(n)   # -(1/2)(delta_i+delta_j) x n = +(1/2) n x (...)
        rows_.append(P @ Mi); rhs.append(-(P @ s2))
    M = np.vstack(rows_); r0 = np.concatenate(rhs)
    y = np.linalg.lstsq(M, r0, rcond=None)[0]; res = M @ y - r0
    return 0.5*(res @ res)/N, 0.5*(r0 @ r0)/N            # relaxed, unrelaxed

def stretch_exact(phi, y, form):
    th = (eps[:, None]*phi[None, :]).reshape(-1) + Q @ y
    R = [rot(th[3*i:3*i + 3]) for i in range(N)]; out = []
    for (i, j, n) in con:
        s = n - 0.5*(R[i] + R[j]) @ n
        if form == 'a': s = s - (s @ n)*n
        out.append(s)
    return np.concatenate(out)

def relax_exact(phi, form, iters=60):
    y = np.zeros(3*N - 3)
    for _ in range(iters):
        r = stretch_exact(phi, y, form); J = np.zeros((len(r), len(y))); h = 1e-6
        for k in range(len(y)):
            e = np.zeros(len(y)); e[k] = h; J[:, k] = (stretch_exact(phi, y + e, form) - stretch_exact(phi, y - e, form))/(2*h)
        dy = np.linalg.lstsq(J, -r, rcond=None)[0]; y = y + dy
        if np.linalg.norm(dy) < 1e-13: break
    r = stretch_exact(phi, y, form); return 0.5*(r @ r)/N

axes = [('100', [1, 0, 0]), ('110', [1, 1, 0]), ('111', [1, 1, 1])] + [('r%02d' % k, rng.normal(size=3)) for k in range(20)]

if __name__ == '__main__':
    print("(a) G0 kinematic identity: worst relative difference between the slip velocity of the two surfaces at the contact and (d/2)(w_i + w_j) x n over 200 random finite rotation histories:", f"{check_identity():.2e}")
    print()
    for form in ('a', 'b'):
        print(f"(b) G1{form}: fourth-order energy per sphere, e4 = E/(k_t d^2 phi^4), uniform alternating turn about the axis")
        vals = {}
        for lab, ax in axes:
            rel, unrel = e4_second_order(ax, form); vals[lab] = rel
            p = np.array(ax, float); p /= np.linalg.norm(p)
            if lab in ('100', '110', '111'): print(f"    axis {lab}: e4 relaxed = {rel:.10f}   (before relaxing: {unrel:.10f})")
        r = [vals[l] for l, _ in axes[3:]]; print(f"    20 random axes: e4 from {min(r):.6f} to {max(r):.6f}")
        # cubic form e4 = a + b * sum p_i^4, from [100] and [111]; check on the rest
        b_ = (vals['100'] - vals['111'])/(1 - 1/3); a_ = vals['100'] - b_
        worst = 0
        for lab, ax in axes:
            p = np.array(ax, float); p /= np.linalg.norm(p); worst = max(worst, abs(a_ + b_*(p**4).sum() - vals[lab]))
        print(f"    two-term cubic form e4 = a + b sum p_i^4 with a = {a_:.10f}, b = {b_:.10f}; worst misfit over all 23 axes {worst:.2e}")
        print("    exact energy, relaxed by Gauss-Newton, E/phi^4:")
        for lab, ax in axes[:3]:
            p = np.array(ax, float); p /= np.linalg.norm(p)
            print(f"      axis {lab}:", [f"phi={f}: {relax_exact(f*p, form)/f**4:.8f}" for f in (0.05, 0.1, 0.2)])
        # (c) curvature of the fourth-order energy on a uniform turn phi0 (not an equilibrium): eigenvalues of d^2 f / d phi d phi, f = a (phi.phi)^2 + b sum phi_i^4
        print("    (c) local rest frequency of the uniform pattern on a static turn phi0: w^2 I/(k_t d^2 phi0^2) = eigenvalues of 4a(1 + 2 pp^T) + 12 b diag(p_i^2):")
        for lab, ax in axes[:3]:
            p = np.array(ax, float); p /= np.linalg.norm(p)
            H = 4*a_*(np.eye(3) + 2*np.outer(p, p)) + 12*b_*np.diag(p*p)
            # finite-difference Hessian of the exact relaxed energy at phi0 = 0.05 p
            f0 = 0.05; h = 0.005; Hn = np.zeros((3, 3)); E = lambda v: relax_exact(v, form)
            for u in range(3):
                for w in range(3):
                    eu = np.zeros(3); eu[u] = h; ew = np.zeros(3); ew[w] = h
                    Hn[u, w] = (E(f0*p + eu + ew) - E(f0*p + eu - ew) - E(f0*p - eu + ew) + E(f0*p - eu - ew))/(4*h*h)
            print(f"      axis {lab}: from the form {np.round(np.linalg.eigvalsh(H), 6)};  finite-difference Hessian of the exact energy at phi0 = 0.05, divided by phi0^2: {np.round(np.linalg.eigvalsh(Hn)/f0**2, 4)}")
        # swing of the whole pattern in the quartic well along [100]: V = c phi^4 with c = e4 k_t d^2, inertia I: frequency = phi0 sqrt(2c/I) * pi/(2 K), K = integral_0^1 du/sqrt(1-u^4)
        K = gamma(0.25)**2/(4*sqrt(2*pi)); c = vals['100']
        print(f"    extra: free swing of the whole pattern released at phi0 along [100]: angular frequency = {sqrt(2*c)*pi/(2*K):.6f} * phi0 * sqrt(k_t d^2/I)")
        print()
