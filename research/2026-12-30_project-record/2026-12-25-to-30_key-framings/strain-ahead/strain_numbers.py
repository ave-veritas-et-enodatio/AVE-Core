# The strain ahead of an electron (test 6): the simple numbers worked again, on an even net of cubes only.
# It has no foam in it. The spread from voxel to voxel on uneven foam (0.0019 to 0.0101 beats) is taken from the thread's note.
import math
hb=1.054571817e-34; c=299792458.0; e=1.602176634e-19; me=9.1093837e-31; al=1/137.035999
s=3.5e-29; beat=hb*c/s; w=me*c*c; lP=1.616255e-35
# the net's answer to one count: G(0) for capacitors eps0*s in every wall, by a midpoint sum that is carried on to an endless net
def G(n):
    cs=[2-2*math.cos(2*math.pi*(i+0.5)/n) for i in range(n)]
    h=n//2; half=cs[:h]; t=0.0
    for i,a in enumerate(half):
        for j in range(i,h):
            b=a+half[j]; m=1 if j==i else 2
            t+=m*sum(1/(b+z) for z in half)
    return 8*t/n**3
g1,g2=G(48),G(96); G0=2*g2-g1; G1=G0-1/6
print(f"G(0) {G0:.5f} (known 0.25273), next voxel's voltage {G1/G0:.3f} of the count's own")
E=2*math.pi*al*G0; own=6*0.5/36/(0.5*G0)
print(f"field of one count {E:.4f} beats = {E*beat:.1f} J = {E*beat/w:.2e} electron weights; share in its own six walls {own:.2f}; outside them {E*beat*(1-own):.1f} J")
print(f"outside a ball of one voxel's width as radius {al/2*beat:.1f} J = {al/2*beat/w:.1e} weights")
A=4*math.pi*al/6; print(f"saved on a step {A:.4f} beats = {A*beat:.1f} J; the step 0.5 beats = {0.5*beat:.0f} J; ratio {0.5/A:.1f}")
# pace on cubes along an edge, tie r: b = 1/3 - r^2/4
for r in (1,0.5,0):
    slope=al/math.pi*(5.22/3-0.75/12-5.38*r*r/4); print(f"tie {r}: bare b {1/3-r*r/4:.4f}, change for a wave e times longer {slope:.5f}")
k=2.3e15*e/(hb*c); lam=2*math.pi/k; n=lam/s
sl=al/math.pi*(5.22/3-0.75/12-5.38/4); sh=0.0044+sl*math.log(n/314)
print(f"2.3 PeV wave: {n:.2e} widest voxels long; strain's share in b {sh:.4f} = {sh/(1/12)*100:.0f} % of the lag; voxels wider by {1/math.sqrt(1-sh*12):.3f}")
s2=3.8e-32; sh2=0.0044+sl*math.log(lam/s2/314); print(f"  at 3.8e-32 m {sh2*12*100:.0f} % and wider by {1/math.sqrt(1-sh2*12):.3f} (told 1.13)")
print(f"asked for: {3.5e-29/9.4e-32:.0f} to {3.5e-29/1.9e-32:.0f} times")
# thrown off: weight that differs by d beats from voxel to voxel, golden rule for a fast electron, way = 2 pi/(d^2 k^2 s)
way=lambda d,s,k: 2*math.pi/(d*d*k*k*s)
B=1.12e-8; R=2.3e15/(c*B); print(f"round in the Crab, radius {R:.2e} m")
for d in (0.0019,0.0101):
    print(f"spread {d} beats = {d*beat:.1f} J: way at the widest voxel {way(d,s,k):.1e} m, at the Planck length {way(d,lP,k)*1e3:.2g} mm, widest voxel for one round {s*way(d,s,k)/R:.0e} m")
print(f"spread allowed for one round: {math.sqrt(2*math.pi/(k*k*s*R)):.1e} beats at the widest voxel, {math.sqrt(2*math.pi/(k*k*lP*R)):.1e} at the Planck length")
kL=104.5e9*e/(hb*c)
for d in (0.0019,0.0101): print(f"LEP, 104.5 GeV, spread {d}: way {way(d,s,kL)*100:.2g} cm at the widest voxel, {way(d,lP,kL)/1e3:.3g} km at the Planck length")
print(f"LEP: {c/26659:.0f} laps a second, one hour is {c*3600:.1e} m; widest voxel for one hour, spread 0.0019: {s*way(0.0019,s,kL)/(c*3600):.0e} m")
gam=2.3e15*e/w; print(f"field straight ahead of 2.3 PeV: {1/gam**2:.1e} of the one at rest; front one voxel ahead after {2*gam**2*s:.1e} m")
print(f"weight that the strain adds: 0.0343 beats = {0.0343*beat:.0f} J, 0.048 to 0.050 = {0.048*beat:.0f} to {0.050*beat:.0f} J; an electron's weight is 1 part in {0.0343*beat/w:.1e}")
