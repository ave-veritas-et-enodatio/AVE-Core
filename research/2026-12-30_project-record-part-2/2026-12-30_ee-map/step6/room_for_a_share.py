"""Step 6, after the audit: how much room is there for a share of a medium's own that fades above a rate Lam? 2026-12-30. Rough sums of mine.
Borrowed: the law of 1936 as a local law, L = a [ (E^2-B^2)^2 + 7 (E.B)^2 ], natural units, a = 2 alpha^2/(45 m^4).
A share 's times the electron's own' has the same shape. 'Along only' has the second bracket alone. Sharp stop at r = 1/Lam."""
from math import pi, sin, sqrt
from scipy.integrate import quad
al, m, hc, h = 1/137.035999, .51099895, 197.32698, 4.135667e-15   # m in MeV, hc in MeV fm
print('A. hydrogen\'s lowest level (sees the first bracket only)')
unit = 4*al**7*m*1e6/(225*pi)/h
for Lam in (.511, 1, 3, 5, 10, 30): print('   same size, fades at %5.1f MeV: shift %.3g kHz' % (Lam, unit*(Lam/m)**2/1e3))
print('B. light of 2.754 MeV scattered by the field of a plutonium nucleus, Z = 94 (sees both brackets: 4 and 7)')
Z, w = 94, 2.754
def amp(Lam, deg, part=11.):            # fm; forward weights 4 and 7, mean over directions, form factor of 1/r^4 cut at 1/Lam
    D = 2*w*sin(deg*pi/360); rc = 1/Lam                 # 1/MeV
    g = 1. if deg == 0 else rc*quad(lambda r: sin(D*r)/(D*r**3), rc, 400*rc, limit=2000)[0]
    return w*w*(part/2)*(al/(90*pi))*(4/3)*(Z*al)**2/al*al*Lam/m**4*g*hc
el0 = 73/2304*al*(Z*al)**2*w*w/m**3*hc
print('   the electron\'s own, low-rate law carried up to 2.754 MeV, straight ahead: %.2f fm (real one is smaller, its loop fades)' % el0)
for Lam in (1, 2.754, 5, 10):
    print('   same size, fades at %6.3f MeV: ' % Lam + ', '.join('%d deg %.2f fm = %.3g mb/sr' % (d, amp(Lam, d), 10*amp(Lam, d)**2) for d in (0, 60, 90, 120)) + '; along only, 90 deg %.3g mb/sr' % (10*amp(Lam, 90, 7.)**2))
