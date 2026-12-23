"""Static checks for the rest-rate step. Usage: rest_tests.py <contact-pattern script folder> <out json>
Identities, static geometry of the net, eigenvalues of small fixed matrices, arithmetic. No time stepping. About two seconds."""
import sys, json, math
import numpy as np
cp_dir, outp = sys.argv[1], sys.argv[2]
sys.path.insert(0, cp_dir)
from cp_bloch import Cell, PRIM
hbar = 1.054571817e-34; c = 299792458.0; me = 9.1093837015e-31; alpha = 7.2973525693e-3; e = 1.602176634e-19
lam = hbar / (me * c); mc2 = me * c * c; d = 5e-28; lP = 1.616255e-35
out = {}
# Q1
a = 1e-3
def line(a, b): return math.sqrt((1 + a) * (1 + b)), math.sqrt((1 + a) / (1 + b))
dl1, z1 = line(a, a); g1 = (z1 - 1) / (z1 + 1); dl2, z2 = line(a, -a); g2 = (z2 - 1) / (z2 + 1)
out["Q1"] = dict(common=dict(delay_factor=dl1, impedance_factor=z1, reflection=g1), differential=dict(delay_factor=dl2, impedance_factor=z2, reflection=g2, a_over_2=a / 2),
                 hold=bool(g1 == 0.0 and abs(dl1 - (1 + a)) < 1e-6 and abs(dl2 - 1) < 1e-6 and abs(g2 - a / 2) < 1e-6))
# Q2
C = Cell(); w = np.exp(2j * np.pi / 3); rows = []; ok2 = True; normals = []
for s in range(4):
    U = np.array([C.bpos[b] + np.array(T) @ PRIM - C.bpos[s] for (b, T) in C.nb[s]]); ln = np.linalg.norm(U, axis=1); U = U / ln[:, None]
    n = np.cross(U[0], U[1]); n /= np.linalg.norm(n); e1 = U[0]; e2 = np.cross(n, e1)
    ang = np.array([math.atan2(u @ e2, u @ e1) % (2 * math.pi) for u in U]); order = np.argsort(ang); U = U[order]; ang = ang[order]
    copl = abs(np.cross(U[0], U[1]) @ U[2]); dots = [float(U[i] @ U[j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    res = {}
    for hand in (1, -1):
        P = np.array([(u @ e1) - 1j * hand * (u @ e2) for u in U])          # phasor of E(phi).u for E = e1 cos phi + hand e2 sin phi
        res[hand] = dict(common=abs(P.sum() / 3), positive=abs((P[0] + w * P[1] + w * w * P[2]) / 3), negative=abs((P[0] + w * w * P[1] + w * P[2]) / 3))
    along = float(np.abs(U @ n).max())
    good = (copl < 1e-9 and all(abs(x + 0.5) < 1e-9 for x in dots) and np.abs(np.abs(n) - 1 / math.sqrt(3)).max() < 1e-9 and abs(ln - 1).max() < 1e-9
            and res[1]["common"] < 1e-9 and res[-1]["common"] < 1e-9 and abs(res[1]["positive"] - 1) < 1e-9 and res[1]["negative"] < 1e-9
            and abs(res[-1]["negative"] - 1) < 1e-9 and res[-1]["positive"] < 1e-9 and along < 1e-9)
    ok2 = ok2 and good; normals.append(n)
    rows.append(dict(sphere=s, contact_lengths=[float(x) for x in ln], coplanar=float(copl), cosines=dots, normal=[float(x) for x in n], hand_plus=res[1], hand_minus=res[-1], along_normal=along))
N = np.array(normals); cross = [abs(float(N[i] @ N[j])) for i in range(4) for j in range(i + 1, 4)]
ok2 = ok2 and all(abs(x - 1 / 3) < 1e-9 for x in cross) and len(C.edges) == 6
out["Q2"] = dict(spheres=rows, normals_pairwise_abs_cos=cross, contacts_in_cell=len(C.edges), spheres_in_cell=4, left_over=len(C.edges) - 4, hold=bool(ok2))
# directions
dirs = [np.array(v, float) for v in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [2, 1, 0], [3, 2, 1])]
rng = np.random.default_rng(11); dirs += [rng.normal(size=3) for _ in range(16)]; dirs = [v / np.linalg.norm(v) for v in dirs]
# Q3
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]], complex); I2 = np.eye(2)
def H(k, v=1.0, Om=1.0):
    sk = v * (k[0] * sx + k[1] * sy + k[2] * sz); return np.block([[sk, Om * I2], [Om * I2, -sk]])
worst = 0.0
for kk in (0.7, 3.0):
    for n in dirs:
        ev = np.sort(np.linalg.eigvalsh(H(kk * n))); t = math.sqrt(1 + kk * kk); worst = max(worst, float(np.abs(ev - np.array([-t, -t, t, t])).max()))
H0 = H(np.zeros(3)); chi = np.array([1.0, 0.0]); s_mode = np.concatenate([chi, chi]) / math.sqrt(2); d_mode = np.concatenate([chi, -chi]) / math.sqrt(2)
rs = float(np.abs(H0 @ s_mode - s_mode).max()); rd = float(np.abs(H0 @ d_mode + d_mode).max())
kk = 1e-3; om = float(np.linalg.eigvalsh(H(kk * dirs[2]))[-1]); env = (om - 1.0) / (kk * kk / 2)
out["Q3"] = dict(worst_eigenvalue_error=worst, sum_mode_residual=rs, difference_mode_residual=rd, envelope_ratio=env,
                 hold=bool(worst < 1e-12 and rs < 1e-12 and rd < 1e-12 and abs(env - 1) < 1e-6))
# Q4
K = hbar / e; V = K * (mc2 / hbar); gap = 2 * mc2 / e / 1e6
out["Q4"] = dict(hbar_over_e=K, volts_at_rest_rate=V, mc2_over_e=mc2 / e, gap_MeV=gap,
                 hold=bool(abs(K - 6.582e-16) < 1e-19 and abs(V - 510999) < 1 and abs(V - mc2 / e) < 1e-6 and abs(gap - 1.022) < 1e-3))
# Q5
kappa = hbar * c / (16 * math.sqrt(2) * math.pi * alpha * d); rho = math.sqrt(2) * hbar * d / (math.pi * alpha * c); Om = mc2 / hbar
J = rho * Om * Om; Jk = J / kappa; lJ = c * math.sqrt(rho / J)
def nbr(k):
    M = np.zeros((4, 4), complex)
    for s in range(4):
        for (b, T) in C.nb[s]: M[s, b] += np.exp(1j * (k @ (np.array(T) @ PRIM)))
    return M
mus = []
for n in dirs:
    ev = np.linalg.eigvalsh(nbr(0.01 * n)); mus.append(float((3 - ev[-1]) / 1e-4))
herm = float(np.abs(nbr(0.3 * dirs[5]) - nbr(0.3 * dirs[5]).conj().T).max()); ev0 = [float(x) for x in np.linalg.eigvalsh(nbr(np.zeros(3)))]
Istar = J * rho / (64 * kappa); hop_c = math.sqrt(1.5); link = (d / lam) / hop_c; fcount = 0.8688 * alpha * (lam / d)
q5 = dict(J_over_kappa=Jk, formula=32 * (d / lam) ** 2, second_length_over_lambda_bar=lJ / lam, mu_over_kd2=mus, mu_spread=max(mus) - min(mus), neighbour_matrix_hermitian=herm,
          levels_at_zone_centre=ev0, I_over_rho=Istar / rho, half_d_over_lambda_sq=(d / lam) ** 2 / 2, hop_for_light_speed=hop_c, link_over_hop=link, count_rest_energy_electrons=fcount)
q5["hold"] = bool(abs(Jk / 5.36e-29 - 1) < 0.01 and abs(Jk / q5["formula"] - 1) < 1e-9 and abs(lJ / lam - 1) < 1e-9 and all(abs(m - 0.5) < 1e-3 for m in mus)
                  and abs(q5["I_over_rho"] / 8.4e-31 - 1) < 0.01 and abs(q5["I_over_rho"] / q5["half_d_over_lambda_sq"] - 1) < 1e-9 and abs(link / 1.06e-15 - 1) < 0.01
                  and abs(fcount / 4.9e12 - 1) < 0.02)
out["Q5"] = q5
# Q6
r1 = d / lam; r2 = lP / lam
out["Q6"] = dict(rate_over_grain_rate=r1, at_planck_length=r2, needed=dict(spring_J_over_kappa=Jk, sphere_inertia_I_over_rho=q5["I_over_rho"], link_over_hop=link),
                 hold=bool(abs(r1 / 1.29e-15 - 1) < 0.01 and abs(r2 / 4.19e-23 - 1) < 0.01 and all(1e-30 * 0.1 < x < 1e-14 for x in (Jk, q5["I_over_rho"], link))))
out["R1"] = dict(rest_rate_rad_per_s=Om, one_turn_seconds=2 * math.pi / Om, torque_per_ampere=K, josephson_hz_per_volt=2 * e / (2 * math.pi * hbar), muon_link_ratio=206.7682830)
out["all_hold"] = bool(all(out[k]["hold"] for k in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6")))
json.dump(out, open(outp, "w"), indent=1)
for k in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6"): print(k, "HOLD" if out[k]["hold"] else "FAIL")
print("all", out["all_hold"])
