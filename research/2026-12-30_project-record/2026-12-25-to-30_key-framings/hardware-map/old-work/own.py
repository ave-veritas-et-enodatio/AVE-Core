# Own numbers for the check's points V3 and V4 (plain arithmetic, nothing stepped in time)
import math
G=6.67430e-11; c=2.99792458e8; Ms=1.98847e30; hb=1.054571817e-34
print('V3: energy that moves the edge out over a mirror one part out')
for M in (9.62,65.,67.9):
    rs=2*G*M*Ms/c**2
    for a in (3.5e-29,1e-31,1.616e-35):
        dr=a*a/(4*rs)                 # radius gained by a true length a at the edge
        E=dr*c**4/(2*G)
        print('  %5.2f suns, parts %.2e m: %.2e J = %.2e eV'%(M,a,E,E/1.602177e-19))
M=67.9; rs=2*G*M*Ms/c**2
for E in (1e46,1e47):
    print('  a wave of %.0e J moves the edge out by %.0f m'%(E, 2*G*E/c**4))
print('  merger wave over what fits: %.1e to %.1e'%(1e46/((1e-31)**2/(4*rs)*c**4/(2*G)),1e47/((1e-31)**2/(4*rs)*c**4/(2*G))))
print('V4: a state of rest, no lean: alpha_1 = -4(1+gamma): slowing alone -4, slowing and stretching -8')
lim=4.1e-5   # largest size inside the 95 percent band of 1209.4503: -0.4 -3.1 +3.7 (in 1e-5)
print('  over the limit by', 4/3.5e-5, 8/3.5e-5)
print('  Gravity Probe B: 37.2 +- 7.2 against none:', 37.2/7.2, 'sigma')
R=6.371e6; Me=5.972e24; U=G*Me/(R*c*c)
v=370e3
print('  lean at the ground, one way against the other, for the Earth under way: 4U v/c =', 4*U*v/c)
J=0.3307*Me*R*R*7.2921e-5
print('  for its turning, at the equator: 2GJ/(c^3 r^2) =', 2*G*J/(c**3*R**2), ' both ways', 4*G*J/(c**3*R**2))
print('Delay in a hole of 67.9 suns, small wave on rows in rings (parts 1e-31, 3.5e-29 m), 250 Hz')
for a in (1e-31,3.5e-29):
    w=2*math.pi*250
    # pace falls as N=sqrt(1-rs/r); turning where 2 N c/a = w
    N=w*a/(2*c); dr=N*N*rs
    t=2*rs/c*math.log((3*rs-rs)/dr)   # there and back from three radii, slow part only
    print('  parts %.1e m: turning at N=%.2e, true distance %.2f parts, about %.2f s'%(a,N,2*rs*N/a,t))
