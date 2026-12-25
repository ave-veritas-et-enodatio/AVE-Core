"""Q804 to Q808: two ports each, plain and two-part waves on the four-port net, the miss, and the circuit words."""
import json
import numpy as np
from scipy.optimize import brentq, minimize
from ha_lib import *

out = {}
n4 = ports(4)
J4 = np.ones((4, 4))
S_plain = (J4 / 2 - np.eye(4)).astype(complex)

# ---------------------------------------------------------------- Q804
axes = np.vstack([np.eye(3), -np.eye(3)])
rows = []
for ax in axes:
    for kd in (0.05, 0.5, 1.0, 2.0, 3.0, 5.0):
        k = kd * ax
        U = U_four(k, n4, S_plain)
        w, v = np.linalg.eig(U)
        want = np.exp(-1j * kd / np.sqrt(3))
        i = int(np.argmin(abs(w - want)))
        # the eigenvector with that phase, built directly: in by the two ports it comes from
        a = np.where(n4 @ ax < 0, 1.0, 0.0).astype(complex)       # at A the contact in direction n_j brings a wave that runs along -n_j
        b = np.where(-(n4 @ ax) < 0, 1.0, 0.0).astype(complex)    # at B the port j points along -n_j
        # phase between the two kinds of voxel fixed by one hop
        b = b * np.exp(1j * 0)
        # fit relative phase
        best = None
        for ph in np.exp(1j * np.linspace(0, 2 * np.pi, 3601)):
            x = np.concatenate([a, ph * b]) / 2
            r = np.linalg.norm(U @ x - want * x)
            if best is None or r < best:
                best = r
        # what is sent back by the ports it came in by
        back = float(np.sum(abs((S_plain @ a)[a != 0]) ** 2) / np.sum(abs(a) ** 2))
        rows.append(dict(axis=[int(x) for x in ax], kd=kd, eig_error=float(abs(w[i] - want)), state_error=float(best), sent_back=back))
out['Q804_axes'] = dict(worst_eig=max(r['eig_error'] for r in rows), worst_state=max(r['state_error'] for r in rows),
                        worst_sent_back=max(r['sent_back'] for r in rows), cases=len(rows))

def both_ways(kh):
    p = np.sqrt(3) * (n4 @ kh)
    inn, outt = (1 - p) ** 2, (1 + p) ** 2
    return float(np.sum(np.minimum(inn, outt)) / np.sum(inn))
# check the long-wave form against the exact state at small k
chk = 0
for kh in rand_dirs(50, 804):
    k = 1e-4 * kh
    U = U_four(k, n4, S_plain)
    w, v = np.linalg.eig(U)
    i = int(np.argmin(abs(-np.angle(w) - 1e-4 / np.sqrt(3))))
    a = v[:4, i]
    p = np.sqrt(3) * (n4 @ kh)
    f = (1 - p) / np.linalg.norm(1 - p)
    chk = max(chk, 1 - abs(np.vdot(f, a / np.linalg.norm(a))))
zeros = []
for kh in rand_dirs(400, 8040):
    r = minimize(lambda x: both_ways(x / np.linalg.norm(x)), kh, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-14, maxiter=4000))
    x = r.x / np.linalg.norm(r.x)
    if r.fun < 1e-9:
        zeros.append(tuple(np.round(x, 4) + 0.0))
out['Q804_directions'] = dict(long_wave_form_error=float(chk), directions_with_no_port_both_ways=sorted(set(zeros)),
                              found_from=len(zeros), at_a_contact=both_ways(n4[0]), at_a_face_diagonal=both_ways(np.array([1, 1, 0]) / np.sqrt(2)))
S3 = 2 / 3 * np.ones((3, 3)) - np.eye(3)
def back3(x, P):
    a = np.zeros(3, complex)
    a[list(P)] = np.array(x[:len(P)]) + 1j * np.array(x[len(P):])
    b = S3 @ a
    return float(np.sum(abs(b[list(P)]) ** 2) / np.sum(abs(a) ** 2))
best3 = {}
rng = np.random.default_rng(3)
for P in ((0,), (0, 1)):
    best3[str(len(P))] = min(minimize(back3, rng.normal(size=2 * len(P)), args=(P,), method='Nelder-Mead',
                                      options=dict(xatol=1e-10, fatol=1e-14)).fun for _ in range(20))
out['Q804_three_ports'] = dict(least_sent_back=best3, one_ninth=1 / 9)

# ---------------------------------------------------------------- Q805
res = []
dirs = rand_dirs(200, 805)
for d3 in (0.1, 0.25, 0.5, 0.75, 0.9):
    S = S_two_part(n4, 1, -1, np.exp(1j * np.pi * d3))
    lv = levels(U_four(np.zeros(3), n4, S))
    cnt = int(np.sum(abs(lv) < 1e-9))
    kd = 1e-3
    sp_, spl = [], []
    for kh in dirs:
        l = levels(U_four(kd * kh, n4, S))
        near = np.sort(l[np.argsort(abs(l))[:4]])
        sp_.append((near[2:].mean() - near[:2].mean()) / 2 / kd)
        spl.append(max(near[3] - near[2], near[1] - near[0]) / kd)
    res.append(dict(delta3_over_pi=d3, at_rest=cnt, speed_min=float(min(sp_)), speed_max=float(max(sp_)), pair_split=float(max(spl))))
out['Q805_speeds'] = res

def halves(axis, h, d3=0.5, kd=1e-4):
    """state of hand h running along +axis: spin along travel if h = +1. Returned: incoming power at the ports of A, from the exact state"""
    S = S_two_part(n4, 1, -1, np.exp(1j * np.pi * d3))
    U = U_four(kd * axis, n4, S)
    w, v = np.linalg.eig(U)
    om = -np.angle(w)
    idx = [i for i in np.argsort(abs(om))[:4] if om[i] > 0]
    V = np.linalg.qr(v[:, idx])[0]
    # spin along the axis, taken over all ports: splits the two hands
    M = np.kron(np.eye(8), nsig(axis))
    e, u = np.linalg.eigh(V.conj().T @ M @ V)
    st = V @ u[:, int(np.argmax(h * e))]
    a = st[:8].reshape(4, 2)
    b = (S @ st[:8]).reshape(4, 2)
    a2 = np.sum(abs(a) ** 2, axis=1)
    # hand on each contact: incoming at port j runs along -n_j; outgoing along +n_j
    hin = [float(np.real(np.vdot(a[j], -nsig(n4[j]) @ a[j]) / max(a2[j], 1e-300))) for j in range(4)]
    b2 = np.sum(abs(b) ** 2, axis=1)
    hout = [float(np.real(np.vdot(b[j], nsig(n4[j]) @ b[j]) / max(b2[j], 1e-300))) for j in range(4)]
    return a2 / a2.sum(), b2 / b2.sum(), hin, hout
ax = np.array([0, 0, 1.0])
shares = {}
for name, axis, h in (('right_running_up', ax, +1), ('left_running_down', -ax, -1), ('left_running_up', ax, -1)):
    i, o, hi, ho = halves(axis, h)
    behind = n4 @ axis < 0
    shares[name] = dict(in_by_pair_it_comes_from=float(i[behind].sum()), in_by_other_pair=float(i[~behind].sum()),
                        out_by_pair_ahead=float(o[~behind].sum()), hand_on_contacts_in=hi, hand_on_contacts_out=ho,
                        in_by_port=[float(x) for x in i])
con = n4[0]
i, o, _, _ = halves(con, +1)
shares['right_running_along_a_contact'] = dict(in_by_port=[float(x) for x in i], out_by_port=[float(x) for x in o])
i, o, _, _ = halves(-con, +1)
shares['right_running_against_a_contact'] = dict(in_by_port=[float(x) for x in i], out_by_port=[float(x) for x in o])
out['Q805_shares'] = shares
# the two halves together: (1 - n.sigma) chi + (1 + n.sigma) chi = 2 chi
chi = np.array([1, 0], complex)
R = np.array([(s0 - nsig(v)) @ chi for v in n4])
L = np.array([(s0 + nsig(v)) @ chi for v in n4])
tot = R + L
out['Q805_together'] = dict(R_power=[float(x) for x in np.sum(abs(R) ** 2, 1) / 8], L_power=[float(x) for x in np.sum(abs(L) ** 2, 1) / 8],
                            sum_power=[float(x) for x in np.sum(abs(tot) ** 2, 1) / 16], sum_same_spin=float(np.max(abs(tot - 2 * chi))))

# ---------------------------------------------------------------- Q806
mu = 0.01
rows = []
for d3 in (0.25, 0.5, 0.75):
    for sg in (+1, -1):
        S = S_two_part(n4, np.exp(-1j * sg * mu), -np.exp(1j * sg * mu), np.exp(1j * np.pi * d3))
        l0 = levels(U_four(np.zeros(3), n4, S))
        near0 = np.sort(l0[np.argsort(abs(l0))[:4]])
        # which wave is the upper one at rest
        w, v = np.linalg.eig(U_four(np.zeros(3), n4, S))
        om = -np.angle(w)
        iu = int(np.argmin(abs(om - mu)))
        Cc = np.vstack([common(4), common(4)]) / np.sqrt(2)
        frac = float(np.linalg.norm(Cc.conj().T @ v[:, iu]) ** 2)
        worst = 0; shift = 0
        for kd in (0.003, 0.01, 0.03):
            for kh in dirs:
                l = levels(U_four(kd * kh, n4, S))
                nr = np.sort(l[np.argsort(abs(l))[:4]])
                hd = (nr[2:].mean() - nr[:2].mean()) / 2
                worst = max(worst, abs(hd / np.sqrt(mu ** 2 + (kd / 3) ** 2) - 1))
                shift = max(shift, abs(nr.mean()))
        rows.append(dict(delta3_over_pi=d3, sign=sg, rest_levels=[float(x) for x in near0], upper_is_common=frac, worst_off=float(worst), common_shift=float(shift)))
# first order in the miss
lin = []
for m in (0.02, 0.01, 0.005, 0.001):
    S = S_two_part(n4, np.exp(-1j * m), -np.exp(1j * m), 1j)
    l0 = levels(U_four(np.zeros(3), n4, S))
    lin.append(dict(miss=m, rest_rate=float(np.min(abs(l0)))))
out['Q806'] = dict(rows=rows, linear=lin)

# ---------------------------------------------------------------- Q807   (exp(-i omega t): a coil has admittance i/(omega L), a capacitor -i omega C)
def S_shunt(om, coil=None, cap=None):
    Y = 0
    if coil is not None:
        Y += 1j / (om * coil)      # in units of 1/Z0, coil in units Z0 tau
    if cap is not None:
        Y += -1j * om * cap        # cap in units tau/Z0
    return 2 / (4 + Y) * J4 - np.eye(4)
gam = lambda k: abs(np.sum(np.exp(1j * (n4 @ k)))) / 4
def det_level(k, om, **kw):
    U = U_four(k, n4, S_shunt(om, **kw))
    return np.min(abs(np.exp(1j * om) * np.linalg.eigvals(U) - 1))
rows = []
for kh in rand_dirs(30, 807):
    for kd in (0.0, 0.05, 0.3, 1.0):
        for Lc in (0.5, 5, 500):
            g = gam(kd * kh)
            f = lambda om: np.cos(om) + np.sin(om) / (4 * om * Lc) - g
            om = brentq(f, 1e-9, np.pi - 1e-9)
            w0sq = 1 / (2 * Lc); pred = np.sqrt(w0sq + kd ** 2 / 3)
            rows.append(dict(kd=kd, L=Lc, level=float(om), residual=float(det_level(kd * kh, om, coil=Lc)), long_wave=float(pred)))
capr = []
for kh in rand_dirs(10, 8070):
    for Cc_ in (0.5, 4.0):
        kd = 0.01
        g = gam(kd * kh)
        f = lambda om: np.cos(om) - om * Cc_ * np.sin(om) / 4 - g
        om = brentq(f, 1e-9, 0.5)
        capr.append(dict(C=Cc_, speed=om / kd, formula=float(np.sqrt(1 / 3 / (1 + Cc_ / 2))), residual=float(det_level(kd * kh, om, cap=Cc_))))
lw = [r for r in rows if r['L'] == 500 and r['kd'] <= 0.05]
Z0 = 376.730313668; c = 2.99792458e8; d = 5e-28; hbar = 1.054571817e-34; me = 9.1093837e-31
w0 = me * c ** 2 / hbar; cs = np.sqrt(3) * c
out['Q807'] = dict(cases=len(rows), worst_residual=max(r['residual'] for r in rows), rest_check=[r for r in rows if r['kd'] == 0][:3],
                   long_wave_worst=max(abs(r['level'] / r['long_wave'] - 1) for r in lw), capacitor=capr[:2], cap_worst=max(abs(r['speed'] / r['formula'] - 1) for r in capr),
                   cap_residual=max(r['residual'] for r in capr),
                   coil_for_the_electrons_rate_henry=float(Z0 * cs / (2 * d * w0 ** 2)), contact_own_inductance_henry=float(Z0 * d / cs))

# ---------------------------------------------------------------- Q808
def tank(om, om0, T):
    return np.exp(2j * np.arctan((om - om0) * T / 2))
rows = []
for T in (0.2, 0.5, 1, 2, 5):
    for wc, wh in ((0.005, -0.005), (0.008, -0.002), (-0.005, 0.005)):
        # levels at k = 0: exp(i om) S_c(om) = 1; exp(i om) S_h(om) = -1 with S_h = -tank
        lc = brentq(lambda o: np.angle(np.exp(1j * o) * tank(o, wc, T)), -0.2, 0.2)
        lh = brentq(lambda o: np.angle(np.exp(1j * o) * tank(o, wh, T)), -0.2, 0.2)
        rr = abs(lc - lh) / 2
        rows.append(dict(T=T, wc=wc, wh=wh, rest_rate=rr, formula=abs(wc - wh) / 2 * T / (T + 1), off=abs(rr / (abs(wc - wh) / 2 * T / (T + 1)) - 1)))
# speed with storage, from the network with S(omega)
def level_near(kvec, T, wc, wh, guess, tau=1.0, extra=0.0):
    """root of a level of exp(i om tau) U(k; S(om)); extra: time moved from contact to voxel at each port"""
    def phase(o):
        S = S_two_part(n4, tank(o, wc, T), -tank(o, wh, T), 1j * np.exp(1j * o * 0.3)) * np.exp(2j * o * extra)
        l = np.angle(np.linalg.eigvals(U_four(kvec, n4, S)) * np.exp(1j * o * (tau - 2 * extra)))
        return l[np.argsort(abs(l))]
    o = guess
    for _ in range(60):
        l = phase(o)
        o2 = o - 0.5 * l[0] / ((tau + T))
        if abs(l[0]) < 1e-14:
            break
        o = o2
    return o, abs(l[0])
sp = []
for T in (0.2, 1, 5):
    kd = 0.003
    kh = rand_dirs(1, 9)[0]
    o, r = level_near(kd * kh, T, 0.0, 0.0, kd / 3 / (1 + T))
    sp.append(dict(T=T, speed=o / kd, formula=1 / 3 / (1 + T), residual=float(r)))
# moving the border
mv = []
for ex in (0.0, 0.1, 0.25, 0.4):
    kh = rand_dirs(1, 10)[0]
    o, r = level_near(0.02 * kh, 1.0, 0.005, -0.005, 0.006, extra=ex)
    mv.append(dict(moved=ex, level=float(o), residual=float(r)))
out['Q808'] = dict(worst_off=max(r['off'] for r in rows), rows=rows[:3], speeds=sp, border=mv)
json.dump(out, open('out/ports.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
