"""Q2207, Q2212 and Q2216: a locked salient rotor on capacitors, a line of plus and minus voxels, and the electron on a ramp.

The ramp carries two complex numbers. There is no net and no medium in it, and no engine.
"""
import numpy as np
from ur_lib import *

rng = np.random.default_rng(2207)
out = {}

# ---------------------------------------------------------------- Q2207
Ls, Ld_ = 1.3, 0.4
w = 0
for _ in range(500):
    th = rng.uniform(0, 7)
    i = crand(rng, 1)[0]
    # real two-winding table of a salient machine, stationary frame
    Q = np.array([[np.cos(2 * th), np.sin(2 * th)], [np.sin(2 * th), -np.cos(2 * th)]])
    lam = (Ls * np.eye(2) + Ld_ * Q) @ np.array([i.real, i.imag])
    w = max(w, abs(lam[0] + 1j * lam[1] - (Ls * i + Ld_ * np.exp(2j * th) * np.conj(i))))
    # forward current f e^{jwt}, backward b e^{-jwt}: flux in the forward slot and (conjugate) in the backward one
    f, b = crand(rng, 2)
    t = rng.uniform(0, 9)
    ii = f * np.exp(1j * t) + b * np.exp(-1j * t)
    la = Ls * ii + Ld_ * np.exp(2j * th) * np.conj(ii)
    T = np.array([[Ls, Ld_ * np.exp(2j * th)], [Ld_ * np.exp(-2j * th), Ls]])
    lf, lb = T @ np.array([f, np.conj(b)])
    w = max(w, abs(la - (lf * np.exp(1j * t) + np.conj(lb) * np.exp(-1j * t))))
al = 0.77
El = np.array([[0, np.exp(1j * al)], [np.exp(-1j * al), 0]])          # the electron at rest, tie at an angle
out['Q2207_table'] = dict(space_vector_form=float(w), electron_levels=np.linalg.eigvalsh(El).tolist(),
                          machine_levels=np.linalg.eigvalsh(np.array([[Ls, Ld_ * np.exp(2j * th)], [Ld_ * np.exp(-2j * th), Ls]])).tolist(), Ld_Lq=[Ls + Ld_, Ls - Ld_])


def tank(sal, N=4001):
    """locked rotor, alike capacitors on both axes, no losses. Exact: d and q ring each at its own rate"""
    Ld, Lq = 1 + sal, 1 - sal
    wd, wq = 1 / np.sqrt(Ld), 1 / np.sqrt(Lq)
    wm = (wd + wq) / 2
    split = abs(wd - wq)
    T = np.pi / split if split > 0 else 500 * 2 * np.pi
    t = np.linspace(0, T, N)
    # start as a forward field: d leads, q follows by a quarter turn, equal volts
    vd, vq = np.cos(wd * t), np.sin(wq * t)
    vd_, vq_ = np.sin(wd * t), -np.cos(wq * t)                       # the same a quarter cycle on
    s = vd + 1j * vq; sh = vd_ + 1j * vq_                             # space vector and its quadrature
    fw, bw = (s + 1j * sh) / 2, (s - 1j * sh) / 2
    pf, pb = abs(fw) ** 2, abs(bw) ** 2
    return dict(saliency=sal, half_split=split / 2, time_to_backward=T, forward_at_start=float(pf[0] / (pf[0] + pb[0])), backward_at_end=float(pb[-1] / (pf[-1] + pb[-1])),
                follows_sin2=float(abs(pb / (pf + pb) - np.sin(split / 2 * t) ** 2).max()))
out['Q2207_tank'] = [tank(0.01), tank(0.2), tank(0.0)]
# the same tank by a plain ordinary-differential solver, to have it from other code
from scipy.integrate import solve_ivp
Ld, Lq = 1.01, 0.99
wd, wq = 1 / np.sqrt(Ld), 1 / np.sqrt(Lq); T = np.pi / abs(wd - wq)
y0 = [1.0, 0.0, 0.0, -np.sqrt(1 / Lq)]                                # vd, id, vq, iq ; C = 1; i = -dv/dt
rhs = lambda t, y: [-y[1], y[0] / Ld, -y[3], y[2] / Lq]
sol = solve_ivp(rhs, (0, T), y0, rtol=1e-10, atol=1e-12, t_eval=np.linspace(T - 2 * np.pi, T, 4000), method='DOP853')
sv = sol.y[0] + 1j * sol.y[2]
ph = np.unwrap(np.angle(sv))
out['Q2207_solver'] = dict(turns_in_the_last_cycle=float((ph[-1] - ph[0]) / 2 / np.pi), roundness=float(abs(sv).min() / abs(sv).max()),
                           energy_kept=float(0.5 * (sol.y[0][-1] ** 2 + sol.y[2][-1] ** 2 + Ld * sol.y[1][-1] ** 2 + Lq * sol.y[3][-1] ** 2) / (0.5 * (1 + Lq * y0[3] ** 2)) - 1))

# ---------------------------------------------------------------- Q2212
SX, SY, SZ = SIG


def seg(E, m, l=1.0):
    K = 1j * E * SZ + m * SY
    k2 = m * m - E * E
    kap = np.sqrt(k2 + 0j)
    sh = np.sinh(kap * l) / kap if abs(kap) > 1e-12 else l
    return np.cosh(kap * l) * S0 + K * sh


def level(K, M1, M2):
    """lowest level at or above nought for two voxels in turn with ties M1 and M2 (c = 1, voxel = 1)"""
    from scipy.optimize import brentq
    F = lambda E: (np.trace(seg(E, M2) @ seg(E, M1)).real / 2 - np.cos(2 * K))
    Es = np.linspace(0, 1.2, 4001)
    v = np.array([F(E) for E in Es])
    if abs(v[0]) < 1e-13:
        return 0.0
    i = np.where(np.sign(v[:-1]) != np.sign(v[1:]))[0]
    return brentq(F, Es[i[0]], Es[i[0] + 1], xtol=1e-15)
rows = []
for M in (0.1, 0.3, 1.0, 2.0):
    Z = M / np.sinh(M)
    d_ = 1e-3
    sp = level(1e-3, M, -M) / 1e-3
    we = level(0.0, M + d_, -M + d_) / d_
    # a full sweep: running sum of the tie, by numbers
    x = np.linspace(0, 2, 200001); fsum = np.where(x < 1, M * x, M * (2 - x))
    Zn = 1 / np.sqrt(np.trapezoid(np.exp(2 * fsum), x) / 2 * np.trapezoid(np.exp(-2 * fsum), x) / 2)
    both = level(5e-4, M + d_, -M + d_)
    rows.append(dict(M=M, factor=float(Z), factor_by_sums=float(Zn), speed=float(sp), weight_over_offset=float(we), weight_without_offset=float(level(0.0, M, -M)),
                     moving=float(both), moving_by_rule=float(Z * np.hypot(d_, 5e-4)),
                     up_by_half_down_by_half=float(abs(level(0.0, M + d_, -(M - d_)) - we * d_))))
out['Q2212'] = rows

# ---------------------------------------------------------------- Q2216
def ramp(e, k0, k1, steps):
    """two complex numbers (forward, backward), tie 1, imbalance k from k0 to k1 at the rate e. Each small step is an exact turn
    at the middle value of k. Time in 1/w0, k in w0/c, e in units of 1.32e18 V/m. Returns state, final k and the energy books."""
    dt = (k1 - k0) / e / steps
    ks = k0 + e * dt * (np.arange(steps) + 0.5)
    en = np.hypot(ks, 1)
    co, si = np.cos(en * dt), np.sin(en * dt) / en
    U = np.empty((steps, 2, 2), complex)
    U[:, 0, 0] = co - 1j * si * ks; U[:, 1, 1] = co + 1j * si * ks
    U[:, 0, 1] = U[:, 1, 0] = -1j * si
    return dt, ks, U


def lowest(k, sign=1):
    e, v = np.linalg.eigh(np.array([[k, 1], [1, -k]]))
    return v[:, 1 if sign > 0 else 0]


def chain(U):
    while len(U) > 1:
        if len(U) % 2:
            U = np.concatenate([U, np.eye(2, dtype=complex)[None]])
        U = U[1::2] @ U[0::2]
    return U[0]
# rest to 0.6 c at one hundredth of the clamp, with the books kept
b = 0.6; g = 1 / np.sqrt(1 - b * b); kend = g * b
books = []
for steps in (20000, 80000):
    dt, ks, U = ramp(0.01, 0.0, kend, steps)
    psi = lowest(0.0); work = 0.0; en = lambda k, p: float(np.real(np.vdot(p, np.array([[k, 1], [1, -k]]) @ p)))
    e0 = en(0.0, psi)
    k = 0.0
    for s_ in range(steps):
        # half a step of push at fixed state (work = force x velocity x time), a turn at fixed push, half a step of push
        v_ = abs(psi[0]) ** 2 - abs(psi[1]) ** 2
        work += 0.01 * dt / 2 * v_
        psi = U[s_] @ psi
        v_ = abs(psi[0]) ** 2 - abs(psi[1]) ** 2
        work += 0.01 * dt / 2 * v_
    e1 = en(kend, psi)
    f2, b2 = abs(psi) ** 2
    books.append(dict(steps=steps, forward=float(f2), want=(1 + b) / 2, backward=float(b2), energy_start=e0, energy_end=e1, work=float(work), gap=float(e0 + work - e1),
                      motion_part=float(kend * (f2 - b2)), want_motion=g * b * b, tie_part=float(2 * np.real(np.conj(psi[0]) * psi[1])), want_tie=1 / g))
out['Q2216_books'] = books
# how fast is too fast
slip = []
for e in (0.01, 0.1, 0.3, 0.5, 1.0, 2.0):
    ends = []
    for K in (60.0, 120.0):
        steps = int(max(4e4, 40 * K * K / e)) if e > 0.05 else int(40 * 60 * 60 / 0.1)
        KK = K if e > 0.05 else 20.0
        dt, ks, U = ramp(e, -KK, KK, steps)
        psi = chain(U) @ lowest(-KK)
        ends.append(float(abs(np.vdot(lowest(KK, -1), psi)) ** 2))
    slip.append(dict(push=e, volts_per_meter=e * 1.3232855e18, slipped=ends, want=float(np.exp(-np.pi / e))))
out['Q2216_slip'] = slip
# in SI
hbar, me, c_, qe = 1.054571817e-34, 9.1093837139e-31, 299792458.0, 1.602176634e-19
w0 = me * c_ ** 2 / hbar
out['numbers'] = dict(w0=w0, f0=w0 / 2 / np.pi, split_of_the_two_standing_waves_Hz=2 * w0 / 2 / np.pi, clamp_V_per_m=me ** 2 * c_ ** 3 / qe / hbar, rest_keV=me * c_ ** 2 / qe / 1e3,
                      at_0_6c_keV=dict(total=g * me * c_ ** 2 / qe / 1e3, tie=me * c_ ** 2 / g / qe / 1e3, motion=g * b * b * me * c_ ** 2 / qe / 1e3, gained=(g - 1) * me * c_ ** 2 / qe / 1e3))
print(json.dumps(out, indent=1))
save('machine.json', out)
