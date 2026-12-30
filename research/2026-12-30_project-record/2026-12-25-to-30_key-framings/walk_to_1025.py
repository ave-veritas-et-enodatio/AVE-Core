"""Own recomputation of the simple figures said between 10:21 and 10:25 Pacific and in the two newest lane notes, 2026-12-25."""
from math import pi, log, log10, exp, sqrt
hbar=1.054571817e-34; c=299792458.0; me=9.1093837e-31; e=1.602176634e-19; eps0=8.8541878188e-12
a=e*e/(4*pi*eps0*hbar*c); L=hbar/(me*c); re=a*L
print("electron over widest voxel: %.2g"%(L/3.5e-29))
print("ball of radius %.3g m with spin hbar/2: edge at %.0f times light's speed"%(re,1.25/a))
print("13 skin depths: %.0f dB; needed %.1f dB = %.2f depths"%(13*20/log(10),-20*log10(sqrt(2)*0.51099895e-3/246.21965),-log(sqrt(2)*0.51099895e-3/246.21965)))
hc=1.973269804e-16 # GeV m
for n,d in (("widest voxel",3.5e-29),("Planck length",1.616255e-35)):
    M=hc/d; print("%s: level %.3g GeV; (174/level)^2 = %.2g, that is %.1f digits"%(n,M,(174.1/M)**2,-2*log10(174.1/M)))
# mass of the bowl against the measured level
print("bowl over the vacuum's level: %.1f powers of ten"%log10(2.5e45/5.3e-10))
# row of waves: 1/137 and 0.0736 per octave check of the count: kinds of wave 24, 15 a side -> 720 at a port
print("15 waves a side, 24 kinds, two sides: %d at a port"%(15*24*2))
# energy going round in the electron's own fields, outside one electron length
print("share of the spin in the fields outside one electron length: %.2f per cent"%(100*2*a/3))
# rest-frequency
print("rest frequency %.3g Hz"%(me*c*c/(2*pi*hbar)))
# cancelling: heavier partner, digits left for a partner of weight m : (m/125 GeV)^2 * 3 yt^2/(4 pi^2) * log
for m in (1000.,3000.):
    print("partner at %g GeV: noise left over the bias's own scale about %.0f"%(m,(3*0.93**2/(4*pi**2))*m*m*2*log(5.64e12/m)/(125.13**2)))
