"""Own check of the simple numbers of test 13 (does dark energy's level drift?).
Nothing here is read from the other thread's scripts. Put in: the best fits as that note quotes them
(w0, wa, h, matter), the level 5.25e-10 J/m3, Planck's constant, light's speed. Runs in a few seconds."""
import math
from fractions import Fraction

LEVEL = 5.25e-10            # J/m3, measured
H0_UNIT = 1/3.0856775814913673e19   # 1 km/s/Mpc in 1/s
GYR = 3.15576e16
HBAR_EV = 6.582119569e-16
OR_H2 = 4.15e-5             # light and light neutrinos today, times h squared

def rho(z, w0, wa):
    a = 1/(1+z)
    return a**(-3*(1+w0+wa))*math.exp(-3*wa*(1-a))

def w(z, w0, wa):
    return w0 + wa*z/(1+z)

def E(z, om, lev, h):
    orr = OR_H2/h**2
    return math.sqrt(om*(1+z)**3 + orr*(1+z)**4 + (1-om-orr)*lev(z))

def back(z, om, lev, h, n=4000):
    """years back to redshift z, Simpson in ln(1+z)"""
    x1 = math.log(1+z); s = 0
    for i in range(n+1):
        x = x1*i/n
        c = 1 if i in (0, n) else (4 if i % 2 else 2)
        s += c/E(math.expm1(x), om, lev, h)
    return s*x1/n/3/(100*h*H0_UNIT)/GYR

def sigma2(gain):
    """gain in chi squared for two more dials -> sigma"""
    p = math.exp(-gain/2)
    lo, hi = 0, 10
    for _ in range(80):
        m = (lo+hi)/2
        if math.erfc(m/math.sqrt(2)) > p: lo = m
        else: hi = m
    return lo

fits = {  # name: w0, wa, h, matter, gain, as the note gives them
 'no supernovae': (-0.451, -1.62, 0.6839, 0.3003, 7.86),
 'Pantheon+':     (-0.828, -0.58, 0.6825, 0.3021, 10.12),
 'Union3.1':      (-0.756, -0.81, 0.6832, 0.3012, 9.92),
 'DES-Dovekie':   (-0.821, -0.64, 0.6825, 0.3022, 10.73),
}
print('1. THE ROOM')
steady = lambda z: 1.0
print('   younger than redshift 0.5: %.4f of the room; the pull pays %.3f e-10 J of %.2f, there before %.3f' % (
    1-1/1.5**3, LEVEL*(1-1/1.5**3)*1e10, LEVEL*1e10, LEVEL/1.5**3*1e10))
for z in (0.417, 0.5, 1.0): print('   steady level, matter 0.302, h 0.683: redshift %.3f is %.2f billion years ago' % (z, back(z, .302, steady, .683)))
print('   steady: age %.2f billion years; younger than the Sun (redshift 0.417): %.1f %% of the room' % (back(3000, .302, steady, .683, 40000), 100*(1-1/1.417**3)))

print('2. TWO NUMBERS')
for name, (w0, wa, h, om, gain) in fits.items():
    lev = lambda z: rho(z, w0, wa)
    x = (-1-w0)/wa                      # z/(1+z) where w is -1
    zp = x/(1-x)
    # ledger since redshift 0.5, per cubic meter of today's room: stored(z) = level(z)*a^3; pull pays -w*level*dV
    n = 20000; pay = 0
    for i in range(n):
        a = (1/1.5) + (1-1/1.5)*(i+.5)/n
        z = 1/a-1
        pay += -w(z, w0, wa)*lev(z)*3*a*a*(1-1/1.5)/n
    before = lev(.5)/1.5**3
    print('   %-14s -w now %.3f, at 1 %.3f; highest %.1f %% over today at redshift %.2f, %.1f billion years ago; at 0.5 %.3f, at 2 %.2f; gain %.1f is %.2f sigma'
          % (name, -w0, -w(1, w0, wa), 100*(lev(zp)-1), zp, back(zp, om, lev, h), lev(.5), lev(2), gain, sigma2(gain)))
    print('   %-14s there before %.3f + the pull %.3f = %.3f e-10 J' % ('', before*LEVEL*1e10, pay*LEVEL*1e10, (before+pay)*LEVEL*1e10))
    # a new voxel cost most, against what one holds TODAY: the top of -w*level
    best = max(((-w(z/1000, w0, wa)*lev(z/1000)), z/1000) for z in range(0, 3000))
    print('   %-14s a new voxel cost most at redshift %.2f, %.1f billion years ago, %.2f of what one holds today' % ('', best[1], back(best[1], om, lev, h), best[0]))
print('   sigma for a gain of 6.2: %.2f, 11.8: %.2f' % (sigma2(6.2), sigma2(11.8)))

print('3. RARE MEANS SHARP')
n = math.log(1e54)
print('   once in 1e54 beats: a steepness of ln(1e54) = %.1f' % n)
Ehalf = E(.5, .302, steady, .683)
print('   coming in late: the pull has to climb with the pace of growth, (%.3f)^(1/%.0f): %.2f %% since redshift 0.5' % (Ehalf, n, 100*(Ehalf**(1/n)-1)))
t0 = back(3000, .302, steady, .683, 40000); t5 = t0-back(.5, .302, steady, .683)
print('   old ones that slip: level goes as time^(-1/%.0f), time %.2f to %.2f: %.2f %%' % (n-1, t5, t0, 100*((t0/t5)**(1/(n-1))-1)))

print('4. SIZE OF THE VOXELS')
for lv in (1.083, 1.086, 1.129):
    print('   level %.3f at redshift 0.5: size up by %.1f to %.1f %% (level as 1/size^4 to 1/size^3)' % (lv, 100*(lv**.25-1), 100*(lv**(1/3)-1)))

print('5. A LEAK')
for name, tau, h, om in (('Pantheon+', 67, .6825, .3021), ('Union3.1', 89, .6832, .3012), ('DES-Dovekie', 75, .6825, .3022)):
    # level leaks at 1/tau into dark heat; both together hold 5.25 today. Heat that thins like matter (3) or like light (4)
    H = 100*h*H0_UNIT*GYR
    orr = OR_H2/h**2; ode = 1-om-orr
    for kind, word in ((3, 'like matter'), (4, 'like light')):
     def run(L0, zstart=30, n=60000):
         # forward from zstart with vacuum L0 (in units of today's total) and no heat
         x = -math.log(1+zstart); dx = -x/n; L, q = L0, 0.0; at5 = None
         work = 0.0; a3 = None
         for i in range(n):
             def f(x, L, q):
                 e = math.sqrt(om*math.exp(-3*x)+orr*math.exp(-4*x)+ode*(L+q))
                 return -L/(tau*H*e), L/(tau*H*e)-kind*q
             k1 = f(x, L, q); k2 = f(x+dx/2, L+dx/2*k1[0], q+dx/2*k1[1])
             L, q = L+dx*k2[0], q+dx*k2[1]; x += dx
             if at5 is None and x >= -math.log(1.5): at5 = L+q
         return L, q, at5
     lo, hi = 1.0, 1.6
     for _ in range(18):
         m = (lo+hi)/2; L, q, at5 = run(m, n=6000)
         if L+q < 1: lo = m
         else: hi = m
     L, q, at5 = run((lo+hi)/2)
     print('   %-12s leak %.0f billion years, heat that thins %s: heat today %.3f e-10 J/m3 = %.1f %% of the level = %.0f times the oldest light; level at 0.5 %.3f; there before %.3f, the pull %.3f'
           % (name, tau, word, q*LEVEL*1e10, 100*q, q*LEVEL/4.17e-14, at5, at5/1.5**3*LEVEL*1e10, (1-at5/1.5**3)*LEVEL*1e10))
aT = 7.565733e-16*2.7255**4
print('   the oldest light holds %.3g J/m3' % aT)

print('6. ONE BEAT OF THE WHOLE VACUUM')
print('   today\'s pace of growth as a beat: %.2e eV; a voxel at 3.5e-29 m beats at %.2e eV, %.1f powers of ten more than 1.05e-33 eV'
      % (HBAR_EV*68.3*H0_UNIT, HBAR_EV*299792458/3.5e-29, math.log10(HBAR_EV*299792458/3.5e-29/1.05e-33)))
print('7. THE LEVEL AGAINST LIGHT\'S NOISE at 3.5e-29 m')
print('   10,200 J a voxel over (3.5e-29 m)^3 = %.2e J/m3; the level is %.1e of it' % (10200/3.5e-29**3, LEVEL/(10200/3.5e-29**3)))
