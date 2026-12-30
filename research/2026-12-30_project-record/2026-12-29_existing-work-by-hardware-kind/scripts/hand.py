# small sums by hand for the strikes that are quoted to Grant
from math import pi,sqrt
hbar=1.054571817e-34;c=299792458.;e=1.602176634e-19;G=6.6743e-11;Ms=1.98847e30;a0=5.29177210903e-11
print('thread in helium, hbar pi c <1/r12>, <1/r12>=0.945818/a0: %.0f eV; half of it (resting level) %.0f eV; bound by 79.0'%(hbar*pi*c*0.945818/a0/e,hbar*pi*c*0.945818/a0/e/2))
for m,n,R in((1.4,'1.4 suns',None),(1.418,'J0437-4715',11.36),(1.44,'J0030+0451',13.0),(2.08,'J0740+6620',12.4),(70,'GW150914, sum of both',350)):
    r=7*G*m*Ms/c**2/1e3; print(n,'7GM/c2 = %.1f km'%r,'measured',R)
rs=2*G*9.62*Ms/c**2; s=3.5e-29; dr=s*s/4/rs; print('room one voxel out, 9.62 suns: %.2f eV'%(dr*c**4/2/G/e))
# mirror's distance from the edge: a wave of frequency f on parts spaced a, beat ~2c/a, turns where the pace has fallen to f/fmax
for a in(1e-31,1.616e-35):
    M=67.9; m=G*M*Ms/c**2; w=2*pi*250; wmax=2*c/a; N=w/wmax; 
    # near the edge pace N = kappa * distance / c, kappa=c^4/4GM
    d=N*4*m; print('spacing',a,'mirror sits %.2e m from the edge = %.2f spacings = %.1e of the hole mass length'%(d,d/a,d/m))
print('light past the sun, half: %.3f arcsec'%(2*G*Ms/c**2/6.957e8*206264.8), 'full %.3f'%(4*G*Ms/c**2/6.957e8*206264.8))
