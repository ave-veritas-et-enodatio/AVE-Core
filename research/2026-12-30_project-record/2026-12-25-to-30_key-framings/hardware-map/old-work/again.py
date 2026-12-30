# The check's second reading of the frozen star: its numbers worked again by hand (paper sums only)
import math
G=6.67430e-11; c=2.99792458e8; hbar=1.054571817e-34; Msun=1.98847e30; yr=3.15576e7
def R(m): return 2*G*m*Msun/c**2
for m in (10,67.9,4.3e6):
    r=R(m); print(f"{m:>9} suns: edge {r:.3e} m, r/c {r/c:.3e} s")
r=R(67.9)
print("light's way out of a frozen star, 2R/(c eps):", f"eps=1e-22 {2*r/c/1e-22/yr:.2e} yr; eps=1e-11 {2*r/c/1e-11/yr:.2e} yr")
print("lean short of one that still holds a wave 13.8e9 yr:", f"{r/c/(13.8e9*yr):.2e}", " eps=2(1-v):", f"{2*r/c/(13.8e9*yr):.2e}")
s=1e-31
def pace(w): return 1.5*(w*s/c)**(2/3)
for n,w in (("250 Hz",2*math.pi*250),("visible 5e14 Hz",2*math.pi*5e14),("proton at rest",1.67262192e-27*c*c/hbar),("electron at rest",9.1093837e-31*c*c/hbar)):
    p=pace(w); t=r/c/p
    k3=0.2*(r/c)*(w*s/c)**(-4/3)
    print(f"{n:18} pace/c {p:.2e}  one row, 67.9 suns {t/86400:.3g} days = {t/yr:.3g} yr; 10 suns {R(10)/c/p/86400:.3g} days; needs 1-v under {p:.1e}; three directions (the check's K4) {k3/yr:.2e} yr")
# exact check of the row's law at lean 1: w = 2 sin(k/2) - sin k = k^3/8
for k in (1e-2,1e-1):
    print("k",k,"w",2*math.sin(k/2)-math.sin(k),"k^3/8",k**3/8, "pace",math.cos(k/2)-math.cos(k),"3k^2/8",3*k*k/8)
# matter of the frozen star
rho=lambda x: c**4/(8*math.pi*G*x*x)
print("pull along the radius at the surface:", f"{rho(r):.2e} Pa; mass inside in suns {c*c*r/(2*G)/Msun:.2f}")
# delay on rows with Einstein's steep lean: e-folds from the hole's size down to four parts
print("e-folds", math.log(r/(4*s)), " delay 2 r/c * ln:", 2*r/c*math.log(r/(4*s)))
# Gravity Probe B: way round (geodetic) at 642 km
GM=3.986004418e14; a=6.371e6+6.42e5
om=1.5*GM**1.5/(c*c*a**2.5)
print("going round the Earth turns a gyroscope by", om*yr*180/math.pi*3600*1000, "mas a year")
# What "small" means for a mirror one part out: the edge moves out over it once a wave brings E = c^4 s^2/(8 G R)
h=2*math.pi*hbar; eV=1.602176634e-19
for m,s in ((67.9,1e-31),(67.9,3.5e-29),(9.62,3.5e-29),(4.3e6,1e-31),(4.3e6,3.5e-29)):
    E=c**4*s*s/(8*G*R(m)); print(f"{m:>9} suns, parts {s:.1e} m: small means under {E:.2e} J = {E/eV:.2e} eV; a photon of 550 nm has {h*c/550e-9/E:.2e} times that")
# READ BY NOBODY: the oldest light that falls in while such a wave is on its way (0.2 s at 67.9 suns)
u=4*5.670374419e-8*2.7255**4/c; rg=R(67.9)/2; P=c*u*27*math.pi*rg*rg
E=c**4*1e-62/(8*G*R(67.9)); print(f"oldest light into 67.9 suns: {P:.2e} W, {0.2*P:.2e} J in 0.2 s, {0.2*P/E:.1e} times what the mirror can stand")
