"""Recheck of the figures in the walk from 9:24 to 10:00 on December 25, and of the two lane results.
Standard constants only (CODATA 2022), plus the published inputs named in each line."""
from math import pi, sqrt, log, log2, log10
h=6.62607015e-34; hbar=h/(2*pi); c=299792458.0; e=1.602176634e-19
eps0=8.8541878188e-12; mu0=1.25663706127e-6; me=9.1093837139e-31; alpha=7.2973525643e-3
Z0=sqrt(mu0/eps0); RK=h/e**2; lam=hbar/(me*c); Ee=me*c**2/e
d=3.5e-29; lP=1.616255e-35
print("== the 68")
print(f"h/e2 = {RK:.1f} ohm, 377 = {Z0:.3f} ohm, ratio {RK/Z0:.3f}, 1/(2 alpha) = {1/(2*alpha):.3f}")
for k in (11.9,12,16,16.3): print(f"share {k}: {RK/k:.0f} ohm, rest {RK/Z0-k:.1f} -> {RK/(RK/Z0-k):.0f} ohm")
per_oct=2*log(2)/(3*pi)/2   # (Q^2 e^2/(6 pi^2 hbar c)... ) channel per octave, checked below
# running of 1/alpha per octave for one Dirac fermion: (2/3pi) ln2 ; in units of the 68.5 = 1/(2 alpha): half of it
print(f"one charged wave of the electron's kind adds {per_oct:.4f} of the 68.5 per octave")
print(f"electron alone from its own length to 3.5e-29 m: {per_oct*log2(lam/d):.2f}; to Planck {per_oct*log2(lam/lP):.2f}")
print("== clamp")
print(f"511 kV over one electron length = {Ee/lam:.3e} V/m; pair threshold {2*Ee/1e6:.3f} MeV = {2*me*c**2/h:.3e} Hz; cutoff {me*c**2/h:.4e} Hz")
Ec=Ee/lam
E_vox=(hbar*c/d)/(e*d); print(f"a voxel's own field (hbar c/e d^2) = {E_vox:.2e} V/m, over the pair field 10^{log10(E_vox/Ec):.1f}; Planck 10^{log10((hbar*c/lP)/(e*lP)/Ec):.1f}")
print("== x-ray laser")
I=7.7e21*1e4; E0=sqrt(2*I*Z0); print(f"peak field at 7.7e21 W/cm2 = {E0:.3e} V/m; 43.65 kV over one electron length = {43650/lam:.3e} V/m, ratio {43650/lam/E0:.0f}")
Rletter=4.89e10; Rlim=7e4
print(f"letter over limit {Rletter/Rlim:.2e}; index ratios {sqrt(Rletter):.3e} and {sqrt(Rlim):.0f}; bound on the curve's level {43650/lam*sqrt(sqrt(Rletter)/sqrt(Rlim)):.2e} V/m")
dn=2*alpha/(15*pi)*(E0/Ec)**2; print(f"standard index difference head-on {dn:.2e}, allowed {dn*sqrt(Rlim):.2e}")
print(f"letter's flipped photons per shot, seen 0.4649 on, 0.4636 off")
print("== waveguide")
for f in (1.001,1.01,1.1,2,10): print(f"at {f} times cutoff: group speed {sqrt(1-1/f**2):.3f} c, guide wavelength {h/(me*c)/sqrt(f**2-1):.3e} m = h/p")
print(f"fade-out length far below cutoff {lam:.3e} m")
print("== shared ground")
print(f"electron over bias {Ee/174.1e9:.3e}; electron length over voxel {lam/d:.2e}")
print("== new voxels")
u=5.25e-10; V=8/(3*sqrt(3))*d**3; print(f"room of one voxel {V:.3e} m3, stores {u*V/e:.3e} eV; noise share 6.6e21 eV is {6.6e21/(u*V/e):.1e} times; voxel's beat {hbar*c/d/e:.2e} eV")
H=67.4e3/3.0857e22; print(f"new voxel per old one in {1/(3*H)/3.156e7/1e9:.2f} billion years; edges 3H/(d c) = {3*H/(d*c):.0f} m per m3")
print("== the bias's bowl")
mH=125.2; v=246.22; GeV4=(1e9*e)**4/(hbar*c)**3; V0=-mH**2*v**2/8; print(f"depth {V0:.3e} GeV^4 = {V0*GeV4:.2e} J/m3; over 5.25e-10: 10^{log10(-V0*GeV4/u):.1f}")
print("== bias lane: fading")
for f in (8.06,8.31): print(f"{f} dB a decade over {log10(hbar*c/d/e/1.067e12):.2f} decades = {f*log10(hbar*c/d/e/1.067e12):.0f} dB")
import math
print(f"electron grip {20*log10(Ee/174.1e9):.1f} dB; top (172.6 GeV) {20*log10(172.6/174.1):.2f} dB, running grip at about 1 TeV is lower")
