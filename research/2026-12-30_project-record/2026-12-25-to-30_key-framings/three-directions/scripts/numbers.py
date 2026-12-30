import math
# how flat: equal blocks in a closed round space of radius R, side a
q0=2*math.pi/math.acos(1/3); print("corners round a wall that fill flat space with equal blocks: %.4f, neighbors %.3f, corners a voxel %.3f"%(q0,12/(6-q0),12/(6-q0)/2-1))
c=299792458.0; H=67.66e3/3.0856775814913673e22; RH=c/H
for Ok in (0.0023+0.0011,):
    R=RH/math.sqrt(Ok); print("Omega_K at most %.4f: radius of curvature at least %.2e m"%(Ok,R))
for a in (1e-31,3.5e-29):
    x=a/R
    # exact small-x: cos theta = cos x/(1+2 cos x) -> d theta = x^2/(18 sin theta0)
    dth=x*x/(18*math.sqrt(8)/3); dq=q0*q0/(2*math.pi)*dth
    print("side %.1e m: (side/radius)^2 = %.1e, the average may be off by at most %.1e = %.0f digits"%(a,x*x,dq,-math.log10(dq/q0)))
L=1.1e-52; print("dark energy's level in the same units (level x side^2): %.1e"%(L*1e-62))
# closed foams
for q,name in ((5,"all walls five-sided"),):
    N3=600; N0=120; print(name,"closes after",N0,"voxels, volume of the round space in voxels")
# voxels and beats in the seen universe
R0=4.4e26; V=4/3*math.pi*R0**3; n=V/1e-93; beats=4.35e17/(1e-31/c); print("voxels %.1e, beats since the beginning %.1e, product %.1e"%(n,beats,n*beats))
# extra direction open to light: E = hbar c/R > 4.16 TeV
hb=1.054571817e-34; eV=1.602176634e-19; print("radius under %.1e m"%(hb*c/(4.16e12*eV)))
# light's noise, unit
u=0.501861; print("unit of the dice's noise: %.0f J at 1e-31 m"%(u*1e6))
for n_,v in (("flat (Kelvin)",7.10),):
    print(n_,v*u)
