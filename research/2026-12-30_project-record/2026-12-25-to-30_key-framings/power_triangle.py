# Power triangle against the electron's energy equation, and whether anything sloshes.
# Two halves f (runs out) and b (runs in), tie w0, in units m = c = hbar = 1.
import numpy as np
np.set_printoptions(precision=6, suppress=True)

def state(beta, sign=+1):
    g = 1/np.sqrt(1-beta**2); p = g*beta
    H = np.array([[p, 1.0],[1.0, -p]])          # forward half, backward half, tie 1
    w, v = np.linalg.eigh(H)
    i = 1 if sign > 0 else 0
    return w[i], v[:, i]*np.sign(v[0, i]), H

print("speed   S=E     P=pc    Q=mc2   P/S    Q/S   | forward  backward  fwd-back  2sqrt(fb)")
for beta in (0.0, 0.1, 0.6, 0.8, 0.9, 0.99):
    E, v, H = state(beta); f, b = v
    pf, pb = f*f*E, b*b*E
    print(f"{beta:4.2f} {E:8.4f} {pf-pb:8.4f} {2*np.sqrt(pf*pb):7.4f} {(pf-pb)/E:6.3f} {2*np.sqrt(pf*pb)/E:6.3f} | {f*f:7.4f} {b*b:8.4f} {f*f-b*b:8.4f} {2*f*b:8.4f}")
print("largest miss of S^2 = P^2 + Q^2 over 1000 speeds:",
      max(abs((state(x)[0])**2 - (state(x)[1]@np.diag([1,-1])@state(x)[1]*state(x)[0])**2 - 1) for x in np.random.default_rng(1).uniform(0,0.999,1000)))

# a line with a forward and a reflected wave: complex power V I* at the place where the echo is a quarter turn off
rng = np.random.default_rng(2); worst = 0
for _ in range(1000):
    Pf = rng.uniform(0.1, 5); Pb = Pf*rng.uniform(0, 1)
    a, r = np.sqrt(Pf), 1j*np.sqrt(Pb)          # peak values, Z0 = 1, power = |a|^2 (rms)
    V, I = a + r, a - r
    S = V*np.conj(I)
    worst = max(worst, abs(S.real-(Pf-Pb)), abs(abs(S.imag)-2*np.sqrt(Pf*Pb)), abs(abs(S)-(Pf+Pb)))
print("line with an echo a quarter turn off: P = Pf-Pb, Q = 2 sqrt(Pf Pb), |S| = Pf+Pb, worst miss", worst)

# does anything slosh? time evolution of the strength of the forward half
def run(psi0, H, T, n=2001):
    w, U = np.linalg.eigh(H); t = np.linspace(0, T, n)
    c = U.conj().T@psi0
    psi = (U@(np.exp(-1j*np.outer(w, t))*c[:, None]))
    return t, abs(psi[0])**2
E, v, H = state(0.0)
t, s = run(v.astype(complex), H, 20)
print("electron at rest, forward share over time: min %.6f max %.6f" % (s.min(), s.max()))
E, v, H = state(0.6)
t, s = run(v.astype(complex), H, 20)
print("electron at 0.6 c, forward share over time: min %.6f max %.6f" % (s.min(), s.max()))
H0 = state(0.0)[2]
t, s = run(np.array([1, 0], complex), H0, 20)
per = t[np.where((s[1:-1] < s[:-2]) & (s[1:-1] < s[2:]))[0]+1]
print("only the forward half at the start: share swings %.4f to %.4f, period %.4f (pi = %.4f), so 2 m c^2/h" % (s.min(), s.max(), np.diff(per).mean(), np.pi))
h = 6.62607015e-34; mc2 = 8.1871057e-14
print("that is %.3e Hz; at rest half share in step %.3f, out of step %.3f" % (2*mc2/h, 0.5, 0.5))

# where the energy sits
for beta in (0, .6, .99):
    g = 1/np.sqrt(1-beta**2)
    print("speed %.2f: in the tie Q^2/S = %.4f, in the motion P^2/S = %.4f, together %.4f" % (beta, 1/g, g*beta**2, 1/g+g*beta**2))

# a balanced three-phase line against one phase: does the power pulse?
wt = np.linspace(0, 2*np.pi, 721)
for phi in (0, np.pi/2):
    one = 2*np.cos(wt)*np.cos(wt-phi)
    three = sum(2*np.cos(wt-k*2*np.pi/3)*np.cos(wt-phi-k*2*np.pi/3) for k in range(3))/3
    print("phase lag %.0f deg: one phase swings %.2f to %.2f, three phases together %.4f to %.4f" % (np.degrees(phi), one.min(), one.max(), three.min(), three.max()))
# instantaneous q (Akagi) for a pure reactive load on three phases
va, vb = np.cos(wt), np.sin(wt); ia, ib = np.cos(wt-np.pi/2), np.sin(wt-np.pi/2)
q = vb*ia-va*ib; p = va*ia+vb*ib
print("three phases, 90 deg lag: p %.4f to %.4f, q %.4f to %.4f" % (p.min(), p.max(), q.min(), q.max()))

# per unit of a voxel's own beat
hbar = 1.054571817e-34; c = 299792458.0
for d in (3.5e-29, 1e-31, 1.616255e-35):
    print("voxel %.2e m: beat %.4g J, electron's Q per unit %.3g" % (d, hbar*c/d, mc2/(hbar*c/d)))
# the beat and Q near the ground
GM, R = 3.986004418e14, 6.371e6
print("share by which both sag at the ground: %.3e; one meter: %.3e" % (GM/R/c**2, 9.81/c**2))
