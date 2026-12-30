# Can a lossless solid that creeps carry the turning Earth, and does the electron's row of waves outlive its swaps?
# Hand check, by script. Planck's constant is an input. Nobody else has checked it.
import numpy as np
hb=1.054571817e-34; h=2*np.pi*hb; c=299792458.; G=6.67430e-11; eV=1.602176634e-19
lP=np.sqrt(hb*G/c**3)
yr=3.156e7; age=4.54e9*yr
d=3.5e-29; beatE=hb*c/d; beatT=d/c
print("one beat at 3.5e-29 m: %.0f J, %.2e s"%(beatE,beatT))
# 1. the Earth's slow whirl
J=5.86e33; R=6.371e6
v=2*G*J/(c*c*R*R); rate=3*v/R
print("voxels' drift at the equator %.2e m/s; sliding rate %.2e /s; slid in 4.54e9 y: %.0f spacings; one spacing per %.0f y = %.1e beats"%(v,rate,rate*age,1/rate/yr,1/rate/beatT))
# 2. the pattern itself is carried along: a solid stores the push until it slips
stiff=hb*c/d**4; eta=4e7
print("stiffness of one beat a voxel %.1e Pa; lasting push the Earth's turn allows %.1e Pa; it may bend by %.0e before it slips; reached after %.0e s"%(stiff,eta*rate,eta*rate/stiff,eta*rate/stiff/rate))
nv=1/d**3
print("loss allowed for each swap: %.0e of a beat"%(eta*rate**2/(nv*rate*beatE)))
# 3. voxels stream through a pattern that stays put
Gam=2*np.pi*R*v
m1=h/Gam
print("round the equator the drift adds up to %.1f m2/s; one whole step h/m is as large at %.0f eV a voxel"%(Gam,m1*c*c/eV))
rho=m1/d**3
L=rho*v*R**4*8*np.pi/3
print("at that weight the stream would hold %.0e times the Earth's own spin (one Earth radius of it)"%(L/J))
for lo in (4.7e4,3e5): print("share of the drift that light and matter must be carried by: all but 1 in %.0e"%lo)
# 4. swaps against the electron's own size and time
me=0.51099895e6*eV; lc=hb*c/me; tc=hb/me
N=(lc/d)**3
print("voxels in an electron's size cubed %.1e; swaps there in one of its own beats %.1e"%(N,N*rate*tc))
rs=2*G*10*1.989e30/c**2
print("ten suns: edge %.1f km; one spacing per %.1e s = %.1e beats"%(rs/1e3,1/(1.5*c/rs),1/(1.5*c/rs)/beatT))
# 5. how long may the pattern hold (N beats) if the slip is lossless
print("\ncaps on how long the pattern may hold, in beats, if bending is matched:")
print("%9s %12s %14s %14s %14s"%("size m","3.7 PeV","slip by hops","spring g=1","spring g=50"))
for s in (3.5e-29,1e-30,1e-31,2e-32,1e-32,1e-33,lP):
    f=16*np.pi*(lP/s)**2
    nPeV=(hb*c/s)/(3.7e15*eV)
    nl=1/(0.5*f); n1=np.sqrt(1/f); n50=np.sqrt(1/(50*f))
    print("%9.2e %12.1e %14.1e %14.1e %14.1e"%(s,nPeV,nl,n1,n50))
print("light's own noise: C 0.119 to 0.443 ->share %.2e to %.2e at 3.5e-29 m"%tuple(16*np.pi*C*(lP/d)**2 for C in (0.119,0.443)))
