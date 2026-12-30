# The electron after its three checks of December 27 (sections 9MC, 9MB, 9MH of the living document) and the unchecked sheet 9MI: the simple numbers worked again, my own way.
# (1) joules at both sizes and digits, (2) how far off the flip rule is if turning a port costs something, (3) one price for all corners of a foam without order,
#     for ends that keep apart and for ends that share, (4) the window for the part at a corner, by hand.
# Usage: python3 -I after_checks.py ../matched-handoff ../new-voxels-and-flips      (the foams come from there, as in ../one-input-or-two)
import itertools, math, sys, time
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.spatial import Delaunay
t0 = time.time(); clock = lambda: f"[{time.time()-t0:.0f} s]"
ME = 8.1871e-14; HBC = 1.054571817e-34 * 299792458.0; WIDE = 3.5e-29; QUOTE = 1e-31; X = WIDE / QUOTE; PAIR = 1769.0

print(f"(1) one pair on a seam: {PAIR:.0f} J at the widest voxel, {PAIR*X/1e3:.0f} kJ at 1e-31 m, {X:.0f} times as much")
for name, p in [("lead of the flip rule on five-sided walls", .209), ("  its low end", .206), ("  its high end", .212), ("the same if no crossing counts a quarter of a cycle", .133), ("smallest whole foam, spins carried straight", 1.7652 - 1.1655)]:
    print(f"    {name}: {p:.4f} pairs = {p*PAIR:.0f} J, {p*PAIR*X/1e3:.0f} kJ")
price, steps, pulls = 2373., 775., 3952.
print(f"    an electron's price at one corner {price:.0f} J, less {steps:.0f} from steps and {pulls:.0f} from pulls: {steps+pulls-price:.0f} J over")
for size, k in ((WIDE, 1), (QUOTE, X)):
    r = ME / (price * k); print(f"    voxels {size:g} m: weight over price {r:.2e}, so the match has to be right to 1 part in {1/r:.1e}, {-math.log10(r):.1f} digits")
    w = 4 * .75 * .01 * PAIR * k; print(f"      steps 1 in 100 stronger on four even seams: {4*.75*.01:.3f} pairs = {w:.3g} J = {w/ME:.1e} electrons")

print("(2) four ports, each turned by phi about its own seam (109.47 degrees apart); overlap of two ports, and the turn that is left when two electrons trade places at that corner")
ax = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / 3 ** .5
s = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
turn = lambda n, phi: math.cos(phi / 2) * np.eye(2) - 1j * math.sin(phi / 2) * np.einsum("c,cst->st", n, s)
for deg in (120, 116, 112, 105, 93):
    U = [turn(n, math.radians(deg)) for n in ax]; q = lambda a, b: np.trace(U[a].conj().T @ U[b]).real / 2
    over = q(0, 1); ways = []
    for i, j, k in itertools.permutations(range(4), 3):           # one goes from port i to j, the other from k to j... the two orders of two ways that share a port
        A = U[j].conj().T @ U[i]; B = U[k].conj().T @ U[j]; C = A @ B @ np.linalg.inv(B @ A); ways.append(math.degrees(2 * math.acos(max(-1, min(1, np.trace(C).real / 2)))))
    print(f"    {deg} degrees: overlap {over:+.3f}, ports {math.degrees(2*math.acos(over)):.0f} apart, left after a trade: {min(ways):.0f} to {max(ways):.0f} of 360")

print("(4) the part at a corner: the first step goes downhill up to J* = T/4 (2 g/kappa)^1/2")
T, g, port = 88 / PAIR, .25, 4.4 / PAIR; kappa = 2 * 4 * port / math.radians(120) ** 2; Js = T / 4 * math.sqrt(2 * g / kappa)
print(f"    full turn {T:.3f} pairs, four ports {4*port:.4f} pairs for a third of a turn: J* = {Js:.3f} pairs = {Js*PAIR:.0f} J, {Js*PAIR*X/1e3:.0f} kJ")
for a, b in ((115, 210), (71, 620), (71, 940), (3.5, 60), (3.5, 140), (0, 6.9)): print(f"    {a} to {b} J at the widest voxel are {a*X/1e3:.1f} to {b*X/1e3:.1f} kJ at 1e-31 m")
print(f"    given off by the flicker 1,038 J, stored 197, out {1038-197}: {1038*X/1e3:.0f}, {197*X/1e3:.0f} and {841*X/1e3:.0f} kJ")
line = [w * PAIR * k / d / 299792458.0 ** 2 * 6.6743e-11 / 299792458.0 ** 2 for w in (.11, .26) for d, k in ((QUOTE, X), (WIDE, 1))]
print(f"    a line of wrong walls, 0.11 to 0.26 pairs a voxel: G mu/c2 = {line[0]:.1e} to {line[2]:.1e} at 1e-31 m, {line[1]:.1e} to {line[3]:.1e} at the widest")

ns = {}; exec(open(sys.argv[1] + "/handoff_numbers.py").read().split("def foam(n, rng):")[0], ns); throw = ns["throw"]
src = open(sys.argv[2] + "/swap_numbers.py").read(); ns2 = dict(np=np, itertools=itertools, Delaunay=Delaunay); exec("def cut" + src.split("def cut")[1].split("vol = lambda")[0], ns2); cut = ns2["cut"]
def own(voxels, rng, law):
    p, L = throw(voxels, rng, .85); room, seams, _, far, _ = cut(p, L)
    a = np.array([q[0] for q in seams]); b = np.array([q[1] for q in seams]); area = np.array([q[2] for q in seams]); n = np.array([q[3] for q in seams]); l = np.array([f[3] for f in far])
    pull = area / np.median(area); step = .75 * pull * (np.median(l) / l if law == "wire" else 1); return len(room), a, b, pull, step, n
def levels(f, eps, keep):
    N, a, b, G, t, n = f; d = 2 if keep else 1; A = eps * np.eye(N * d, dtype=complex); D = np.zeros((N * d, N * d), complex)
    for x, y, g_, t_, m in zip(a, b, G, t, n):
        X_ = 1j * g_ * np.einsum("c,cst->st", m, s) if keep else g_ * np.eye(1)
        A[d*x:d*x+d, d*y:d*y+d] -= t_ * np.eye(d); A[d*y:d*y+d, d*x:d*x+d] -= t_ * np.eye(d)
        D[d*x:d*x+d, d*y:d*y+d] += X_; D[d*y:d*y+d, d*x:d*x+d] += X_.conj().T
    return A, D
print("(3) one price for all corners of a foam without order, pulls and steps as the triangles say (or steps as a wire: triangle over length); median pull 1")
for law in ("triangle", "wire"):
    for voxels, seed in ((24, 1), (24, 2), (48, 3)):
        f = own(voxels, np.random.default_rng(seed), law); N = f[0]; A0, D = levels(f, 0., True); I = np.eye(2 * N)
        low = lambda e: np.abs(np.linalg.eigvalsh(np.block([[A0 + e * I, D], [D.conj().T, -A0 - e * I]]))).min()
        top = np.linalg.eigvalsh(-A0)[-1]; grid = np.linspace(.45 * top, 1.02 * top, 60 if N < 200 else 36); v = [low(e) for e in grid]; i = int(np.argmin(v)); h = grid[1] - grid[0]
        # the highest price at which something gets light: walk down from the top of the band to the first dip under 0.03
        dips = [j for j in range(1, len(grid) - 1) if v[j] <= v[j-1] and v[j] <= v[j+1]]; j = dips[-1] if dips else i
        r = minimize_scalar(low, bounds=(grid[j] - h, grid[j] + h), method="bounded", options=dict(xatol=1e-6)); e = r.x
        w, V = np.linalg.eigh(np.block([[A0 + e * I, D], [D.conj().T, -A0 - e * I]])); order = np.argsort(abs(w)); lv = abs(w[order]); P = np.abs(V[:, order[0]]) ** 2; P = P.reshape(2, N, 2).sum((0, 2)); spread = 1 / (P ** 2).sum()
        A1, D1 = levels(f, 0., False); M = np.linalg.eigvalsh(-A1.real + np.abs(D1.real)); Wv = np.linalg.eigh(-A1.real + D1.real); q = Wv[1][:, -1] ** 2; share = 1 / (q ** 2).sum()
        # a spread sharing end at that price: the even wave
        ev = np.ones(N) / N ** .5; a_ = Wv[0][-1] + ev @ A1.real @ ev; d_ = ev @ D1.real @ ev; spreadE = math.sqrt(max(a_ * a_ - d_ * d_, 0))
        print(f"    {law:8s} {voxels:3d} voxels, {N:4d} corners: keeps apart, price {e:.3f}: lightest {lv[0]:.4f} ({'2' if lv[1]-lv[0]<1e-6 else '1'} states), next {lv[4]:.2f} pairs, on {spread:.0f} corners ({spread/N:.2f} of all) | shares: price {Wv[0][-1]:.2f}, light end on {share:.0f} corners, an even one weighs {spreadE:.1f}  {clock()}", flush=True)
