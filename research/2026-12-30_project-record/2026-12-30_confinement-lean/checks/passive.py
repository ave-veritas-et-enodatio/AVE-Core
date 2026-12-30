"""Is the signal's rate of dying off a passive function of the grid step?  Two small tests.

Passive (positive-real): f(s), the rate per grid step, can be followed to complex grid steps s in a disc
|s - r| < r, and its real part never turns negative there.  Confine/Passive.lean: then at least half of
f(r)/r, what f gives in meters, survives on every finer grid, and f(s)(2r-s)/s can only grow as s gets smaller.

1. Two models in two dimensions that can be solved when they have many components.  Spins with N
   components: the gap equation gives beta as a function of w, the squared mass,
       beta(w) = mean of 1/(w + 4 - 2 cos k1 - 2 cos k2) = 1/AGM(4 + w, sqrt(w (8 + w))),
   and the rate along an axis is M = 2 asinh(sqrt(w)/2).  Many-component Gross-Neveu with naive fermions
   has the same equation with w = 4 sigma^2, and its rate is asinh(sigma) = M/2.  So one sum serves for
   both, and this is one check and not two.  The step is s = sqrt(32) exp(-2 pi beta), so that M/s goes to one
   on fine grids.  It can't show the danger, because here the two resting states don't mix.
   In the second model the poles of the whole box sit at half of the 90 degree line (gross_neveu.py).
2. Published glueball masses for three-phase color (arXiv 2007.06422, tables 1 and 7 to 13).  They are
   known at real grid steps only, so all they can test is that f(s)(2r-s)/s never falls as s gets smaller.
   Two rulers for the step: from the pull, and the textbook's.  With the textbook's next term, 1 + 1.14/beta, the
   rate isn't passive in the textbook's step in any disc (textbook_rate_not_passive in the Lean file).
Evidence at best, not proof.  Plain Python, no packages.
"""
import cmath, math

def agm(a, b):
    for _ in range(60):
        a1 = (a + b)/2
        g = cmath.sqrt(a*b)
        if abs(a1 - g) > abs(a1 + g): g = -g
        a, b = a1, g
        if abs(a - b) < 1e-15*abs(a): break
    return a
def beta(w):
    w = complex(w)
    return 1/agm(4 + w, cmath.sqrt(w)*cmath.sqrt(8 + w))
def step(w):  return math.sqrt(32)*cmath.exp(-2*math.pi*beta(w))
def rate(w):  return 2*cmath.asinh(cmath.sqrt(w)/2)
def brute(w, n=1500):
    c = [2 - 2*math.cos(2*math.pi*(i + .5)/n) for i in range(n)]
    return sum(1/(w + x + y) for x in c for y in c)/n**2

if __name__ == "__main__":
    print("the formula against the plain sum, w = 0.5 + 0.7i:", f"{beta(.5+.7j):.10f}", f"{brute(.5+.7j, 400):.10f}")
    print("1. The gap followed to complex grid steps, in the two models")
    print("   where the signal starts to run (w on its cut) the step has turned by this much:")
    for x in (1e-6, 1e-3, 1e-2, .1, .5, 1, 2, 3):
        s = step(complex(-x, 1e-300))
        print(f"     w = -{x:<7}  |s| = {abs(s):.4g}   {math.degrees(cmath.phase(s)):.4f} degrees")

    def solve(s, w):
        for _ in range(100):
            h = 1e-6*abs(w)
            d = (step(w) - s)*2*h/(step(w + h) - step(w - h))
            if abs(d) > .3*abs(w): d *= .3*abs(w)/abs(d)
            w -= d
            if abs(d) < 1e-13*abs(w): return w
        return None
    def rim(r, n=2000, inside=1e-3):
        """walk round the rim from its right end, following the gap; the smallest Re f(s)/Re s"""
        rho = r*(1 - inside)
        w = 4*r*r if r < .3 else 1.0
        w = solve(r, complex(r*r)); f_r = rate(w).real
        for i in range(1, 201): w = solve(r + rho*i/200, w)
        low, at, turn = math.inf, 0, 0
        for i in range(1, n + 1):
            s = r + rho*cmath.exp(1j*math.pi*i/n)
            w1 = solve(s, w)
            if w1 is None or (w1.real < 0 and w1.imag < 0): return f_r, None, i/n*180, 0
            w = w1
            q = rate(w).real/s.real
            if q < low: low, at = q, math.degrees(cmath.phase(s))
            turn = max(turn, math.degrees(cmath.phase(s)))
        return f_r, low, at, turn
    print("   smallest Re f(s) / Re s on the rim of the disc |s - r| < r; passive where it is positive:")
    for r in (.01, .05, .1, .3, .6, 1.0):
        f_r, low, at, turn = rim(r)
        if low is None: print(f"     r = {r:<5} f(r) = {f_r:.4f}   branch lost at {at:.1f} degrees round the rim")
        else: print(f"     r = {r:<5} f(r) = {f_r:.4f}   smallest {low:+.4f} where the step has turned {at:.1f} degrees"
                    f" (largest turn on the rim {turn:.1f})")

    print()
    print("2. Published masses for color, 0++ glueball")
    b  = [5.6924, 5.80, 5.8941, 5.99, 6.0625, 6.235, 6.3380, 6.50]
    rs = [0.3999, 0.31666, 0.26118, 0.21982, 0.19472, 0.15003, 0.12928, 0.10383]      # step x root of the pull
    m0 = [.987, .908, .7991, .7045, .6365, .4969, .4276, .3474]                       # rate per step
    def two_loop(b): return (8*math.pi**2*b/33)**(51/121)*math.exp(-4*math.pi**2*b/33)
    ts = [two_loop(x) for x in b]
    print("   beta     rate     rate/step (from the pull)   rate/step (textbook)   root of the pull/step (textbook)")
    for i in range(len(b)):
        print(f"   {b[i]:<7}  {m0[i]:.4f}   {m0[i]/rs[i]:.3f}                       {m0[i]/ts[i]:6.1f}"
              f"                 {rs[i]/ts[i]:6.1f}")
    def largest_r(s, f):
        """largest r for which f(s)(2r-s)/s never falls as s gets smaller, over all pairs"""
        best = math.inf
        for i in range(len(s)):
            for j in range(i + 1, len(s)):           # s[j] < s[i]
                A, B = f[i]/s[i], f[j]/s[j]          # B (2r - s_j) >= A (2r - s_i)
                if A > B: best = min(best, (A*s[i] - B*s[j])/(2*(A - B)))
        return best
    for name, s, f in (("gap, step from the pull", rs, m0), ("gap, textbook step", ts, m0),
                       ("root of the pull, textbook step", ts, rs)):
        R = largest_r(s, f)
        print(f"   {name}: passed for every disc up to r = {R/s[0]:.2f} times the coarsest step")
