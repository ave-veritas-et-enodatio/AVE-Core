"""Does a falling shell of dust ever get to a point on slices whose swelling is the same everywhere?

Setting of Jacobson and Pulakkat (2508.03106): inside the shell an empty universe that grows (slices are hyperboloids of age tau,
swelling 3/tau), outside a hole of mass M. Here without the extra weight (c_theta = 0), so the spacetime is known exactly and only
the slices are asked for. Units G = c = M = 1. m = rest mass of the shell.
Shell: sqrt(1+R'^2) = 1/m + m/(2R) inside, 1/m - m/(2R) outside (R' by the shell's own time).
The slice's unit normal is the same on both sides of the shell, which fixes C = m R sinh(eta).
Outside, r'^2 = F(r) = 1 - 2/r + (r/tau - C/r^2)^2.
A slice through the shell at R gets out to far away if
  - it starts outward (slope > 0) and F > 0 for every r > R, or
  - it starts inward (slope < 0), F has a root r_t < R (a throat), and F > 0 for every r > r_t.
If neither holds, the slice runs into r = 0 outside the shell and has no far away. With the pace held at 1 far away the slices pile up
before that. (Put right after the check of 10:48 UTC: this script, like the paper, has pace 1 inside, and then it can't be 1 far away.)
Run: python3 -I shell_reaches_point.py
"""
import math

def geom(R, m, tau):
    Ein = 1/m + m/(2*R); Eout = 1/m - m/(2*R)
    Rd = -math.sqrt(max(Ein*Ein - 1, 0.0))
    sh = R/tau; ch = math.sqrt(1 + sh*sh)
    sheta = sh*Ein - ch*Rd; cheta = ch*Ein - sh*Rd
    return m*R*sheta, sheta*Rd + cheta*Eout

def F(r, C, tau):
    return 1 - 2/r + (r/tau - C/r**2)**2

def reaches_out(R, C, slope, tau):
    hi = max(30.0, 4*(C*tau)**(1/3))
    def positive(a):
        n = 6000
        q = (hi/a)**(1/n); r = a
        for _ in range(n):
            r *= q
            if F(r, C, tau) <= 0: return False
        return True
    if slope > 0:
        return positive(R)
    r = R; n = 6000                                    # look inward for the throat
    q = (1e-3/R)**(1/n)
    for _ in range(n):
        r2 = r*q
        if F(r2, C, tau) <= 0:
            a, b = r2, r
            for _ in range(60):
                c = math.sqrt(a*b)
                if F(c, C, tau) <= 0: a = c
                else: b = c
            return positive(b*1.0005)
        r = r2
    return False

def time_left(R, m):
    n = 400; T = 0.0
    for i in range(n):
        x = ((i+0.5)/n)**2*R; dx = R*(((i+1)/n)**2-(i/n)**2)
        e = 1/m + m/(2*x)
        T += dx*e/math.sqrt(max(e*e-1, 1e-14))
    return T

def follow(m, tau_end):
    Rmax = m*m/(2*(m-1)) if m > 1 else 40.0
    R = min(Rmax*0.9995, 40.0); ok_seen = False; last = None
    while R > 2e-3:
        Tm = tau_end - time_left(R, m); t2 = Tm*Tm - R*R
        if Tm > 0 and t2 > 0:
            tau = math.sqrt(t2)
            C, slope = geom(R, m, tau)
            ok = reaches_out(R, C, slope, tau)
            if ok: ok_seen = True; last = R
            elif ok_seen: return 'stops, the shell never gets further in than %.3f' % last
        R *= 0.985
    return 'GETS TO A POINT' if ok_seen else 'no good slice found at all'

if __name__ == '__main__':
    print('widest = widest radius of the shell; age = age of the inside, in units of GM/c^3, when the shell would be a point')
    for m in (0.3, 0.7, 1.0, 1.127, 1.3, 1.5, 1.62, 1.8, 1.95):
        widest = '%.2f' % (m*m/(2*(m-1))) if m > 1 else 'no limit'
        print('m = %.3f, widest %s' % (m, widest))
        for a in (3, 6, 12, 30, 100, 1e4, 1e12):
            print('    age %8g: %s' % (a, follow(m, a)))
