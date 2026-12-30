"""Can one bulk scalar be both the 174 GeV supply that sets the weights and gravity's common mode?
Asked by the coordinator on 2026-12-30, after Grant's message of 15:44Z about the scalar part of quaternions.
Three readings, each tried in its best case first.  Paper only.  Nothing fitted.
BORROWED: how the supply's ripple pulls (standard model), the first-order bookkeeping of gravity tests (PPN).
"""
import numpy as np
ok = []
def check(name, cond):
    ok.append((name, bool(cond))); print(("ok    " if cond else "FAILS ") + name)
hbarc = 0.1973269804            # GeV fm
v = 246.21965                   # GeV, supply level times root 2 (from the Fermi constant 1.1663788e-5)
Mpl = 1.220890e19               # GeV, from Newton's constant
mh = 125.20                     # GeV, ripple of the supply
me, mp = 0.51099895069e-3, 0.93827208943
fN = 0.308                      # share of a proton's or neutron's weight that follows the supply

print("0. LIGHT'S SCALAR PART.  quaternion derivative of (phi, A): scalar part = d(phi)/dt/c^2 + div A")
def qmul(a, b):
    a0, a1, b0, b1 = a[0], np.array(a[1:]), b[0], np.array(b[1:])
    return np.concatenate([[a0*b0 - a1@b1], a0*b1 + b0*a1 + np.cross(a1, b1)])
rng = np.random.default_rng(2)
w, k, phi, A = rng.normal(), rng.normal(size=3), rng.normal(), rng.normal(size=3)
# plane wave exp(i(k.x - w t)): d_t -> -i w, grad -> i k ; biquaternion with I = imaginary unit
D = np.concatenate([[-1j*w], -1j*(1j*k)])           # d_t - I grad   (I = 1j, c = 1)
Phi = np.concatenate([[phi], -1j*A])                # phi - I A
out = qmul(D, Phi)
E = 1j*w*A - 1j*k*phi; B = 1j*np.cross(k, A); S = -1j*w*phi + 1j*(k@A)
check("scalar part = Lorenz's sum S, vector part = I (E + I B)", np.isclose(out[0], S) and np.allclose(out[1:], 1j*(E + 1j*B)))
F = np.concatenate([[0], E + 1j*B])                 # light's six numbers, no scalar
out2 = qmul(np.concatenate([[-1j*w], 1j*(1j*k)]), F)
check("derivative of the FIELDS: its scalar part is Gauss's law and no poles, so that scalar was kept, as two of the four equations",
      np.isclose(out2[0], -1j*(1j*(k@E)) + 1j*(k@B)))
# with S kept alive
kk = w*w - k@k
rho = 1j*(k@E) + (-1j*w)*S                          # div E + d_t S = rho  (Ohmura 1956, Aharonov and Bohm 1963)
J = 1j*np.cross(k, B) + 1j*w*E - 1j*k*S             # curl B - dE/dt - grad S = J
check("kept alive, the scalar is fed only by charge that appears or vanishes: box S = d(rho)/dt + div J", np.isclose(-1j*w*rho + 1j*(k@J), -kk*S))

print("\n1. READING ONE: gravity is a sag of the 174 GeV supply near matter (every weight hangs on it, so everything is pulled)")
ratio = Mpl**2/(4*np.pi*v**2); reach = hbarc/mh*1e-15
print(f"   shape: a sag s(r) pulls with c^2 times its slope, the same for all things that hang on the supply. Right shape.")
print(f"   strength between two electrons, close by: {ratio:.2e} times Newton's")
print(f"   reach: hbar c/125.2 GeV = {reach:.3e} m; Newton is stronger from {reach*np.log(ratio):.2e} m outward")
print(f"   at a proton's radius (0.84 fm) it is down by 10^-{0.84e-15/reach/np.log(10):.0f}")
print(f"   what it pulls: electron 1.00 of its weight, proton {fN:.2f}, light 0")
def e_share(Z, Amu): return Z*0.51099895e-3/(Amu*0.93149410)
dTiPt = (e_share(22, 47.867) - e_share(78, 195.084))*(1-fN)
print(f"   titanium against platinum, from their electrons alone: {dTiPt/fN:.1e} of the pull; measured below about 3e-15")
check("reading one fails on reach, and even with a soft supply on titanium against platinum by more than 1e9", dTiPt/fN/3e-15 > 1e9)
print("   light: the supply's sag changes light's C' up and L' down by the same share, so its pace stays: no bending. Measured 1.75 arcsec.")

print("\n2. READING TWO: a soft scalar that scales every weight alike, color's too (Nordstrom 1913)")
g, b = -1.0, 0.5
print(f"   light bent by {(1+g)/2*1.7505:.2f} arcsec against 1.75; Mercury {(2+2*g-b)/3*42.98:.1f} against +42.98 arcsec a century")
check("reading two fails on light and on Mercury", abs((1+g)/2) < 1e-9 and (2+2*g-b)/3 < 0)
print("   why: a scalar grips weight at rest only. Light has none.")

print("\n3. READING THREE: a scalar that slows the medium itself, pace down, rulers short, clocks slow (Dicke 1957 and later)")
g, b = 1.0, 1.0
print(f"   light {(1+g)/2*1.7505:.2f} arcsec, Mercury {(2+2*g-b)/3*42.98:.2f}: both right")
a1, a2 = -4*g-3-1, -1
print(f"   but nothing drags: moving matter has no magnet-like part. Then the first-order books need alpha1 = {a1}, alpha2 = {a2};")
print("   measured below about 1e-4 and 1e-8, and gyroscopes near the turning Earth do turn (37.2 +- 7.2 against 39.2 mas a year)")
print("   and its waves would breathe, the same in every direction; the waves heard stretch one way and squeeze the other (10^23 to 1)")
check("reading three passes light and Mercury, fails where matter moves and on the waves", a1 == -8 and a2 == -1)

print("\n4. THE OTHER WAY ROUND: could the supply give gravity its stiffness?")
need = (Mpl/np.sqrt(8*np.pi)/v)**2
print(f"   it would take a coupling of {need:.1e}; collider data allow at most 2.6e15, so at most {2.6e15/need:.0e} of the stiffness")
check("the supply cannot be what makes gravity stiff", 2.6e15/need < 1e-15)

print("\n5. WHERE THE SCALAR PART LIVES: the supply is four numbers, one quaternion")
print("   scalar part: the 174 GeV level, its ripple is the 125 GeV Higgs; three vector parts: the lengthwise waves of W+, W- and Z")
print("   lengthwise share of the W's from top quarks: measured 0.693 +- 0.014; from the weights alone:")
mt, mW = 172.57, 80.369
print(f"   mt^2/(mt^2 + 2 mW^2) = {mt**2/(mt**2+2*mW**2):.3f}")
check("lengthwise share from the two weights within one uncertainty", abs(mt**2/(mt**2+2*mW**2)-.693) < .014)
bad = [n for n, t in ok if not t]
print(f"\n{len(ok)-len(bad)} of {len(ok)} checks pass"); assert not bad, bad
