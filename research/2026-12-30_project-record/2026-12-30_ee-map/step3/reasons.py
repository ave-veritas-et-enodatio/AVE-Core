"""Step 3, the ten circuits of frozen-list.md, asked for a reason for 2/3. Textbook circuits only, nothing from a voxel's parts: no try.
v = the three amplitudes (roots of the weights); K = sum v^2 / (sum v)^2. Energy: v^2 is energy or power, books printed for R1."""
import numpy as np, math
from math import sqrt, pi, cos, sin, radians
rng = np.random.default_rng(3)
K = lambda v: (np.abs(v)**2).sum()/abs(np.abs(v).sum())**2
print('=== R1: a wave running on a flat net, three alike lines at every junction (honeycomb), Kirchhoff at the junctions, lossless')
E = np.array([[cos(radians(a)), sin(radians(a))] for a in (90, 210, 330)])
def wave(q, ang):
    n = np.array([cos(radians(ang)), sin(radians(ang))]); ph = np.exp(-1j*q*(E@n)); f = ph.sum()/3
    k = math.acos(min(1, abs(f)));  VB = (f.conjugate()/abs(f)) if abs(f) > 1e-12 else 1.0      # V_A = 1, sum over lines of V_B at the far ends = 3 cos k
    far = VB*ph; I = (cos(k)-far)/(1j*sin(k)); return (1+I)/2, (1-I)/2, k, I
for q in (0.01, 0.3, 0.8, 1.5):
    r = [];  rc = []; bal = []
    for a in np.arange(0, 360, 5.0):
        b, inn, k, I = wave(q, a+0.123); r.append(K(b)); rc.append((abs(b)**2).sum()/abs(b.sum())**2); bal.append((abs(b)**2).sum()-(abs(inn)**2).sum())
    print('   %5.1f bars to a wavelength: K with phases kept %.6f to %.6f; with the roots taken as sizes %.6f to %.6f; energy out minus in, worst %.0e' % (2*pi/q, min(rc), max(rc), min(r), max(r), max(map(abs, bal))))
b, inn, k, I = wave(1e-4, 90+12.7324); w = np.sort(abs(b)**2)/(abs(b)**2).sum()*1883.099; w2 = np.sort(abs(inn)**2)/(abs(inn)**2).sum()*1883.099
print('   travelling 12.73 degrees off a line: powers leaving %s MeV, powers arriving %s MeV (out of 1883.1 both ways)' % (np.round(w, 2), np.round(w2, 1)))
print('   turn the direction by 1 degree and the lightest goes to %.3f MeV' % (np.sort(abs(wave(1e-4, 90+13.7324)[0])**2)[0]/(abs(wave(1e-4, 90+13.7324)[0])**2).sum()*1883.099))
for N, D, lab in ((3, 2, 'three lines in a plane'), (4, 3, 'four lines in space, as in diamond'), (4, 2, 'four lines in a plane'), (6, 3, 'six lines, a cube')):
    ln = {3: E, 4: np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3) if D == 3 else np.array([[1,0],[0,1],[-1,0],[0,-1]]), 6: np.vstack([np.eye(3), -np.eye(3)])}[N]
    ks = []
    for _ in range(200):
        n = rng.normal(size=D); n /= np.linalg.norm(n); v = 1+sqrt(D)*(ln@n); ks.append((v**2).sum()/v.sum()**2)
    print('   long wave, %-34s K = %.4f to %.4f, 2/N = %.4f' % (lab, min(ks), max(ks), 2/N))
print('   three lines can\'t balance and be alike in all directions of space: best spread of sum (n.e)^2 over directions for any three balanced unit lines is 0 to 1.5, for four 1.333')
print('\n=== R2: three coils that saturate each by itself. Rest points of sum v^4 at fixed sum v^2')
seen = set()
for _ in range(400):
    v = rng.normal(size=3); v /= np.linalg.norm(v)
    for it in range(4000):                                   # Newton-free: find stationary points by descending |projected gradient|^2
        g = 4*v**3; g -= (g@v)*v
        H = np.diag(12*v**2)-4*(v**4).sum()*np.eye(3); st = H@g; st -= (st@v)*v
        v -= 0.02*st; v /= np.linalg.norm(v)
        if np.linalg.norm(g) < 1e-10: break
    s = abs(v.sum()); seen.add(round(1/s**2, 3) if s > 1e-4 else math.inf)
print('   K at the rest points: %s. Never 0.667' % sorted(seen))
print('\n=== R3: the most through a choke: energy ~ -(common x twisted), self terms a and c')
x = lambda a, b, c: (b-2*c)/(2*b-2*a-2*c)
for a in (0, 1e-5, 1e-3, 1e-2, 0.1): print('   self terms differ by %.0e of the cross term: K = %.6f' % (a, 1/(3*x(a, 1., 0.))))
print('   to stay on the reading the two self terms must be alike to about %.0e' % (2*1.5e-5/2))
print('\n=== R4 passive limit, no coil below nought at any twist: 2B = A, K = %.4f' % ((1+0.5)/3))
print('=== R5 a ring that builds itself out of its own filled modes: %s' % {str(f): round(K(np.array(f, float)), 4) for f in ((1,0,0), (1,1,0), (1,1,1), (1,.5,0))})
t = np.linspace(0, 2*pi, 36000, endpoint=False); sq = (np.cos(t) > 0).astype(float)
print('=== R6 on/off at half duty: DC power %.4f, AC power %.4f, so half and half. Three samples 120 degrees apart: K = %s; with the ground wave alone %.4f' % (sq.mean()**2, sq.var(), sorted({round(K(np.array([sq[(i+12000*j) % 36000] for j in range(3)])), 4) for i in range(7, 36000, 11)}), (1+(4/pi)**2/2)/3))
g = np.abs(rng.normal(size=(400000, 3))); c = np.abs(rng.normal(size=(400000, 3))+1j*rng.normal(size=(400000, 3)))
kk = lambda a: (a**2).sum(1)/a.sum(1)**2
print('=== R7 fed by noise: average K %.3f (one real amplitude each), %.3f (two each); within 5e-6 of 2/3 in %.1e of throws' % (kk(g).mean(), kk(c).mean(), np.mean(abs(kk(g)-2/3) < 5.1e-6)))
print('=== R8 one phase driven: K = %.4f. R9 flattest three-coil filter, modes 0, 1, 2: K = %.4f' % (K(np.array([1., 0, 0])), K(np.array([0., 1, 2]))))
print('=== R10 a half-turn line used twice: simply squared, 1 + cos: K = %.4f. Counted, shares 1/4 1/2 1/4: common part 1/2, K = %.4f' % ((1+0.5)/3, 1/(3*0.5)))
from math import comb
for n in (2, 4, 6): print('   %d half turns: %.4f of the counts cancel' % (n, comb(n, n//2)/2**n))
print('\n=== where the half and half sits in a ring matrix: coils 3 A^2, links 6 B^2')
A2 = 313.850; print('   A^2 = %.2f MeV: in the coils %.2f, in the links %.2f MeV' % (A2, 3*A2, 6*A2/2))
