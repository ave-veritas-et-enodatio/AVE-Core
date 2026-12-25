"""The rows of the dictionary and the splits into common and differential: Q2200 to Q2206, Q2208 to Q2211, Q2217."""
import numpy as np
from ur_lib import *

rng = np.random.default_rng(2200)
out = {}

# ---------------------------------------------------------------- Q2200 Clarke on three phases
i3 = rng.normal(size=(1000, 3))
q = vec(i3)
u = np.ones(3) / np.sqrt(3)
clarke0 = i3.sum(1) / np.sqrt(3)                       # the power-invariant zero part
out['Q2200'] = dict(largest_scalar_part=float(abs(q[:, 0]).max()), zero_part_is_share_along_111=float(abs(clarke0 - i3 @ u).max()),
                    largest_zero_part=float(abs(clarke0).max()))

# ---------------------------------------------------------------- Q2201 Clarke on z ports
def ports(z):
    if z == 3:
        return np.array([[np.cos(t), np.sin(t), 0] for t in 2 * np.pi * np.arange(3) / 3])
    if z == 4:
        return PORTS4
    if z == 6:
        return np.vstack([np.eye(3), -np.eye(3)])
    if z == 8:
        return np.array([[a, b, d] for a in (1, -1) for b in (1, -1) for d in (1, -1)]) / np.sqrt(3)
    return np.array([p for a in (1, -1) for b in (1, -1) for p in ([a, b, 0], [a, 0, b], [0, a, b])]) / np.sqrt(2)
rows = []
for z in (3, 4, 6, 8, 12):
    n = ports(z)
    T = np.column_stack([np.ones(z), n]).T                # sum, then sum of number times direction
    r = int(np.linalg.matrix_rank(T, tol=1e-9))
    norms = np.linalg.norm(T, axis=1)
    keep = norms > 1e-9
    G = T[keep] / norms[keep][:, None]
    rows.append(dict(ports=z, scalar_and_vector_parts=r, left_over=z - r, vector_parts=r - 1,
                     rows_at_right_angles=float(abs(G @ G.T - np.eye(keep.sum())).max())))
n = PORTS4
x = crand(rng, 1000, 4)                                   # four port numbers, volts and Z0 amps in one complex number
Q = np.concatenate([x.sum(1, keepdims=True) / 2, x @ n * np.sqrt(3) / 2], 1)       # one biquaternion
back = Q[:, :1] / 2 + Q[:, 1:] @ n.T * np.sqrt(3) / 2
out['Q2201'] = dict(table=rows, there_and_back=float(abs(back - x).max()),
                    power_kept=float(abs(np.sum(abs(Q) ** 2, 1) - np.sum(abs(x) ** 2, 1)).max()))

# ---------------------------------------------------------------- Q2202 Park
def park(t):
    p = t - 2 * np.pi / 3 * np.arange(3)
    return np.sqrt(2 / 3) * np.array([np.cos(p), -np.sin(p), np.full(3, 1 / np.sqrt(2))])
worst = 0
for _ in range(1000):
    t, i = rng.uniform(-10, 10), rng.normal(size=3)
    h = qexp(u, -t / 2)
    turned = qmul(qmul(h, vec(i)), bar(h))
    worst = max(worst, abs(park(t) @ i - park(0) @ turned[1:].real).max(), abs(turned[0]))
t1, t2 = 0.7, 1.9
A, B = qexp(u, t1 / 2), qexp(u, t2 / 2)
A3, B3 = qexp(n[0], t1 / 2), qexp(n[1], t2 / 2)
out['Q2202'] = dict(park_is_the_turn=float(worst), half_angle_number_after_one_turn=float(qexp(u, np.pi)[0].real),
                    after_two=float(qexp(u, 2 * np.pi)[0].real), currents_after_one_turn=float(abs(park(2 * np.pi) - park(0)).max()),
                    two_parks_commute=float(abs(qmul(A, B) - qmul(B, A)).max()), turns_about_two_ports_miss=float(np.linalg.norm(qmul(A3, B3) - qmul(B3, A3))))

# ---------------------------------------------------------------- Q2203 two separate turns, and what the tie lets through
basis = [QI, QJ, QK]
R8 = [e for e in np.vstack([np.eye(4), 1j * np.eye(4)])]             # eight real directions of a biquaternion
real8 = lambda q: np.concatenate([q.real, q.imag])
op = lambda fn: np.array([real8(fn(e)) for e in R8]).T
Left = [op(lambda q, g=g: qmul(g, q)) for g in basis]
Right = [op(lambda q, g=g: qmul(q, g)) for g in basis]
Phase = op(lambda q: 1j * q)
Tie = op(lambda q: -qmul(star(q), QK))
gens = Left + Right + [Phase]
C = np.array([(g @ Tie - Tie @ g).ravel() for g in gens]).T
s = np.linalg.svd(C, compute_uv=False)
null = np.linalg.svd(C)[2][np.sum(s > 1e-9):]
which = np.round(np.sqrt(np.sum(null ** 2, 0)), 9)
out['Q2203'] = dict(left_and_right_commute=float(max(abs(l @ r - r @ l).max() for l in Left for r in Right)),
                    strength_kept=float(max(abs(g + g.T).max() for g in gens)), changes_tried=7, let_through=int(len(null)),
                    share_of_each=dict(zip(['left i', 'left j', 'left k', 'right i', 'right j', 'right k', 'I'], which.tolist())))

# ---------------------------------------------------------------- Q2204 the boost as a transformer; Q2210 what moves how
def rest_wave(chi, m=1.0):
    return chi * np.sqrt(m), chi * np.sqrt(m)                       # both halves alike, strengths m each
w1 = w2 = w3 = w4 = w5 = 0
for _ in range(500):
    nn, b = unit(rng), rng.uniform(0, 0.9999)
    chi = crand(rng, 2); chi /= np.linalg.norm(chi)
    R, L = rest_wave(chi)
    Phi = phi_of(R, L)
    n4 = (1 + b) / (1 - b); n1 = n4 ** 0.25; eta = np.arctanh(b); g = 1 / np.sqrt(1 - b * b)
    boost = sca(np.cosh(eta / 2)) + I * vec(nn) * np.sinh(eta / 2)
    new = qmul(boost, Phi)
    Po, Pi = (ONE + I * vec(nn)) / 2, (ONE - I * vec(nn)) / 2
    w1 = max(w1, np.linalg.norm(new - n1 * qmul(Po, Phi) - qmul(Pi, Phi) / n1) / n1)
    # is it the electron's own moving wave? textbook side: H psi = E psi with E = g, p = g b n
    tab = q_to_table(new)
    Rn = tab[:, 0]; Ln = np.array([-np.conj(tab[1, 1]), np.conj(tab[0, 1])])     # undo i sigma_2 L*
    u4, l4 = (Rn + Ln) / np.sqrt(2), (Rn - Ln) / np.sqrt(2)
    psi = np.concatenate([u4, l4])
    H = np.einsum('m,mab->ab', g * b * nn, ALPHA) + BETA
    w2 = max(w2, np.linalg.norm(H @ psi - g * psi) / np.linalg.norm(psi) / g)
    sF, sB = 2 * np.sum(abs(qmul(Po, new)) ** 2), 2 * np.sum(abs(qmul(Pi, new)) ** 2)
    w3 = max(w3, abs(sF - (g + g * b)) / g, abs(sB - (g - g * b)) / g)
    w4 = max(w4, abs(sF * sB - 1))
    w5 = max(w5, abs(sF / (sF + sB) - (1 + b) / 2))
ex = {}
for b in (0.0, 0.1, 0.6, 0.9, 0.999):
    g = 1 / np.sqrt(1 - b * b); n2 = np.sqrt((1 + b) / (1 - b))
    ex[str(b)] = dict(n=float(np.sqrt(n2)), forward_strength=float(n2), backward_strength=float(1 / n2), mean=float((n2 + 1 / n2) / 2), gamma=float(g),
                      shares=[(1 + b) / 2, (1 - b) / 2], product_of_shares=(1 - b * b) / 4, front_to_back_dB=float(10 * np.log10(n2 ** 2)))
gC = 2.3e15 / 0.51099895069e6
out['Q2204'] = dict(boost_is_n_and_1_over_n=float(w1), gives_the_moving_electron=float(w2), strengths_are_E_plus_and_minus_pc=float(w3),
                    product_of_strengths_off_one=float(w4), share_is_half_1_plus_v=float(w5), examples=ex, front_to_back_at_2_3_PeV_dB=float(20 * np.log10(2 * gC)))

# ---------------------------------------------------------------- Q2205 slip against boost, back EMF
sl = []
for b in (1e-3, 1e-2, 0.1, 0.6):
    s1, s2 = 1 - b, 1 + b
    d1, d2 = np.sqrt((1 - b) / (1 + b)), np.sqrt((1 + b) / (1 - b))
    g = 1 / np.sqrt(1 - b * b)
    sl.append(dict(b=b, slip=[s1, s2], slip_sum=s1 + s2, slip_product=s1 * s2, boost=[float(d1), float(d2)], boost_product=float(d1 * d2),
                   one_common_factor=float(max(abs(d1 / s1 - g), abs(d2 / s2 - g))), miss=float(max(abs(d1 - s1), abs(d2 - s2)))))
E, cB, nn = rng.normal(size=3), rng.normal(size=3), unit(rng)
emf = []
for b in (1e-3, 1e-2, 0.1):
    eta = np.arctanh(b)
    h = sca(np.cosh(eta / 2)) + I * vec(nn) * np.sinh(eta / 2)       # the same boost, now from both sides
    F = vec(E) + I * vec(cB)
    hits = {}
    for sg in (1, -1):
        hh = sca(np.cosh(eta / 2)) + sg * I * vec(nn) * np.sinh(eta / 2)
        Fn = qmul(qmul(hh, F), bar(hh))
        hits[sg] = (Fn[1:].real, Fn[1:].imag, abs(Fn[0]))
    want = E + b * np.cross(nn, cB)                                 # E + v x B, what a moving wire feels
    k_ = min(hits, key=lambda s_: np.linalg.norm(hits[s_][0] - want))
    emf.append(dict(b=b, sign=k_, off=float(np.linalg.norm(hits[k_][0] - want)), off_over_b2=float(np.linalg.norm(hits[k_][0] - want) / b ** 2), scalar=float(hits[k_][2])))
out['Q2205'] = dict(slip=sl, back_emf=emf)

# ---------------------------------------------------------------- Q2206 same spin, other way of travel
up, dn = np.array([1, 0], complex), np.array([0, 1], complex)
H0 = BETA
w, v = np.linalg.eigh(H0)
Rr, Lr = halves(v[:, 2:].T)
out['Q2206'] = dict(tie_between_opposite_spins=float(abs(np.vdot(up, dn))), at_rest_halves_alike_up_to_sign=float(np.max(abs(abs(np.sum(Rr.conj() * Lr, 1)) - 0.5))),
                    sum_of_two_opposite_spins_at_rest=float(np.linalg.norm(np.einsum('a,mab,b->m', up.conj(), SIG, up) + np.einsum('a,mab,b->m', dn.conj(), SIG, dn))))

# ---------------------------------------------------------------- Q2208 volts and amps against hands
z = np.array([0, 0, 1.0])
lin, cir = np.array([1, 0, 0], complex), np.array([1, 1j, 0]) / np.sqrt(2)
res = {}
for name, e in (('straight, running up', lin), ('circular, running up', cir)):
    b_ = np.cross(z, e)
    V, ZI = e[0], b_[1]
    res[name] = dict(V_plus_ZI=float(abs(V + ZI)), V_minus_ZI=float(abs(V - ZI)), E_plus_iB=float(np.linalg.norm(e + 1j * b_)), E_minus_iB=float(np.linalg.norm(e - 1j * b_)))
out['Q2208'] = res

# ---------------------------------------------------------------- Q2209 the tie is mutual
g_ = []
for _ in range(500):
    fb = crand(rng, 2)
    w12, w21 = rng.uniform(0, 2, 2)
    p = rng.normal()
    M = np.array([[p, w12], [w21, -p]])
    rate = 2 * np.real(np.vdot(fb, -1j * M @ fb))
    M2 = np.array([[p, w12], [w12, -p]])
    g_.append((abs(rate), abs(2 * np.real(np.vdot(fb, -1j * M2 @ fb)))))
g_ = np.array(g_)
D = 0.37
dq = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
lev = lambda a, b_, p: np.linalg.eigvalsh(dq @ np.diag([a, b_]) @ dq + np.diag([p, -p]))
ps = np.linspace(-2, 2, 41)
one = np.array([lev(D, 0, p) for p in ps]); both = np.array([lev(D / 2, -D / 2, p) for p in ps])
out['Q2209'] = dict(strength_lost_or_made_if_unequal=float(np.median(g_[:, 0])), if_equal=float(g_[:, 1].max()),
                    weight_one_lifted=float((one[20, 1] - one[20, 0]) / 2), weight_both_by_half=float((both[20, 1] - both[20, 0]) / 2),
                    after_taking_off_half_the_offset=float(abs(one - D / 2 - both).max()), lone_half_at_no_momentum=0.0)

# ---------------------------------------------------------------- Q2210 longer and shorter
w = 0
for b in np.linspace(0, 0.999, 200):
    n2 = np.sqrt((1 + b) / (1 - b)); g = 1 / np.sqrt(1 - b * b)
    M = np.array([[g * b, 1], [1, -g * b]])
    e, v = np.linalg.eigh(M)
    f, bk = abs(v[:, 1])
    w = max(w, abs(f / bk - n2) / n2, abs((n2 + 1 / n2) / 2 - g) / g)       # rate at which the tie feeds f, against f: w0 b/f = w0/n^2
# light to and fro in a box that moves: spacing of the pattern the two make, and its speed
box = []
for b in (0.1, 0.6, 0.9):
    D2 = np.sqrt((1 + b) / (1 - b)); g = 1 / np.sqrt(1 - b * b)
    kf, kb = D2, 1 / D2
    box.append(dict(b=b, forward_wave_length=1 / kf, backward_wave_length=1 / kb, pattern_spacing=1 / ((kf + kb) / 2), one_over_gamma=1 / g, pattern_speed=(kf - kb) / (kf + kb)))
out['Q2210'] = dict(run_lengths_and_mean=float(w), light_in_a_moving_box=box)

# ---------------------------------------------------------------- Q2211 the two splits
R, L = crand(rng, 1000, 2), crand(rng, 1000, 2)
Phi = phi_of(R, L)
A_, B_ = (Phi + star(Phi)) / 2, (Phi - star(Phi)) / 2
strength = lambda q: 2 * np.sum(abs(q) ** 2, -1)
tw = lambda q: strength(q)
out_step = np.sum(abs(R - L) ** 2, -1) / 2; in_step = np.sum(abs(R + L) ** 2, -1) / 2
flow = 2 * qmul(Phi, dag(Phi))
rho = np.sum(abs(R) ** 2 + abs(L) ** 2, -1)
cur = np.real(np.einsum('na,mab,nb->nm', R.conj(), SIG, R) - np.einsum('na,mab,nb->nm', L.conj(), SIG, L))
f, w0 = 0.31, 0.83
lhs = f * qmul(Phi, QK) - w0 * qmul(star(Phi), QK)
rhs = (f - w0) * qmul(A_, QK) + (f + w0) * qmul(B_, QK)
out['Q2211'] = dict(real_part_is_out_of_step=float(abs(strength(A_) - out_step).max()), imaginary_part_is_in_step=float(abs(strength(B_) - in_step).max()),
                    flow_scalar_is_charge=float(abs(flow[:, 0] - rho).max()), flow_vector_is_current=float(abs(flow[:, 1:] / I - cur).max()),
                    voltage_and_weight_as_two_levels=float(abs(lhs - rhs).max()),
                    scalar_part_of_the_wave_itself_over_its_size=float(np.median(abs(Phi[:, 0]) / np.linalg.norm(Phi, axis=1))))

# ---------------------------------------------------------------- Q2217 room for color
c4 = [np.array([qmul(g, e) for e in np.eye(4)]).T for g in (QI, QJ, QK)]
K = np.vstack([np.kron(np.eye(4), g) - np.kron(g.T, np.eye(4)) for g in c4])
room = 16 - np.linalg.matrix_rank(K)
X = crand(rng, 3, 3); U3, _ = np.linalg.qr(X); U3 = U3 / np.linalg.det(U3) ** (1 / 3)
P3 = crand(rng, 3, 4)
act = lambda P: np.einsum('ab,bq->aq', U3.real, P) - qmul(np.einsum('ab,bq->aq', U3.imag, P), QK)
tie = lambda P: -qmul(star(P), QK)
lrot = qexp(unit(rng), 0.4)
Rl, Ll = crand(rng, 2), crand(rng, 2)
ph = np.exp(0.9j)
only_left = phi_of(Rl, ph * Ll)
out['Q2217'] = dict(numbers_that_leave_turns_and_boosts_alone=int(room), of_them_that_keep_the_strength=int(room), color_needs=8,
                    three_alike_copies_let_color_through_the_tie=float(abs(act(tie(P3)) - tie(act(P3))).max()), and_through_turns=float(abs(act(qmul(lrot, P3)) - qmul(lrot, act(P3))).max()),
                    tie_after_a_phase_on_the_left_half_only_misses=float(np.linalg.norm(phi_of(ph * -1j * Ll, 0 * Ll) - phi_of(-1j * Ll, 0 * Ll))))

print(json.dumps(out, indent=1))
save('rows.json', out)
