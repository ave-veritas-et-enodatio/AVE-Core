"""Q2213: one equation for the electron, for one port, and for light. Random cases, no limit taken."""
import numpy as np
from ur_lib import *

rng = np.random.default_rng(2213)
N = 1000
out = {}
c = 1.7                                   # any number: units are free here

# --- the electron, bulk. Textbook side: i dpsi/dt = [c alpha.(p - a) + beta w0 + f] psi, a = qA/hbar, f = q phi/hbar
psi = crand(rng, N, 4)
grad = crand(rng, N, 3, 4)                # slopes of psi along x, y, z
f = rng.normal(size=N)
a = rng.normal(size=(N, 3))
w0 = rng.uniform(0.1, 3, N)
pi_psi = -1j * grad - a[:, :, None] * psi[:, None, :]
rhs = c * np.einsum('mab,nmb->na', ALPHA, pi_psi) + w0[:, None] * np.einsum('ab,nb->na', BETA, psi) + f[:, None] * psi
dt = -1j * rhs
Phi = phi_of(*halves(psi))
dPhi = phi_of(*halves(dt))
gPhi = phi_of(*halves(grad))              # (N, 3, 4)
units = np.stack([QI, QJ, QK])
nabla = sum(qmul(units[m], gPhi[:, m]) for m in range(3))
left = dPhi + I * c * nabla
right = qmul(qmul(sca(f) - I * c * vec(a), Phi), QK) - w0[:, None] * qmul(star(Phi), QK)
size = np.sqrt(np.sum(abs(left) ** 2, -1))
out['electron_bulk_worst'] = float(np.max(np.linalg.norm(left - right, axis=-1) / size))
# what each piece is worth: leave one out and look
for name, r in dict(no_star=qmul(qmul(sca(f) - I * c * vec(a), Phi), QK) - w0[:, None] * qmul(Phi, QK),
                    phase_from_the_left=qmul(QK, qmul(sca(f) - I * c * vec(a), Phi)) - w0[:, None] * qmul(star(Phi), QK)).items():
    out['electron_bulk_if_' + name] = float(np.median(np.linalg.norm(left - r, axis=-1) / size))

# --- one port: slopes only along the port's axis n
n = unit(rng, N)
g1 = crand(rng, N, 4)
an = np.sum(a * n, -1)
grad1 = n[:, :, None] * g1[:, None, :]
a1 = n * an[:, None]
pi1 = -1j * grad1 - a1[:, :, None] * psi[:, None, :]
dt1 = -1j * (c * np.einsum('mab,nmb->na', ALPHA, pi1) + w0[:, None] * np.einsum('ab,nb->na', BETA, psi) + f[:, None] * psi)
Pout, Pin = (ONE + I * vec(n)) / 2, (ONE - I * vec(n)) / 2     # the ideal directional coupler
F, B = qmul(Pout, Phi), qmul(Pin, Phi)
d1 = phi_of(*halves(dt1))
s1 = phi_of(*halves(g1))
Ft, Bt, Fs, Bs = qmul(Pout, d1), qmul(Pin, d1), qmul(Pout, s1), qmul(Pin, s1)
e1 = Ft + c * Fs - (f - c * an)[:, None] * qmul(F, QK) + w0[:, None] * qmul(star(B), QK)
e2 = Bt - c * Bs - (f + c * an)[:, None] * qmul(B, QK) + w0[:, None] * qmul(star(F), QK)
out['port_biquaternion_worst'] = float(max(np.max(np.linalg.norm(e1, axis=-1)), np.max(np.linalg.norm(e2, axis=-1))) / np.median(size))

# the same port as two unrolled motors: spin up and spin down along n, each with a line out, a line in and the tie
R, L = halves(psi)
Rt, Lt = halves(dt1)
Rs, Ls = halves(g1)
sn = np.einsum('nm,mab->nab', n, SIG)
w, v = np.linalg.eigh(sn)
up, dn = v[:, :, 1], v[:, :, 0]
br = lambda s, x: np.einsum('na,na->n', s.conj(), x)
worst = 0
for s, (fo, ft, fs), (ba, bt, bs) in ((up, (R, Rt, Rs), (L, Lt, Ls)), (dn, (L, Lt, Ls), (R, Rt, Rs))):
    ff, bb = br(s, fo), br(s, ba)
    r1 = br(s, ft) + c * br(s, fs) + 1j * (f - c * an) * ff + 1j * w0 * bb
    r2 = br(s, bt) - c * br(s, bs) + 1j * (f + c * an) * bb + 1j * w0 * ff
    worst = max(worst, abs(r1).max(), abs(r2).max())
out['port_two_motors_worst'] = float(worst / np.median(size))
# what runs out holds psi_R up and psi_L down, and nothing else
out['runs_out_is_R_up_and_L_down'] = float(np.max(abs(np.sum(abs(F) ** 2, -1) * 2 - abs(br(up, R)) ** 2 - abs(br(dn, L)) ** 2)))
out['runs_in_is_R_down_and_L_up'] = float(np.max(abs(np.sum(abs(B) ** 2, -1) * 2 - abs(br(dn, R)) ** 2 - abs(br(up, L)) ** 2)))

# --- light: the same left side. Units with eps0 = 1
E, cB = rng.normal(size=(N, 3)), rng.normal(size=(N, 3))
gE, gB = rng.normal(size=(N, 3, 3)), rng.normal(size=(N, 3, 3))        # g[m, a] = slope along m of part a; gB is of cB
J = rng.normal(size=(N, 3))
rho = np.einsum('nmm->n', gE)
gB[:, 2, 2] -= np.einsum('nmm->n', gB)
curl = lambda g: np.stack([g[:, 1, 2] - g[:, 2, 1], g[:, 2, 0] - g[:, 0, 2], g[:, 0, 1] - g[:, 1, 0]], -1)
Et = c * curl(gB) - J
cBt = -c * curl(gE)
G = vec(E) + I * vec(cB)
Gt = vec(Et) + I * vec(cBt)
gG = vec(gE) + I * vec(gB)
nab = sum(qmul(units[m], gG[:, m]) for m in range(3))
leftL = Gt + I * c * nab
rightL = -I * c * (sca(rho) - I * vec(J) / c)
out['light_worst'] = float(np.max(np.linalg.norm(leftL - rightL, axis=-1)))
# the eight real numbers of that one equation are the eight of Maxwell's four, each once
cols = []
for r in range(8):
    x = np.zeros(8); x[r] = 1
    dEt, dBt, de, dm = x[:3], x[3:6], x[6], x[7]                 # an error in each of the four laws
    q = vec(dEt) + I * vec(dBt) + I * c * (-sca(de)) + I * c * I * (-sca(dm))
    cols.append(np.concatenate([q.real, q.imag]))
out['light_rank'] = int(np.linalg.matrix_rank(np.array(cols)))
for k_, v_ in out.items():
    print(f'{k_:36s} {v_}')
save('equation.json', out)
