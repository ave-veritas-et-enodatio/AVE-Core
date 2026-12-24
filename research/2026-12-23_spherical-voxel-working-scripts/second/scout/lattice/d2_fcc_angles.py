"""Face-centred net, half a turn through the faces of every second tetrahedron.
On this net the spheres across a square's diagonal DO touch, so a static angle of the medium's own
light on a contact (run-backwards-odd) is a first-neighbour pattern.  Question (not known beforehand):
do static contact angles have a rest-rate part here, and with the real clean links do they
give the two copies different rest rates?"""
import numpy as np, io, contextlib, itertools
with contextlib.redirect_stdout(io.StringIO()):
    import d_fcc as F
np.set_printoptions(precision=5, suppress=True, linewidth=170)
n = F.n; Zs = F.Zs; k = F.k
def Hang(k, th):
    h = np.zeros((8, 8), complex)
    for bi, (c, di) in enumerate(F.bonds):
        q = np.array(c) + F.dirs[di]
        j = F.cid[tuple(np.mod(q, 2))]; i = F.cid[c]
        amp = F.sign[bi] * np.exp(1j * th[bi]) * np.exp(1j * k @ (F.dirs[di] @ F.a))
        h[i, j] += amp; h[j, i] += np.conj(amp)
    return h
ang = []
for bi in range(len(F.bonds)):
    d = np.zeros(len(F.bonds)); d[bi] = 1e-6
    ang.append(Zs.conj().T @ ((Hang(k, d) - Hang(k, -d)) / 2e-6) @ Zs)
flat = F.flat; split = F.split
Rs = [split(V)[0] for V in ang]
print("static contact angles: independent actions", int(np.sum(np.linalg.svd(np.array([flat(x) for x in ang]), compute_uv=False) > 1e-7)),
      " rest-rate parts", int(np.sum(np.linalg.svd(np.array([flat(x) for x in Rs]), compute_uv=False) > 1e-7)))
def clean(mats):
    N = np.array([flat(V - split(V)[0] - np.trace(split(V)[1]) / n * np.eye(n)) for V in mats])
    u, sv, vt = np.linalg.svd(N.T, full_matrices=True)
    co = vt[int(np.sum(sv > 1e-7)):]
    cl = [split(sum(c * V for c, V in zip(cc, mats)))[0] for cc in co]
    cl = [x for x in cl if np.abs(x).max() > 1e-7]
    # orthonormal basis of their span
    if not cl: return []
    C = np.array([flat(x) for x in cl]); u, sv, vt = np.linalg.svd(C, full_matrices=False)
    r = int(np.sum(sv > 1e-7))
    out = []
    for i in range(r):
        w = u[:, i] / sv[i]
        out.append(sum(a * b for a, b in zip(w, cl)))
    return out
def contrast(cl, trials=4000):
    rg = np.random.default_rng(9); best = 0; arg = None
    for t in range(trials):
        w = rg.normal(size=len(cl)); Mx = sum(x * y for x, y in zip(w, cl))
        ev = np.sort(np.abs(np.linalg.eigvalsh((Mx + Mx.conj().T) / 2)))
        cc = (ev[-1] - ev[0]) / (ev[-1] + ev[0])
        if cc > best: best, arg = cc, ev
    return best, arg
c_ang = clean(ang)
print("clean links among static contact angles alone:", len(c_ang), " contrast over their mixtures:", "%.2e" % (contrast(c_ang)[0] if c_ang else 0))
lev = F.lev; con = F.con
c_even = clean(lev + con)
c_all = clean(lev + con + ang)
print("clean links: real patterns", len(c_even), "; real patterns and static angles together", len(c_all))
b, ev = contrast(c_all)
print("largest contrast of the copies over mixtures of all clean links: %.4f" % b, " rates there:", np.round(ev[::4], 4) if ev is not None else None)
# all 8 rest-rate parts reachable?
allR = [split(V)[0] for V in lev + con + ang]
print("rest-rate parts reached by levels, strengths and angles together:", int(np.sum(np.linalg.svd(np.array([flat(x) for x in allR]), compute_uv=False) > 1e-7)), "of 8")
