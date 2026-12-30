"""The same question as shell_reaches_point.py, now with the extra weight on swelling switched on (c_theta = 3(lambda-1)).

Jacobson and Pulakkat (2508.03106) show that after a shell of dust has become a point, on slices of even swelling in an empty universe
that grows, nothing fixes what comes next. They leave open if the slices pile up before that. Here the shell is followed with their law:
 inside : empty universe that grows, swelling K = 3/t, size a = t/sqrt(1+c/2), pace 1
 outside: r'^2 = F(r) = 1 - 2M/r + (c/18) K^2 r^2 + (K/3 - C/r^3)^2 r^2   (M and C change from slice to slice)
 shell  : rapidity x against the slices (x < 0 inward); jumps: C = -m R sinh x, r'_out = r'_in - m cosh x / R,
          pace gradient jump m cosh x (1+tanh^2 x)/R^2; motion by the mean of both sides.
Units G = c_light = 1. Run: python3 -I shell_with_weight.py
"""
import math

def F(r, M, C, K, c):
    return 1 - 2*M/r + (c/18)*K*K*r*r + (K/3 - C/r**3)**2*r*r

def rhs(R, x, t, m, c):
    a2 = t*t/(1 + c/2)
    rin = math.sqrt(1 + R*R/a2)
    ch, sh = math.cosh(x), math.sinh(x)
    v = sh/ch
    C = -m*R*sh
    dR = ch*R/t + sh*rin
    dx = -(0.5*m*ch*(1+v*v)/R**2*ch + (1/t + C/R**3)*sh)
    return dR, dx, ch

def outside(R, x, t, m, c):
    a2 = t*t/(1 + c/2); K = 3/t
    rin = math.sqrt(1 + R*R/a2)
    rout = rin - m*math.cosh(x)/R
    C = -m*R*math.sinh(x)
    M = (R/2)*(1 + (c/18)*K*K*R*R + (K/3 - C/R**3)**2*R*R - rout*rout)
    return M, C, K, rout

def reaches_out(R, M, C, K, c, rout):
    hi = max(60*abs(M)+20, 6*(abs(C)*3/K)**(1/3))
    def positive(a):
        n = 3000; q = (hi/a)**(1/n); r = a
        for _ in range(n):
            r *= q
            if F(r, M, C, K, c) <= 0: return False
        return True
    if rout > 0: return positive(R)
    n = 3000; q = (1e-3*R/R)**(1/n); r = R
    for _ in range(n):
        r2 = r*q
        if F(r2, M, C, K, c) <= 0:
            lo, up = r2, r
            for _ in range(50):
                mid = math.sqrt(lo*up)
                if F(mid, M, C, K, c) <= 0: lo = mid
                else: up = mid
            return positive(up*1.0005)
        r = r2
    return False

def follow(m, c, t0, R0, x0):
    R, x, t = R0, x0, t0
    good = None; M = None
    for step in range(400000):
        d = rhs(R, x, t, m, c)
        h = 0.004*min(R/abs(d[0]) if d[0] else 1e9, 1/abs(d[1]) if d[1] else 1e9, t/d[2])
        k1 = d
        k2 = rhs(R+h*k1[0]/2, x+h*k1[1]/2, t+h*k1[2]/2, m, c)
        R, x, t = R+h*k2[0], x+h*k2[1], t+h*k2[2]
        if R < 1e-3: return 'GETS TO A POINT (M = %.3f)' % M
        if R > 1e7: return 'flies apart'
        if step % 12 == 0:
            M, C, K, rout = outside(R, x, t, m, c)
            if R < 4*abs(M):
                if reaches_out(R, M, C, K, c, rout): good = R/M
                elif good is not None:
                    return 'loses the far away: M = %.3f, K M = %.2g, furthest in %.3f M' % (M, K*M, good)
                else:
                    return 'the slice at the first test runs into r = 0 (R = %.2f M)' % (R/M)
    return 'ran out of steps at R = %.3g' % R

if __name__ == '__main__':
    print('check against the exact case c = 0: known limits 1.438 (m = M, no growth)')
    print('   ', follow(1.0, 0.0, 1e6, 30.0, -math.asinh(math.sqrt((1+1/60)**2-1))))
    for c in (-1.0, -0.3, 0.012, 0.3, 1.0, 5.0):
        print('c_theta = %g' % c)
        for t0, R0, x0 in ((1e4, 10.0, 0.0), (100.0, 10.0, 0.0), (20.0, 5.0, 0.0), (5.0, 3.0, 0.0), (2.0, 2.0, 0.0), (1.0, 1.0, 0.3), (0.3, 0.5, 0.5)):
            print('   start: age %g, radius %g, speed %g -> %s' % (t0, R0, x0, follow(1.0, c, t0, R0, x0)))
