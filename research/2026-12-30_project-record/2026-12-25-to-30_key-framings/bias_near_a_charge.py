"""Does the bias rise or dip next to an electron? Own check of the trapped waves lane's figure (note of 10:18 Pacific, 2026-12-25).
Static field of a left or right half; L = 1/2 (grad phi)^2-type term + 1/2 (gZ^2 phi^2/4) Z0^2 + same for W+-.
Equation at rest: lap(phi)/phi = -(gZ^2/4) Z0^2 - (g^2/4) W0^2  -> phi grows towards the charge, by K per factor e."""
from math import pi, log, sqrt
sw2=0.2312; g=2*80.37/246.2; gz=g/sqrt(1-sw2)
def K(QZ,wpm): return (gz**4*QZ**2 + g**4*wpm)/(64*pi**2)
KL=K(-0.5+sw2,0.5); KR=K(sw2,0.0)
print("rise for each factor e in distance: left %.3g, right %.3g"%(KL,KR))
hbarc=1.973269804e-16  # GeV m
r0=hbarc/80.37; r1=3.5e-29
print("from the W's range %.3g m down to 3.5e-29 m: %.2f factors e -> left %.2f per cent"%(r0,log(r0/r1),100*KL*log(r0/r1)))
print("13 skin depths: %.1f dB; 12.74 skin depths: %.2f dB"%(13*8.6859,12.739*8.6859))
print("W over electron: %.0f"%(80.37e3/0.51099895))
print("9.08 TeV over electron: %.3g"%(9.08e6/0.51099895))
