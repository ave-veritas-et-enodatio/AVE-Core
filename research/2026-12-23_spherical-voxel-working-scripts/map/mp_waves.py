"""Q1000 to Q1003: the map on light's waves, the parts, the counts, and light that runs along contacts."""
import json
import numpy as np
from mp_lib import *

out = {}
nets = [six(), four(), three()]

# ---------------------------------------------------------------- parts, counts, speeds
for net in nets:
    z, V = net.z, net.V
    C = 6 * V / z                                                       # in units of eps0 d
    A2 = sum(a @ a for _, a, _ in net.rings) / len(net.pos)              # ring area squared, summed per voxel
    L = A2 / (3 * V)                                                    # in units of mu0 d
    r = dict(volume_per_voxel=V, contacts_per_cell=len(net.contacts), voxels_per_cell=len(net.pos), rings_per_cell=len(net.rings),
             ring_area=float(np.linalg.norm(net.rings[0][1])), C=C, L=L, piece_of_surface=C)
    # Q1001: common part of light's waves, and the number of waves
    worst, counts = 0, set()
    for k in np.random.default_rng(3).uniform(-4, 4, (400, 3)):
        K, D = net.K(k), net.D(k)
        w, u = np.linalg.eigh(K.conj().T @ K)
        light = w > 1e-9 * w.max()
        counts.add((int(light.sum()), int(np.linalg.matrix_rank(D, tol=1e-8)), len(net.contacts)))
        worst = max(worst, float(abs(D @ u[:, light]).max()))
    r['light_waves_charge_patterns_contacts'] = sorted(counts)
    r['largest_common_part_of_light'] = worst
    # Q1002: speed at 0.01 and the miss
    def om(k):
        K = net.K(k)
        w = np.linalg.eigvalsh(K.conj().T @ K)
        return np.sqrt(np.maximum(w[-2:], 0) / (L * C))
    dd = np.vstack([dirs(300, 5), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]])
    sp = np.array([om(0.01 * u) / 0.01 for u in dd])
    r['speed_at_0.01'] = [float(sp.min()), float(sp.max())]
    miss = {}
    for kd in (0.02, 0.04, 0.08, 0.16):
        m = 1 - np.array([om(kd * u) / kd for u in dd])
        miss[kd] = m
    r['power_of_miss'] = slope([0.02, 0.04, 0.08, 0.16], [miss[q].mean() for q in miss])
    b = miss[0.04] / 0.04 ** 2
    r['miss_over_kd2'] = dict(least=float(b.min()), most=float(b.max()), mean=float(b.mean()), one_over_least=float(1 / b.min()), one_over_most=float(1 / b.max()),
                              cube_axis=b[-3].tolist(), contact_or_body_diagonal=b[-2].tolist(), face_diagonal=b[-1].tolist(),
                              largest_split_of_the_two_waves=float(abs(b[:, 0] - b[:, 1]).max()))
    r['odd_part'] = float(max(abs(om(0.3 * u) - om(-0.3 * u)).max() for u in dd[:40]))
    out[net.name] = r

# ---------------------------------------------------------------- Q1000: reading a wave of light back from ports
net = nets[1]
G = 0.75
nn = net.vec                                                            # the four contacts, A to B
ks = [0.01, 0.02, 0.04, 0.08]
one, mean = [], []
for kd in ks:
    m1 = m2 = 0
    for u in dirs(60, 11):
        k = kd * u
        K = net.K(k)
        w, v = np.linalg.eigh(K.conj().T @ K)
        for e in v[:, -2:].T:
            E0 = G * nn.T @ e                                            # the smooth wave's strength
            FA = G * nn.T @ (e * np.exp(1j * nn @ k / 2))                 # read at one A voxel
            FB = G * nn.T @ (e * np.exp(-1j * nn @ k / 2))                # read at a B voxel, taken back to its own place
            pair = (FA + FB * np.mean(np.exp(1j * nn @ k))) / 2           # A and its four B neighbours
            m1 = max(m1, np.linalg.norm(FA - E0) / np.linalg.norm(E0))
            m2 = max(m2, np.linalg.norm(pair - E0) / np.linalg.norm(E0))
    one.append(m1); mean.append(m2)
n3 = three()
ranks = [int(np.linalg.matrix_rank(sum(np.outer(n3.vec[q], n3.vec[q]) for q, sg in at))) for at in n3.at]
out['Q1000'] = dict(kd=ks, one_voxel=one, with_its_neighbours=mean, power_one=slope(ks, one), power_mean=slope(ks, mean),
                    three_ports_directions_seen_by_one_voxel=ranks,
                    sum_nn=(nn.T @ nn).tolist(), sum_n=np.abs(nn.sum(0)).max())
# the flip: a field and a shear at one voxel, read outward
E = np.array([1, 0, 0]); Q = np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]]) * S3 / 2
fA, fB = nn @ E, -nn @ E
sA = np.einsum('ij,jk,ik->i', nn, Q, nn); sB = np.einsum('ij,jk,ik->i', -nn, Q, -nn)
out['flip'] = dict(field_x_on_A=fA.tolist(), field_x_on_B=fB.tolist(), shear_yz_on_A=sA.tolist(), shear_yz_on_B=sB.tolist(),
                   shear_along_the_cube_axes_on_A=np.einsum('ij,jk,ik->i', nn, np.diag([2, -1, -1]), nn).tolist())

# ---------------------------------------------------------------- Q1003: waves of two crosswise parts along contacts, four ports
def crosswise(n):
    z = len(n)
    P = [np.eye(3) - np.outer(v, v) for v in n]
    X = [np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]) for v in n]
    E = np.linalg.qr(np.vstack(P).astype(complex))[0]; H = np.linalg.qr(np.vstack(X).astype(complex))[0]
    T = np.zeros((3 * z, 3 * z), complex)
    for j in range(z):
        T[3 * j:3 * j + 3, 3 * j:3 * j + 3] = P[j]
    PE, PH = E @ E.conj().T, H @ H.conj().T
    S = PE - PH + 1j * (T - PE - PH)
    w, u = np.linalg.eigh(T)
    return S, u[:, w > .5], float(np.linalg.norm(PE @ PH))
S, Qm, ov = crosswise(N4)
kds = [1e-3, 0.01, 0.02, 0.04, 0.08]
res = {}
one3 = np.eye(3)
for kd in kds:
    v = []
    still = 0
    for u in np.vstack([dirs(100, 812), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]]):
        ph = np.exp(-1j * kd * (N4 @ u))
        Dm = np.kron(np.diag(ph), one3)
        a = Qm.conj().T @ Dm.conj() @ S @ Qm; b = Qm.conj().T @ Dm @ S @ Qm
        n8 = a.shape[0]
        U = np.zeros((2 * n8, 2 * n8), complex); U[:n8, n8:] = a; U[n8:, :n8] = b
        l = -np.angle(np.linalg.eigvals(U))
        nr = np.sort(l[np.argsort(abs(l))[:6]])
        v.append([nr[-1] / kd, nr[-2] / kd, -nr[0] / kd, -nr[1] / kd]); still = max(still, abs(nr[2:4]).max() / kd)
    v = np.array(v)
    res[kd] = dict(least=float(v.min()), most=float(v.max()), miss=float(abs(v - 0.5).max()), two_that_stand_still=float(still))
out['Q1003'] = dict(at=res, overlap_of_E_and_H_parts=ov, power_of_miss=slope(kds[1:], [res[q]['miss'] for q in kds[1:]]),
                    unitary=float(np.linalg.norm(U @ U.conj().T - np.eye(2 * n8))))
json.dump(out, open('out/waves.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
