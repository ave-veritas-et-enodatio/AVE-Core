"""The simple numbers of the vacuum full of rings (9PL), worked again from the foam's shape. Not a copy of the author's scripts."""
import numpy as np, math
from scipy.optimize import brentq
hbar=1.054571817e-34; c=299792458; e=1.602176634e-19; eps0=8.8541878128e-12; mu0=1/(eps0*c*c)
alpha=e*e/(4*math.pi*eps0*hbar*c)
d=3.5e-29
unit=hbar*c/d; hop=unit/2
print("unit %.1f J, hop %.1f J"%(unit,hop))
# Kelvin's foam, cube side 1: edge sqrt2/4, 8 hexagons at sqrt3/2, 6 squares at 1
s=math.sqrt(2)/4; hexA=1.5*math.sqrt(3)*s*s; sqA=s*s; h6=math.sqrt(3)/2; h4=1.0
mean=(8*h6+6*h4)/14
tri=0.5*1*math.sqrt(3/4-1/4)
print("mean gap %.4f of the cube, areas %.4f %.4f, triangle round a seam %.4f, triangle/edge %.4f"%(mean,hexA,sqA,tri,tri/s))
# strong push at the voxel's level
def a3(E): # GeV, one loop, all six quarks
    a=1/0.118; mt=172.; mz=91.19
    a+= (23/3)/(2*math.pi)*math.log(mt/mz)
    return a+7/(2*math.pi)*math.log(E/mt)
for name,E in (("one unit",unit),("one hop",hop)):
    EG=E/e/1e9
    A=a3(EG)
    side=d/mean
    L=mu0*tri/s*side             # seam as a coil
    ring=(hbar/e)**2/L/hop      # hops, light's own
    strand=ring*2*alpha*A       # strong push in place of 1/137, half of it a strand's own share
    wrong=3.5*strand
    C6=eps0*hexA/h6*side; C4=eps0*sqA/h4*side
    q6=e*e/(2*C6)/hop/(alpha*A)*15/8; q4=e*e/(2*C4)/hop/(alpha*A)*15/8
    K=wrong/2
    halves=1.5
    print(name,"%.3g GeV, 1/strong %.1f, wrong ring %.1f hops, line %.2f and %.2f hops"%(EG,A,wrong,q6,q4))
    rings=12*K*hop; lines=(4*q6+3*q4)/2*hop; hv=7*halves/2*hop
    print("   a voxel: rings give %.0f J, lines take %.0f J, halves take %.0f J, less stored %.0f J"%(rings,lines,hv,rings-lines-hv))
    # tipping
    e6,e4=q6+halves,q4+halves
    def f(x):
        k=x*K
        # Kelvin: every seam joins 2 hexagons and 1 square
        dark=-12*k*k/(2*e6+e4)
        liq=-12*k+(4*e6+3*e4)/2-(4*(e6/2)**2/(2*6*k)+3*(e4/2)**2/(2*4*k))
        return dark-liq
    x=brentq(f,0.03,0.5)
    print("   ring current over the tipping point %.1f times"%(1/x))
    bare=sum(n*(0.5-(q+2*0.75)/(4*K*m))*1.5 for n,m,q in ((4,6,q6),(3,4,q4)))
    print("   bare lines lie lower by %.2f hops, %.0f J; hold needed more %.3f hop = %.1f in 100"%(bare,bare*hop,bare/12,100*bare/12/K))
    print("   an untied pair stops 4 or 6 rings: %.0f to %.0f J"%(2*K*4*hop/2,2*K*6*hop/2))
# leash
for g in (1.5,1.4515):
    print("leash with the best ring at %.4f: %.1f J a voxel, %.2g N"%(g,(1-1.401484/g)*unit,(1-1.401484/g)*unit/d))
# half unit on a voxel, two halves
print("half a unit on a voxel %.0f J, two halves that cancel save %.0f J"%(0.75*hop,1.5*hop))
# the electron's step
P=unit/ (8*0.25/h6+2)*mean
print("a pair, from light's speed: %.1f J; price 14 of them %.1f J; two halves saved in steps %.2f"%(P,14*P,1.5*hop/P))
