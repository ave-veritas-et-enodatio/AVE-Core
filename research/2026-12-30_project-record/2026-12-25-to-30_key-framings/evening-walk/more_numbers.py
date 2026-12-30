# The numbers told to Grant between 20:08 and 20:23 (Pacific) on December 26, 2026, worked again from constants.
from math import *
import numpy as np
c=299792458.;hb=1.054571817e-34;h=2*pi*hb;e=1.602176634e-19;me=9.1093837e-31;eps0=8.8541878128e-12;a=1/137.036
mHe=6.6464731e-27
d=3.5e-29; beat=hb*c/d; mc2=me*c*c
print('--- 20:09 electron bubble in liquid helium: box energy h^2/(8 m R^2) against surface tension 3.6e-4 N/m')
sig=3.6e-4; R=(h*h/(8*me)*2/(8*pi*sig))**.25
print('    radius',R*1e9,'nm')
print('--- 20:08 strain in the skin: how hard may a wall pull along itself?')
bound=1.2e-78*hb*c/d**3
print('    bound of section 9WB, 1.2e-78 hbar c/s^3 =',bound,'N/m (water 0.07)')
rhoL=5.3e-10; A=5.306/2*d*d   # wall area for each voxel of Kelvin's foam, shared by two
print('    a skin with only dark energy:',rhoL*d**3/A,'N/m')
print('    a skin that holds 10,200 J a voxel:',10200/A,'N/m; over the bound by',10200/A/bound)
print('--- 20:14 golden ratio: ring of five equal hops')
for sgn in (1,-1):
    H=np.zeros((5,5))
    for i in range(5): H[i,(i+1)%5]=H[(i+1)%5,i]=1
    H[0,4]*=sgn;H[4,0]*=sgn
    print('    sign',sgn,np.round(np.linalg.eigvalsh(H),4))
print('--- 20:18 / 20:21 photon that goes around twice')
lam=h/(me*c); Rl=lam/(4*pi)
print('    wave',lam,'m; two trips of 2 pi R = one wave: R =',Rl,'m; turning = R p / hbar =',Rl*me*c/hb)
Ec=me*me*c**3/(e*hb)
for name,V in (('ring as thick as its radius, 2 pi^2 R^3',2*pi**2*Rl**3),('ball of that radius (tighter than a wave can be)',4/3*pi*Rl**3)):
    E=sqrt(mc2/V/eps0); one=2*a/(45*4*pi)*(E/Ec)**2
    print('   ',name,': field',E,'V/m; light slows by',4*one,'(across the field) to',7*4*one,'(head-on); too weak by',1/(28*one),'to',1/(4*one),'; field over AVE yield 1.13e17:',E/1.13e17)
print('--- 20:23 one charge held on one voxel')
U=e*e/(8*pi*eps0*d); print('    field energy outside one voxel width',U,'J =',U/mc2,'electron weights =',U/beat,'beats')
print('    in standard physics, smeared: 3a/(2pi) ln(length/width) =',3*a/(2*pi)*log(hb/(me*c)/d),'of one weight')
print('--- 20:01 gravity energy to all in view, in units of m c^2, with 2GM/(c^2 R)=1: G M m/R =',.5,' from the middle of an even ball',.75)
