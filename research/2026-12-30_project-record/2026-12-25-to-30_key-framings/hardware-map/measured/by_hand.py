"""What the readings behind the 13 lines ask of a material. By hand formulas only (Claude, 2026-12-30). Nobody has checked it.
Every number that goes in stands in lines-as-measured.tsv with its source."""
from math import pi, sqrt, log10
c=299792458.0; h=6.62607015e-34; hbar=h/2/pi; e=1.602176634e-19; kB=1.380649e-23; G=6.67430e-11
yr=3.15576e7; a=1e-31                         # a = width of one part, the size we quote
eV=e; GeV=1e9*e
print('LINE 1')
age=13.8e9*yr; way=c*age
print('  way of the oldest light %.3g m, parts across %.3g' % (way, way/a))
print('  loss of 1 in 10,000 over that way: %.2g for each part, %.2g for each metre' % (1e-4*a/way, 1e-4/way))
T0=2.7255; arad=pi**2*kB**4/(15*hbar**3*c**3); u=arad*T0**4
print('  the oldest light holds %.3g J/m3 today; 1 in 10,000 of that is %.2g J/m3' % (u, 1e-4*u))
print('  half of it lost would be %.2g for each part (the older, looser limit: ln 2 instead of 1e-4)' % (0.693*a/way))
print('LINE 2')
mu0=1.25663706127e-6
print('  Z0 = mu0 c = %.9f ohm, error 1.6e-10 of it' % (mu0*c))
sig_m, sig_err = 5.66967e-8, 0.00076e-8
sig=2*pi**5*kB**4/(15*h**3*c**2)
print('  Stefan-Boltzmann from h, k, c with two waves: %.6g; measured %.6g(%.2g)' % (sig, sig_m, sig_err))
print('  so the number of waves is %.4f +- %.4f' % (2*sig_m/sig, 2*sig_err/sig))
EPl=1.220890e28                              # eV
print('  light of 1e12 eV against soft light: under %.2g (linear, 10 Planck energies)' % (1e12/(10*EPl)))
print('LINE 3')
b=0.338; g=1/sqrt(1-b*b)
print('  ions at 0.338 c beat slower by a factor %.5f; right to 2.3e-9' % g)
print('  a muon at gamma 29.327 lasts %.3f us (2.1969811 at rest), checked to 0.1 percent; speed %.6f c' % (2.1969811*29.327, sqrt(1-1/29.327**2)))
print('LINE 5')
print('  704 +- 38 degrees lies %.1f errors from 720 and %.1f errors from 360' % ((720-704)/38, (704-360)/38))
print('LINE 6')
rho=5.83e-30*1e3*c**2; err=0.16e-30*1e3*c**2
print('  dark energy %.3g +- %.2g J/m3' % (rho, err))
print('LINE 7')
me=9.1093837139e-31
print('  electron at rest %.5g J = %.6f keV, beat %.5g Hz' % (me*c**2, me*c**2/e/1e3, me*c**2/h))
print('LINE 8')
E12=h*2466061413187018/e
print('  1S-2S: %.6f eV, three quarters of 13.6057 is %.6f' % (E12, 0.75*13.605693122990))
print('LINE 9')
print('  gyroscope: 37.2 +- 7.2 is %.0f percent; expected 39.2 lies %.1f errors away' % (720/37.2, (39.2-37.2)/7.2))
D=40*3.0857e22                               # 40 Mpc
print('  130 million light years: %.3g s on the way, 1.74 s apart: %.2g' % (D/c, 1.74/(D/c)))
print('LINE 10')
print('  2.42 +- 0.20 lies %.1f errors above 2; 2.0747 +- 0.0033 lies %.0f; 2.37 +- 0.09 lies %.1f; most there can be 2.8284' % (0.42/0.20, 0.0747/0.0033, 0.37/0.09))
print('LINE 11')
GF=1.1663785e-5
v=1/sqrt(sqrt(2)*GF)
mm=0.1056583755; me_=0.51099895069e-3
tau0=192*pi**3/(GF**2*mm**5)*hbar/GeV
x=(me_/mm)**2
f=1-8*x+8*x**3-x**4-12*x*x*__import__('math').log(x)
rad=1+ (1/137.035999)/(2*pi)*(25/4-pi**2)
print('  the bias from the muon life: %.3f GeV /sqrt2 = %.3f GeV; muon life back from it %.5g s' % (v, v/sqrt(2), tau0/f/rad))
print('  one-sidedness 1.00084 (+0.00168 -0.00069): room below 1 at 95 percent is about %.1g' % max(0, 1.645*0.00069-0.00084))
print('LINE 12')
print('  R below charm: one colour %.3f, three %.3f; between charm and bottom: one %.3f, three %.3f' % (6/9, 2, 10/9, 10/3))
r=sqrt(0.003**2+0.067**2+0.049**2)
print('  measured 2.204 +- 0.03 and 3.591 +- %.3f; colours from them, first guess without the push: %.2f and %.2f' % (r, 2.204/(2/3), 3.591/(10/9)))
for as_,R0,m in ((0.24,2,2.204),(0.175,10/3,3.591)):
    k=1+as_/pi+1.5*(as_/pi)**2
    print('  with the push (about %.3f): three colours give %.2f, measured %.2f' % (as_, R0*k, m))
s=0.18*GeV**2/(hbar*c)
print('  pull of a string of 0.18 GeV2: %.3g N, or %.2f GeV each fm' % (s, 0.18/0.1973269804))
print('  loose thirds: under 1.17e-22 for each nucleon in 70.1 mg: %.2g nucleons looked at' % (70.1e-6/1.6726e-27))
print('LINE 13')
print('  tau over electron %.1f' % (1776.93/0.51099895069))
for n,d in (('small',7.60e-5),('large',2.445e-3)):
    print('  swap over and back, %s difference: %.0f km for each GeV' % (n, 4*pi*hbar*c*GeV/(d*e*e)/1e3/1.0))
print('LINE 14')
print('  D = 3.98 (+0.07 -0.09), time included: three directions, give or take 0.1')
print('LINE 1, a second look: could a small shift of temperature hide a gray loss?')
import math
def fit(lo=2.27,hi=21.3,n=43,dust=False):
    ks=[lo+(hi-lo)*i/(n-1) for i in range(n)]                 # waves per cm, the range the satellite read
    x=[100*h*c*k/(kB*2.728) for k in ks]
    B=[t**3/(math.exp(t)-1) for t in x]; peak=max(B)
    D=[b*t*math.exp(t)/(math.exp(t)-1) for b,t in zip(B,x)]   # what a small rise in temperature does
    # take eps*B out, give the best share of D back, look at what is left
    s=sum(b*d for b,d in zip(B,D))/sum(d*d for d in D)
    rest=[b-s*d for b,d in zip(B,D)]
    return math.sqrt(sum(r*r for r in rest)/n)/peak, s
k,s=fit()
print('  a gray loss of 1 leaves %.3f of the peak (rms) after the best shift of temperature; so 5e-5 allows %.1e' % (k, 5e-5/k))
print('  for each part 1e-31 m wide: %.1e' % (5e-5/k*a/way))

# ---- added 17:22Z on December 30, 2026: the sums behind the readings that changed after the check (nobody has checked this block)
import math
print()
me, hc = 510998.95, 1.973269804e-7           # eV, eV m
E1, E2, Eg = 1.1e15, 1.12e15, 1e12            # eV
print('one_pace_colors: 1e12 eV over 1.0e20 GeV =', f'{Eg/1.0e29:.1e}', ' ahead: over 1.1e20 GeV =', f'{Eg/1.1e29:.1e}')
print('electrons_ahead: (weight/energy)^2/2 =', f'{(me/E1)**2/2:.2e}', '   light_ahead: 2 (weight/energy)^2 =', f'{2*(me/E2)**2:.2e}')
print('turn_electrons: 1.96 errors and the middle of the widest rows of table 1:', f'{5.0e-21+1.96*9.3e-21:.1e}', f'{6.3e-21+1.96*8.9e-21:.1e}')
# depth of known gas from now back to a stretch of 7: Thomson's area times loose electrons, hydrogen and helium once stripped, all loose
sT, mp, H0 = 6.6524587e-29, 1.67262e-27, 67.4e3/3.0857e22
c, G, Obh2, Om, Y = 2.99792458e8, 6.6743e-11, 0.0224, 0.315, 0.245
rc100 = 3*(1e5/3.0857e22)**2/(8*math.pi*G); nb = Obh2*rc100/mp; ne = nb*(1-Y+Y/4)
f = lambda z: (1+z)**2/math.sqrt(Om*(1+z)**3+1-Om)
def tau(zm, n=20000): h = zm/n; return sT*ne*c/H0*h*sum(f((i+.5)*h) for i in range(n))
print('old_light_turned: known gas back to a stretch of 6.5 and 7:', f'{tau(5.5):.3f} {tau(6):.3f}', '  so', f'{1-math.exp(-(0.090-0.04)):.3f}', 'unexplained,', f'{1-math.exp(-(0.090+2*0.012-0.04)):.3f}', 'at two errors; with polarization', f'{1-math.exp(-(0.054+2*0.007-0.04)):.3f}')
print('dark_level with the faster growth rate (73.2 for 67.7), same share:', f'{5.24e-10*(73.2/67.7)**2:.2e}', 'J/m3')
print('ohms_near_mass: two metals fall alike to', f'{1.5e-15+1.96*2.7e-15:.1e}', '; their shares of light\'s force differ by some 1.9e-3 (1712.00483), so', f'{(1.5e-15+1.96*2.7e-15)/1.9e-3:.1e}')
