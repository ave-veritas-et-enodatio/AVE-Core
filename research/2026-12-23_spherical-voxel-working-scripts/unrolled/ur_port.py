"""Q2214 and Q2215: one voxel with four ports, as a law for what leaves by each port.

Units: a contact is d = 1 long and takes tau = 1. A wave at a port is two complex numbers. Fixed matrices, one
wave number at a time; nothing is stepped in time.
"""
import sys
import numpy as np
from ur_lib import *
sys.path.insert(0, os.path.join(HERE, '..', 'halves'))
import ha_lib                                             # section 9HA's own voxel, for comparison only

rng = np.random.default_rng(2214)
out = {}
n = PORTS4
NQ = np.array([-1j * np.einsum('m,mab->ab', v, SIG) for v in n])      # n_j as a quaternion acting on a two-part wave


def law(w, mu, delta):
    """out_j = e^{-I mu} A + e^{I mu} n_j B + e^{I delta} (in_j - A + n_j B);  A mean of in, B mean of n in"""
    A = w.mean(0)
    B = np.einsum('jab,jb->a', NQ, w) / 4
    nB = np.einsum('jab,b->ja', NQ, B)
    return np.exp(-1j * mu) * A + np.exp(1j * mu) * nB + np.exp(1j * delta) * (w - A + nB)


def S_of(mu, delta):
    S = np.zeros((8, 8), complex)
    for r in range(8):
        e = np.zeros(8, complex); e[r] = 1
        S[:, r] = law(e.reshape(4, 2), mu, delta).ravel()
    return S


# the same voxel as section 9HA's?
w = 0
for mu in (0, 0.01, 0.3):
    for d3 in (0.25, 0.5, 0.75):
        w = max(w, abs(S_of(mu, np.pi * d3) - ha_lib.S_two_part(n, np.exp(-1j * mu), -np.exp(1j * mu), np.exp(1j * np.pi * d3))).max())
S = S_of(0.2, 1.0)
out['same_voxel_as_9HA'] = float(w)
out['power_out_is_power_in'] = float(abs(S.conj().T @ S - np.eye(8)).max())


def round_trip(k, S, f=0.0, a=np.zeros(3)):
    """contacts from A (ports n_j) to B (ports -n_j): delay, and light's Park angle f - a.n on the way out"""
    kk = np.atleast_2d(k)
    ph = np.exp(-1j * (kk @ n.T)) * np.exp(1j * (n @ a))
    D = np.repeat(ph, 2, axis=1)
    U = np.zeros((len(kk), 16, 16), complex)
    U[:, :8, 8:] = np.exp(-1j * f) * D.conj()[:, :, None] * S
    U[:, 8:, :8] = np.exp(-1j * f) * D[:, :, None] * S
    return U


def levels(k, S, f=0.0, a=np.zeros(3)):
    return np.sort(-np.angle(np.linalg.eigvals(round_trip(k, S, f, a))), axis=1)


# long waves: +- sqrt(mu^2 + (kd/3)^2), twice each, with light's potentials as a shift
rows = []
for d3 in (0.25, 0.5, 0.75):
    for mu in (0.01, 0.003):
        S = S_of(mu, np.pi * d3)
        kk = unit(rng, 200) * rng.uniform(0, 3 * mu, 200)[:, None]
        l = levels(kk, S)
        o = np.argsort(abs(l), axis=1)[:, :4]
        near = np.sort(np.take_along_axis(l, o, 1), axis=1)
        want = np.sqrt(mu ** 2 + np.sum(kk ** 2, 1) / 9)
        rows.append(dict(delta_over_pi=d3, mu=mu, worst=float(max(abs(near[:, 2:].mean(1) / want - 1).max(), abs(near[:, :2].mean(1) / -want - 1).max())),
                         half_distance_worst=float(abs((near[:, 2:].mean(1) - near[:, :2].mean(1)) / 2 / want - 1).max()),
                         split_of_a_pair=float(max(abs(near[:, 3] - near[:, 2]).max(), abs(near[:, 1] - near[:, 0]).max()) / mu),
                         next_level=float(np.min(np.sort(abs(l), axis=1)[:, 4]))))
out['long_waves'] = rows
S = S_of(0.01, np.pi / 2)
f, a = 0.002, np.array([0.004, -0.007, 0.003])
kk = unit(rng, 50) * 0.02
l1 = levels(kk + a, S, f, a); l0 = levels(kk, S)
out['even_potentials_only_shift'] = float(abs(np.sort(np.exp(-1j * l1).imag, 1) - np.sort(np.exp(-1j * (l0 + f)).imag, 1)).max())

# one electron and no twin: every wave number of one cell of the reciprocal lattice, on a grid
g = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) * 2 / np.sqrt(3)       # steps between like voxels: n_i - n_j
rec = 2 * np.pi * np.linalg.inv(g).T
m = 36
frac = (np.stack(np.meshgrid(*[np.arange(m)] * 3, indexing='ij'), -1).reshape(-1, 3) + 0.5) / m
allk = frac @ rec
shifts = np.stack(np.meshgrid(*[[-1, 0, 1]] * 3, indexing='ij'), -1).reshape(-1, 3) @ rec
dist = np.min(np.linalg.norm(allk[:, None] - shifts[None], axis=2), axis=1)
twins = {}
for d3 in (0.25, 0.5, 0.75):
    S = S_of(0.0, np.pi * d3)
    lo = np.concatenate([np.min(abs(levels(q_, S)), axis=1) for q_ in np.array_split(allk, 40)])
    far = dist > 0.3
    twins[str(d3)] = dict(nearest_level_beyond_kd_0_3=float(lo[far].min()), at_kd=float(dist[far][np.argmin(lo[far])]), beyond_kd_1=float(lo[dist > 1].min()))
out['twins'] = dict(wave_numbers=int(len(allk)), by_delta=twins)

# at a port that looks along the travel: power out over power in, in the electron's own spin line
mu, d3 = 0.002, 0.5
S = S_of(mu, np.pi * d3)
prt = []
for j in range(4):
    for b in (0.0, 0.1, 0.3, 0.6, 0.9, 0.99):
        kd = 3 * mu * b / np.sqrt(1 - b * b)
        k = kd * n[j]
        ww, vv = np.linalg.eig(round_trip(k, S)[0])
        om = -np.angle(ww)
        idx = [i for i in np.argsort(abs(om))[:4] if om[i] > 0]
        V = np.linalg.qr(vv[:, idx])[0]
        sp = np.kron(np.eye(8), np.einsum('m,mab->ab', n[j], SIG))
        e, u = np.linalg.eigh(V.conj().T @ sp @ V)
        st = V @ u[:, 1]                                    # spin along the travel
        inn = st[:8].reshape(4, 2)
        ou = law(inn, mu, np.pi * d3)
        es, vs = np.linalg.eigh(np.einsum('m,mab->ab', n[j], SIG))
        up = vs[:, 1]
        po, pi_ = abs(up.conj() @ ou[j]) ** 2, abs(up.conj() @ inn[j]) ** 2
        prt.append(dict(port=j, b=b, out_over_in=float(po / pi_), want=(1 + b) / (1 - b), off=float(po / pi_ / ((1 + b) / (1 - b)) - 1),
                        dB=float(10 * np.log10(po / pi_)), spin=float(e[1]),
                        power_out_all_ports_less_in=float(np.sum(abs(ou) ** 2) - np.sum(abs(inn) ** 2))))
out['at_the_port_ahead'] = dict(worst=float(max(abs(p['off']) for p in prt)), rows=prt[:6])
# where does the electron at rest sit: on A (in step) or on B (follows the ports)?
S = S_of(0.01, np.pi / 2)
ww, vv = np.linalg.eig(round_trip(np.zeros(3), S)[0]); om = -np.angle(ww)
sits = []
for i in np.argsort(abs(om))[:4]:
    st = vv[:8, i].reshape(4, 2); st = st / np.linalg.norm(st)
    A = st.mean(0) * 2; B = np.einsum('jab,jb->a', NQ, st) / 2
    sits.append(dict(level=float(om[i]), share_in_step=float(np.sum(abs(A) ** 2)), share_follows_ports=float(np.sum(abs(B) ** 2))))
out['at_rest'] = sorted(sits, key=lambda r: r['level'])

# ---------------------------------------------------------------- Q2215: the simplest rule, a hop is half a turn about the port's axis
def H_simple(k, w0):
    k = np.atleast_2d(k)
    G = 0.75 * np.einsum('nj,jab->nab', np.exp(1j * (k @ n.T)), np.array([np.einsum('m,mab->ab', v, SIG) for v in n]))
    H = np.zeros((len(k), 4, 4), complex)
    H[:, :2, 2:] = G
    H[:, 2:, :2] = np.conj(np.swapaxes(G, 1, 2))
    H[:, :2, :2] = -w0 * S0
    H[:, 2:, 2:] = w0 * S0
    return H
w0 = 0.01
kk = unit(rng, 200) * rng.uniform(0, 0.03, 200)[:, None]
E = np.linalg.eigvalsh(H_simple(kk, w0))
want = np.sqrt(w0 ** 2 + np.sum(kk ** 2, 1))
simple = dict(long_waves_worst=float(abs(E[:, 2:].mean(1) / want - 1).max()))
# further waves at the electron's level: at X = 0 along 3 cosY cosZ = 1 + cosY + cosZ, away from the origin
s = np.linspace(1, 4, 41)
Y, Z = np.arccos((1 - s) / 3), np.arccos((1 - 4 / s) / 3)
line = np.column_stack([0 * Y, Y, Z]) * np.sqrt(3) / 2
E = np.linalg.eigvalsh(H_simple(line, 0.0))
simple['level_along_the_line_by_head'] = float(np.min(abs(E), axis=1).max())
simple['nearest_to_the_electron_kd'] = float(np.linalg.norm(line, axis=1).min())
lo = np.min(abs(np.linalg.eigvalsh(H_simple(allk, 0.0))), axis=1)
simple['share_of_wave_numbers_under_0_02'] = float(np.mean(lo[dist > 0.3] < 0.02))
simple['nearest_level_beyond_kd_0_3'] = float(lo[dist > 0.3].min())
# real part on one kind of voxel, imaginary part on the other
e, v = np.linalg.eigh(H_simple(np.zeros(3), w0)[0])
simple['at_rest_share_on_A_by_level'] = [dict(level=float(e[i]), on_A=float(np.sum(abs(v[:2, i]) ** 2))) for i in range(4)]
out['Q2215'] = simple
print(json.dumps(out, indent=1))
save('port.json', out)
