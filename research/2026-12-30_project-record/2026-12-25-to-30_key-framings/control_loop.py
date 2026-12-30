# Grant's 12:30 ask, by hand: a control loop that holds plus and minus voxels in balance.
import math
hc=1.973269804e-16; me=0.51099895e-3; J=1.602176634e-10
print("gain in dB if the disturbance is as big as the swing: error 1e-16 ->",20*math.log10(1e16), " 2e-19 ->",20*math.log10(1/2e-19))
# store per voxel in beats: E(x) = K x^2/2 - c x^2 - h x, x = imbalance. c from the foam walls lane: 1.4 to 97 beats
for c in (1.4,97):
    print('c',c,'stiffness needed K >',2*c,'beats a voxel')
# proportional loop with matched signs: x = h/(K-2c). With h the bias's offset in beats
for d in (3.5e-29,1e-31):
    beat=hc/d; print('voxel',d,'beat %.2e GeV = %.0f J'%(beat,beat*J),' 174 GeV in beats %.1e'%(174.1/beat),' electron %.1e'%(me/beat))
# ringing: a loop with two lossless stores rings for good. Energy of the ring, as weight:
# electron weight wobble of a share a costs nothing seen by itself; the field that wobbles weighs rho = (dx amplitude)^2 ...
# star point of three legs, in shares of the bus
for n in range(4): print(n,'legs high: star point at',n/3,' from the midpoint',n/3-.5)
# hypercharge/2 of the left-handed doublets: lepton -1/2, quark +1/6
print('d -1/3 = -1/2 + 1/6', -1/2+1/6, ' e -1 = -1/2 - 1/2')
# saliency echo: high-frequency voltage turning forward gives a forward current ~ (Ld+Lq)/2 and a backward one ~ (Ld-Lq)/2
Ld,Lq=1.0,1.2
S=(Ld+Lq)/(2*Ld*Lq); D=(Lq-Ld)/(2*Ld*Lq); print('forward',S,'backward',D,'ratio',D/S,'=(Lq-Ld)/(Lq+Ld)',(Lq-Ld)/(Lq+Ld))
