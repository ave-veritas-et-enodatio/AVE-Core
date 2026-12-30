# The sums that carry the list for steps 3 and 5, done once more from the readings alone.
import math
hbar=1.054571817e-34; c=2.99792458e8; e=1.602176634e-19; me=9.1093837e-31; NA=6.02214076e23
mc2=me*c*c/e; G=1.519267e42               # eV; eV^2/s in one GeV^3
yr13=13.8e9*3.156e7
# trap: no jump in 638870 s, 83 percent seen, 90 percent sure, 148 GHz
rate=math.log(10)/(0.83*638870); w=2*math.pi*148e9; hw=hbar*w/e
k=rate*mc2*hw/2
print("trap: rate < %.2e /s, k < %.2e GeV^3, two directions %.2e eV/s, three %.2e eV/s = %.1e J/s, in 13.8 billion years %.1e eV"%(rate,k/G,2*k/mc2,3*k/mc2,3*k/mc2*e,3*k/mc2*yr13))
# silicon: 39.8 loose electrons a day and gram, 4.9 eV each, 4 outer electrons an atom
n=4*NA/28.085; P=39.8/86400/n*4.9; ks=mc2*P/3
print("silicon: %.2e outer electrons a gram, %.2e eV/s = %.1e J/s each, k < %.2e GeV^3, trap/silicon 10^%.1f, in 13.8 billion years %.1e eV"%(n,P,P*e,ks/G,math.log10(k/ks),P*yr13))
# hopper with memory L, flashes l apart
def kh(l,L): return 0.1824*mc2**2*c*l**(8/3)/L**(11/3)
lc=hbar/(me*c)
for l in (1e-31,1.616e-35): print("flashes %.3g m apart, memory = own length %.2e m: k = %.2e GeV^3, over silicon %.3g times"%(l,lc,kh(l,lc)/G,kh(l,lc)/ks))
print("memory that gets past silicon at 1e-31 m: %.2e m = %.1f own lengths; spacing at which the own length gets past: %.1e m"%(lc*(kh(1e-31,lc)/ks)**(3/11),(kh(1e-31,lc)/ks)**(3/11),1e-31*(ks/kh(1e-31,lc))**(3/8)))
# neutrino limit carried over with the square of the weight, at equal memory
for m in (0.01,0.05): print("k = 1e-61 for a neutrino of %.2f eV gives an electron %.1e GeV^3"%(m,1e-61*(mc2/m)**2))
# turn of polarization
for b,s in ((0.277,0.057),(0.20,0.0735),(0.20,0.064),(0.20,0.055),(0.277,math.hypot(0.055,0.3)),(0.20,0.04)): print("turn %.3f with error %.3f: %.1f sigma"%(b,s,b/s))
# a law that nearly holds: half the step
f=429.228e12; print("strontium clock: half a step %.2e J; 13.6 TeV: %.2e J"%(math.pi*hbar*f,13.6e12*e/2))
