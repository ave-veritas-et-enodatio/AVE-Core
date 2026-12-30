# If the vacuum runs into a black hole, where would the walls between voxels let go?
# A voxel that runs in feels only the stretch between its two sides: neighbors part at s*dv/dr, with v = c*sqrt(rs/r).
# Walls let go, by size, where neighbors part by about one voxel a beat: (s/2)*sqrt(rs/r^3) = 1.
import math
hbar=1.054571817e-34; c=2.99792458e8; G=6.6743e-11; Ms=1.98841e30
lP=math.sqrt(hbar*G/c**3)
for M in (10,4.3e6):
    rs=2*G*M*Ms/c**2
    for name,s in (('widest voxel',3.5e-29),('1e-31 m',1e-31),('Planck length',lP)):
        r=(rs*s*s/4)**(1/3)
        edge=(s/2)*math.sqrt(rs/rs**3)
        print('%.3g suns, edge at %.3g m, %s: walls let go %.1e m from the center; at the edge a voxel stretches by %.1e of itself a beat'%(M,rs,name,r,edge))
# time left from there to the center for something that falls from rest far away: t = (2/3) r^1.5/(c sqrt(rs))
rs=2*G*10*Ms/c**2
print('ten suns: from edge to center %.1e s'%((2/3)*rs/c))

# The other flow: voxels keep their size (a drain). Standard gravity cut into slices whose volume doesn't change
# (maximal slicing): the slices stop at r = 1.5 GM/c^2 and pile up there in a throat.
print()
m=G*10*Ms/c**2                       # ten suns, in meters
C=3*math.sqrt(3)/4*m**2
print('drain: flow at the edge C/r^2 = %.4f of c'%(C/(2*m)**2))
print('drain: throat at %.2f of the edge radius, it lengthens by %.3f light seconds a second'%(1.5*m/(2*m),C/(1.5*m)**2))
stretch=2*C/(1.5*m)**3*c             # largest stretch rate on the throat, 1/s
for name,s in (('widest voxel',3.5e-29),('Planck length',lP)):
    print('drain: on the throat a voxel is stretched by %.1e of itself a beat (%s)'%(stretch*s/c,name))
# check that the throat is where the slice's shape function has its double root: 1-2m/r+C^2/r^4 = 0 at r = 1.5 m
r=1.5*m; print('shape function at the throat %.1e'%(1-2*m/r+C**2/r**4))
