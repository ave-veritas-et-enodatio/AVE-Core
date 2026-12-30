# Closed formulas for the metamaterial walk. Every line says what goes in. Nothing is stepped in time.
from math import pi, log, log2, log10, exp, sqrt
h=6.62607015e-34; hb=h/(2*pi); c=299792458.0; e=1.602176634e-19; G=6.6743e-11
yr=3.15576e7; H=67.7e3/3.0857e22; T=13.8e9*yr; EPl=sqrt(hb*c**5/G)/e; lPl=sqrt(hb*G/c**3)
s=1e-31; grain=hb*c/s
print("GIVEN: part s=1e-31 m, its quantum hbar c/s = %.3g J = %.3g eV, growth H=%.3g /s = %.3g a year, age %.3g s"%(grain,grain/e,H,H*yr,T))

print("\n1 PUMPED, slow: do the ohms stay while space grows?")
d,sg=1.8e-19,2.5e-19
print("  drift of 1/137 %.1e +- %.1e a year against growth %.2e a year: under %.0e of the growth (2 sigma)"%(d,sg,H*yr,(d+2*sg)/(H*yr)))

print("\n2 HOW MANY QUANTA SIT IN ONE WAVE OF THE DARK SKY, n = I_nu c^2/(2 h nu^3)")
nu=c/0.608e-6; occ=lambda x,nu:x/nu*c**2/(2*h*nu**3)
nall=occ(11.16e-9,nu); nleft=occ((2.99+2*2.03)*1e-9,nu)
print("  visible 0.608 um: all of it %.2e, unexplained at most %.2e (2 sigma)"%(nall,nleft))
A=7.2e-6*1e4*(2.32-1)/0.1
def ngam(E): # GeV
    nuE=E*1e9*e/h; return c**2/(2*nuE**2)*A*(E/0.1)**-2.32*h/(1e9*e)
for E in (1,100): print("  gamma %g GeV: %.2e"%(E,ngam(E)))

print("\n3 PUMPED, fast: ohms swing as 1 + d cos(Wt), all of space in step")
print("  a wave at W/2 grows at rate W d/4 (pump.py). Growth of space sweeps it through: n = pi w d^2/(4H), w=W/2")
def dmax(n,w): return sqrt(4*H*n/(pi*w))
for name,n,w in (("visible",nleft,2*pi*nu),("1 GeV",ngam(1),1e9*e/hb),("100 GeV",ngam(100),1e11*e/hb)):
    print("  waves %-8s: swing under %.1e at a pump beat of %.1e Hz"%(name,dmax(n,w),2*w/(2*pi)))
w=c/s
print("  power made per cubic meter = hbar w^5 d^2/(4 pi c^3): at the parts' own beat w=c/s: %.2e d^2 W/m3"%(hb*w**5/(4*pi*c**3)))
uEBL=4*pi/c*60e-9; cap=uEBL/T
print("  all light of the sky besides the oldest, about 60 nW/m2/sr = %.1e J/m3, over the age: %.1e W/m3 at most, so the swing stays under %.0e"%(uEBL,cap,sqrt(cap/(hb*w**5/(4*pi*c**3)))))
uCMB=4.17e-14; print("  the oldest light's shape (y under 1.5e-5): under %.1e W/m3"%(4*1.5e-5*uCMB/T))

print("\n4 POWERED: gain and loss in balance add g quanta a meter to every wave")
print("  over the sky's %.2e m: e-folds of hidden gain under %.0e (visible), %.0e (1 GeV)"%(c*T,nleft,ngam(1)))

print("\n5 NEGATIVE and long links: does the pace depend on the beat?")
E1=10*EPl; E2=6e-8*EPl
print("  LHAASO: E_QG,1 > %.2e eV: 10 TeV light keeps pace to %.0e. E_QG,2 > %.2e eV"%(E1,1e13/E1,E2))
print("  rms reach of links in light's line under sqrt(12) hbar c/E_QG,2 = %.1e m"%(sqrt(12)*hb*c/e/E2))
print("  photon weight under 1e-18 eV: no gap above %.1e Hz"%(1e-18*e/h))

print("\n6 NONLINEAR: double refraction in 2.5 T: 12 +- 17 against 2.5, all e-23: leftover under %.1e (2 sigma), %.0f times the known bend"%((12+34-2.5)*1e-23,(12+34)/2.5))

print("\n7 DEPTH: stages for a weight m = (hbar c/s) (1-w^2) w^N, w = share kept a stage")
for name,m in (("neutrino 0.05 eV",0.05),("electron",0.51099895e6),("muon",105.658e6),("tau",1776.9e6),("top",172.6e9)):
    N=lambda dB:(log(grain/e/m)+log(1-10**(-dB/10)))/(dB/20*log(10))   # dB lost a stage, with the factor (1-w^2) at every loss
    print("  %-17s %.1f dB, at half a stage %.0f stages; at 5 dB %.0f, at 4 dB %.0f"%(name,20*log10(grain/e/m),N(20*log10(2)),N(5),N(4)))
print("  first heavier copy of light on 80 stages: %.1e eV; no copy seen: depth under 5e-20 m = %.0e stages"%(pi*grain/e/80,5e-20/s))

print("\n8 LEVEL: light's noise 0.755e6 J in s^3 = %.2e J/m3 against 5.25e-10: a trim to %.0f digits"%(0.755e6/s**3,log10(0.755e6/s**3/5.25e-10)))
print("\n9 AN ELASTIC SOLID with no resistance to even squeezing: push-pull wave runs %.3f times as fast as the two sideways ones"%sqrt(4/3))
print("\n10 PUMPING A FIXED NUMBER OF ROWS instead of adding rows: each part's noise sinks by %.1e J a year"%(0.755e6*H*yr))

# 11: a lean near the Earth made by pumping at the parts' own beat
print("\n11 A LEAN MADE BY PUMPING, near the Earth")
G_=6.674e-11; c_=2.998e8; JE=5.86e33; RE=6.371e6; hb=1.0546e-34; s_=1e-31
lean=2*G_*JE/(c_**3*RE**2)            # size of the lean at the surface, equator
from math import pi as _pi, log as _log, sqrt as _sq
w_=c_/s_; P1=hb*w_**5/(4*_pi*c_**3)    # W/m3 for a swing of 1
heat=4.7e13/(4/3*_pi*RE**3)           # the Earth's own heat, W/m3
d2=lean                                # a lean from pumping goes as the square of the swing
print("  lean %.1e, swing about %.1e, light made if unmatched %.1e W/m3, the Earth's own heat %.1e W/m3"%(lean,_sq(d2),P1*d2,heat))
print("  so matched to 1 part in %.0e, or a pump about %.0f times faster than the fastest wave (heating falls as exp(-ratio))"%(1/_sq(heat/(P1*d2)),_log(P1*d2/heat)))
# 12: how sharp the loss per stage has to be
print("\n12 DEPTH: 74 stages at 5 dB: a loss per stage off by %.1f parts in 1000 changes the weight by a quarter"%(1000*_log(1.25)/74))
