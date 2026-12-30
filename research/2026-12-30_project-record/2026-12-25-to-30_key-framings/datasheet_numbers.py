# Numbers for the datasheet: the same dial read at different scales, and what follows from what.
from math import pi, sqrt, log
h=6.62607015e-34; hb=h/(2*pi); c=299792458.0; e=1.602176634e-19
a=1/137.035999177
Z0=2*a*h/e**2; RK=h/e**2
print("h/e^2 = %.3f ohm, Z0 = %.4f ohm, ratio = %.4f, 1/(2a) = %.4f"%(RK,Z0,RK/Z0,1/(2*a)))
me=9.1093837139e-31*c**2/e   # eV
v=246.21965e9; b=v/sqrt(2)
print("bias = %.3f GeV, electron = %.4f keV, grip = %.4e = 1 in %.0f"%(b/1e9,me/1e3,me/b,b/me))
hc=hb*c/e # eV m
# one-loop running of light's strength above the Z with the known particles
MZ=91.1876e9; ainv=127.951; s2=0.23122
a2=ainv*s2; a1=(1-s2)*ainv*3/5
print("at the Z: 1/(2a) = %.2f"%(ainv/2))
for d in (1e-18,3.5e-29,1e-31,1.616255e-35):
    mu=hc/d; L=log(mu/MZ)
    A1=a1-(41/10)/(2*pi)*L; A2=a2+(19/6)/(2*pi)*L
    A=A2+5/3*A1
    a3=1/0.1180+7/(2*pi)*L
    print("d=%.3g m: mu=%.3g GeV, 1/a=%.1f, half of it=%.1f; color 1/(2a3)=%.1f"%(d,mu/1e9,A,A/2,a3/2))
# electron weight per beat of a voxel
for d in (3.5e-29,1e-31,7e-32,1.616255e-35):
    print("d=%.3g m: beat=%.4g J = %.3g GeV, electron per beat=%.2e, bias per beat=%.2e"%(d,hc*e/d,hc/d/1e9,me*d/hc,b*d/hc))
G=6.67430e-11
print("gravity between two electrons over Coulomb: %.2e"%(G*(9.1093837139e-31)**2/(hb*c)/a))
print("Planck length %.4e m; G*(1 beat at 3.5e-29)... "%sqrt(hb*G/c**3))
# top speed limits
for Eg in (1.4e15,2.5e15): print("light faster, photon %.1f PeV intact: %.1e"%(Eg/1e15,2*(me/Eg)**2))
print("electron faster, 2.3 PeV: %.1e"%((me/2.3e15)**2/2))
