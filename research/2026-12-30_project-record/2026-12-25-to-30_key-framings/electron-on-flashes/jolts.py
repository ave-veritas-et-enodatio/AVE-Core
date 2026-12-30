# How hard do flashes jolt an electron that hops from flash to flash?
# Simplest published model (Dowker, Henson, Sorkin 2004): the next flash lies within proper time tau_f
# ("memory") of the last one and is the one that changes the velocity least.
# Lengths in m, density of flashes 1/l^4. By hand + a small throw of dice as a check.
import math, random
hbar=1.054571817e-34; c=2.99792458e8; kB=1.380649e-23; eV=1.602176634e-19
me=9.1093837e-31; mp=1.67262192e-27
GeV=1e9*eV
# 1. analytic: region of the forward cone with proper time < T and rapidity < y has 4-volume (pi/3) T^4 y^3 (small y)
g=math.gamma(5/3)*(math.pi/3)**(-2/3)          # <y^2> = g (l/T)^(8/3)
A=g/0.8                                         # mean proper time a step = 0.8 T
print("mean square of the kick in rapidity a step = %.3f (l/T)^(8/3); per proper time T: %.3f (l/T)^(8/3)"%(g,A))
# 2. dice: throw flashes into the region, take the one with the least rapidity change
random.seed(3)
def one(NT):
    # NT = T/l ; work with l=1 ; region rapidity< Y with mean number 12 inside
    T=NT; Y=(12/((math.pi/3)*T**4))**(1/3)
    n=0
    # Poisson(12)
    L=math.exp(-12); p=1.0
    while True:
        p*=random.random()
        if p<L: break
        n+=1
    best=None
    for i in range(n):
        y=Y*random.random()**(1/3)              # density ~ y^2 (small y)
        t=T*random.random()**(1/4)              # density ~ tau^3
        if best is None or y<best[0]: best=(y,t)
    return best
N=200000; s=0; st=0; m=0
for i in range(N):
    b=one(100.0)
    if b: s+=b[0]**2; st+=b[1]; m+=1
print("dice, T = 100 flashes: <y^2>/(l/T)^(8/3) = %.3f, mean step/T = %.3f (%d steps)"%(s/m*100**(8/3), st/m/100, m))
# 3. momentum diffusion k: d<p^2>/dt = 6k
def k_of(m,l,L): return (m*c)**2*c*A*l**(8/3)/L**(11/3)/6
def Lmin(m,l,kmax): return ((m*c)**2*c*A*l**(8/3)/6/kmax)**(3/11)
toG=lambda k: k*(c/GeV)**2*(hbar/GeV)           # kg^2 m^2/s^3 -> GeV^3
# 4. the electron that sat still: 7.4 days, no jump, < 4.3e-6 per s at 148 GHz (2208.06519)
rate=4.3e-6; w=2*math.pi*148e9
# two directions across the field: dE/dt = 2k/m ; first rung hbar w
ke=rate*me*hbar*w/2
print("trapped electron: k < %.2e kg2 m2/s3 = %.2e GeV^3 ; energy picked up < %.2e J/s = %.2e eV/s (all three directions %.2e eV/s)"%(ke,toG(ke),2*ke/me,2*ke/me/eV,3*ke/me/eV))
print("  one rung = %.2e J = %.2f meV"%(hbar*w,hbar*w/eV*1e3))
kp=1e-56
print("hydrogen (2004): k < %.0e = %.1e GeV^3"%(kp,toG(kp)))
knu=1e-61
print("relic neutrinos (2006): k < 1e-61 GeV^3 = %.1e kg2 m2/s3"%(knu/toG(1.0)))
for l in (1e-31,1.616e-35):
    print("flashes %.3g m apart: electron must remember its direction for > %.2e m = %.1e flashes ; proton (hydrogen limit) > %.2e m"%(l,Lmin(me,l,ke),Lmin(me,l,ke)/l,Lmin(mp,l,kp)))
    lc=hbar/(me*c)
    k=k_of(me,l,lc); T=13.8e9*3.156e7
    print("   memory = the electron's own length %.2e m: k = %.1e kg2 m2/s3, %.1e of the limit; in 13.8 billion years %.1e eV"%(lc,k,k/ke,3*k/me*T/eV))
    k=k_of(me,l,10*l)
    print("   memory = 10 flashes: energy picked up %.1e J/s"%(3*k/me))
