"""Rechecks the 'electron tank' of 10:16 Pacific on 2026-12-25: a lossless L-C line with an inductor from each section to ground."""
from math import pi, sqrt, log, cos, sin
h=6.62607015e-34; hbar=h/(2*pi); e=1.602176634e-19; c=299792458.0; me=9.1093837139e-31
Z0=376.730313
lam=hbar/(me*c); w0=me*c*c/hbar
print("electron length %.4g m, w0 %.4g rad/s, f0 %.4g Hz"%(lam,w0,w0/(2*pi)))
for name,Z in (("light's line, 377 ohm",Z0),("electron's own wave, h/2e2",h/(2*e*e))):
    Lp,Cp=Z/c,1/(Z*c)
    L,C=Lp*lam,Cp*lam
    Lt=1/(w0*w0*C)
    print("%-28s Z %.0f: L %.3g H, C %.3g F, L tie %.3g H, tie/L %.3f"%(name,Z,L,C,Lt,Lt/L))
print("ratio of the two impedances %.2f"%(h/(2*e*e)/Z0))
# a capacitor to ground instead of the inductor: lowest frequency stays zero
def lowest(L,C,Lt=None,Ct=0.0,k=0.0):
    num=(4/L)*sin(k/2)**2+(1/Lt if Lt else 0.0)
    return sqrt(num/(C+Ct))/(2*pi)
L,C=Z0/c*lam,lam/(Z0*c); Lt=1/(w0*w0*C)
print("lowest frequency with the inductor %.4g Hz, with a capacitor instead %.4g Hz"%(lowest(L,C,Lt),lowest(L,C,None,C)))
# speed of long waves with an extra C to ground equal to the line's own
k=1e-4
print("speed with that extra capacitor over without: %.4f"%(lowest(L,C,None,C,k)/lowest(L,C,None,0,k)))
# fade-out length below the lowest frequency
for f in (0.0,0.5,0.9):
    print("at %.1f of the lowest frequency a wave fades over %.2f electron lengths"%(f,1/sqrt(1-f*f)))
print("stored at rest: %.4f MeV"%(me*c*c/e/1e6))
# the Higgs test signal
print("electron: limit on the coupling from B(H->ee): sqrt(3.0e-4/5.0e-9) = %.0f times the simple value"%sqrt(3.0e-4/5.0e-9))
v=174.1e9; me_=0.51099895e6
print("if the bias itself made the barrier, a 1 percent rise in the bias would move the electron's weight by about %.0f to %.0f percent"%(log(v/me_)-1,2*log(v/me_)+1))
