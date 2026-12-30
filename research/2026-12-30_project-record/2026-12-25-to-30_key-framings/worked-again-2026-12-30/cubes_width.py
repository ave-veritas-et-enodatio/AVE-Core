"""How wide may the cubes of neat rows be, if the Crab nebula's electrons mustn't outrun their own light? By hand, December 30, 2026.
Light's short waves fall behind: beat^2 = (pace k)^2 (1 - lag (k w)^2), w the width.
An electron of push p sheds a share x of it as light if energy and push both allow it:
  (lag/2) x^3 p^3 w^2  >  (m^2 / 2p) x / (1 - x)      ->   lag w^2 > (m^2 / p^4) / (x^2 (1 - x)),  smallest at x = 2/3: 27/4.
'any' hop: the electron may fall behind by as much again as its weight makes it, so 27/2.
Lag on cubes: edge 1/12, face 1/24, corner 1/36 if the clock simply runs. If a step in time counts like a step along the rows, 1/12 more for each.
An electron that circles in a magnetic field sweeps a ring of directions. Every such ring passes a direction at least as bad as the face's.
Borrowed: known physics' law for light and electrons, 2.3 PeV for the Crab's fastest electrons (2111.06545). Assumed: rows stand still, no seam feels the next one."""
from math import sqrt, pi, cos, sin
import random
unit = 0.51099895e6*1.973269804e-7/2.3e15**2
print('m c^2 hbar c / p^2 = %.3e m' % unit)
for name, l in (('clock simply runs', 1/24), ('steps in time like steps along the rows', 1/8)):
    print('%-42s any hop %.2e m, textbook hop %.2e m' % (name, unit*sqrt(13.5/l), unit*sqrt(6.75/l)))
random.seed(1); worst = 9
for _ in range(4000):
    z = 2*random.random()-1; ph = 2*pi*random.random(); r = sqrt(1-z*z); n = (r*cos(ph), r*sin(ph), z)
    a = (1,0,0) if abs(n[0]) < .8 else (0,1,0)
    u = [a[1]*n[2]-a[2]*n[1], a[2]*n[0]-a[0]*n[2], a[0]*n[1]-a[1]*n[0]]; s = sqrt(sum(t*t for t in u)); u = [t/s for t in u]
    v = [n[1]*u[2]-n[2]*u[1], n[2]*u[0]-n[0]*u[2], n[0]*u[1]-n[1]*u[0]]
    worst = min(worst, max(sum((u[i]*cos(q)+v[i]*sin(q))**4 for i in range(3)) for q in [k*pi/90 for k in range(90)]))
print('sum of fourth powers of the direction: edge 1, face 0.5, corner 0.333. Every ring reaches at least %.2f' % worst)
