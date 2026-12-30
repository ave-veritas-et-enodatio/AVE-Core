# Quick check of the numbers around a boundary flow that would pay for new voxels.
# Standard constants and the standard expansion picture only. No voxel model in here.
from math import pi, sqrt
c=2.99792458e8; G=6.67430e-11; Msun=1.98841e30; Mpc=3.0856776e22; Gly=9.4607e24; yr=3.15576e7
H0=67.66e3/Mpc; OL=0.6889; Om=0.3111; sig=5.670374e-8; T=2.7255
rc=3*H0**2/(8*pi*G)*c**2; rL=OL*rc
print(f"critical density {rc:.3g} J/m3, dark energy {rL:.3g} J/m3")
PG=c**5/G; print(f"c^5/G = {PG:.3g} W")
def need(R,rho): V=4/3*pi*R**3; return 3*H0*V*rho
RH=c/H0
# event horizon today (proper distance), simple integral over a from 1 to infinity
def E(a): return sqrt(Om/a**3+OL+9.2e-5/a**4)
def integ(f,a,b,n=200000):
    h=(b-a)/n; return h*(0.5*f(a)+0.5*f(b)+sum(f(a+i*h) for i in range(1,n)))
Re=RH*integ(lambda u:1/E(1/u),1e-9,1.0,20000)            # a=1/u, da/(a^2 E)=du/E
Rp=RH*integ(lambda a:1/(a*a*E(a)) ,1e-5,1.0,400000)       # particle horizon, coarse near 0
for n,R in (("where space recedes at light's speed",RH),("event horizon",Re),("farthest light in view",46.1*Gly)):
    P=need(R,rL); print(f"{n:38s} R={R/Gly:5.1f} Gly  dark energy needs {P:.3g} W = {P/PG:.3g} c^5/G ; noise needs {need(R,10200/(3.5e-29)**3):.3g} W = {need(R,10200/(3.5e-29)**3)/PG:.3g}")
print("1.5 x share of dark energy =",1.5*OL)
print(f"work of the pull at the edge, p x area x c = {rL*4*pi*RH**2*c:.4g} W (same as above: {need(RH,rL):.4g})")
F=rL*c; Fcmb=sig*T**4; ucmb=4*Fcmb/c
print(f"flow through the edge {F:.3g} W/m2 ; oldest light {Fcmb:.3g} W/m2, ratio {F/Fcmb:.3g}; density of oldest light {ucmb:.3g} J/m3, dark energy / it {rL/ucmb:.3g}")
print(f"radiation's share of all energy today (photons+light neutrinos if massless) {1.68*ucmb/rc:.2g}")
V=4/3*pi*RH**3
for nm,path in (("straight in, R/4",0.25),("from any point of the edge, 6R/5",1.2)):
    print(f"under way {nm}: {need(RH,rL)*path*RH/c/(rL*V):.2f} times the dark energy inside")
# black holes
for nm,d in (("stellar, 5e7 Msun/Mpc3",5e7),("supermassive, 4e5 Msun/Mpc3",4e5),("Fukugita-Peebles stellar 7e-5 of critical",7e-5*rc/c**2*Mpc**3/Msun)):
    rho=d*Msun*c**2/Mpc**3; print(f"{nm}: share {rho/rc:.2g}; emptied, pays {rho/(3*H0*rL)/yr:.3g} yr of growth; if built up over 1e10 yr, inflow is short by {3*H0*rL/(rho/(1e10*yr)):.3g}")
# Hawking light of a 10 Msun hole
hb=1.054571817e-34; M=10*Msun; print(f"Hawking power of a 10-sun hole {hb*c**6/(15360*pi*G**2*M**2):.2g} W")
v=(3.5e-29)**3; print(f"room per voxel: {rL*v:.3g} J; noise 10,200 J is {10200/(rL*v):.3g} times that; one new voxel for each old one in {1/(3*H0)/yr/1e9:.2f} billion years")
print(f"new voxels per second out to there: {3*H0*V/v:.3g}")
