"""Step 6, opposite (a): what do circuit rules alone say about light in a magnet? Loss and delay belong together (Kramers and Kronig).
Borrowed: how light in a steady field crossed to it slows down and is swallowed, one electron line (Narozhny 1969; as in hep-th/0605130, eqs 40 and 88).
My own sums: is the delay at low rates the area under the loss at high rates, for each direction of light alone? 2026-12-30, after the freeze."""
import numpy as np
from scipy.special import airy
from scipy.integrate import quad
pi = np.pi
def weight(x, s):                     # s=+1: light along the magnet (7), s=-1: across it (4)
    u = x*(1-x); return u*(2+(1+3*s)*u)
norm = {s: quad(weight, 0, 1, args=(s,))[0] for s in (1, -1)}
print('at rate nought, along : across = %.6f : 4' % (4*norm[1]/norm[-1]))
xg, wg = np.polynomial.legendre.leggauss(400); X = .5*(xg+1); W = .5*wg
def loss(k, s):                       # loss part, over the delay at rate nought; k = (rate / electron's rest rate) x (magnet / 4.414e9 T)
    u = X*(1-X); z = (k*u)**(-2/3); aip = airy(z)[1]
    return float(np.sum(W*weight(X, s)*z*z*pi*(-aip))/norm[s])
t = np.linspace(np.log(1e-2), np.log(1e14), 40001); K = np.exp(t)
for s, nm in ((-1, 'across the magnet (4)'), (1, 'along it (7)')):
    y = np.array([loss(k, s) for k in K]); area = np.concatenate([[0], np.cumsum(.5*(y[1:]+y[:-1])*np.diff(t))])*2/pi
    q = [float(np.interp(f*area[-1], area, K)) for f in (.1, .5, .9)]
    print('  light %-22s delay at rate nought from the loss alone, over the delay itself: %.4f; smallest loss anywhere %.1e; a tenth, half, nine tenths of the area lie below k = %.1f, %.1f, %.0f' % (nm, area[-1], y.min(), *q))
    if s == 1: half = q
Bc, me = 4.41400522e9, .51099895e-6   # T, TeV
for B in (2.5, 5.3):
    print('  %.1f T: k = 1 is light of %.0f TeV; tenth, half, nine tenths of the area below %s TeV' % (B, me*Bc/B, ', '.join('%.0f' % (q*me*Bc/B) for q in half)))
# the same by hand: with z = (k u)^(-2/3), the area is 3 x integral of z(-Ai'(z)) = 3 x integral of Ai = 3 x 1/3 = 1, for every u, so for both directions
print('  by hand: 3 x integral of z(-Ai\') = %.6f' % (3*quad(lambda z: -z*airy(z)[1], 0, 40)[0]))
print('--- what is the smallest set of rules that fixes the sign?')
print('  1 no answer before the push, 2 light is only ever swallowed, never added to, 3 light of endless rate runs at c in the magnet too, 4 without the magnet nothing is swallowed at any rate')
# counter-case: drop rule 4. A stuff with a loss line of its own at rate g; the magnet takes a share h of it away. The change of the delay at low rates is minus h times that line's area.
g, st, h = 1., 1e-20, 1e-3
im = lambda y, a: a*(.05*g*y)/((g*g-y*y)**2+(.05*g*y)**2)
d0 = lambda a: 2/pi*quad(lambda y: im(y, a)/y, 0, 200, points=[1.], limit=400)[0]
print('  counter-case, rule 4 dropped: a loss line of area %.2e; the magnet takes a thousandth of it away: delay changes by %+.1e, so light speeds up' % (d0(st), d0(st*(1-h))-d0(st)))
print('--- the odds for the split, truth spread as PVLAS reads it, 4.8 +- 6.7 times the number, next meter +- a third')
from math import erf, sqrt, hypot
Phi = lambda z: .5*(1+erf(z/sqrt(2)))
now, dn, p = 4.76, 6.75, 1/3; t_ = hypot(dn, p); P = lambda k: Phi((1+k*p-now)/t_)-Phi((1-k*p-now)/t_)
print('  a wrong law still stands %.0f %%, is sunk %.0f %%' % (100*P(2), 100*(1-P(3))))
