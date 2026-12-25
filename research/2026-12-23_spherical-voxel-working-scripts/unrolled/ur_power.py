"""Q2218 to Q2225: the power triangle at one port. Apparent, real and reactive against energy, momentum and weight.

f runs out and b runs in, in one motor at one port. Time in 1/w0, wave numbers in w0/c, a push in units of 1.32e18 V/m.
"""
import numpy as np
from scipy.integrate import solve_ivp
from ur_lib import (ALPHA, BETA, PORTS4, bar, crand, dag, halves, phi_of, qexp, qmul, save, unit, json)

rng = np.random.default_rng(2218)
out = {}
beta = lambda k: k / np.hypot(k, 1)
gam = lambda v: 1 / np.sqrt((1 - v) * (1 + v))


def level(k, sign=1):
    """forward and backward number of a steady wave along the port: electron (+1) or positron (-1), both running with v = beta(k) > 0"""
    e, v = np.linalg.eigh(np.array([[sign * k, 1], [1, -sign * k]]))
    s = v[:, 1 if sign > 0 else 0]
    return s * np.sign(s[0])


# ---------------------------------------------------------------- Q2218
f, b = crand(rng, 1000), crand(rng, 1000)
S, P, Q = abs(f) ** 2 + abs(b) ** 2, abs(f) ** 2 - abs(b) ** 2, 2 * abs(f * b)
w = float(abs(S ** 2 - P ** 2 - Q ** 2).max() / (S ** 2).max())
bad = [0.0, 0.0, 0.0, 0.0]
for _ in range(500):
    p = unit(rng) * 10 ** rng.uniform(-2, 2)                       # momentum in mc, any direction, any spin
    H = np.einsum('a,aij->ij', p, ALPHA) + BETA                    # Dirac's own table
    en = np.hypot(np.linalg.norm(p), 1)
    psi = (np.eye(4) + H / en) @ crand(rng, 4)
    psi = psi / np.linalg.norm(psi)
    R, L = halves(psi)
    Phi = phi_of(R, L)
    flow = qmul(Phi, dag(Phi))                                      # scalar and I times vector
    norm = qmul(Phi, bar(Phi))                                      # one complex number
    s, vec_, q = flow[0].real, np.linalg.norm(flow[1:]), abs(norm[0])
    bad[0] = max(bad[0], abs(vec_ / s - np.linalg.norm(p) / en))    # P/S = v/c
    bad[1] = max(bad[1], abs(q / s - 1 / en))                       # Q/S = mc^2/E
    bad[2] = max(bad[2], abs(norm[1:]).max() / s)                   # the norm has no direction
    U = qmul(qexp(unit(rng), rng.uniform(0, 3)), qexp(unit(rng), 1j * rng.uniform(0, 2)))
    P2 = qmul(U, Phi)
    bad[3] = max(bad[3], abs(qmul(P2, bar(P2))[0] - norm[0]) / s)   # turns and boosts leave it alone
out['Q2218'] = dict(triangle_any_wave=w, power_factor_is_v=bad[0], reactive_factor_is_1_over_gamma=bad[1], norm_has_no_direction=bad[2], turns_and_boosts_leave_the_norm=bad[3])

# ---------------------------------------------------------------- Q2219
w = dict(equal_size=0.0, product=0.0, cosine=0.0, in_step_on_dq=0.0, standing_wave_ratio=0.0)
rows = []
for v in list(rng.uniform(0.001, 0.9999, 300)) + [0.6]:
    k = v * gam(v)
    for sign in (1, -1):
        f, b = level(k, sign)
        V, ZI = (f + 1j * b) / np.sqrt(2), (f - 1j * b) / np.sqrt(2)
        pr = V * np.conj(ZI)
        w['equal_size'] = max(w['equal_size'], abs(abs(V) - abs(ZI)))
        w['product'] = max(w['product'], abs(pr - (v + sign * 1j / gam(v)) / 2))
        w['cosine'] = max(w['cosine'], abs(np.cos(np.angle(pr)) - v))
        Vd, Id = (f + b) / np.sqrt(2), (f - b) / np.sqrt(2)
        eta = np.arctanh(v)
        big, small = max(abs(Vd), abs(Id)), min(abs(Vd), abs(Id))
        w['in_step_on_dq'] = max(w['in_step_on_dq'], abs(np.imag(Vd * np.conj(Id))))
        w['standing_wave_ratio'] = max(w['standing_wave_ratio'], abs(small / big * (1 / np.tanh(eta / 2)) - 1))
        if v == 0.6:
            rows.append(dict(which='electron' if sign > 0 else 'positron', angle_between_volts_and_amps_deg=float(np.degrees(np.angle(pr))), swr=float(big / small), gamma_b_over_f=float(b / f)))
out['Q2219'] = dict(worst={a: float(x) for a, x in w.items()}, at_0_6c=rows)

# ---------------------------------------------------------------- Q2220: one axis, two real numbers pairs carried in time by their own real equation
def axis(k, T=2 * np.pi, n=2001):
    """f = fc cos kx + fs sin kx, B = jb likewise; (d_t + d_x) f = -B, (d_t - d_x) B = f. All real. Read at x = 0."""
    en = np.hypot(k, 1); v = beta(k)
    a, g = np.sqrt((1 + v) / 2), np.sqrt((1 - v) / 2)
    y0 = [a, 0, 0, -g]                                              # f = a cos(kx - wt), B = -g sin(kx - wt) at t = 0
    rhs = lambda t, y: [-k * y[1] - y[2], k * y[0] - y[3], k * y[3] + y[0], -k * y[2] + y[1]]
    t = np.linspace(0, T / en, n)
    s = solve_ivp(rhs, (0, T / en), y0, t_eval=t, rtol=1e-11, atol=1e-13)
    return t * en, s.y[0], s.y[2], v


w = dict(flow=0.0, other_axis=0.0)
rows = []
for v in (0.0, 0.1, 0.6, 0.9, 0.99):
    k = v * gam(v)
    ph, f1, B1, vv = axis(k)
    flow1 = f1 ** 2 - B1 ** 2
    w['flow'] = max(w['flow'], abs(flow1 - 0.5 * (v + np.cos(2 * ph))).max())
    # the other axis is the same feed a quarter beat later
    q = 500
    f2, B2 = f1[q:], B1[q:]
    tot = flow1[:len(f2)] + f2 ** 2 - B2 ** 2
    strength = f1[:len(f2)] ** 2 + B1[:len(f2)] ** 2 + f2 ** 2 + B2 ** 2
    w['other_axis'] = max(w['other_axis'], abs(tot - v).max(), abs(strength - 1).max())
    fw = f1 ** 2 / (f1 ** 2 + B1 ** 2)
    rows.append(dict(v=v, one_axis_mean_flow=float(flow1[:-1].mean()), one_axis_swing=float((flow1.max() - flow1.min()) / 2), forward_share_from=float(fw.min()), to=float(fw.max()),
                     peaks_in_one_beat=int(np.sum((f1[1:-1] ** 2 > f1[:-2] ** 2) & (f1[1:-1] ** 2 >= f1[2:] ** 2)) + 1)))
out['Q2220'] = dict(worst={a: float(x) for a, x in w.items()}, rows=rows)


# ---------------------------------------------------------------- Q2221: the part on its way
def push(e, marks, k0=-1.5, rise=80.0, n=400000):
    """two complex numbers that start as an electron of momentum k0, a push that comes up smoothly within `rise` and is then steady.
    Each step is an exact turn at the middle value of k. Returns sin(delta) where k passes the marks, all of them after the rise."""
    T = rise + (max(marks) + 0.05 - k0 - e * rise / 2) / e
    dt = T / n
    t = (np.arange(n) + 0.5) * dt
    ee = np.where(t < rise, e * np.sin(np.pi * t / rise / 2) ** 2, e)
    kk = k0 + np.cumsum(ee) * dt - ee * dt / 2
    assert k0 + e * rise / 2 < min(marks)
    en = np.hypot(kk, 1)
    co, si = np.cos(en * dt), np.sin(en * dt) / en
    f, b = np.linalg.eigh(np.array([[k0, 1], [1, -k0]]))[1][:, 1].astype(complex)
    at = {int(np.argmin(abs(kk + ee * dt / 2 - m))): m for m in marks}
    got = {}
    for i in range(n):
        f, b = (co[i] - 1j * si[i] * kk[i]) * f - 1j * si[i] * b, -1j * si[i] * f + (co[i] + 1j * si[i] * kk[i]) * b
        if i in at:
            c = np.conj(f) * b
            got[at[i]] = (float(kk[i] + ee[i] * dt / 2), float(c.imag / abs(c)))
    return got


rows = []
for e in (0.01, 0.1):
    for m, (k, sd) in push(e, [0.0, 0.75, 2.0], k0=-1.5 if e < 0.05 else -6.0).items():
        rows.append(dict(push=e, v=float(beta(k)), sin_delta=sd, want=float(e / 2 / (1 + k * k)), off_per_cent=float(100 * (sd / (e / 2 / (1 + k * k)) - 1))))
lone = []
for v in (0.0, 0.3, 0.6, 0.9):
    k = v * gam(v); en = np.hypot(k, 1)
    t = np.linspace(0, 2 * np.pi / en, 4001)
    H = np.array([[k, 1], [1, -k]])
    back = np.array([abs(((np.cos(en * x) * np.eye(2) - 1j * np.sin(en * x) / en * H) @ [1, 0])[1]) ** 2 for x in t])
    lone.append(dict(v=v, handed_over=float(back.max()), want=1 - v * v, times_in_one_beat=int(np.sum((back[1:-1] > back[:-2]) & (back[1:-1] >= back[2:])))))
steady = max(abs(2 * np.imag(np.conj(level(k)[0]) * level(k)[1])) for k in rng.uniform(0, 50, 200))
out['Q2221'] = dict(at_steady_speed=float(steady), under_a_push=rows, a_lone_half=lone)

# ---------------------------------------------------------------- Q2222
db = lambda pf: 10 * np.log10((1 + pf) / (1 - pf))
w = 0
for _ in range(1000):
    a, c = rng.uniform(-0.999, 0.999, 2)
    w = max(w, abs(db(a) + db(c) - db((a + c) / (1 + a * c))))
g = 2.3e15 / 510998.95
out['Q2222'] = dict(dB_at_0_6=float(db(0.6)), decibels_add_worst=float(w), crab=dict(dB=float(20 * np.log10(g + np.sqrt(g * g - 1))), short_of_1_by=float(1 / (g * (g + np.sqrt(g * g - 1))))),
                    lep=dict(dB=float(20 * np.log10(2 * 104.5e9 / 510998.95)), short_of_1_by=float(0.5 * (510998.95 / 104.5e9) ** 2)))

# ---------------------------------------------------------------- Q2223
s1, s2 = 3 + 4j, 5 + 0j                                             # two loads on one feeder, kW and kvar
q2 = lambda e, p: float(np.sqrt(max(e * e - np.dot(p, p), 0)))
beams = dict(each=q2(1.0, [1.0]), together=q2(2.0, [0.0]))
rnd = 0
for _ in range(2000):
    p1, p2 = rng.normal(size=3), rng.normal(size=3)
    m1, m2 = rng.uniform(0, 1, 2)
    E1, E2 = np.sqrt(m1 ** 2 + p1 @ p1), np.sqrt(m2 ** 2 + p2 @ p2)
    rnd = min(rnd, q2(E1 + E2, p1 + p2) - m1 - m2)                  # weights never add up to less
f, b = level(0.75)
out['Q2223'] = dict(feeder=dict(watts=(s1 + s2).real, vars=(s1 + s2).imag, volt_amps_together=abs(s1 + s2), volt_amps_one_by_one=abs(s1) + abs(s2)), two_beams_of_1_MeV=beams,
                    together_less_the_parts_never_below=float(rnd), own_two_halves=dict(vars_each=[q2(f * f, [f * f]), q2(b * b, [-b * b])], vars_together=q2(f * f + b * b, [f * f - b * b]), want=1 / 1.25))

# ---------------------------------------------------------------- Q2224
mc2 = 510.99895
rows = []
for v in (0.0, 0.6, 0.9):
    g = gam(v); f, b = level(v * g)
    S, P, Q = g * mc2, g * v * mc2, mc2
    rows.append(dict(v=v, S=S, P=P, Q=Q, tie=float(2 * f * b * mc2), tie_is_Q_times_reactive_factor=Q * Q / S, motion=float(v * g * (f * f - b * b) * mc2), motion_is_P_times_power_factor=P * P / S, push_paid=S - mc2))
out['Q2224_keV'] = rows

# ---------------------------------------------------------------- Q2225
w = [0.0, 0.0, 0.0]
for _ in range(500):
    u = unit(rng); v = rng.uniform(0, 0.999); p = u * v * gam(v)
    H = np.einsum('a,aij->ij', p, ALPHA) + BETA
    psi = (np.eye(4) + H / np.hypot(np.linalg.norm(p), 1)) @ crand(rng, 4)
    R, L = halves(psi / np.linalg.norm(psi))
    Phi = phi_of(R, L)
    read = []
    for n in PORTS4:
        from ur_lib import ONE, vec
        F, B = qmul((ONE + 1j * vec(n)) / 2, Phi), qmul((ONE - 1j * vec(n)) / 2, Phi)
        so, si_ = np.sum(abs(F) ** 2), np.sum(abs(B) ** 2)
        read.append((so - si_) / (so + si_))
    read = np.array(read)
    w[0] = max(w[0], abs(read - v * PORTS4 @ u).max()); w[1] = max(w[1], abs(read.sum())); w[2] = max(w[2], abs(0.75 * read @ PORTS4 - v * u).max())
out['Q2225'] = dict(reading_is_v_times_cosine=float(w[0]), four_add_up_to=float(w[1]), three_quarters_of_the_sum_is_the_speed=float(w[2]))

print(json.dumps(out, indent=1))
save('power.json', out)
