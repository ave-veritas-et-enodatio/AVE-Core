"""Q1913 to Q1916: the electron's tank in standard ideal parts. One line with a tie to ground, two one-way lines with a tie between them, and one line
with two tanks on a carrier. Every circuit is written as node and branch laws, X' = M X for lossless parts, and its beats are the roots of M. The formulas
stand beside them and are not used to get them. Units: electron's length, electron's beat, line impedance 1, unless a name says otherwise."""
from ci_lib import *

out = {}
I1 = 1j
ks = np.array([0., .05, .1, .3, 1., 3., 10.])
beta = ks / np.sqrt(1 + ks ** 2)


def roots(M, E=None):
    """beats and waves of X' = M X with stored energy X+ E X / 2; the beats of a lossless circuit are real"""
    w, X = np.linalg.eig(1j * M)                                          # X ~ exp(-i w t)
    assert abs(w.imag).max() < 1e-7 * max(1, abs(w).max()), w
    return w.real, X


def lossless(M, E):
    """energy is kept: E M + M+ E = 0"""
    return float(abs(E @ M + M.conj().T @ E).max())


# ---------------------------------------------------------------- the smooth circuits, one wave number at a time
def one_line(k, coil=1., cap=0.):
    """V, I, current in the coil to ground. (1 + cap) V' = -dI/dx - i, I' = -dV/dx, i' = coil V (coil = 1/L_tie)"""
    M = np.array([[0, -I1 * k / (1 + cap), -1 / (1 + cap)], [-I1 * k, 0, 0], [coil, 0, 0]], complex)
    return M, np.diag([1 + cap, 1, 1 / coil if coil else 1.])


def two_lines(k, kind, t):
    """right-going voltage R, left-going voltage S, and the current in a coil if there is one. A one-way line keeps C(dR/dt + c dR/dx) = -(current out)"""
    if kind == 'coil':                                                   # i' = t (R - S)
        return np.array([[-I1 * k, 0, -1], [0, I1 * k, 1], [t, -t, 0]], complex), np.diag([1, 1, 1 / t])
    if kind == 'capacitor':                                              # i = t d(R - S)/dt
        E = np.array([[1 + t, -t], [-t, 1 + t]])
        return np.linalg.solve(E, np.diag([-I1 * k, I1 * k])), E
    if kind == 'gyrator':                                                # out of R goes t S, out of S goes -t R
        return np.array([[-I1 * k, -t], [t, I1 * k]], complex), np.eye(2)


rows, worst = [], dict(one_line_coil=0, two_lines_coil=0, gyrator=0, not_lossless=0, same_circuit=0)
lean = dict(coil=[], gyrator=[])
for k, b in zip(ks, beta):
    ask = np.sqrt(1 + k * k)
    M1, E1 = one_line(k)
    w1, X1 = roots(M1)
    M2, E2 = two_lines(k, 'coil', .5)                                    # w0^2 = 2 t
    w2, X2 = roots(M2)
    M3, E3 = two_lines(k, 'gyrator', 1.)
    w3, X3 = roots(M3)
    for nm, w in (('one_line_coil', w1), ('two_lines_coil', w2), ('gyrator', w3)):
        worst[nm] = max(worst[nm], float(abs(w.max() / ask - 1)), float(abs(w.min() / ask + 1)))
    worst['not_lossless'] = max(worst['not_lossless'], lossless(M1, E1), lossless(M2, E2), lossless(M3, E3))
    # one line written as its two one-way waves a = (V + I)/sqrt2, b = -(V - I)/sqrt2, coil current scaled: is it the two-line circuit?
    T = np.array([[1, 1, 0], [-1, 1, 0], [0, 0, np.sqrt(2)]]) / np.sqrt(2)
    A = T @ M1 @ np.linalg.inv(T)
    S2 = np.diag([1, 1, np.sqrt(2)])                                     # coil current in units that make both couplings alike
    B = S2 @ M2 @ np.linalg.inv(S2)
    worst["same_circuit"] = max(worst["same_circuit"], float(abs(A - B).max()))
    for nm, w, X, E in (('coil', w2, X2, E2), ('gyrator', w3, X3, E3)):
        x = X[:, np.argmax(w)]
        e = (abs(x) ** 2 * np.diag(E)); e = e / e.sum()
        lean[nm].append([float(b)] + [float(q) for q in e] + [float((e[0] - e[1]) / (e[0] + e[1]))])
out['Q1913'] = dict(worst=worst, capacitor=[])
for r in (.1, 1., 5.):
    c1 = []
    for k in (1e-3, 1.):
        M, E = one_line(k, coil=0, cap=r); w, _ = roots(M); c1.append(float(w.max() / k * np.sqrt(1 + r)))
        M, E = two_lines(k, 'capacitor', r); w, _ = roots(M); c1.append(float(w.max() / k * np.sqrt(1 + 2 * r)))
        worst['not_lossless'] = max(worst['not_lossless'], lossless(M, E))
    out['Q1913']['capacitor'].append(dict(C_tie_over_C=r, speed_times_root_one_line_and_two_lines=c1))
out['Q1914'] = dict(columns='v/c, share right, share left, (share in the coil), lean of the two lines', **lean)
out['Q1914']['formulas_worst'] = dict(
    coil=max(max(abs(q[1] - (1 + q[0]) ** 2 / 4), abs(q[2] - (1 - q[0]) ** 2 / 4), abs(q[3] - (1 - q[0] ** 2) / 2), abs(q[4] - 2 * q[0] / (1 + q[0] ** 2))) for q in lean['coil']),
    gyrator=max(max(abs(q[1] - (1 + q[0]) / 2), abs(q[2] - (1 - q[0]) / 2), abs(q[3] - q[0])) for q in lean['gyrator']))

# ---------------------------------------------------------------- the same as chains of lumped sections, for circuits one could solder
# (a) one line: series coil L, shunt capacitor C, shunt coil to ground, sections of length s
chain = []
for s in (1., .3, .1, .03):
    for k in (.3, 1.):
        n = 1                                                             # one section with the phase k s
        M = np.array([[0, -(1 - np.exp(-I1 * k * s)) * (-1), -1 / 1], [(1 - np.exp(I1 * k * s)) * (-1) * -1, 0, 0], [1, 0, 0]], complex)
        # C = s, L = s, L_tie = 1/s; V' = (I_in - I_out - i)/C, I' = (V_left - V_right)/L, i' = V/L_tie
        M = np.array([[0, (1 - np.exp(I1 * k * s)) / s, -1 / s], [(np.exp(-I1 * k * s) - 1) / s, 0, 0], [s, 0, 0]], complex)
        w, _ = roots(M)
        chain.append([s, k, float(w.max() / np.sqrt(1 + k * k) - 1)])
out['chain_of_sections'] = dict(columns='section over electron length, wave number, beat over the electron law, less 1', rows=chain,
                                top_of_the_band_with_one_electron_length_a_section=float(np.sqrt(1 + 4)))

# ---------------------------------------------------------------- Q1915: on a carrier
# one line with a tank in series (L1, C1) and a tank to ground (C2, L2), sections of length s, resonances at wm + w0 and wm - w0 or the other way round
car = []
for wm in (10., 100., 1000.):
    s = 1e-3 / 1.0
    L1, C2 = s / 2, s / 2                                                # half an ordinary line's: the speed near the middle is then 1
    ws, wh = wm - 1, wm + 1                                              # series short under the middle, open to ground over it: electron over, positron under
    C1, L2 = 1 / (ws ** 2 * L1), 1 / (wh ** 2 * C2)
    for k in (0., .3, 1., 3.):
        p = np.exp(I1 * k * s)
        # unknowns: V node, i2 in L2, I1 series current, q1 voltage on C1
        M = np.array([[0, -1 / C2, (1 - p) / C2, 0], [1 / L2, 0, 0, 0], [(1 / p - 1) / L1, 0, 0, -1 / L1], [0, 0, 1 / C1, 0]], complex)
        E = np.diag([C2, L2, L1, C1])
        w, X = roots(M)
        for sign in (1, -1):
            ask = wm + sign * np.sqrt(1 + k * k)
            j = np.argmin(abs(w - ask))
            x = X[:, j]
            e = abs(x) ** 2 * np.diag(E); e = e / e.sum()
            tank_ground, tank_line = e[0] + e[1], e[2] + e[3]
            V, I = x[0] * np.sqrt(C2), x[2] * np.sqrt(L1) * np.exp(I1 * k * s / 2)
            a, b = abs(V + I) ** 2, abs(V - I) ** 2
            car.append([wm, k, sign, float(w[j] - wm), float((w[j] - wm) / (sign * np.sqrt(1 + k * k)) - 1), float(tank_ground), float((a - b) / (a + b)),
                        float(sign * k / np.sqrt(1 + k * k))])
out['Q1915'] = dict(columns='carrier over electron beat, wave number, electron +1 or positron -1, beat from the middle, miss of the law, energy in the tank to ground, lean, v/c',
                    two_tanks=car)
# two one-way lines that cross nought wave number at the carrier, with a capacitor or a coil between them
tie = []
for wm in (10., 100., 1000.):
    for kind in ('capacitor', 'coil'):
        for k in (0., .3, 1., 3.):
            # each one-way line is a row of tanks at wm: V' = -(+-) dV/dx - i_L/C, i_L' = V/L with 1/(LC) = wm^2, plus the tie; first order lines with a carrier
            # energy: C V^2/2 + L i^2/2. The one-way step acts on both quadratures alike, so that the envelope runs at speed 1
            t = 2 / wm if kind == 'capacitor' else 2 * wm                 # C_tie/C, or 1/(L_tie C): both split the two alike tanks by 2 w0
            Z = np.zeros((2, 2)); s3 = np.diag([1., -1])
            Cm = np.eye(2) + (t * np.array([[1, -1], [-1, 1]]) if kind == 'capacitor' else 0)
            Km = wm ** 2 * np.eye(2) + (t * np.array([[1, -1], [-1, 1]]) if kind == 'coil' else 0)
            M = np.block([[-I1 * k * np.linalg.solve(Cm, s3), -np.linalg.solve(Cm, Km)], [np.eye(2), -I1 * k * s3]])
            w, X = np.linalg.eig(1j * M)
            pos = np.nonzero(w.real > wm / 2)[0]
            pos = pos[np.argsort(w[pos].real)]
            mid = w[pos].real.mean()
            up = X[:, pos[-1]]; e = abs(up[:2]) ** 2
            half = (w[pos[-1]].real - w[pos[0]].real) / 2
            tie.append([wm, kind, k, float(half / np.sqrt(1 + k * k) - 1), float((e[0] - e[1]) / e.sum()), float(k / np.sqrt(1 + k * k)), float(mid / wm - 1), float(abs(w.imag).max())])
out['Q1915']['tie_between_two_lines'] = dict(columns='carrier, part, wave number, miss of half the split, lean, v/c, shift of the middle, loss', rows=tie)

# ---------------------------------------------------------------- Q1916: values
RK2 = H / (2 * Q ** 2)
E0 = ME * C ** 2
val = {}
for nm, Z in (('377 ohms', Z0), ('h/2e^2', RK2)):
    L, Cc = Z / C, 1 / (Z * C)                                            # for each meter
    val[nm] = dict(ohm=Z, L_per_m=L, C_per_m=Cc, for_one_electron_length=dict(L=L * LAM, C=Cc * LAM, L_tie=1 / (W0 ** 2 * Cc * LAM)),
                   for_one_voxel=dict(L=L * D, C=Cc * D, L_tie=1 / (W0 ** 2 * Cc * D)), tie_over_line_coil_in_a_voxel=(LAM / D) ** 2,
                   one_electron_energy=dict(volt=float(np.sqrt(2 * E0 * Z * W0)), ampere=float(np.sqrt(2 * E0 * W0 / Z)), charges=float(np.sqrt(2 * HBAR / Z) / Q)))
cross = np.sin(D / LAM)
val['two one-way lines'] = dict(crossover_a_voxel=float(cross), dB=float(20 * np.log10(cross)), gyrator_siemens_per_m_at_h_2e2=1 / (RK2 * LAM), siemens_a_voxel=D / (RK2 * LAM),
                                per_electron_length_neper=1.0, electron_beat_Hz=W0 / (2 * np.pi), electron_length_m=LAM)
out['Q1916'] = val
save('tank', out)
