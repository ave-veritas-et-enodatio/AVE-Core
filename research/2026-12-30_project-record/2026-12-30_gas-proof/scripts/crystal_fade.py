"""How far would light get as the sideways sound of a crystal of hard balls 1e-31 m wide? Asked for by the second reading, 2026-12-30.
Borrowed: computed tables for hard balls (no size of their own: ball width, ball weight and warmth are 1), arXiv 2311.00757, tables II, IV and V,
last column (endless crystal). Cross-check: arXiv 2312.11697, tables II to VII, where the fade is read off the waves themselves.
Sideways wave: pace = root(stiffness / density), fade in time = stickiness / (2 density) x (2 pi / wave)^2, so it runs
  X = (pace / fade number) x wave^2 / (4 pi^2 x ball width)        until its height is down to 1/2.7.
My picks: the pace of the wave is set to light's, and the plain laws are carried down to 1e-31 m, where nobody has tested them. Nothing steps in time.
Run: python3 crystal_fade.py"""
from math import pi, sqrt
ly = 9.4607e15; d = 1e-31; green = 5.0e-7; ray = 1.98644586e-25/(12.2e12*1.602176634e-19)
#        n       push     C11      C12      C44      eta11   eta12   eta44
T = [(1.037, 11.545,   71.66,   19.67,   44.58,   3.237, -1.097,   4.209),
     (1.1,   14.594,  116.98,   31.50,   70.77,   3.658, -1.615,   5.365),
     (1.2,   23.362,  291.82,   75.58,  180.77,   5.543, -2.709,   8.671),
     (1.3,   47.778, 1167.51,  287.39,  740.82,  10.895, -5.432,  17.955),
     (1.4,  417.288, 84213.0, 20051.0, 55769.0,  95.78, -47.89,  154.96)]
other = {(1.037, 'cube edge, both'): (5.64, 2.03), (1.037, 'face diagonal, softer'): (3.73, 1.04), (1.037, 'space diagonal, both'): (4.46, 1.37),
         (1.3, 'cube edge, both'): (23.09, 6.91), (1.3, 'face diagonal, softer'): (17.37, 3.14), (1.3, 'space diagonal, both'): (19.46, 4.39)}
lo, hi = 1e99, 0
print('filling  wave runs along         pace    fade number   green light gets, light years   12.2 TeV ray, m')
for n, p, c11, c12, c44, e11, e12, e44 in T:
    b11, b12, b44 = c11 - p, c12 + p, c44 - p
    for name, b, e in (('cube edge, both', b44, e44), ('face diagonal, softer', (b11 - b12)/2, (e11 - e12)/2), ('space diagonal, both', (b11 - b12 + b44)/3, (e11 - e12 + e44)/3)):
        c, g = sqrt(b/n), e/(2*n); X = c/g*green**2/(4*pi**2*d); Y = c/g*ray**2/(4*pi**2*d); lo, hi = min(lo, X), max(hi, X)
        if (n, name) in other: co, go = other[n, name]; assert abs(c/co - 1) < 0.01 and abs(g/go - 1) < 0.03, (n, name, c, g)
        print('%4.0f %%   %-22s %7.2f %9.2f %18.1f %28.1e' % (100*pi*n/6, name, c, g, X/ly, Y))
print('\ngreen light, 5.0e-7 m: %.1f to %.1f light years. The other paper agrees within 1 percent in pace and 3 in fade where both have a value.' % (lo/ly, hi/ly))
