# own sums behind V3 (the mirror isn't tested) and V4 (the Earth's turning), by hand, nothing stepped in time
from math import pi,sqrt,cos,radians
import numpy as np
G=6.6743e-11;c=299792458.;h=6.62607015e-34;hbar=h/(2*pi);Ms=1.98847e30;yr=3.15576e7;mas=pi/180/3600/1e3

print('V3. How heavy may a wave be before the edge passes the mirror?')
# A small wave turns about one part outside the edge (hand.py: 1.05 parts). One part a, measured by a ruler, is a^2/(4 rs) in radius.
# A wave of energy E that weighs moves the edge out by 2 G E/c^4. So the room is E = a^2 c^4/(8 G rs).
a=1e-31
for M in(68.,):
    rs=2*G*M*Ms/c**2; E=a*a*c**4/(8*G*rs)
    print('  %.0f suns, parts of %.0e m: room %.2e J, one quantum of %.2e Hz; a quantum of green light (2.3 eV) is %.1e times more'%(M,a,E,E/h,2.3*1.602e-19/E))
    for W in(1e46,1e47): print('  a merger\'s wave of %.0e J: %.0e times over, moves the edge by %.2f km'%(W,W/E,2*G*W/c**4/1e3))

print('V4a. The Earth\'s turning and the gyroscope of Gravity Probe B (polar orbit, 642 km up)')
# Schiff 1960: turning rate = (G/(c^2 r^3)) (3 n (J.n) - J), n = direction to the gyroscope. It comes from the part of the law that
# differs for the two ways round (g_0i). It's odd in J. If links are alike both ways, a pattern at rest reads the same with time run backward,
# while J turns over, so nothing odd in J is left and the rate from the turning is 0, whatever slows or stretches.
# Needs: parts keep their places, links alike both ways, the pattern stays as it is, light and matter follow one law.
J=5.86e33; r=(6371.0+642.0)*1e3
t=np.linspace(0,2*pi,100001)[:-1]; n=np.c_[np.cos(t),0*t,np.sin(t)]; Jv=np.array([0,0,J])
rate=(G/(c*c*r**3)*(3*n*(n@Jv)[:,None]-Jv)).mean(0)[2]
due=rate*yr/mas*cos(radians(16.84))   # the guide star stands 16.84 degrees north
print('  due by hand %.1f thousandths of an arcsecond a year (the paper says 39.2), measured 37.2 +- 7.2, with links alike both ways 0.0: off by %.1f times the error'%(due,37.2/7.2))
Ue=G*5.972e24/(6.371e6*c*c)
print('  lean at the ground: 4 U v/c = %.1e for 370 km/s, about %.1e for the turning'%(4*Ue*370e3/c,2*G*J/(c**3*6.371e6**2)))

print('V4b. A state of rest: alpha_1 without a lean')
# Post-Newtonian form: g_0i = -(4g+3+a1-a2)/2 V_i - (1+a2)/2 W_i in the frame at rest (all other parameters 0). V_i-W_i can be shifted
# away by the choice of clocks. So no lean for moving loads means (4g+3+a1-a2)+(1+a2)=0, that is a1 = -4(1+g).
for g,w in((0,'gravity slows the parts alone'),(1,'light bends in full')):
    a1=-4*(1+g); print('  g=%d (%s): alpha_1 = %d, over the limit of about 4e-5 by %.0e'%(g,w,a1,abs(a1)/4e-5))
