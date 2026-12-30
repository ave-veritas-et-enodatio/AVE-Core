# How far would an electron run through a FROZEN random plus|minus pattern? Lowest order, white noise.
# 1/tau = (2 pi/hbar) * Delta * rho * 1/2,  Delta = (g hbar v/d)^2 * V, rho = k^2/(2 pi^2 hbar v), V = 1.54 d^3 a voxel
# -> free path l = 2 pi/(g^2 * 1.54 * k^2 * d); g = weight per unit of level times level, 0.9 to 1.9 (checkerboard_sponge.py)
import math
hc=1.973269804e-16  # GeV m
for name,d in (('widest voxel 3.5e-29 m',3.5e-29),('Planck length',1.616e-35)):
    for E in (1.,100.):
        k=E/hc; l=[2*math.pi/(g*g*1.54*k*k*d) for g in (1.9,0.94)]
        print(f'{name}, {E:g} GeV: {l[0]:.2g} to {l[1]:.2g} m')
# balance needed for the electron's weight at the widest voxel
me=0.51099895e-3; 
for md,f in ((1,.9438),(3,.6339),(6,.2652),(10,.0956)):
    print('level*d',md,'balance of plus and minus needed',f'{me/(hc/3.5e-29)/(md*f):.1e}', 'at Planck',f'{me/(hc/1.616e-35)/(md*f):.1e}')
# metal-like voxels at one potential with thin even gaps: eps = h/g, mu = 2g/h -> speed 1/sqrt2 of the gap's
for h in (1.,):
    g=.01; print('speed over the gap speed',1/math.sqrt((h/g)*(2*g/h)))
