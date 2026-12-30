# Step 6 of the particle plan, "one number nobody has measured", worked again by hand after its check
# (independent-audit/ee-step6-one-number-2026-12-30/CHECK.md, 22:27 UTC). Paper only.
# 1 the split of light's pace in a magnet, 2 the same from what the magnet lets light swallow, 3 a line that a magnet speeds up.
# Run: python3 -I step6_by_hand.py   (a second or two)
import numpy as np
from scipy import constants as k, integrate, special

a = k.fine_structure; lam = k.hbar/(k.m_e*k.c); mc2 = k.m_e*k.c**2
Bc = mc2**2/(k.e*k.hbar*k.c**2)                                  # 4.41e9 T, where a magnet's step is worth an electron's weight
base = a/(4*np.pi)/Bc**2                                         # the law of 1936: n - 1 = a/4pi (B/Bc)^2 (8/45 across, 14/45 along)
across, along = 8/45*base, 14/45*base
split = along - across
print(f"1. field of the pair level {Bc:.3e} T. Light slows by {across:.3e} (across) and {along:.3e} (along) per T^2, 4 to 7")
print(f"   split {split:.3e} per T^2; with the next load, times 1 + 25a/4pi = {1+25*a/4/np.pi:.4f}: {split*(1+25*a/4/np.pi):.3e}")

# 2. What a line swallows at high rates it pays with delay at low ones (cause before effect, books that balance):
#    n(0) - 1 = (c/pi) * integral of loss(w)/w^2. Loss: light that turns into a pair in the magnet (Tsai and Erber's form, borrowed).
#    loss = a/2 * (1/lam) * (B/Bc) * T(l), l = 1.5 (B/Bc) (rate / electron's rate)
def T(l, f):
    g = lambda v: f(v)/(1-v*v)*special.kve(2/3, 4/(l*(1-v*v)))*np.exp(-4/(l*(1-v*v)))
    return 4*np.sqrt(3)/(np.pi*l)*integrate.quad(g, 0, 1, limit=200)[0]
fal = lambda v: 1 - v*v/3
fac = lambda v: 0.5 + v*v/6
def low(f):                                                      # integral of T/l^2, by u = ln l
    h = lambda u: T(np.exp(u), f)*np.exp(-u)
    return integrate.quad(h, np.log(0.02), np.log(1e7), limit=400)[0]
Ial, Iac = low(fal), low(fac)
print(f"2. from the loss alone: across {3*Iac*45/2:.4f}, along {3*Ial*45/2:.4f} (in units where the law of 1936 has 4 and 7)")
assert abs(3*Iac*45/2 - 4) < 2e-3 and abs(3*Ial*45/2 - 7) < 4e-3
#    in closed form: integral = I/6 with I = 16/45 across and 28/45 along
print(f"   closed form: across {16/45/6*3*45/2:.4f}, along {28/45/6*3*45/2:.4f}")

# 3. The check's counter-case: a perfect line, pace 1, ohms 1, with a small capacitor to ground after each length 1.
#    It swallows nothing and sends some light back. Exact beat of a wave of low rate: cos q = cos w - (w C/2) sin w
def pace(C, w=1e-3): return w/np.arccos(np.cos(w) - w*C/2*np.sin(w))
C0 = 0.1
print(f"3. a line with small capacitors: low light runs at {pace(C0):.3f} of the line's own pace; 10 percent off the capacitors: {pace(0.9*C0):.3f}")
print(f"   a cubic mesh of perfect lines: low light runs at {1/np.sqrt(3):.3f} of the links' pace, as fast as a front gets along the body's diagonal")
print("   So where low light runs below its links' own pace, a magnet may speed it up and nothing is given for free. In empty space with electrons in it it can only slow.")
print("Energy: nobody pays for a delay. The light comes later, with all it had. The magnet's field is paid once by whoever raises it.")
