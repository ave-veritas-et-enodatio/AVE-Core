"""Recheck of the closed-shield note's simple figures (Dec 25, 10:45 Pacific)."""
from math import log, log10, pi, sqrt, exp
hbc=1.973269804e-16 # GeV m
me=0.51099895e-3; v=174.1; d=3.5e-29; a=d/2
print("bias over electron: %.0f, %.2f depths, %.1f dB"%(v/me,log(v/me),20*log10(v/me)))
for w,n in ((9.5e14,"wall half a radius thick"),):
    print("wall itself joins: %.1f depths, %.0f dB; strength check: 42.1 depths in a/2 -> %.2e GeV"%(log(w/me),20*log10(w/me),42.1*hbc/(a/2)*1.0))
print("one depth of the measured bias over a voxel's radius: %.2e"%(hbc/v/a))
E=2*0.2651*hbc/a; print("cost of one line's end: %.2e GeV = %.2e electron weights"%(E,E/me))
print("rate over cost: %.2e"%(me/E))
print("largest hole for the electron, d/2a rounds: %.2e of the radius"%(2*me/(hbc/a)))
# a hole of radius h (depths) in a wall w depths thick in a shield 40 depths in radius: (h/2a) e^{-w/2h}; compare e^-w (in wall strength, one round = 1/40)
def hole(h,w,A=40): return (h/(2*A))*exp(-w/(2*h))*(1/A)
from math import e
for h in (1,2):
    w=12.7; print("hole %g depths: %.2e against wall %.2e: ratio %.2f; same as a wall of %.1f depths"%(h,hole(h,w),exp(-w),hole(h,w)/exp(-w),-log(hole(h,w))))
