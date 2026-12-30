# If light's noise adds inertia to sliding voxels and no stiffness, how far would gravity's waves lag light?
import math
hbar=1.054571817e-34; c=2.99792458e8; G=6.67430e-11
lP=math.sqrt(hbar*G/c**3)
own=c**2/(16*math.pi*G)            # gravity's own inertia against sliding, kg/m
print('gravity own inertia %.3e kg/m, Planck length %.3e m'%(own,lP))
for s in (3.5e-29,1.0e-31,2.0e-32):
    for k in (0.119,0.443):        # light's noise, in hbar/(c s^2): slantwise and along the cube (branch section 9WC)
        x=k*hbar/(c*s**2)/own
        print('s=%.1e m, k=%.3f: share %.2e, lag of the waves %.2e, over the measured 3e-15 by %.1e'%(s,k,x,x/2,(x/2)/3e-15))
for k in (0.119,0.443):
    s_eq=math.sqrt(k*hbar/(c*own))
    s_min=math.sqrt(k*hbar/(c*own*2*3e-15))
    print('k=%.3f: equal at %.2f Planck lengths; lag under 3e-15 asks for s over %.2e m'%(k,s_eq/lP,s_min))
