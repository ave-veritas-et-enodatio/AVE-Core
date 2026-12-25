"""Q813: the three half turns that swap a four-port voxel's ports in pairs, on ports, on a two-part wave, and on a strip.
Added after: the plain junction with a spin that only rides along."""
import json
import numpy as np
from ha_lib import *

out = {}
n4 = ports(4)
E = np.eye(3)

def spin_turn(axis, ang):
    return np.cos(ang / 2) * s0 - 1j * np.sin(ang / 2) * nsig(np.asarray(axis, float))
def turn(axis, ang):
    a = np.asarray(axis, float)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K
def swap(R):
    return [int(np.argmin(np.linalg.norm(n4 - R @ v, axis=1))) for v in n4]
half_turns = {ax: (swap(turn(E[i], np.pi)), spin_turn(E[i], np.pi)) for i, ax in enumerate('xyz')}
out['port_swaps'] = {k: v[0] for k, v in half_turns.items()}
u = half_turns['z'][1] @ half_turns['y'][1] @ half_turns['x'][1]
R = turn(E[2], np.pi) @ turn(E[1], np.pi) @ turn(E[0], np.pi)
out['one_after_the_other'] = dict(ports_back=swap(R), turn_is_none=float(np.linalg.norm(R - np.eye(3))), spin_factor=float(np.real(u[0, 0])),
                                  spin_is_number=float(np.linalg.norm(u - u[0, 0] * s0)))
out['each_twice'] = {k: float(np.real((v[1] @ v[1])[0, 0])) for k, v in half_turns.items()}
out['same_pair_of_turns_other_order'] = float(np.real(np.trace(half_turns['x'][1] @ half_turns['y'][1] @ np.linalg.inv(half_turns['y'][1] @ half_turns['x'][1])) / 2))

# ---------------- a strip from the voxel (radius 1) to its neighbour (radius 2), drawn through turned shells
def path(seq):
    """seq: list of (axis, angle); returns R(s), s in [0, 1], the turns made one after the other"""
    def Rs(s):
        M = np.eye(3)
        x = s * len(seq)
        for i, (a, g) in enumerate(seq):
            f = min(max(x - i, 0), 1)
            f = f * f * (3 - 2 * f)
            M = turn(a, g * f) @ M
        return M
    return Rs
def edges(n, seq, eps=0.02, m=1500):
    Rs = path(seq)
    e = np.cross(n, [0.3, -0.5, 0.81]); e /= np.linalg.norm(e)
    r_in = np.linspace(-6, 1, 60)[:-1]
    r_sh = np.linspace(1, 2, m)
    r_out = np.linspace(2, 6, 60)[1:]
    C, F = [], []
    for r in r_in:
        C.append(r * n); F.append(e)
    for r in r_sh:
        M = Rs(2 - r)                       # full turn at the voxel's side, none at the neighbour's
        C.append(M @ (r * n)); F.append(M @ e)
    for r in r_out:
        C.append(r * n); F.append(e)
    C, F = np.array(C), np.array(F)
    return C + eps * F, C - eps * F
def link(a, b, view):
    """half the signed number of crossings of two long lines seen along 'view'"""
    v = view / np.linalg.norm(view)
    x = np.cross(v, [0.1, 0.9, 0.2]); x /= np.linalg.norm(x); y = np.cross(v, x)
    pa, za = np.c_[a @ x, a @ y], a @ v
    pb, zb = np.c_[b @ x, b @ y], b @ v
    da, db = pa[1:] - pa[:-1], pb[1:] - pb[:-1]
    tot = 0
    for i in range(len(da)):
        w = pb[:-1] - pa[i]
        den = da[i, 0] * db[:, 1] - da[i, 1] * db[:, 0]
        with np.errstate(divide='ignore', invalid='ignore'):
            s = (w[:, 0] * db[:, 1] - w[:, 1] * db[:, 0]) / den
            t = (w[:, 0] * da[i, 1] - w[:, 1] * da[i, 0]) / den
        hit = (s >= 0) & (s < 1) & (t >= 0) & (t < 1)
        for j in np.where(hit)[0]:
            hz = (za[i] + s[j] * (za[i + 1] - za[i])) - (zb[j] + t[j] * (zb[j + 1] - zb[j]))
            tot += np.sign(den[j]) * np.sign(hz)
    return tot / 2
one = [(E[0], np.pi), (E[1], np.pi), (E[2], np.pi)]
cases = dict(one_round=one, two_rounds=one + one, half_turn_and_back=[(E[0], np.pi), (E[0], -np.pi)], one_full_turn=[(E[2], 2 * np.pi)], other_order=[one[1], one[0], one[2]])
views = [np.array([0.31, 0.77, 0.55]), np.array([-0.62, 0.21, 0.75])]
out['twists_in_the_strip'] = {k: {str(j): [float(link(*edges(n4[j], q), v)) for v in views] for j in range(4)} for k, q in cases.items()}

# ---------------- added after: the engine's plain junction, with the spin only riding along (S_three = -1)
S_ride = np.kron(np.ones((4, 4)) / 2 - np.eye(4), s0)
out['plain_junction_is_delta3_pi'] = float(np.linalg.norm(S_ride - S_two_part(n4, 1, -1, -1)))
l0 = levels(U_four(np.zeros(3), n4, S_ride))
kd = 1e-3
sp = []
for kh in rand_dirs(20, 5):
    l = levels(U_four(kd * kh, n4, S_ride))
    nr = np.sort(l[np.argsort(abs(l))[:8]]) / kd
    sp.append(nr)
sp = np.array(sp)
out['spin_riding_along'] = dict(levels_at_nought=int(np.sum(abs(l0) < 1e-9)), speeds=[[float(a), float(b)] for a, b in zip(sp.min(0), sp.max(0))])
# does its moving wave have a hand? the two waves that run up at one level: any spin will do, so none is tied to the travel
U = U_four(kd * np.array([0, 0, 1.0]), n4, S_ride)
w, v = np.linalg.eig(U)
om = -np.angle(w)
idx = np.argsort(-om * (abs(om) < 0.1))[:2]
V = np.linalg.qr(v[:, idx])[0]
a = V[:8].reshape(4, 2, 2)
pw = np.array([[np.sum(abs(a[j] @ np.linalg.eigh(V.conj().T @ np.kron(np.eye(8), nsig(E[2])) @ V)[1][:, s]) ** 2) for j in range(4)] for s in (0, 1)])
out['spin_riding_along']['shares_at_ports_for_the_two_spins'] = (pw / pw.sum(1)[:, None]).tolist()
json.dump(out, open('out/quat.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
