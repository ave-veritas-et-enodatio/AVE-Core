# Q1, Q2: closed formulas for light made by swinging ohms, and what the sky allows. My own.
from math import pi, sqrt, exp, log, sinh, asinh
import numpy as np
from scipy.integrate import solve_ivp, quad
h=6.62607015e-34; hb=h/(2*pi); c=299792458.0; e=1.602176634e-19; H=67.7e3/3.0857e22; T=13.8e9*3.15576e7
E=lambda z: sqrt(0.31*(1+z)**3+0.69)
print("H %.3e"%H)
# (a) n = exp(pi kappa^2/alpha)-1, kappa=w d/2, alpha=H w. Exact by parabolic cylinder functions (Landau-Zener continued): check with the first-order integral
print("first order: |int kappa exp(i alpha t^2) dt|^2 = pi kappa^2/alpha = pi w d^2/(4H)")
nu=c/0.608e-6; w=2*pi*nu
n=(2.99+2*2.03)*1e-9/nu*c**2/(2*h*nu**3); d=sqrt(4*H*n/(pi*w)); print("visible n %.2e d %.2e, time on resonance 1/sqrt(Hw) = %.1f s, sqrt(pi/(Hw)) = %.1f s"%(n,d,1/sqrt(H*w),sqrt(pi/(H*w))))
def ngam(EG):
    A=7.2e-6*1e4*1.32/0.1; nuE=EG*1e9*e/h; return c**2/(2*nuE**2)*A*(EG/0.1)**-2.32*h/(1e9*e)
wg=1e9*e/hb; dg=sqrt(4*H*ngam(1)/(pi*wg)); print("1 GeV n %.2e d %.2e, time on resonance %.1e s = %.0f km"%(ngam(1),dg,1/sqrt(H*wg),c/sqrt(H*wg)/1e3))
# if ONLY a ball of radius 12 light-seconds is pumped: brightness spread over the measured broad band
P=lambda w,d: hb*w**5*d*d/(4*pi*c**3)
R=c/sqrt(H*w); I=P(w,d)*R/(4*pi); print("only 12 light-seconds pumped, d=8.5e-26: sky %.1e W/m2/sr against %.1e left over: share %.1e. Swing allowed then %.1e"%(I,7.05e-9,I/7.05e-9,d*sqrt(7.05e-9/I)))
print("line width dw/w = %.1e"%(1/(R/c*w)))
# light seen in New Horizons' band 0.4 to 0.9 um from a pump whose half beat is 0.4 um: made at z up to
for lp in (0.4,0.608):
    z=0.9/lp-1; t=quad(lambda z:1/((1+z)*E(z)),0,z)[0]/H/3.156e16; print("half beat at %.3f um, seen at 0.9 um: made at z=%.2f, %.1f billion years ago, H then %.2f times today's, d by %.2f"%(lp,z,t,E(z),sqrt(E(z))))
print("\nQ2: the parts' own beat")
s=1e-31; tau=quad(lambda z:1/((1+z)**5*E(z)),0,1000)[0]/H; print("age %.2e s; with thinning as (1+z)^4, a steady pump counts for %.2e s"%(T,tau))
A=7.2e-6*1.32/0.1; Iint=A*0.1**2.32*(0.1**-0.32-820**-0.32)/0.32   # GeV/cm2/s/sr
ug=4*pi/2.998e10*Iint*1e9; print("Fermi isotropic 0.1 to 820 GeV: %.2e GeV/cm2/s/sr = %.2e eV/cm3 = %.2e J/m3"%(Iint,ug,ug*1e6*e))
uE=4*pi/c*60e-9
caps={"all light 60 nW":uE,"all of Fermi's isotropic":ug*1e6*e,"30 percent lands there":ug*1e6*e/0.3,"what sources leave, 8e-8 eV/cm3 (memory)":8.3e-8*1e6*e,"no shower of 2e24 eV in 1e5 km2 sr yr (by head)":4*pi/c*3e-5/(1e6*3.156e7)*hb*c/s,"any radiation, 5 percent of the critical density":0.05*7.8e-10}
for W,nm in ((2*c/s,"pump at 2c/s, light at c/s"),(c/s,"pump at c/s, light at c/2s")):
    print(nm,"light %.2e eV, power %.2e d^2 W/m3"%(hb*W/2/e,P(W/2,1)))
    for k,u in caps.items(): print("   %-48s u=%.1e J/m3: d under %.1e (age) to %.1e (thinned)"%(k,u,sqrt(u/T/P(W/2,1)),sqrt(u/tau/P(W/2,1))))
# fate of such a photon in smooth space
E0=hb*c/s/e
print("on the oldest light: sqrt(s)=%.1e eV; two-pair production 6.5e-34 m2 x 4.11e8 /m3: free path %.1e m = %.0f Mpc"%(sqrt(4*E0*6.3e-4),1/(6.5e-34*4.11e8),1/(6.5e-34*4.11e8)/3.086e22))
for B in (1e-9,1e-12,1e-15):
    g=E0/2/5.11e5; print("  electron %.0e eV in %.0e G: synchrotron light %.1e eV, loss length %.1e pc"%(E0/2,B,1.5*g*g*1.158e-8*B,5.11e5/(4/3*6.65e-25*g*(B*B/(8*pi)*6.24e11))/3.086e18))
# on rows light of this beat is slower than long waves
for x in (1.0,0.5): k=2*np.arcsin(x/2); print("  on rows, beat %.1f c/s along a row: phase pace %.4f c"%(x,x/k))
print("energy a background quantum needs to turn it into a pair if it's slower by 1 percent: %.0e eV"%(E0*0.01/2))
