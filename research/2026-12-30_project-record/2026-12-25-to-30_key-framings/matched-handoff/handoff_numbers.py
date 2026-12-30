# Test 7, a matched handoff at an uneven corner: the simple numbers worked again, with a foam of my own.
# The foam: middles thrown at random in a box without edges, no two nearer than 0.8 of the mean spacing, cut by scipy's Delaunay.
# Corner = tetrahedron of four middles. Seam = triangle of three middles, it runs along the triangle's normal.
# Not worked here: evened foams, and how fast light's and an electron's waves are thrown off once the pulls match (W in the thread's note).
import math, sys, time
import numpy as np
from scipy.spatial import Delaunay, cKDTree
t0 = time.time()
hbc = 1.054571817e-34 * 299792458.0; c = 299792458.0; e = 1.602176634e-19; me = 510998.95; lP = 1.616255e-35
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])

def throw(n, rng, dmin=0.8):
    L = n ** (1 / 3); p = []
    while len(p) < n:
        x = rng.random(3) * L
        if p:
            d = np.array(p) - x; d -= L * np.round(d / L)
            if (d ** 2).sum(1).min() < dmin ** 2: continue
        p.append(x)
    return np.array(p), L

def foam(n, rng):
    p, L = throw(n, rng)
    sh = np.array(np.meshgrid(*[[-1, 0, 1]] * 3, indexing="ij")).reshape(3, -1).T
    allp = (p[None] + sh[:, None] * L).reshape(-1, 3); who = np.tile(np.arange(n), 27); im = np.repeat(sh, n, axis=0)
    keep = ((allp > -2.6) & (allp < L + 2.6)).all(1) if L > 2.6 else np.ones(len(allp), bool)
    allp, who, im = allp[keep], who[keep], im[keep]
    D = Delaunay(allp); T = D.simplices
    v = allp[T]; a = v[:, 1:] - v[:, :1]
    with np.errstate(all="ignore"):
        det = np.linalg.det(a)
        good = abs(det) > 1e-9
        cc = np.full((len(T), 3), 1e9)
        cc[good] = np.linalg.solve(a[good], ((a[good] ** 2).sum(2) / 2)[:, :, None])[:, :, 0] + v[good, 0]
    cell = np.floor(cc / L).astype(int); home = (cell == 0).all(1)
    ids = {}
    def name(t):
        k = sorted((int(who[i]), *(int(q) for q in im[i] - cell[t])) for i in T[t]); return tuple(k)
    H = np.where(home)[0]
    for i, t in enumerate(H): ids[name(t)] = i
    N = len(H); other = np.zeros((N, 4), int); nrm = np.zeros((N, 4, 3)); area = np.zeros((N, 4)); length = np.zeros((N, 4)); room = abs(det[H]) / 6
    for i, t in enumerate(H):
        for f in range(4):
            u = D.neighbors[t][f]; other[i, f] = ids[name(u)]
            q = allp[np.delete(T[t], f)]; m = np.cross(q[1] - q[0], q[2] - q[0]); A = np.linalg.norm(m) / 2; m /= 2 * A
            if m @ (q[0] - allp[T[t][f]]) < 0: m = -m                                   # out of the corner
            nrm[i, f], area[i, f], length[i, f] = m, A, (cc[u] - cc[t]) @ m
    return dict(n=n, L=L, N=N, other=other, d=nrm, w=area, l=length, room=room)

rng = np.random.default_rng(20261227)
big = [foam(216, rng) for _ in range(3)]
d = np.concatenate([f["d"] for f in big]); w = np.concatenate([f["w"] for f in big]); N = len(d)
print(f"foam of my own, as it fell: {N} corners, {N/648:.2f} a voxel; room of all corners over the box {sum(f['room'].sum() for f in big)/648:.6f}; shortest seam {min(f['l'].min() for f in big):.4f}")
pull = np.linalg.norm((d * w[:, :, None]).sum(1), axis=1) / w.mean(); one = np.linalg.norm(d.sum(1), axis=1)
print(f"pulls by the triangle: miss at most {pull.max():.1e} of a seam's pull; all alike: root mean square {math.sqrt((one**2).mean()):.3f}, at most {one.max():.2f}")
cs = np.clip(np.einsum("nic,njc->nij", d, d), -1, 1)[:, *np.triu_indices(4, 1)]; an = np.degrees(np.arccos(cs)); print(f"angles between seams {an.mean():.1f} +- {an.std():.1f} degrees")
r = np.sort((w / w.mean()).ravel()); print(f"triangles over their mean, 95 of 100: {r[int(.025*len(r))]:.2f} to {r[int(.975*len(r))]:.2f}")
echo = (1 - 2 * w / w.sum(1, keepdims=True)) ** 2; print(f"echo of what comes in by one seam: {echo.mean():.4f} on the mean, at most {echo.max():.2f}; even corner {(1-2/4)**2}")
for f in big[:1]:
    X = 0.5 * np.einsum("nf,nf,nfi,nfj->ij", f["w"], f["l"], f["d"], f["d"]) / f["L"] ** 3; print("sum of area x length x nn over the room (should be 1):", np.round(X, 6).tolist(), "-> long waves run at a third of the speed along the seams")
# lossless and even wave: 8 lanes in, 8 lanes out
def up(n):
    v = np.array([1 + n[2], n[0] + 1j * n[1]]); v = np.array([0, 1 + 0j]) if abs(v[0]) < 1e-9 else v; v = v / np.linalg.norm(v); return v, np.array([v[1].conj(), -v[0].conj()])
def corner(n, w):
    F = np.array([up(x)[0] for x in n]); G = np.array([up(x)[1] for x in n]); R = 2 * np.sqrt(np.outer(w, w)) / w.sum(); I = np.eye(4)
    return np.block([[R * (F.conj() @ G.T), -1j * (I - R * (F.conj() @ F.T))], [-1j * (I - R * (G.conj() @ G.T)), R * (G.conj() @ F.T)]]), F, G
worst = [0, 0, 9]
for i in range(0, N, 5):
    S, F, G = corner(d[i], w[i]); worst[0] = max(worst[0], abs(S.conj().T @ S - np.eye(8)).max())
    rt = np.sqrt(w[i])[:, None]
    for h in range(2):
        chi = np.eye(2)[h]
        for half in range(2):                                                          # the even wave in one half alone: in, and what it should be going out
            z = np.zeros(4); a = np.concatenate([(rt[:, 0] * (G.conj() @ chi)), z] if half == 0 else [z, rt[:, 0] * (F.conj() @ chi)]); b = np.concatenate([(rt[:, 0] * (F.conj() @ chi)), z] if half == 0 else [z, rt[:, 0] * (G.conj() @ chi)])
            worst[1] = max(worst[1], abs(S @ a - b).max())
    S1 = corner(d[i], np.ones(4))[0]; worst[2] = min(worst[2], abs(S1.conj().T @ S1 - np.eye(8)).max())
print(f"straight through, every fifth corner: lossless to {worst[0]:.0e}, even wave passes to {worst[1]:.0e}; the same rule with all seams alike is off by {worst[2]:.1e} at least")
# the minus: three passes by way of one corner, each pass a third of a turn about one seam and back about another
R = 0.5 * np.eye(2) - 1j * math.sin(math.pi / 3) * np.einsum("nfc,cst->nfst", d, SIG); Rd = np.conj(np.swapaxes(R, -1, -2)); out = []
import itertools
for t in itertools.combinations(range(4), 3):
    for a, b, k in (t, t[::-1]):
        P = lambda x, y: Rd[:, y] @ R[:, x]
        out.append(np.trace(P(k, b) @ P(b, a) @ P(a, k), axis1=1, axis2=2).real / 2)
q = np.array(out).T; print(f"the minus with clicks about a corner's own seams: {100*(q<-.5).mean():.0f} of 100 trades at -0.5 or below, {100*(q>0).mean():.0f} count a plus, {100*(q<-.5).all(1).mean():.0f} of 100 corners have all of theirs below -0.5")
# what all seams alike do to the electron's weight: 1/(e B^-1 e) on boxes of my own
def push(f, rule):
    N, V = f["N"], f["L"] ** 3
    if rule == "triangle": W = f["w"]; cube = (V / N) ** (1 / 3); T = 0.5 * cube * W / np.maximum(f["l"], 1e-9); m = f["room"]
    else: W = np.full((N, 4), 3 * V / (f["l"].sum() / 2)); T = 0.375 * W; m = np.full(N, V / N)
    B = np.zeros((2 * N, 2 * N), complex)
    for i in range(N):
        for k in range(4):
            j = f["other"][i, k]; B[2*i:2*i+2, 2*j:2*j+2] += (0.5 * W[i, k] * np.einsum("c,cst->st", f["d"][i, k], SIG) - T[i, k] * np.eye(2)) / math.sqrt(m[i] * m[j]); B[2*i:2*i+2, 2*i:2*i+2] += T[i, k] / m[i] * np.eye(2)
    ev = np.kron(np.sqrt(m / m.sum())[:, None], np.eye(2)); miss = abs(B @ ev).max()
    return (0 if rule == "triangle" else (1 / (np.trace(ev.T @ np.linalg.solve(B, ev)) / 2))), miss
z = []
for s in range(40):
    f = foam(40, rng); z.append(push(f, "alike")[0]); 
    if s < 4: print("  matched pulls: what is left of the even wave, box", s, f"{push(f, 'triangle')[1]:.0e}")
z = np.array(z); S = math.sqrt(40 * (z.real.var(ddof=1) + z.imag.var(ddof=1))); beat = hbc / 3.5e-29
print(f"all seams alike, 40 boxes of 40 voxels: push on the weight {z.real.mean():.4f} beats = {z.real.mean()*beat:.0f} J (thread: 0.046 and 0.051, 42 and 46 J), uneven by {S:.4f} a voxel = {S*beat:.0f} J (thread 0.028 and 0.029)")
# how far it flies
k = 2.3e15 * e / hbc; kL = 98e9 * e / hbc; turn = 2.3e15 / (c * 112e-10); lep = 5 * 3600 * c; s = 3.5e-29
way = lambda D, s, k: 2 * math.pi / (D * D * k * k * s)
for D in (0.0291, 0.0279, S): print(f"uneven by {D:.4f}: 2.3 PeV flies {way(D,s,k):.2e} m at the widest voxel, {way(D,lP,k)*1e6:.1f} micrometers at the Planck length; 98 GeV {way(D,s,kL)*1e3:.2f} mm and {way(D,lP,kL)/1e3:.1f} km; asked for {turn:.2e} m and {lep:.1e} m")
need = math.sqrt(2 * math.pi / (k * k * s * turn)); print(f"right to {need:.2e} beats; pulls to {0.31*math.sqrt(need/0.029):.1e} of one seam's")
for name, y in (("with a stop, evened", 5.42e13), ("with a stop, as it fell", 4.66e13), ("through, evened", 8.59e12), ("through, as it fell", 2.03e13)): print(f"{name}: {y:.2e} m at the widest voxel is 1 part in {turn/y:.0f} of one radius; widest voxel by the fifth root {s*(y/turn)**.2:.2e} m")
for y in (0.0651, 0.395): print(f"one tick for all seams: {y} m, widest voxel by the cube root {s*(y/turn)**(1/3):.1e} m")
# pace: E^2 = m^2 + k^2 [1 + p m q - b (k q)^2], q a corner's own cube; the Crab: off by less than m^2/2k^2
m = me * e / hbc; lim = m * m / (2 * k * k)
def pace(b, p):
    ok = 0
    for q in np.geomspace(1e-34, 1e-30, 40000):
        f = np.linspace(.01, 1, 60); 
        if (abs(p * m * q / 2 * f ** 2 - 1.5 * b * (k * q) ** 2 * f ** 4) < lim).all(): ok = q
        else: break
    return ok
for name, b, p, per in (("stop, evened", .0138, 1.14, 6.5), ("stop, as it fell", .0115, 1.16, 6.53), ("through, evened", .115, .683, 6.5), ("through, as it fell", .126, .682, 6.53)):
    print(f"pace, {name}: voxels up to {pace(b,p)*per**(1/3):.2e} or {pace(b,-p)*per**(1/3):.2e} m, by the sign of the weight")
print(f"the Crab shows {lim:.2e}; stored: {me*e:.2e} J; a beat {beat:.0f} J; {time.time()-t0:.0f} s")
