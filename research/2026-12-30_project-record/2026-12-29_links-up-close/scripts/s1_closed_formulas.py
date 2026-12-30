"""Space made of links: closed formulas and unit conversions, each done a second way.
Paper sums only. Nothing is stepped in time. SI units, CODATA 2018/2022 values typed by hand."""
from mpmath import mp, mpf, pi, log, sqrt, sin, cos, findroot, quad
mp.dps = 30
hbar=mpf('1.054571817e-34'); c=mpf('299792458'); G=mpf('6.67430e-11'); kB=mpf('1.380649e-23')
eV=mpf('1.602176634e-19'); me=mpf('9.1093837e-31'); ln2=log(2)
lP2=hbar*G/c**3; lP=sqrt(lP2)
def show(t,v,u=''): print(f"{t:<86s} {mp.nstr(v,6):>14s} {u}")

print("== 1. HOW MANY LINKS THROUGH A SURFACE (if a horizon's entropy, area/4 in Planck units, is all links) ==")
show("Planck length",lP,"m"); show("Planck area",lP2,"m2")
a1=4*ln2*lP2; n1=1/a1
show("area of one link, 4 ln2 Planck areas",a1,"m2"); show("  its side",sqrt(a1),"m"); show("  its side in Planck lengths",sqrt(a1)/lP)
show("links per square meter",n1,"1/m2")
show("second way: c^3/(4 hbar G ln2)",c**3/(4*hbar*G*ln2),"1/m2")
show("gravity's strength back from that count, c^3/(4 hbar ln2 n)",c**3/(4*hbar*ln2*n1),"m3/kg/s2")
for s in ('1e-31','3.5e-29'):
    show(f"links through a square of side {s} m",mpf(s)**2*n1)
show("links through a proton's cross-section (radius 0.84 fm)",pi*mpf('0.84e-15')**2*n1)

print("\n== 2. WHAT MATTER DOES TO THE COUNT ==")
def shift(E,x): return 2*pi*E*x/(hbar*c*ln2)
lam=hbar/(me*c)
show("an electron at rest, one of its own lengths (hbar/mc) from a cut: 2 pi/ln2 links",shift(me*c**2,lam))
show("one kilogram, one meter from a cut",shift(c**2,1),"links")
show("  as a share of a square meter's links",shift(c**2,1)/n1)
print("  small ball of radius l, energy density rho, everywhere the same. The balance itself holds only for balls smaller than the waves in them;")
print("  for a big ball the first line is what its energy may count for at most, and the second is how much less surface Einstein's law gives it:")
rho=mpf(1000)*c**2   # water
for l in (mpf(1),mpf('0.1')):
    mat=(2*pi/(hbar*c))*rho*4*pi*l**4/15            # integral of (l^2-r^2)/(2l) over the ball
    mat2=(2*pi/(hbar*c))*rho*quad(lambda r:(l**2-r**2)/(2*l)*4*pi*r**2,[0,l])
    dA=-32*pi**2*G*rho*l**4/(15*c**4)
    show(f"  water, l={mp.nstr(l,2)} m: energy counts for (nats)",mat); show("    same by numerical integral",mat2)
    show("    area given up at the same volume (nats) dA/(4 lP^2)",dA/(4*lP2))
    show("    sum (should be 0)",mat+dA/(4*lP2)); show("    share of the ball's links",mat/(pi*l**2/lP2))
# area deficit checked with the exact closed (round) space of the same energy density
print("  the area given up, checked with exact round space (curvature k=8 pi G rho/3c^4):")
l=mpf(1); rho_big=mpf('1e-3')*c**4/(G*l**2)     # strongly exaggerated so that the second order shows
for f in (mpf(1),mpf('0.1'),mpf('0.01')):
    r_=rho_big*f; k=8*pi*G*r_/(3*c**4); a=1/sqrt(k)
    V=4*pi*l**3/3
    chi=findroot(lambda x:2*pi*a**3*(x-sin(x)*cos(x))-V, l/a*(1+k*l**2/15))
    A=4*pi*a**2*sin(chi)**2
    show(f"    ratio exact/first-order at k l^2={mp.nstr(k*l**2,3)}",(A-4*pi*l**2)/(-32*pi**2*G*r_*l**4/(15*c**4)))
print("  a round body as a whole: share of the links of a surface round it, 2 pi E R/(hbar c) over area/4 = r_s/R")
for nm,M,R in (("Earth",mpf('5.972e24'),mpf('6.371e6')),("Sun",mpf('1.989e30'),mpf('6.957e8')),("a black hole of the Sun's weight",mpf('1.989e30'),2*G*mpf('1.989e30')/c**2)):
    sh=(2*pi*M*c**2*R/(hbar*c))/(pi*R**2/lP2)
    show(f"    {nm}",sh); show("      r_s/R",2*G*M/c**2/R)

print("  in plain sizes: how much smaller a round body's surface is than its volume would give in flat space (even density), r_s/(5R) of it")
M,R_=mpf('5.972e24'),mpf('6.371e6'); sh=2*G*M/c**2/(5*R_); show("    Earth, share",sh); show("    Earth, area",sh*4*pi*R_**2,"m2"); show("    Earth, links",sh*4*pi*R_**2*n1)
print("  least price of one more link across a cut, for energy x away: k T ln2 with k T = hbar c/(2 pi x)  (from 'no state has more than 2 pi E x/hbar c')")
for x in ('1','1e-6','1e-10'): show(f"    x={x} m",hbar*c*ln2/(2*pi*mpf(x)),"J")
show("    the same rule at the horizon's distance today (compare section 3)",hbar*c*ln2/(2*pi*(c/(mpf('67.4e3')/mpf('3.0856775814913673e22')))),"J")

print("\n== 3. THE HORIZON, OUR UNIVERSE NOW (H0 = 67.4 km/s/Mpc, matter 0.315, level 0.685, flat) ==")
Mpc=mpf('3.0856775814913673e22'); H=mpf('67.4e3')/Mpc; Om=mpf('0.315'); OL=1-Om
rhoc=3*H**2*c**2/(8*pi*G); R=c/H; S=pi*R**2/lP2; T=hbar*H/(2*pi*kB)
show("critical energy density",rhoc,"J/m3"); show("dark energy's level",OL*rhoc,"J/m3")
show("radius",R,"m"); show("links on it",S/ln2); show("its temperature",T,"K")
show("price of one link there, k T ln2",kB*T*ln2,"J")
flow=4*pi*R**2*c*Om*rhoc     # rho+p, matter only
show("energy that leaves through it",flow,"W")
dSdt=2*(mpf(3)/2*Om)*H*S     # from S ~ 1/H^2 and dH/dt=-(3/2) Om H^2
show("new links per second, from the growth of its area",dSdt/ln2,"1/s")
show("k T times that growth",kB*T*dSdt,"W"); show("ratio to the energy that leaves (identity: 1)",kB*T*dSdt/flow)
Sinf=S/OL
show("links on the last horizon (only the level left)",Sinf/ln2)
show("level back from that count, 3 c^7/(8 hbar G^2 S)",3*c**7/(8*hbar*G**2*Sinf),"J/m3")

print("\n== 4. A CUT, AND GRAVITY'S LIMIT ON IT (needs cut.py for the two pure numbers) ==")
import json,os
f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out','cut.json')
if os.path.exists(f):
    d=json.load(open(f)); cE=mpf(d['light_cost']); cS=mpf(d['light_nats'])
    for w in ('1e-6','1e-7','1e-10','2.5e-18'):
        w_=mpf(w)
        show(f"light only, cut cleanly down to {w} m: energy",cE*hbar*c/w_**3,"J/m2"); show("   links of light cut",cS/ln2/w_**2,"1/m2"); show("   share of all links",cS/ln2/w_**2/n1)
    for L in ('1e-6','1','6.4e6'):
        L_=mpf(L)
        # E = cE hbar c L^2/w^3 ; closed up if 2 G E/c^4 > L/2 (hoop of radius L/2)
        w_=(4*G*cE*hbar*c*L_/c**4)**(mpf(1)/3)
        show(f"patch of side {L} m: thinnest clean cut before it closes up",w_,"m"); show("   energy in it",cE*hbar*c*L_**2/w_**3,"J"); show("   links of light cut, share of all",cS/ln2/w_**2/n1)
        n_=mpf(118)/2; wA=w_*n_**(mpf(1)/3); show("   the same if all 118 known kinds of waves are cut, each priced as half of light: share of all",n_*cS/ln2/wA**2/n1)
else: print("  (run cut.py first)")

print("\n== 5. A BRIDGE IN FLAT SPACE, KNOWN PARTICLES ONLY (Maldacena, Milekhin, Popov, 1807.04726) ==")
print("  r_e^2 = pi q^2 lP^2/g^2,  l = 16 r_e^3/(G N q),  open if pi l > d,  energy = r_e^3/(G l^2) - N q/(8 l).")
print("  q counts whole poles of hypercharge, with the smallest charge (one sixth) called one. So g = g'/6, and N = 54.")
# N: each left or right half of charge Y (in sixths) gives |Y| q waves along the throat; half of them run each way
Y=[(6,1),(3,4),(3,-2),(2,-3),(1,6)]   # (how many, charge in sixths): quark pair, up, down, electron pair, electron
N=3*sum(n*abs(y) for n,y in Y)/2; show("  N, counted here from the charges",mpf(N))
def bridge(d):
    al1=mpf(5)/3*(1/mpf('127.95'))/(1-mpf('0.2312')); g2=mpf('0.128')/36; GeVm=hbar*c/eV/mpf('1e9')
    for _ in range(60):
        k=16*(pi/g2)**mpf(1.5)/N; q=sqrt(d/(pi*k*lP)); re=sqrt(pi/g2)*q*lP
        mu=GeVm/(re/sqrt(q/2))                                   # scale of the mouth's magnetic field
        a1=1/(1/al1-mpf('4.1')/(2*pi)*log(mu/mpf('91.19'))); g2=mpf(3)/5*4*pi*a1/36
    ell=k*q**2*lP; return q,re,ell,mu,g2
d=hbar*c/(mpf('173e9')*eV)
show("  largest distance: hbar c/173 GeV (closer than that all known particles count as weightless)",d,"m")
q,re,ell,mu,g2=bridge(d); M=re*c**2/G
show("  charge q of a mouth, in smallest poles",q); show("  scale of its magnetic field",mu,"GeV"); show("  g'^2 there",g2*36)
show("  radius of a mouth",re,"m"); show("  weight of a mouth",M,"kg"); show("  energy of both",2*M*c**2,"J")
show("  links that join them, the throat's cross-section over 4",pi*re**2/lP2/ln2)
Eb=N*q/(16*ell)*hbar*c; show("  what holds it open, N q/(16 l)",Eb,"J"); show("    second way, G q^2 N^2/(256 r_e^3)",lP2*N**2*q**2/(256*re**3)*hbar*c,"J")
E=lambda x:(re**3/(lP2*x**2)-N*q/(8*x))*hbar*c
xs=[ell*(mpf('0.2')+mpf(i)/1000) for i in range(4000)]; v=[E(x) for x in xs]; i=min(range(len(v)),key=lambda j:v[j])
show("    third way, lowest point of the energy by plain search",-v[i],"J"); show("      at a throat length, over the formula's",xs[i]/ell)
show("  largest quantum that fits through, hbar c/r_e",hbar*c/re,"J")
q2,re2,_,_,_=bridge(d/100); show("  the same at a hundredth of the distance: weight of a mouth",re2*c**2/G,"kg")

print("\n== 6. NOISE IN SPACE (arm 5 m) ==")
L=mpf(5); lp8=mpf('8.1e-35')
show("disputed version at strength 1: sqrt(l L/4 pi)",sqrt(lp8*L/(4*pi)),"m"); show("ordinary version: about one Planck length",lP,"m"); show("  ratio",sqrt(lp8*L/(4*pi))/lP)
