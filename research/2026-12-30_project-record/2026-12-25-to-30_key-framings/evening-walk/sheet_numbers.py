"""Simple numbers for the datasheet: the walk of 20:35 to 20:46 Pacific, December 26, worked again."""
import math
h=6.62607015e-34; hb=h/2/math.pi; c=299792458.0; e=1.602176634e-19
eps0=8.8541878128e-12; mu0=4e-7*math.pi*(1+5.5e-10); G=6.6743e-11; me=9.1093837e-31
al=e*e/(4*math.pi*eps0*hb*c); lC=hb/(me*c); mc2=me*c*c; Msun=1.98841e30
s=3.5e-29; beat=hb*c/s
P=lambda n,v,u='':print(f"{n:<70s}{v:>14.4g} {u}")
print("== voxel"); P("beat at the widest voxel",beat,"J"); P("same in volts for one charge",beat/e,"V")
P("cutoff 2c/s as energy of a light quantum",2*beat/e,"eV"); P("cutoff over 2.5 PeV light",2*beat/e/2.5e15)
P("Z0",math.sqrt(mu0/eps0),"ohm"); P("h/e^2 over Z0",h/e**2/math.sqrt(mu0/eps0))
print("== one charge held on one voxel")
P("field energy outside one voxel width",al/2*beat,"J"); P("in electron weights",al/2*beat/mc2)
P("at 8.9e-31 m, one beat",hb*c/8.9e-31,"J"); P("541 J in beats there",541/(hb*c/8.9e-31)); P("0.013 beats at the widest voxel",0.013*beat,"J")
for N,Ep in((96,3.7e6),(122,3.7e6)): P(f"3.7e6 J over 541 J, against {N} squared",3.7e6/541/N**2)
print("== crossing")
for n,L in(("light, 13.8 billion light-years",13.8e9*9.4607e15),("light, radius 46.5 billion ly",46.5e9*9.4607e15),("electron wave",lC)):
    P("voxels in "+n,L/s)
P("loss per voxel if under one half is lost over 13.8 Gly",math.log(2)/(13.8e9*9.4607e15/s))
sT=6.6524587e-29
def synch(E,B,Ub=0.0):
    g=E*e/mc2; U=B*B/2/mu0+Ub; p=4/3*sT*c*g*g*U; return g,p,E*e/p
g,p,t=synch(2.3e15,1.12e-8); P("Crab 2.3 PeV: gamma",g); P("  life in its own light (112 uG)",t/86400,"days"); P("  path",t*c,"m"); P("  voxels crossed",t*c/s); P("  gyroradius",2.3e15/(c*1.12e-8),"m"); P("  squeezed wave",lC/g,"m")
g2=2e15*e/mc2; P("2 PeV squeezed wave",lC/g2,"m")
g,p,t=synch(1e12,5e-10,4.17e-14); P("cosmic electron 1 TeV: life",t/3.156e7,"yr"); P("  voxels crossed",t*c/s)
print("== top speed, LEP")
g=104.5e9*e/mc2; P("gamma",g); P("short of light, 1/(2 gamma^2)",1/2/g/g); P("squeezed wave",lC/g,"m"); P("in widest voxels",lC/g/s)
rho=3026.; C=26659.; P("loss per lap (bend radius 3026 m)",e*e/(3*eps0)*g**4/rho/e/1e9,"GeV")
P("gamma where the wave is one widest voxel",lC/s); P("  energy",lC/s*mc2/e,"eV")
P("weight in beats at widest voxel (pace error with tie: half of it)",s/lC); P("  half of it",s/lC/2)
print("== shaking an electron")
a=1e20; P("Larmor power at 1e20 m/s2",e*e*a*a/(6*math.pi*eps0*c**3),"W")
print("== handoff")
P("even reflection per voxel = weight in beats",s/lC); P("voxels to turn a slow wave round",lC/s)
print("== offset")
for n,M,r in(("Earth",5.9722e24,6.371e6),("Sun",Msun,6.957e8),("white dwarf 0.6 Msun 8800 km",0.6*Msun,8.8e6),("Crab pulsar 1.4 Msun 12 km",1.4*Msun,1.2e4),("Crab nebula 6 Msun, 1.7 pc",6*Msun,1.7*3.0857e16)):
    u=G*M/r/c/c; P(n+": GM/rc2",u); 
    if u>1e-3: P("  clock rate",math.sqrt(1-2*u))
P("light slowed at the Sun's edge, 2u",2*G*Msun/6.957e8/c/c)
print("== fields against the pair level")
ES=me*me*c**3/e/hb; BS=ES/c; P("pair level, electric",ES,"V/m"); P("same for a magnet",BS,"T")
P("books' yield field sqrt(alpha) E_S",math.sqrt(al)*ES,"V/m"); P("  as a magnet",math.sqrt(al)*BS,"T")
for n,B in(("Crab surface, equator 3.8e8 T",3.8e8),("Crab nebula 1.1e-8 T",1.1e-8),("magnetar 4U 0142+61 1.3e10 T",1.3e10)): P(n+" share",B/BS); 
P("Crab surface as a field",3.8e8*c,"V/m")
b=3.8e8/BS; P("light slowed there, 7/90 and 4/90 alpha/pi b^2",7/90*al/math.pi*b*b); P("  ",4/90*al/math.pi*b*b)
P("field at the pulsar's light cylinder",3.8e8*(1.2e4/(c*0.0334/2/math.pi))**3,"T")
for n,I in(("laser 7.7e21 W/cm2",7.7e25),("laser 1e23 W/cm2",1e27)): E=math.sqrt(2*I/eps0/c); P(n+" field",E,"V/m"); P("  share",E/ES)
E=e/(4*math.pi*eps0*5.29177e-11**2); P("hydrogen atom, share",E/ES)
P("uranium: Z/137",92*al); P("uranium against 173",92/173)
P("push as wide as a voxel: hbar c/(e s^2)",hb*c/e/s/s,"V/m")
print("== Crab energy")
I=1e38; Pp=0.0334; Pd=4.2e-13; P("I Omega Omegadot",4*math.pi**2*I*Pd/Pp**3,"W"); P("light 1.3e31 W share of 4.5e31",1.3e31/4.5e31)
