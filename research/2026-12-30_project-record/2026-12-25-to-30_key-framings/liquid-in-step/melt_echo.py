"""What does a wave do when it meets a melt whose bonds keep swapping partners?
By hand, checked by nobody. Textbook parts: Maxwell's liquid (a sideways shake in a liquid), a conductor's
skin (light where the store across a wall leaks away), and the slow clock near a black hole's edge.

A bond holds for a time tau on average. The stiffness against a sideways shake is then
   G*(w) = G * i w tau / (1 + i w tau)
Solid and melt are alike otherwise (same density, or same coil), so the ratio of impedances is z = sqrt(G*/G).
For light with a leaking wall store: eps*(w) = eps (1 + 1/(i w tau)), and Z = sqrt(mu/eps*) = Z0 * z, the same z.
"""
import numpy as np
def z(x): return np.sqrt(1j*x/(1+1j*x))
def echo(x):                       # thick melt
    zz=z(x); return abs((zz-1)/(zz+1))**2
print("thick melt, bonds that hold for tau. w tau, echo in percent of the power, slow-wave formula 1-2.83 sqrt(w tau)")
for x in [1e-12,1e-6,1e-4,1e-3,1e-2,0.1,0.3,1,1.5,2,3,4.2,5,10,30]:
    print(f"{x:9.3g} {100*echo(x):10.5f} {100*(1-2*np.sqrt(2*x)) if x<0.1 else float('nan'):10.5f}")
from math import pi
# where is the echo 0.35 percent
lo,hi=0.1,100
for _ in range(200):
    m=(lo*hi)**.5
    if echo(m)>0.0035: lo=m
    else: hi=m
print("echo falls to 0.35 percent at w tau =",round(lo,3))
# slab of thickness L (in units of c tau) between two solids: echo, passed, absorbed
def slab(x,L):
    zz=z(x)             # impedance of the melt in units of the solid's
    # wave number in the melt: k = w/c / z  for a stiffness G*: c*=c z ; for light eps*: k = w sqrt(mu eps*) = (w/c)/z
    k=x/zz              # times 1/(c tau)
    # transfer matrix for a layer
    d=k*L
    A=np.cos(d); B=1j*zz*np.sin(d); C=1j*np.sin(d)/zz; D=A
    den=A+B+C+D
    r=(A+B-C-D)/den; t=2/den
    return abs(r)**2,abs(t)**2,1-abs(r)**2-abs(t)**2
print("\nslab between two solids: L in c tau, w tau -> echo, passes, soaked up (percent)")
for L in [0.1,1,2,10]:
    for x in [1e-6,1e-3,0.1,1,3,10]:
        r,t,a=slab(x,L); print(f"L={L:5.1f} wtau={x:8.3g}  echo {100*r:9.4f}  passes {100*t:9.4f}  soaked up {100*a:9.4f}")
# slow limit for a slab: a sheet of 377 ohm per square times (c tau/L)
print("\nslow limit: a layer as thick as light goes in one bond time is a sheet of 377 ohm a square")
for L in [0.1,1,2,10]:
    rs=1/L; r=-1/(2*rs+1); t=2*rs/(2*rs+1)
    print(L, "echo",round(100*r*r,3),"passes",round(100*t*t,3),"soaked up",round(100*(1-r*r-t*t),3))
# black hole: frequency as the voxels at the edge see it
G=6.67430e-11;c=2.99792458e8;Ms=1.98847e30
print("\nat the edge: own frequency of a wave at distance s above the edge (hovering): w_far * 2 rs/s for s << rs")
for M,f,name in [(10,1200,"ten suns, slowest gravity wave that gets in"),(10,800,"ten suns, slowest light"),(62,250,"62 suns, a merger's ring"),(4.3e6,1200*10/4.3e6,"4.3 million suns, slowest gravity wave")]:
    rs=2*G*M*Ms/c**2
    x=2*pi*f*2*rs/c
    print(f"{name:45s} rs={rs/1e3:10.4g} km  w s/c at any height s: {x:6.3f}  -> one beat a bond, one voxel up: echo {100*echo(x):.3f} percent")
# a skin of R (in units of 377 ohm a square) with an open circuit behind it: echo of slow waves
print("\nskin with an open circuit behind it (walls gone): R/377 ohm a square -> echo in percent")
for R in [0.5,0.8,0.888,1.0,1.126,1.25,2.0]:
    print(R, round(100*((R-1)/(R+1))**2,3))
# hold time that grows with the height above the edge, c tau = a s: echo for the slowest gravity wave (w s/c = 1.486) and the slowest light (0.990)
print("\nstep that holds for a times as long as light takes to the edge: a -> echo gravity, light (percent)")
for a in [1,2,2.8,4.2,2*pi]:
    print(round(a,2), round(100*echo(1.486*a),3), round(100*echo(0.990*a),3))
