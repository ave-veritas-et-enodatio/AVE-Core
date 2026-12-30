# What would a soliton cost, if it were an electron? Simple numbers from standard constants.
from math import pi, sqrt
hbar=1.054571817e-34; c=2.99792458e8; e=1.602176634e-19; eps0=8.8541878128e-12; mu0=4e-7*pi*1.00000000055; h=2*pi*hbar
alpha=e*e/(4*pi*eps0*hbar*c); me=9.1093837e-31; Ee=me*c*c; lc=hbar/(me*c); lP=1.616255e-35
print('electron J',Ee,' own length',lc,' 1/alpha',1/alpha)
for d,n in ((3.5e-29,'widest'),(7e-32,'circuit page'),(lP,'Planck')):
    b=hbar*c/d
    print(n,'beat J',b,'| one voxel melted, 5.4 beats: J',5.4*b,' electrons',5.4*b/Ee,'| one charge on one voxel, 1.8/137 beats: J',1.8*alpha*b,' electrons',1.8*alpha*b/Ee,'| beat/electron',b/Ee)
R=2.8e-19
print('weight x size over hbar c: electron <',R/lc,' = 1 in',lc/R)
print('proton',938.27209*0.8409/197.3269804)
f=lambda R:e*e/(8*pi*eps0*R)
print('field of one charge on a shell of 2.8e-19 m: J',f(R),' GeV',f(R)/e/1e9,' electrons',f(R)/Ee)
print('as light as an electron: shell radius',f(1)/Ee,' over limit',f(1)/Ee/R)
Phi=h/e
print('one flux count: ball of size R: J*m',Phi**2/(2*mu0),' radius for electron weight',Phi**2/(2*mu0)/Ee,' ; fat ring (tube radius half the ring radius)',4*Phi**2/mu0/Ee, ' own-length ball in electrons',Phi**2/(2*mu0)/lc/Ee)
print('sphaleron 9 TeV in electrons',9e12*e/Ee)
# leftovers of a freezing vacuum against dark matter
rho=0.12*1.87834e-26
for d,n in ((3.5e-29,'widest'),(lP,'Planck')):
    m=5.4*hbar*c/d/c**2; V=m/rho
    print(n,'leftover kg',m,' at most one per m^3',V,' cube side km',V**(1/3)/1e3)
print('voxels across 2.8e-19 m at the widest',R/3.5e-29,' degrees a voxel for one whole turn',360/(R/3.5e-29))
# polyacetylene
print('polyacetylene: soliton cost 2*Delta/pi, 2Delta=1.4..1.8 eV:',1.4/pi,1.8/pi)
# fluxon in a long junction: 8*(hbar/2e)*Jc*w*lamJ
Jc=1e6; w=1e-5; dm=2*90e-9; lj=sqrt(hbar/(2*e*mu0*Jc*dm)); E=8*hbar/(2*e)*Jc*w*lj
print('long junction 100 A/cm2, 10 um wide: lamJ',lj,' rest energy eV',E/e, ' electrons',E/Ee)
