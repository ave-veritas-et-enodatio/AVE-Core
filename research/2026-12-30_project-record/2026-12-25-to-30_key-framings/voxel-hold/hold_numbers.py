"""What holds a voxel? My own short check of the simple numbers of the weak force thread's table, December 25, 18:08 Pacific
(section 9DU on the branch). Not checked here: the springs, the rim and the fall themselves (they need a foam code)."""
import numpy as np
from scipy.sparse import diags, eye, kron, csr_matrix
from scipy.sparse.linalg import eigsh
hbar, c = 1.054571817e-34, 299792458.0
s = 3.5e-29; beat = hbar * c / s; tb = s / c
print("a beat %.0f J, %.3g s" % (beat, tb))
print("counts: light-like 12 x 2 + 4 plain = %d up, 24 x 4 = %d down; a row of 28 for each kind: %d waves" % (12 * 2 + 4, 24 * 4, 24 * 28))
for lo, hi, nm in ((38, 16, "tie by wall area"), (39, 20, "tie by area over gap")):
    print("  %s: the row asks for %.0f to %.0f times what is borne; the known 24 for %.2f to %.2f" % (nm, 672 / lo, 672 / hi, 24 / lo, 24 / hi))
print("sum at rest: %d to %d beats = %.0f to %.0f kJ" % (140 + 4 - 112, 140 + 4 - 51, 32 * beat / 1e3, 93 * beat / 1e3))
print("one voxel less in the same room frees 4/3 of that: %.0f to %.0f beats" % (32 * 4 / 3, 93 * 4 / 3))
print("push from outside that balances it: %.1e to %.1e Pa" % (32 * beat / 3 / s**3, 93 * beat / 3 / s**3))
# light's noise in stacked cubes: two waves a voxel, half a quantum each
g = 2 * np.pi * (np.arange(80) + 0.5) / 80; kx, ky, kz = np.meshgrid(g, g, g, indexing="ij")
cube = 2 * np.sqrt(np.sin(kx / 2)**2 + np.sin(ky / 2)**2 + np.sin(kz / 2)**2).mean()
print("light's noise in stacked cubes %.2f beats a voxel and kind, in Kelvin's foam 11.65 (theirs): 12 kinds differ by %.0f beats" % (cube, 12 * (11.65 - cube)))
# the lowest wave shut in a voxel, half a wave across it: sphere, cube and Kelvin's cell of one voxel's room
def shut(n):
    a = (1 / (8 * np.sqrt(2)))**(1 / 3)                                    # edge of a truncated octahedron of volume one
    R = np.sqrt(2) * a                                                     # |x|,|y|,|z| <= R and |x|+|y|+|z| <= 3R/2... square faces at sqrt2 a
    x = (np.arange(n) + 0.5) / n * 2 * R - R; h = x[1] - x[0]
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij"); ins = (abs(X) + abs(Y) + abs(Z) <= 1.5 * R)
    D = diags([-np.ones(n - 1), 2 * np.ones(n), -np.ones(n - 1)], [-1, 0, 1]) / h**2; D = D.tolil()
    D[0, 0] = D[-1, -1] = 3 / h**2; D = D.tocsr(); I = eye(n)             # the wall sits half a step outside
    L = kron(kron(D, I), I) + kron(kron(I, D), I) + kron(kron(I, I), D)
    keep = np.flatnonzero(ins.ravel()); L = csr_matrix(L)[keep][:, keep]
    vol = ins.sum() * h**3
    return np.sqrt(eigsh(L, k=1, sigma=0, which="LM", return_eigenvectors=False)[0]) , vol
ks = [(n,) + shut(n) for n in (20, 28, 36)]
print("lowest shut-in wave: sphere %.3f, cube %.3f, Kelvin's cell %s beats" % (np.pi / (3 / 4 / np.pi)**(1 / 3), np.pi * np.sqrt(3), ", ".join("%.3f (n %d, room %.3f)" % (k, n, v) for n, k, v in ks)))
for N in (15, 24, 30, 660): print("  %d of them: %.0f beats, %.3g kJ" % (N, N * 5.19, N * 5.19 * beat / 1e3))
for e in (23, 60): print("e^%d beats = %.1e s" % (e, np.exp(e) * tb))
