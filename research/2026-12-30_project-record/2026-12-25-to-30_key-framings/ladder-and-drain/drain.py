#!/usr/bin/env python3
"""The one rule for handing voxels along (gravity thread, 26 December 00:42Z): simple numbers again.
The rule: as many voxels go out of a place as come in, and beats add to nought round any loop.
In standard words the flow keeps volume (maximal slicing). G, c, hbar and masses are inputs."""
from math import pi,sqrt
G=6.67430e-11;c=2.99792458e8;Ms=1.98847e30;hbar=1.054571817e-34
# lasting flow into a hole: radial speed by own clocks C/r^2, room factor 1-2/r+C^2/r^4 (m=1)
f=lambda r,C:1-2/r+C*C/r**4
# the choke: smallest C for which f no longer reaches nought -> double root
rc=1.5; C=sqrt(rc**3*(2-rc)); print(f"choke at {rc} m = {rc/2} of the edge; strength {C:.4f} = 3 sqrt3/4 = {3*sqrt(3)/4:.4f}")
print(f"   just under it the root is there, just over it is gone: {f(1.5,C*0.9999):+.1e} {f(1.5,C*1.0001):+.1e}")
print(f"voxels cross the edge at {C/4:.3f} c")
t=(8-rc**3)/3/C
for name,M in (("ten suns",10*Ms),("our galaxy's hole, 4.30e6 suns",4.30e6*Ms)):
    T=G*M/c**3
    print(f"{name}: from the edge to the choke {t:.3f} GM/c^3 = {t*T:.3g} s by a voxel's own clock; edge {2*G*M/c**2/1e3:.4g} km;"
          f" takes in {4*pi*C*(G*M/c**2)**2*c:.3g} m^3 a second")
print(f"room grows by {4*pi*C/(4*pi*rc**2):.3f} light seconds of length a second at the choke")
e=3*sqrt(6)/4   # taken from the note; the rate itself is not worked here
print(f"what is left of the difference falls by e in {e:.3f} GM/c^3 = {e*G*10*Ms/c**3*1e6:.1f} microseconds for ten suns")
# a shell from rest far away: distance times inward momentum at the edge, Mc units: strength = R * P
print("\nThe whirl round the turning Earth")
J=5.861e33; R=6.378137e6
v=2*G*J/(c*c*R*R); print(f"  at the equator {v:.3e} m/s; missed beats once round if voxels stood still: {2*pi*R*v/c**2:.2e} s = {2*pi*R*v/c**2*c/3.5e-29:.1e} beats")
m=G*5.972e24/c**2; R=6.371e6
print(f"An Earth gathered from twice as far out draws in {2*pi*m*3*R*R:.2e} m^3 = {2*pi*m*3*R*R/1e9:.0f} cubic kilometers")
print(f"u at the ground {m/R:.2e}; at 370 km/s voxels go along at {3.5*m/R*3.7e5*1e3:.2f} mm/s beside and {4*m/R*3.7e5*1e3:.2f} before and behind")
