# coordinator's figures of 14:37-15:06 and mine for the spec
import math
hbar=1.054571817e-34; c=2.99792458e8; G=6.6743e-11; e=1.602176634e-19
a=1e-31
unit=hbar*c/a
print('hbar c / a',unit,'J')
lam=5.25e-10
print('dark energy per voxel (a^3)',lam*a**3)
noise=3.7e6
print('gap powers',math.log10(noise/(lam*a**3)))
n=1/a**3
print('voxels per m3',n,' sqrt',math.sqrt(n))
print('random swing J',math.sqrt(n)*noise, 'in Suns', math.sqrt(n)*noise/(1.989e30*c**2))
print('noise density J/m3',noise*n,' over dark energy powers', math.log10(noise*n/lam))
R=4.4e26 # m radius of the seen universe
print('skin fraction a/R',a/R,' 3a/R',3*a/R)
RH=c/ (67.7e3/3.0857e22)
print('a/RH',a/RH)
print('noise*a/R powers over de', math.log10(noise*n*a/R/lam))
lp=math.sqrt(hbar*G/c**3)
print('planck',lp, 'a/lp',a/lp)
# electron weight share
me=9.1093837e-31
print('me/mP',me/math.sqrt(hbar*c/G))
# crab offset: 5 msun? 4.6 Msun within 1.7 pc
print('Crab offset', G*5*1.989e30/(1.7*3.0857e16)/c**2)
# electron at 2.3 PeV gamma
g=2.3e15/511e3
print('gamma',g,' 1-v/c',1/(2*g*g))
