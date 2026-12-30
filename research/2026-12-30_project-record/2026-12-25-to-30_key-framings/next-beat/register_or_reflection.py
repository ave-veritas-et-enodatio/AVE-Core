"""Quick check of the question put to Grant at 16:05 Pacific on Dec 25, 2026:
does a voxel hold its own state from tick to tick (a register), or does it only exist in the
exchange with its neighbors (a reflection on a line)? And which of the two is "alike"?

Part A  one dial r (voxels a wave crosses per tick) from register to reflection to alike
Part B  a net of lines whose voxels hold nothing: top speed of light and of a plain wave
Part C  the alike rule stepped forward in time, and the same rule used to add up histories
Textbook pieces: Courant's limit, Johns' node for light, the transfer matrix. Nothing here is news.
"""
import itertools, math
import numpy as np

print("A. V(next) = r^2 * (sum of the 2D neighbors) + (2 - 2D r^2) * V(now) - V(before)")
for D in (1, 3):
    for name, r2 in (("register-like, r^2 = 0.01", 0.01), ("reflection only, r^2 = 1/D", 1.0/D), ("alike, r^2 = 1", 1.0)):
        own = 2 - 2*D*r2
        # shortest wave: every neighbor is opposite; cos(w) = 1 - 2 D r^2
        c = 1 - 2*D*r2
        g = 1.0 if abs(c) <= 1+1e-12 else abs(c) + math.sqrt(c*c-1)
        # speed of long waves, in voxels a tick
        k = 1e-3
        w = math.acos(1 - r2*(1-math.cos(k)))
        print(f"   D={D}  {name:28s} own last beat weighs {own:6.2f}, each neighbor {r2:5.3f}, "
              f"long waves {w/k:5.3f} voxels a tick, shortest wave grows x{g:5.2f} a tick")

print("B. Voxels on a cube net that hold nothing: all of it sits on the lines, one line = one tick")
ax = (0, 1, 2)
eps = np.zeros((3, 3, 3))
for p in itertools.permutations(ax):
    eps[p] = np.linalg.det(np.eye(3)[list(p)])
ports = [(a, s, b) for a in ax for s in (1, -1) for b in ax if b != a]
idx = {p: i for i, p in enumerate(ports)}
S = np.zeros((12, 12))
for (a, s, b), i in idx.items():
    c = 3 - a - b
    for (a2, s2, b2), j in idx.items():
        if b2 == b: S[i, j] += 0.5
        if 3 - a2 - b2 == c: S[i, j] -= 0.5 * s * eps[a, b, c] * s2 * eps[a2, b2, c]
    S[i, idx[(a, -s, b)]] -= 1
print("   light's node is lossless:", np.allclose(S.T @ S, np.eye(12)), " no straight reflection:", np.allclose(np.diag(S), 0))
def step_light(k):
    P = np.zeros((12, 12), complex)
    for (a, s, b), i in idx.items():
        P[idx[(a, -s, b)], i] = np.exp(-1j * s * k[a])
    return P @ S
S6 = np.full((6, 6), 1/3) - np.eye(6)
p6 = [(a, s) for a in ax for s in (1, -1)]
def step_plain(k):
    P = np.zeros((6, 6), complex)
    for (a, s), i in zip(p6, range(6)):
        P[p6.index((a, -s)), i] = np.exp(-1j * s * k[a])
    return P @ S6
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def half_split(k):
    U = np.eye(2, dtype=complex)
    for a in ax:
        U = (math.cos(k[a]) * np.eye(2) - 1j * math.sin(k[a]) * sig[a]) @ U
    return U
rng = np.random.default_rng(1)
dirs = [np.array(v, float) for v in ((1, 0, 0), (1, 1, 0), (1, 1, 1))] + [rng.normal(size=3) for _ in range(3)]
q = 1e-3
for name, f, links in (("light (Johns' node)", step_light, 1), ("a plain wave", step_plain, 1), ("one half, moved along x, then y, then z", half_split, 3)):
    out = []
    for d in dirs:
        k = q * d / np.linalg.norm(d)
        w = np.abs(np.angle(np.linalg.eigvals(f(k))))
        w = np.sort(w[(w > 0.05*q) & (w < 3*q)])
        out.append((len(w)//2, w.min()/q/links, w.max()/q/links))
    print(f"   {name:40s}", "  ".join(f"{n} wave(s) {a:.4f}..{b:.4f}" for n, a, b in out[:3]), "| other directions", " ".join(f"{a:.4f}" for _, a, b in out[3:]), " of the line's speed")

print("C. The alike rule in three directions")
print("   stepped forward: shortest wave grows by", round(5+math.sqrt(24), 2), "a tick; stable only up to", round(1/math.sqrt(3), 4), "voxels a tick")
N = 64
kk = 2*np.pi*np.fft.fftfreq(N)
cx = 1 - np.cos(kk)
x = cx[:, None, None] + cx[None, :, None] + cx[None, None, :]
E = np.arccosh(1 + x)
print("   used to add up histories (imaginary time): every energy is real, from 0 to", round(E.max(), 3), "hbar per tick; long waves run at",
      round(math.acosh(1 + (1-math.cos(q)))/q, 5))
T = np.fft.ifftn(E**2).real
print("   then, in real time, a voxel is tied to voxels further off as well. Ties along an axis, first neighbor = 1:",
      " ".join(f"{T[n,0,0]/T[1,0,0]:+.4f}" for n in range(1, 7)))
print("   diagonal in a face:", f"{T[1,1,0]/T[1,0,0]:+.4f}", " through the body:", f"{T[1,1,1]/T[1,0,0]:+.4f}")
