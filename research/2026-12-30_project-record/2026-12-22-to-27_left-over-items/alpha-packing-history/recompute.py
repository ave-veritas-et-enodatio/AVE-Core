from math import pi, sqrt
# CODATA 2022
ainv=137.035999177; a=1/ainv
e=1.602176634e-19; hbar=1.054571817e-34; c=299792458.0; eps0=8.8541878188e-12; me=9.1093837139e-31
print("alpha from e,hbar,c,eps0:", e*e/(4*pi*eps0*hbar*c), "1/..", 4*pi*eps0*hbar*c/(e*e))
p8=8*pi*a; print("8 pi alpha =", p8)
srs=pi*sqrt(2)/24; fcc=pi/sqrt(18); dia=pi*sqrt(3)/16
print("srs share", srs, " fcc", fcc, " fcc/4", fcc/4, " diamond", dia)
print("srs vs 8pi a: ", (srs/p8-1)*100, "% ; 1/alpha if exact:", 8*pi/srs, "= 96*sqrt2 =", 96*sqrt(2))
print("sphere diameter factor for exact:", (p8/srs)**(1/3), " gap %", (1-(p8/srs)**(1/3))*100)
# srs geometry: 8 vertices per cubic cell a, bond d=a*sqrt2/4
acell=1.0; d=acell*sqrt(2)/4; vol_per=acell**3/8
print("srs volume per vertex / d^3 =", vol_per/d**3, " 2sqrt2=", 2*sqrt(2), " cube root:", (vol_per/d**3)**(1/3), " sphere/cell:", (pi/6*d**3)/vol_per)
print("fcc volume per site / d^3 =", 1/sqrt(2), " ratio srs/fcc vol per sphere:", 2*sqrt(2)*sqrt(2))
# V_node / l^3 identity
lam=hbar/(me*c); ES=me**2*c**3/(e*hbar); usat=0.5*eps0*ES**2; Vn=me*c**2/usat
print("lambda_C bar =", lam, " V_node/l^3 =", Vn/lam**3, " 2e^2/(eps0 hbar c)=", 2*e*e/(eps0*hbar*c))
print("action of one full cell at breakdown for one tick / hbar =", usat*lam**4/c/hbar, " = 1/(8 pi a) =", 1/p8, " ; hbar/(4 pi a) /hbar=", 1/(4*pi*a))
# 4pi^3+pi^2+pi
g=4*pi**3+pi**2+pi; print("4pi^3+pi^2+pi =", g, " rel diff vs CODATA:", (g-ainv)/ainv, " delta_strain=1-ainv/g:", 1-ainv/g)
# EMT
def pstar(z): return (10*z-12)/(z*(z+2))
A=p8; B=2*p8-10; Cc=12
z1=(-B+sqrt(B*B-4*A*Cc))/(2*A); z2=(-B-sqrt(B*B-4*A*Cc))/(2*A)
print("EMT roots z:", z1, z2, " p_G=6/z:", 6/z1, " margin %:", (p8/(6/z1)-1)*100)
print("p*(52) =", pstar(52), " 1/alpha =", 8*pi/pstar(52), " % vs CODATA", (8*pi/pstar(52)/ainv-1)*100, " p off %", (pstar(52)/p8-1)*100)
print("z=16 ->", pstar(16), 8*pi/pstar(16))
# over-bracing
print("(0.3068/0.1834)^(1/3) =", (0.3068/0.1834)**(1/3), " (0.433/0.1834)^(1/3)=", (0.433/0.1834)**(1/3), " 0.3068/0.1834=", 0.3068/0.1834, " 0.433/0.1834=",0.433/0.1834)
# Feb-15 forward rule: l = lambda*(8 pi a/kappa)^(1/4)
for k,name in [(0.433,"0.433 mesh"),(0.3068,"0.3068 mesh"),(srs,"srs spheres"),(fcc,"fcc"),(dia,"diamond")]:
    f=(p8/k)**0.25; print(f"forward pitch for {name}: {f:.5f} lambda = {f*lam:.4e} m  ({(f-1)*100:+.2f}%)")
# script: p_c = z/8
print("script: p_c at z=2.4:", 2.4/8, " 1/alpha:", 8*pi/(2.4/8), " z needed for 0.1834:", 8*p8)
import numpy as np
rs=np.linspace(0.55,0.75,12); dens=2.0
for r in rs:
    z=dens*4/3*pi*r**3
    if 2.4<=z<3.0:
        pc=dens*(4/3)*pi*(r/2)**3; print("script first stop: r=",r," z=",z," p_c=",pc," 1/alpha=",8*pi/pc); break
# 9 Feb
k=15.54; print("<k>^2/(pi sqrt3) =", k*k/(pi*sqrt(3)), " needed prefactor:", 137.036/(k*k/(pi*sqrt(3))), " Meijering 48pi^2/35+2 =", 48*pi*pi/35+2)
# literature
print("Powell 0.183 vs 8 pi a: %", (0.183/p8-1)*100, " Ziff-Torquato 0.199: %", (0.199/p8-1)*100)
# today's view
print("sqrt(kappa rho)/hbar = 1/(4 pi a) =", 1/(4*pi*a), " ; if share exact: 2/srs =", 2/srs)
print("Z0/(hbar/e^2) =", (1/(eps0*c))*e*e/hbar, " 4 pi a=", 4*pi*a, "  Z0/(2 R_K)=", (1/(eps0*c))/(2*2*pi*hbar/(e*e)))
