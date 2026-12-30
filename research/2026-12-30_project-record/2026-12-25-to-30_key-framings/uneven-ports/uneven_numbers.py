"""Simple numbers of the uneven ports result (told 2026-12-26, 21:23 Pacific), worked again.
No model of a net in here: only units, limits and signs. Widest voxel, 3.5e-29 m."""
import math, itertools, random
hb, c, e, k = 1.054571817e-34, 299792458.0, 1.602176634e-19, 1.380649e-23
s = 3.5e-29
hop = hb*c/s                                   # one beat
print(f"one beat {hop:.1f} J; a step is half a beat on the cubic net {hop/2:.0f} J, three quarters on four ports {0.75*hop:.0f} J")

print("\n1. Joules from steps")
for name, st, unit in [("wall, four ports", 0.0556, .75), ("slanting walls, cubic", 0.049, .5), ("slanting walls, cubic", 0.101, .5),
                       ("walls, threads through the voxel", 0.00025, .75), ("walls, threads through the voxel", 0.030, .75),
                       ("left wave tied to its twin", 0.57, .75), ("left wave tied to its twin", 12.7, .75)]:
    print(f"   {name:34s} {st:8.5f} steps = {st*unit*hop:8.2f} J")

print("\n2. What the sky bears: (0.93 MeV)^3")
sky = (0.93e6*e)**3/(hb*c)**2
print(f"   {sky:.2e} J on a square meter, {sky*s*s:.1e} J a contact if one contact takes a voxel's width squared")
for J in (0.17, 38, 45):
    print(f"   {J} J a contact is {J/(sky*s*s):.1e} times that")

print("\n3. Copying: fewer than one miss in 1e28 at today's temperature")
for T in (2.725,):
    print(f"   a miss has to cost {k*T*math.log(1e28)/e*1e3:.1f} thousandths of an electron volt at {T} K")

print("\n4. Trim of the tie, against a neutrino under 0.45 eV")
for J in (390, 8600):
    print(f"   {J} J down to 0.45 eV is 1 part in {J/(0.45*e):.1e}")

print("\n5. A lean of 2e-16 to 2e-12 of a beat")
for x in (2e-16, 2e-12):
    print(f"   {x:g} beat = {x*hop/e/1e6:.3g} MeV")

print("\n6. Patches, if hands froze by themselves when the vacuum cooled through the cost of a miss")
T0 = k*2.725/e
for f in (1.0, 0.01):
    T = f*hop/e                                  # eV
    t = 2.42/math.sqrt(106.75)*(1e6/T)**2        # s, radiation era
    stretch = T/T0*(106.75/3.91)**(1/3)
    print(f"   a miss costs {f:g} beat: age {t:.1e} s, a patch of twice c times the age is {2*c*t*stretch:.0f} m across today")

print("\n7. The two speeds told against the told rule for where the slow one stops, g^2 sin(2 chi) = E0 u/4")
g, E0, u, chi = 0.6, 4.0, 1.0, math.radians(45)
r = 4*g*g*math.sin(2*chi)/(E0*u)
print(f"   by the rule the slow one is {r:.2f} of the way to a stop; (1.54-0.72)/(1.54+0.72) = {(1.54-0.72)/(1.54+0.72):.3f}")

print("\n8. Signs of a voxel's hand, the product of the six differences")
def hand(p):
    r = 1.0
    for i, j in itertools.combinations(range(4), 2):
        r *= p[i]-p[j]
    return r
random.seed(1)
ok = [0, 0, 0, 0]
for _ in range(10000):
    p = [random.gauss(0, 1) for _ in range(4)]
    m = [p[1], p[0], p[2], p[3]]                 # a mirror swaps two ports
    q = [-x for x in p]                          # plus and minus trade places
    ok[0] += math.isclose(hand(m), -hand(p), rel_tol=1e-9)
    ok[1] += math.isclose(hand(q), hand(p), rel_tol=1e-9)
    ok[2] += math.isclose(hand(q)*sum(q), -hand(p)*sum(p), rel_tol=1e-9)
    ok[3] += math.isclose(hand([-x for x in m])*-sum(m), hand(p)*sum(p), rel_tol=1e-9)
print(f"   turns over in a mirror: {ok[0]}; stays if all four biases turn over: {ok[1]}")
print(f"   hand times the net bias turns over in the trade: {ok[2]}; stays under both: {ok[3]}  (of 10000)")
