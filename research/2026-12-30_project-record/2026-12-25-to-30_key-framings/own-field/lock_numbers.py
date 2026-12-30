# Test 9, an electron's own field with its count on one voxel: the simple numbers worked again, with own sums and a foam of my own.
# Not worked here: the lift of one half against the other on uneven voxels (taken from the thread, 2.0e-6 to 6.9e-6 beats a voxel) and the net's own half per cent.
import math, time
import numpy as np
from scipy.spatial import Voronoi
t0 = time.time()
hbc = 1.054571817e-34 * 299792458.0; e = 1.602176634e-19; w = 510998.95 * e; al = 1 / 137.035999; e2 = 4 * math.pi * al; lP = 1.616255e-35
s = 3.5e-29; beat = hbc / s; mb = w / beat
print(f"a beat {beat:.0f} J, the electron's weight {w:.3e} J = {mb:.3e} beats")

# 1. one count held on a voxel of cubes: e^2/2 times the middle of 1/qhat^2; and a charge without exclusion: m^2 = 3 e^2 times the middle of 1/(2 qhat)
def zone(n):
    q = (np.arange(n // 2) + .5) * 2 * math.pi / n; a = 4 * np.sin(q / 2) ** 2; k = a[:, None, None] + a[None, :, None] + a[None, None, :]
    return (1 / k).mean(), (0.5 / np.sqrt(k)).mean()
a, b = zone(80), zone(160); W = 2 * b[0] - a[0]; H = b[1] + (b[1] - a[1]) / 3
print(f"held count {e2/2*W:.6f} beats = {e2/2*W*beat:.2f} J = {e2/2*W*beat/w:.2e} electron weights (thread 10.47 J); with light's strength 1/114: {4*math.pi/114*W/2*beat:.1f} J")
m = math.sqrt(3 * e2 * H); print(f"no exclusion: {m:.4f} beats = {m*beat:.0f} J = {m*beat/w:.1e} electron weights (thread 0.2503, 226 J)")

# 2. cubes: the voxel's flicker, its field, and how definite the count gets with a tie
n = 96; q = (np.arange(n) + .5) * 2 * math.pi / n - math.pi; S = np.stack(np.meshgrid(*[np.sin(q)] * 3, indexing="ij")); E = np.sqrt((S ** 2).sum(0)); S = S / E
F = np.fft.fftn(S, axes=(1, 2, 3)); C = np.fft.ifftn((abs(F) ** 2).sum(0)).real / n ** 3                   # middle over k of unit(k).unit(k+q), q on the plain grid
qq = np.arange(n) * 2 * math.pi / n; h2 = 4 * np.sin(qq / 2) ** 2; K = h2[:, None, None] + h2[None, :, None] + h2[None, None, :]; K[0, 0, 0] = 1; V = 1 / K; V[0, 0, 0] = 0
sq = (1 - C); print(f"cubes: mean square of a voxel's count {sq.mean():.6f}; field of the flicker {e2/2*(sq*V).mean()*beat:.2f} J a voxel (thread 7.02)")
cs = 3 - sum(np.meshgrid(*[np.cos(q)] * 3, indexing="ij"))
print("cubes: definite with our tie: " + ", ".join(f"strength {r}: {(r*cs/np.sqrt(r*r*cs*cs+E*E)).mean():.3f}" for r in (.5, 1)) + " (thread 0.730 and 0.884)")

# 3. a foam of my own: four waves on each voxel, steps by wall area, all levels filled up to nought
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
def foam(n, rng):
    L = n ** (1 / 3); p = []
    while len(p) < n:
        x = rng.random(3) * L
        if p:
            d = np.array(p) - x; d -= L * np.round(d / L)
            if (d ** 2).sum(1).min() < .64: continue
        p.append(x)
    p = np.array(p); sh = np.array(np.meshgrid(*[[0, -1, 1]] * 3, indexing="ij")).reshape(3, -1).T; al_ = (p[None] + sh[:, None] * L).reshape(-1, 3); who = np.tile(np.arange(n), 27)
    v = Voronoi(al_); A = np.zeros((n, n, 3)); T = np.zeros((n, n)); room = np.zeros(n)
    for (i, j), r in zip(v.ridge_points, v.ridge_vertices):
        for i_, j_ in ((i, j), (j, i)):
            if i_ < n:
                c = v.vertices[r]; f = np.cross(c - c[0], np.roll(c, -1, 0) - c[0]).sum(0) / 2; d = al_[j_] - al_[i_]; g = np.linalg.norm(d); d = d / g; ar = np.linalg.norm(f)
                A[i_, who[j_]] += ar * d; T[i_, who[j_]] += ar / g; room[i_] += ar * g / 6
    return n, A, T, room
rng = np.random.default_rng(9); keep = []; one = []; sqs = []; c1 = []; c5 = []; spin = []
for _ in range(12):
    n_, A, T, room = foam(64, rng); r = 1 / np.sqrt(room); assert abs(room.sum() - n_) < 1e-6
    h = 0.5j * np.einsum("ijc,cst->isjt", A * (r[:, None] * r[None, :])[:, :, None], SIG).reshape(2 * n_, 2 * n_)
    t = np.diag(T.sum(1)) - T; t = np.kron(t * (r[:, None] * r[None, :]), np.eye(2)) / 2
    for tie in (0, .5, 1):
        B = np.block([[h, tie * t], [tie * t, -h]]); ev, U = np.linalg.eigh(B)
        g = np.where(abs(ev) < 1e-9, 0, np.sign(ev)); Q = (U * g) @ U.conj().T                                # 1 - 2P with the even waves half filled
        for i in range(n_):
            ix = [2 * i, 2 * i + 1, 2 * n_ + 2 * i, 2 * n_ + 2 * i + 1]; o = Q[np.ix_(ix, ix)]
            c = (o[0, 2] + o[1, 3]).real / 2
            if tie == 0:
                u = np.array([1, 0, 1, 0]) / math.sqrt(2); keep.append(abs(u @ o @ u)); one.append(o[0, 0].real); spin.append(abs(o[0, 1])); sqs.append(1 - (np.trace(o @ o).real) / 4)
            else: (c1 if tie == 1 else c5).append(c)
print(f"foam, 12 boxes of 64: halves apart: an electron at rest keeps at most {max(keep):.0e} of the own voxel's bill; one half alone {math.sqrt(np.mean(np.square(one))):.3f} (thread 0.030); mean square of the count {np.mean(sqs):.4f}, least {min(sqs):.3f} (thread 0.9991, 0.988)")
print(f"foam: definite with our tie {np.mean(c5):.2f} and {np.mean(c1):.2f} (thread 0.79 and 0.90)")

# 4. the row of stages on cubes: the thread's closed form against whole matrices built from the hop itself, at random waves
G0 = np.block([[np.zeros((2, 2)), np.eye(2)], [np.eye(2), np.zeros((2, 2))]]); Gj = [np.block([[np.zeros((2, 2)), -1j * x], [1j * x, np.zeros((2, 2))]]) for x in SIG]; G5 = np.diag([-1, -1, 1, 1]); Pp = (np.eye(4) + G5) / 2; Pm = (np.eye(4) - G5) / 2
G5t = G0 @ Gj[0] @ Gj[1] @ Gj[2]; assert abs(abs(G5t) - np.eye(4)).max() < 1e-12
if abs(G5t - G5).max() > 1e-9: G5 = G5t.real; Pp = (np.eye(4) + G5) / 2; Pm = (np.eye(4) - G5) / 2
def whole(N, q, om):
    I = np.eye(N); up = np.eye(N, k=1); D = np.kron(I, 1j * G0 * om + 1j * sum(g * math.sin(x) for g, x in zip(Gj, q)) + np.eye(4) * sum(1 - math.cos(x) for x in q)) - np.kron(up, Pp) - np.kron(up.T, Pm)
    G = np.linalg.inv(D); qh = 2 * np.sin(q / 2); k = (qh ** 2).sum(); P = np.eye(3) - np.outer(qh, qh) / k
    v = [np.kron(I, 1j * g * math.cos(x / 2) + np.eye(4) * math.sin(x / 2)) for g, x in zip(Gj, q)]; v0 = np.kron(I, 1j * G0)
    M = -v0 @ G @ v0 / k - sum(P[i, j] * v[i] @ G @ v[j] for i in range(3) for j in range(3)) / (om * om + k) + np.eye(4 * N) * np.trace(P) / 2 / (om * om + k)
    return np.trace(Pp @ M[4 * (N - 1):4 * N, :4] @ Pp).real / 2
def closed(N, q, om):
    q = np.asarray(q); b = (1 - np.cos(q)).sum(0); s2 = (np.sin(q) ** 2).sum(0); D = om * om + s2; ch = (1 + b * b + D) / 2 / b; kp = np.arccosh(ch); z = np.exp(-kp)
    x = 2 * np.sinh(kp) * z ** (N + 1) / (1 - z ** (2 * N + 2) - (z - z ** (2 * N + 1)) / b); t = x / b; y = x if N == 1 else -D * x / b ** 2
    c = np.cos(q / 2); d = -np.sin(q / 2); sj = -np.sin(q); qh = 2 * np.sin(q / 2); k = (qh ** 2).sum(0)
    dot = lambda u, v: (u * v).sum(0) - (u * qh).sum(0) * (v * qh).sum(0) / k                                 # u.P.v
    r = x / k - (2 * dot(c * sj, d) * t + dot(d, d) * y - ((c * c).sum(0) - (c * c * qh * qh).sum(0) / k) * x) / (om * om + k)
    return r + (1 / (om * om + k) if N == 1 else 0)
bad = 0
for N in (1, 2, 3, 5, 9):
    for _ in range(12):
        q = rng.uniform(-math.pi, math.pi, 3); om = rng.normal() * 2; u, v = whole(N, q, om), closed(N, q, om); bad = max(bad, abs(u - v) / max(abs(v), 1e-12))
print(f"row: whole matrices against the closed form, 60 random waves, 1 to 9 stages: differ by at most {bad:.0e} of themselves")
def push(N, n, mo=40):
    q = (np.arange(n) + .5) * math.pi / n; x = np.stack(np.meshgrid(q, q, q, indexing="ij")).reshape(3, -1); keep = (x[0] <= x[1]) & (x[1] <= x[2]); x = x[:, keep]
    wt = np.where((x[0] == x[1]) & (x[1] == x[2]), 1, np.where((x[0] == x[1]) | (x[1] == x[2]), 3, 6)) / n ** 3
    g, gw = np.polynomial.legendre.leggauss(mo); u = (g + 1) / 2; tot = 0
    for ui, wi in zip(u, gw / 2):
        om = 2 * ui / (1 - ui); tot += wi * 2 / (1 - ui) ** 2 * (wt * closed(N, x, om)).sum()
    return e2 * tot / math.pi
th = {1: 31.0, 2: 2.2, 4: .15, 8: 1.7e-3, 12: 3.6e-5, 28: 7.2e-11, 37: 7.6e-14, 44: 4.1e-16}; old = None; line = []
for N in (1, 2, 4, 8, 12, 28, 36, 37, 44):
    p1, p2 = push(N, 24), push(N, 48); p = p2 + (p2 - p1) / 3
    line.append(f"{N}: {p*beat:.3g} J" + (f" (thread {th[N]:.2g})" if N in th else "") + f" = {p/mb:.2g} weights")
print("push of the own field on the weight, by stages: " + "; ".join(line))

# 5. what is left, and how far fast electrons get
f = math.log(hbc / w / s); print(f"3 alpha/2 pi = {150*al/math.pi:.4f} % for each factor of 2.718, {150*al/math.pi*math.log(10):.2f} % for each factor of ten; {f:.2f} factors from one voxel to {hbc/w:.2e} m: {150*al/math.pi*f:.1f} %; with the thread's net end 1.44: {150*al/math.pi*(f+1.4387):.1f} % = {1.5*al/math.pi*(f+1.4387)*w:.2e} J; steady field two thirds")
way = lambda d, s_, E_: 2 * math.pi / (d * d * (E_ * e / hbc) ** 2 * s_)
for d in (2.0e-6, 6.9e-6): print(f"lift uneven by {d:.1e} beats a voxel: 2.3 PeV flies {way(d,s,2.3e15)*1e3:.2g} mm at the widest voxel, {way(d,lP,2.3e15):.3g} m at the Planck length; 98 GeV {way(d,s,98e9)/1e3:.3g} km")
print(f"allowed for one radius of 7e14 m: {math.sqrt(2*math.pi/((2.3e15*e/hbc)**2*s*6.85e14)):.1e} beats; our tie: its 31 J have to be set off to 1 part in {31/w:.1e} to leave one electron weight")
print(f"{time.time()-t0:.0f} s")
