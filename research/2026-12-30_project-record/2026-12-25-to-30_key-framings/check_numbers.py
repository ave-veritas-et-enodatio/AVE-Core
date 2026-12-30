# Recomputes the simple numbers quoted in the walk of 2026-12-25 (project chat, 15:18Z to 16:37Z).
# Plain arithmetic from CODATA 2022 / PDG values; nothing here is a model of the vacuum.
import math as m
h=6.62607015e-34; hb=h/(2*m.pi); c=299792458.0; e=1.602176634e-19
eps0=8.8541878188e-12; mu0=1.25663706127e-6; G=6.67430e-11; kB=1.380649e-23
al=e*e/(4*m.pi*eps0*hb*c)
me=9.1093837139e-31; me_eV=me*c*c/e; lam=hb/(me*c)
hbc_GeVm=hb*c/e/1e9
lP=m.sqrt(hb*G/c**3); EP=m.sqrt(hb*c**5/G)/e/1e9
def dB(x): return 20*m.log10(x)
print("alpha 1/%.6f   me %.6f MeV   own length %.5e m   own time %.4e s  own rate %.4e rad/s  mc2/h %.5e Hz"%(1/al,me_eV/1e6,lam,lam/c,c/lam,me_eV*e/h))
print("Planck length %.4e m, Planck energy %.4e GeV"%(lP,EP))
v=174.0
g=v/(me_eV/1e9)
print("\n-- grip: 174 GeV / me = %.0f = %.2f dB = %.3f nepers = %.2f decades; 1/that = %.3e; muon/me %.2f"%(g,dB(g),m.log(g),m.log10(g),1/g,105.6583755/0.51099895))
print("   six hops: %.1f dB each = 1 in %.2f; six 9:1 hops = %.1f dB"%(dB(g)/6,g**(1/6),dB(9**6)))
for d,name in ((5e-28,'5e-28 (three ports)'),(3.5e-29,'3.5e-29 (four ports)'),(lP,'Planck')):
    E=hbc_GeVm/d
    dec=m.log10(E/v)
    print("\n== spacing",name)
    print("   voxel's own energy hbar c/d = %.3e GeV; c/d = %.3e /s; (c/d)/2pi = %.2e Hz"%(E,c/d,c/d/2/m.pi))
    print("   bias below it: %.2f decades = %.0f dB amplitude; loss needed per decade for the grip: %.1f dB"%(dec,dB(E/v),dB(g)/dec))
    r=d/lam
    print("   electron weight / voxel energy = %.2e ; squared %.2e = %.1f powers of ten"%(r,r*r,-m.log10(r*r)))
    print("   voxels across the electron's own length %.2e, in a cube %.1e, in a ball %.1e (4-port: volume/voxel 1.54 d^3: cube %.1e)"%(1/r,r**-3,4/3*m.pi*r**-3,r**-3/1.5396))
    print("   m d/3 (halves at 1/3 of contact speed) = %.1e, m d/2 = %.1e"%(r/3,r/2))
    print("   field share of weight, QED log 3a/2pi ln = %.3f ; field at rest outside d alone a/2 * lam/d = %.2e electrons"%(3*al/(2*m.pi)*m.log(1/r),al/2/r))
    # running of 1/alpha above mZ
    L=m.log(E/91.1876); aMZ=127.95
    ferm=8*4/3/(2*m.pi); sm=(11/3)/(2*m.pi)
    a_f=aMZ-ferm*L; a_sm=aMZ-sm*L
    print("   1/alpha at the voxel: fermions only %.1f (supply %.1f of 137), with W %.1f (supply %.1f); ratio 1/(2a): %.1f / %.1f"%(a_f,1/al-a_f,a_sm,1/al-a_sm,a_f/2,a_sm/2))
    print("   electron-type wave alone from me: %.2f per decade, decades %.2f -> %.1f"%(2/(3*m.pi)*m.log(10),m.log10(lam/d),2/(3*m.pi)*m.log(lam/d)))
    print("   gravity left over: (d/lP)^2 = %.2e = %.1f powers"%((d/lP)**2,2*m.log10(d/lP)))
aG=G*me*me/(hb*c)
print("\n-- gravity: G me^2/hbar c = %.4e = %.2f powers; electric/gravity between electrons = %.3e"%(aG,-m.log10(aG),al/aG))
print("   split at Planck length: grip %.2f decades, bias below Planck %.2f decades, total %.2f; doubled %.1f + %.1f = %.1f"%(m.log10(g),m.log10(EP/v),m.log10(EP/(me_eV/1e9)),2*m.log10(g),2*m.log10(EP/v),2*m.log10(EP/(me_eV/1e9))))
Z0=mu0*c; RK=h/e**2
print("\n-- 68:1: Z0 %.3f ohm, h/e2 %.3f ohm, ratio %.3f, 2alpha %.7f vs %.7f ; hbar/e2 %.1f"%(Z0,RK,RK/Z0,2*al,Z0/RK,hb/e**2))
print("   one contact as LC, C=4/sqrt3 eps0 d, L=4/sqrt3 mu0 d: (e2/2C)/(hbar w) = %.4f ; e2/C over it %.4f; jitter of a lone LC sqrt(hbar/2Z)/e = %.2f"%(e*e*Z0/(2*hb),e*e*Z0/hb,m.sqrt(hb/(2*Z0))/e))
print("   field outside own length alpha/2 = 1/%.0f = %.3f %%"%(2/al,50*al))
# atom ringing: hydrogen 2p-1s
A=6.2649e8; f=2.4661e15
print("   hydrogen 2p: %.1e cycles in one lifetime"%(f/A))
print("\n-- gravity near the Sun: 2GM/Rc2 = %.2e"%(2*G*1.98847e30/(6.957e8*c*c)))
print("-- self-loading: horizon radius of one quantum hbar c/d equals d at %.3f lP = %.2e m; diameter equals d at %.3f lP; with half a quantum radius %.3f lP"%(m.sqrt(2),m.sqrt(2)*lP,2,1))
print("-- proton: quark weights 2*2.16+4.70 = %.2f MeV = %.1f %% ; hbar c/0.8409 fm = %.0f MeV, x3 = %.0f ; mp/(3me) = %.0f"%(2*2.16+4.70,100*(2*2.16+4.70)/938.272,197.32698/0.8409,3*197.32698/0.8409,938.272/(3*0.51099895)))
print("-- temperatures: 155 MeV = %.2e K ; 160 GeV = %.2e K"%(155e6*e/kB,160e9*e/kB))
Ecr=me**2*c**3/(e*hb)
print("-- pair threshold 2mc2 = %.3f MeV; critical field %.3e V/m; voxel's own field scale hbar c/(e d^2) at 3.5e-29 = %.1e V/m, ratio %.1e"%(2*me_eV/1e6,Ecr,hb*c/(e*3.5e-29**2),hb*c/(e*3.5e-29**2)/Ecr))
rhoL=5.3e-10
for d in (3.5e-29,lP): print("-- level: hbar c/d^4 at %.2e m = %.2e J/m3; dark energy about %.1e J/m3; ratio 1e%.0f"%(d,hb*c/d**4,rhoL,m.log10(hb*c/d**4/rhoL)))
print("-- light's floor: 1e-18 eV = %.1e Hz ; electron floor %.4e Hz ; ratio %.0e"%(1e-18*e/h,me_eV*e/h,(1e-18*e/h)/(me_eV*e/h)))
print("-- electron/positron on four ports: Planck length / 2.5e-41 m = %.1e ; 3.5e-29/2.5e-41 = %.1e"%(lP/2.5e-41,3.5e-29/2.5e-41))
print("-- 2^50 = %.3e"%2**50)
