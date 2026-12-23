"""Derivation 4, paper part. (a) the 24 frequency branches of the gear medium (small turns; the same for G0, G1a, G1b);
(b) one sphere with its three neighbours held, marked-point readings G1a (slide-only spring) and G1b (full spring): exact energy,
torque, swinging and turning about the axis normal to the plane of its contacts; (c) the first-order leak condition.
Linear algebra on matrices of 36 by 24 and one-dimensional quadrature. Units d = 1, k_t = 1, I = 1: frequency in sqrt(k_t d^2/I), energy in k_t d^2.
With c^2 = k_t d^4/16 I (derivation 1): k_t d^2 = 16 I c^2/d^2 and sqrt(k_t d^2/I) = 4 c/d. Imports the nets of derivation 1 (d1.py)."""
import numpy as np
from math import sqrt, pi, cos, sin
from d1 import net, bonds
np.set_printoptions(precision=6, suppress=True, linewidth=220)
def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
def rot(m, al):
    m = np.array(m, float)/np.linalg.norm(m); K = skew(m); return np.eye(3) + sin(al)*K + (1 - cos(al))*(K @ K)
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8); acell = A8[0, 0]
con = [(a, b, v) for (a, b, v) in bl if a < b]; assert len(con) == 12
def Cmat(k):
    C = np.zeros((36, 24), complex)
    for c, (i, j, n) in enumerate(con):
        X = -0.5*skew(n)
        C[3*c:3*c + 3, 3*i:3*i + 3] += X*np.exp(-0.5j*(k @ n)); C[3*c:3*c + 3, 3*j:3*j + 3] += X*np.exp(0.5j*(k @ n))
    return C
def w2(k): C = Cmat(np.array(k, float)); return np.linalg.eigvalsh(C.conj().T @ C)

print("(a) frequency branches, omega^2 in units k_t d^2 / I")
print("   at zero wave vector:", np.round(w2([0, 0, 0]), 6))
ng = 16; allw = []
for n1 in range(ng):
    for n2 in range(ng):
        for n3 in range(ng):
            allw.append(w2(2*pi/acell*np.array([n1, n2, n3])/ng))
rng = np.random.default_rng(11)
for t in range(600): allw.append(w2(2*pi/acell*rng.uniform(0, 1, 3)))
for d_ in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
    for t in np.linspace(0, 1, 201): allw.append(w2(2*pi/acell*t*np.array(d_, float)))
allw = np.array(allw); lo = allw.min(axis=0); hi = allw.max(axis=0)
print(f"   wave vectors sampled: {len(allw)} (a {ng}^3 grid, 600 random, 603 on the lines [100], [110], [111])")
print(f"   highest omega^2 found: {allw.max():.9f}  (3/2 = 1.5); omega_max = {sqrt(allw.max()):.6f} sqrt(k_t d^2/I) = {4*sqrt(allw.max()):.6f} c/d")
imax = np.unravel_index(allw.argmax(), allw.shape); print(f"   it is reached at sample {imax[0]} (0 is zero wave vector), branch {imax[1]}; number of branches equal to it at zero wave vector: {int((abs(w2([0,0,0]) - allw.max()) < 1e-9).sum())}")
print("   range of each branch (sorted by size at each wave vector):")
for b in range(24): print(f"      branch {b:2d}: {lo[b]:.6f} to {hi[b]:.6f}" + ("   <-- flat" if hi[b] - lo[b] < 1e-9 else ""))
gaps = [(hi[b], lo[b + 1]) for b in range(23) if lo[b + 1] - hi[b] > 1e-6]
print("   gaps between branches (none means the band is continuous from 0 to the top):", gaps if gaps else "none")
v0 = allw[ng**3 + 5]; flat = [v for v in v0 if all(np.abs(row - v).min() < 1e-9 for row in allw)]
print("   values that are a frequency at every sampled wave vector (flat branches):", np.round(flat, 9) if flat else "none")
# density of states, coarse, to see whether the band is thin anywhere
h, edges = np.histogram(allw[:ng**3].ravel(), bins=30, range=(0, 1.5)); print("   share of the grid's frequencies in 30 equal bins of omega^2 from 0 to 1.5 (per cent):"); print("     ", np.round(100*h/h.sum(), 1))

print("(b) one sphere, its three neighbours held")
i0 = 0; ns = [v if a == i0 else -v for (a, b, v) in con if i0 in (a, b)]; assert len(ns) == 3
m = np.cross(ns[0], ns[1]); m /= np.linalg.norm(m)
print("   contact directions of sphere 0:", [np.round(n, 4).tolist() for n in ns], "; axis normal to their plane:", np.round(m, 4), "; n.m =", np.round([n @ m for n in ns], 12), "; angles between them (deg):", np.round([np.degrees(np.arccos(ns[a] @ ns[b])) for a, b in ((0, 1), (1, 2), (0, 2))], 6))
def V(R, full):
    e = 0.0
    for n in ns:
        s = 0.5*(n - R @ n)
        if not full: s = s - n*(n @ s)
        e += 0.5*(s @ s)
    return e
def torque(R, full, h=1e-6):
    return -np.array([(V(rot(e, h) @ R, full) - V(rot(e, -h) @ R, full))/(2*h) for e in np.eye(3)])
print("   angle   V slide-only   (3/8) sin^2   V full spring   (3/4)(1-cos)   torque off the axis (slide-only, full)   torque along the axis (slide-only, full)   -(3/8) sin 2a, -(3/4) sin a")
worst = [0.0, 0.0, 0.0, 0.0]
for al in np.linspace(0, 2*pi, 25)[:-1]:
    R = rot(m, al); Va, Vb = V(R, False), V(R, True); ta, tb = torque(R, False), torque(R, True)
    offa, offb = np.linalg.norm(ta - m*(ta @ m)), np.linalg.norm(tb - m*(tb @ m))
    worst = [max(worst[0], abs(Va - 0.375*sin(al)**2)), max(worst[1], abs(Vb - 0.75*(1 - cos(al)))), max(worst[2], offa, offb), max(worst[3], abs(ta @ m + 0.375*sin(2*al)), abs(tb @ m + 0.75*sin(al)))]
    if abs((al/(pi/6)) - round(al/(pi/6))) < 1e-9 and round(al/(pi/6)) % 2 == 0 or abs(al - pi/2) < 1e-9:
        print(f"   {np.degrees(al):6.1f}   {Va:.6f}       {0.375*sin(al)**2:.6f}      {Vb:.6f}        {0.75*(1 - cos(al)):.6f}        {offa:.1e}, {offb:.1e}                         {ta @ m:+.6f}, {tb @ m:+.6f}                    {-0.375*sin(2*al):+.6f}, {-0.75*sin(al):+.6f}")
print(f"   over 24 angles: largest difference from the closed forms: slide-only {worst[0]:.1e}, full {worst[1]:.1e}; largest torque off the axis {worst[2]:.1e}; largest difference of the axial torque from the closed forms {worst[3]:.1e}")
# is the axis stable against tilting? second derivative of V for small rotations about the two axes perpendicular to m, at angle al
e1 = ns[0] - m*(ns[0] @ m); e1 /= np.linalg.norm(e1); e2 = np.cross(m, e1)
def tilt_stiff(al, full, h=1e-4):
    R = rot(m, al); out = []
    H = np.zeros((2, 2))
    for a, ea in enumerate((e1, e2)):
        for b, eb in enumerate((e1, e2)):
            f = lambda x, y: V(rot(ea, x) @ rot(eb, y) @ R, full)
            H[a, b] = (f(h, h) - f(h, -h) - f(-h, h) + f(-h, -h))/(4*h*h)
    return np.linalg.eigvalsh(0.5*(H + H.T))
print("   stiffness against tilting the axis (two values; negative means the turning sphere would tip over at that angle if left alone), by angle:")
for al in (0, pi/4, pi/2, 3*pi/4, pi):
    print(f"      angle {np.degrees(al):5.1f}: slide-only {np.round(tilt_stiff(al, False), 4)}, full {np.round(tilt_stiff(al, True), 4)}")
# torque on a held neighbour (what the sphere pushes with)
def torque_on_neighbour(al, full, n):
    R = rot(m, al); s = 0.5*(n - R @ n)
    if not full: s = s - n*(n @ s)
    return np.cross(-0.5*n, -s)                              # force on the neighbour's marked point is -k_t s, lever arm -(d/2) n
tw = max(np.linalg.norm(torque_on_neighbour(al, f, n) + 0.25*sin(al)*m) for al in np.linspace(0, 2*pi, 37) for f in (False, True) for n in ns)
print(f"   torque on each held neighbour: -(1/4) k_t d^2 sin(angle) along the axis, in both readings; largest difference {tw:.1e}")

def agm_K(k):                                                # complete elliptic integral K(k) by the arithmetic-geometric mean
    a, b = 1.0, sqrt(1 - k*k)
    for _ in range(40): a, b = 0.5*(a + b), sqrt(a*b)
    return pi/(2*a)
def turn_rate(E, Vf, period):                                # mean rate of turning (angle per time) at energy E > barrier, by quadrature over one period of the potential
    al = (np.arange(200000) + 0.5)*period/200000; T = np.sum(1/np.sqrt(2*(E - Vf(al))))*period/200000
    return period/T
Va = lambda al: 0.375*np.sin(al)**2; Vb = lambda al: 0.75*(1 - np.cos(al))
print("   small swings: omega_0^2 = 3/4 in both readings; omega_0 = %.6f" % sqrt(0.75))
print("   swinging (full spring; the slide-only reading is the same pendulum in twice the angle, barrier 3/8): energy, frequency")
for E in (0.01, 0.3, 0.75, 1.2, 1.45, 1.4999): print(f"      E = {E:6.4f}: omega = {pi*sqrt(0.75)/(2*agm_K(sqrt(E/1.5))):.6f}")
print("   turning: energy, mean rate (full spring, barrier 3/2; slide-only, barrier 3/8)")
for E in (1.51, 1.6, 2.0, 3.0, 5.0): print(f"      E = {E:5.2f}: full {turn_rate(E, Vb, 2*pi):.6f}" + f"   | E = {E/4:6.4f}: slide-only {turn_rate(E/4, Va, pi):.6f}")

print("(c) leak condition at first order: the push on the neighbours is sin(angle(t)), with frequencies at multiples of the rate of whole turns")
wmax = sqrt(allw.max())
def bis(f, a, b):
    for _ in range(200):
        c_ = 0.5*(a + b)
        if f(c_) > 0: b = c_
        else: a = c_
    return 0.5*(a + b)
Eb = bis(lambda E: turn_rate(E, Vb, 2*pi) - wmax, 1.5 + 1e-9, 50); Ea = bis(lambda E: turn_rate(E, Va, pi) - wmax, 0.375 + 1e-9, 50)
print(f"   band top omega_max = {wmax:.6f}; small-swing frequency {sqrt(0.75):.6f} is inside the band: {sqrt(0.75) < wmax}")
for lab, E, bar in (("full spring", Eb, 1.5), ("slide-only", Ea, 0.375)):
    print(f"   {lab}: least energy with the rate of turning above the band top: E = {E:.6f} k_t d^2 = {16*E:.4f} I c^2/d^2 (barrier {bar}); kinetic part at that rate (1/2) I omega_max^2 = {0.5*wmax**2:.6f}; mean angular momentum I*omega_max = {wmax:.6f} sqrt(k_t d^2 I) = {4*wmax:.6f} I c/d; E/(L*rate) = {E/wmax**2:.6f}")
print("   rate of turning just above the barrier tends to zero (the sphere lingers at the top), so slow turning sits inside the band:")
for lab, Vf, bar, per in (("full spring", Vb, 1.5, 2*pi), ("slide-only", Va, 0.375, pi)):
    print(f"      {lab}: " + ", ".join(f"E = barrier*{f}: rate {turn_rate(bar*f, Vf, per):.4f}" for f in (1.0001, 1.01, 1.1, 1.5, 2.0)))
