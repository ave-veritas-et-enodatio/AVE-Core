"""Boundary view (Grant, 10:34 Pacific, Dec 25): what a closed surface shows of an electron, and how far an
electron is from a black hole of its own weight. Paper arithmetic only. hbar, c, G, e and the mass are inputs."""
from math import pi, sqrt, log10
c=2.99792458e8; h=6.62607015e-34; hb=h/2/pi; G=6.67430e-11; e=1.602176634e-19; me=9.1093837e-31
eps0=8.8541878128e-12; ke=1/(4*pi*eps0); MeV=1e6*e; alpha=ke*e*e/hb/c
half_rs=G*me/c**2                      # half the Schwarzschild radius
a=(hb/2)/(me*c)                        # spin over mass, as a length
rq=sqrt(G*ke)*e/c**2                   # charge, as a length
print("weight as a length  G m/c^2  = %.3e m"%half_rs)
print("spin as a length    J/(m c)  = %.3e m, %.2e times the weight's"%(a,a/half_rs))
print("charge as a length           = %.3e m, %.2e times the weight's"%(rq,rq/half_rs))
print("a hole needs a^2 + rq^2 <= (G m/c^2)^2; here the left side is %.1e times the right"%((a*a+rq*rq)/half_rs**2))
lC=hb/(me*c)
for r,n in ((lC,"one electron length (3.86e-13 m)"),(1e-10,"an atom's size, 1e-10 m")):
    U=ke*e*e/(2*r); print("electric field energy outside %s: %.3e MeV, %.3f percent of 0.511 MeV"%(n,U/MeV,100*U/(me*c*c)))
print("alpha/2 = %.4f percent"%(100*alpha/2))
# three equal arrows that add to nothing
import cmath
for n in (2,3,4):
    print(n,"equal arrows evenly spaced add to",abs(sum(cmath.exp(2j*pi*k/n) for k in range(n)))<1e-12)
# three equal arrows can only sum to zero at 120 degrees: scan
import itertools
bad=[]
for A in range(1,360):
    for B in range(1,360):
        s=1+cmath.exp(1j*pi*A/180)+cmath.exp(1j*pi*B/180)
        if abs(s)<1e-9: bad.append((A,B))
print("three equal arrows sum to zero only at",bad)
# a foam cell (Kelvin's truncated octahedron) against a ball of the same volume
# truncated octahedron edge 1: V = 8*sqrt(2); distances from the center: hexagon face sqrt(6)/2, square face sqrt(2), corner sqrt(10)/2
V=8*sqrt(2); R=(3*V/4/pi)**(1/3)
print("Kelvin cell: ball of the same volume has R=%.3f edges; near face %.3f, far face %.3f, corner %.3f -> from %.0f%% to %.0f%% of R"%(R,sqrt(6)/2,sqrt(2),sqrt(10)/2,100*sqrt(6)/2/R,100*sqrt(10)/2/R))
# more room inside than the surface says (Feynman's excess radius G M / 3 c^2)
Me=5.9722e24
print("Earth: %.2f mm of extra radius"%(1e3*G*Me/(3*c*c)))
# how many extra voxels an electron's weight would be, if the extra room is voxels
for d,n in ((3.5e-29,"widest voxel with four ports"),(1.616e-35,"Planck length")):
    R=lC; point=2*pi*half_rs*R*R; spread=0.8*pi*half_rs*R*R; ball=4/3*pi*R**3
    print("%s: %.1e to %.1e extra voxels inside one electron length, out of %.1e"%(n,spread/d**3,point/d**3,ball/d**3))
# roundness: the bound on the electron's dipole, 4.1e-30 e cm at 90 percent
off=4.1e-30*1e-2; print("charge off center by less than %.1e m: 1/%.0f of the widest voxel, %.0f Planck lengths"%(off,3.5e-29/off,off/1.616e-35))
