# how much energy fits one voxel (proper distance) outside a hole's edge before the edge lies outside it
from math import *
G=6.6743e-11;c=299792458.;hb=1.054571817e-34;Ms=1.98847e30;eV=1.602176634e-19
def room(s,M): rs=2*G*M*Ms/c**2; return s*s*c**4/(8*G*rs)
for M in(9.62,67.9,4.3e6,6.5e9):
    rs=2*G*M*Ms/c**2
    print(M,'suns, rs %.3g m, unit 2rs/c %.3g s'%(rs,2*rs/c))
    for s in(3.5e-29,1e-31,1.616e-35):
        E=room(s,M); f=250. if M<1e3 else 2.3e11
        print('   s=%.3g room %.3g eV = %.3g quanta of %.3g Hz'%(s,E/eV,E/(2*pi*hb*f),f))
# where a real ring-down has room: energy E=x M c^2 -> distance l=2 rs sqrt(x)
for x in(1e-2,1e-3,1e-4): print('share',x,'needs proper distance',2*sqrt(x),'rs')
# time until an exponentially dying ring-down fits
M=67.9;rs=2*G*M*Ms/c**2
E0=1e-3*M*Ms*c*c; tau=4.1e-3*M/68
for s in(3.5e-29,1e-31): print('s',s,'ring-down of 1e-3 M fits after',tau/2*log(E0/room(s,M)),'s ; first return after',2*(2*rs/c)/2*2*log(rs*2/s)/2*1.0,'s approx (4GM/c^3 * ln * ...)')
# delay: 2*int dr/(1-rs/r) from light ring to l: ~ 2*rs/c*ln((l_ring_proper^2/(4rs))/(s^2/(4rs)))
for s in(3.5e-29,1e-31,1.616e-35): print('delay about %.3f s'%(2*rs/c*2*log(2*rs*sqrt(.5)/s)))
