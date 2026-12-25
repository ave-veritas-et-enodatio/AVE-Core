"""Added after the fixed lines: how the share at the port ahead does near light's speed, what sits in step and what follows
the ports while an electron moves, and the backward field of the salient tank read off a solver's curve."""
import numpy as np
from ur_lib import *
from ur_port import S_of, round_trip, law, NQ, n as PN
from scipy.integrate import solve_ivp

out = {}


def moving(mu, b, j=0, d3=0.5):
    S = S_of(mu, np.pi * d3)
    kd = 3 * mu * b / np.sqrt(1 - b * b)
    ww, vv = np.linalg.eig(round_trip(kd * PN[j], S)[0])
    om = -np.angle(ww)
    idx = [i for i in np.argsort(abs(om))[:4] if om[i] > 0]
    V = np.linalg.qr(vv[:, idx])[0]
    sn = np.einsum('m,mab->ab', PN[j], SIG)
    e, u = np.linalg.eigh(V.conj().T @ np.kron(np.eye(8), sn) @ V)
    st = V @ u[:, 1]
    inn = st[:8].reshape(4, 2); inn = inn / np.linalg.norm(inn)
    ou = law(inn, mu, np.pi * d3)
    up = np.linalg.eigh(sn)[1][:, 1]
    po, pi_ = abs(up.conj() @ ou[j]) ** 2, abs(up.conj() @ inn[j]) ** 2
    A = inn.mean(0) * 2; B = np.einsum('jab,jb->a', NQ, inn) / 2
    return dict(mu=mu, b=b, kd=float(kd), out_over_in=float(po / pi_), want=(1 + b) / (1 - b), off=float(po / pi_ * (1 - b) / (1 + b) - 1),
                in_step=float(np.sum(abs(A) ** 2)), follows_ports=float(np.sum(abs(B) ** 2)), want_in_step=float((1 + np.sqrt(1 - b * b)) / 2))


rows = [moving(mu, b) for b in (0.6, 0.9, 0.99, 0.999) for mu in (2e-3, 2e-4, 2e-5)]
out['port_ahead'] = rows
# what the weightless forward half itself brings in by the port ahead, by wave number: the floor under the front-to-back ratio
fl = []
for kd in (0.3, 0.1, 0.03, 0.01, 0.003):
    S = S_of(0.0, np.pi / 2)
    ww, vv = np.linalg.eig(round_trip(kd * PN[0], S)[0]); om = -np.angle(ww)
    idx = [i for i in np.argsort(abs(om))[:4] if om[i] > 0]
    V = np.linalg.qr(vv[:, idx])[0]
    sn = np.einsum('m,mab->ab', PN[0], SIG)
    e, u = np.linalg.eigh(V.conj().T @ np.kron(np.eye(8), sn) @ V)
    st = V @ u[:, 1]; inn = st[:8].reshape(4, 2); ou = law(inn, 0.0, np.pi / 2); up = np.linalg.eigh(sn)[1][:, 1]
    r = abs(up.conj() @ inn[0]) ** 2 / abs(up.conj() @ ou[0]) ** 2
    fl.append(dict(kd=kd, in_over_out=float(r), over_kd2=float(r / kd ** 2), dB=float(-10 * np.log10(r)), speed_over_third=float(om[idx[0]] / kd * 3)))
out['floor'] = fl
hbar_c = 197.3269804e-15 * 1e6            # eV m
k = 2.3e15 / hbar_c
out['crab'] = {str(d): dict(kd=k * d, floor_dB=float(-10 * np.log10(fl[-1]['over_kd2'] * (k * d) ** 2)), tie_alone_dB=float(20 * np.log10(2 * 2.3e15 / 0.51099895069e6))) for d in (3.5e-29, 7e-32)}

# the salient tank, read off the solver's curve over one cycle round the end time
res = []
for sal in (0.01, 0.0):
    Ld, Lq = 1 + sal, 1 - sal
    wd, wq = 1 / np.sqrt(Ld), 1 / np.sqrt(Lq); wm = (wd + wq) / 2; T = np.pi / abs(wd - wq) if sal else 100 * np.pi
    t = np.linspace(T - np.pi / wm, T + np.pi / wm, 20001)
    sol = solve_ivp(lambda t, y: [-y[1], y[0] / Ld, -y[3], y[2] / Lq], (0, t[-1]), [1.0, 0.0, 0.0, -np.sqrt(1 / Lq)], rtol=1e-11, atol=1e-13, t_eval=t, method='DOP853')
    s = sol.y[0] + 1j * sol.y[2]
    F = np.trapezoid(s * np.exp(-1j * wm * t), t); B = np.trapezoid(s * np.exp(1j * wm * t), t)
    res.append(dict(saliency=sal, time=float(T), cycles=float(T * wm / 2 / np.pi), backward_share=float(abs(B) ** 2 / (abs(B) ** 2 + abs(F) ** 2))))
out['tank_solver'] = res
# the same tank with a real motor's numbers, for scale: Ld 0.20 mH, Lq 0.22 mH, 100 uF
Ld, Lq, C = 0.20e-3, 0.22e-3, 100e-6
fd, fq = 1 / np.sqrt(Ld * C) / 2 / np.pi, 1 / np.sqrt(Lq * C) / 2 / np.pi
out['bench'] = dict(fd=fd, fq=fq, half_split_Hz=(fd - fq) / 2, time_to_backward_ms=1e3 / (fd - fq) / 2)
print(json.dumps(out, indent=1))
save('more.json', out)
