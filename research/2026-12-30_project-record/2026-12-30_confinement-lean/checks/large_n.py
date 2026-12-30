# Large-N O(N) model in two dimensions (nearest neighbours): where does the response lose analyticity
# at complex coupling, and is that the quarter-turn line of its own mass gap?
# It is the edge of the endless box, not poles of finite boxes.  Meurice found this line in 2009 (arXiv 0907.2980).
# gap equation: beta = int d2k/(2pi)^2 1/(m2 + 2(1-cos k1) + 2(1-cos k2)) = 2/(pi (4+m2)) K(k=4/(4+m2)),
# K(k) = pi/(2 agm(1, sqrt(1-k^2))).  Along an axis the decay rate per step is m = 2 asinh(sqrt(m2)/2).
import cmath, math
def agm(a, b):
    for _ in range(60):
        a, b = (a+b)/2, cmath.sqrt(a*b) if (cmath.sqrt(a*b)*((a+b)/2).conjugate()).real >= 0 else -cmath.sqrt(a*b)
        if abs(a-b) < 1e-15*abs(a): break
    return a
def beta(m2):
    k = 4/(4+m2)
    return 2/(math.pi*(4+m2))*math.pi/(2*agm(1, cmath.sqrt(1-k*k)))
def direct(m2, n=2000):   # the sum over one direction by hand, the other exactly; an independent check
    tot = 0
    for i in range(n):
        a = m2 + 2 - 2*math.cos(2*math.pi*(i+0.5)/n) + 2
        r = cmath.sqrt(a*a-4)
        if (r*a.conjugate()).real < 0 if isinstance(a, complex) else False: r = -r
        tot += 1/r
    return tot/n
print("on the axis: m2, beta by formula, beta by direct sum, 32 exp(-4 pi beta)")
for m2 in (1.0, 0.1, 0.001):
    b = beta(complex(m2)).real
    print("  %8.4f  %.6f  %.6f  %.6f" % (m2, b, direct(complex(m2)).real, 32*math.exp(-4*math.pi*b)))
print("edge of the pole-free region: m2 on the cut, -s + i0")
print("   s         Re beta   |Im beta|    direct sum (s + 0.01 i)")
for s in (2, 1, 0.5, 0.1, 0.01, 1e-4, 1e-6):
    z = beta(complex(-s, 1e-12*s))
    d = direct(complex(-s, 0.01)) if s >= 0.1 else None
    print("  %-9g %.5f   %.5f    %s" % (s, z.real, abs(z.imag), "%.3f %.3f" % (d.real, abs(d.imag)) if d else ""))
print("phase of the gap m on that edge, in degrees:")
for s in (1, 0.01, 1e-6):
    m = 2*cmath.asinh(cmath.sqrt(complex(-s, 1e-12*s))/2)
    print("  s = %-8g %.3f" % (s, math.degrees(cmath.phase(m))))
print("quarter-turn line of this model, step exp(-2 pi beta): pi/(2*2 pi) = 0.25")
