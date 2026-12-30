"""One cell of the grid with continuous time: is the gap between its two lowest levels passive in the stiffness?

Energy = K/beta + beta V.  K is the electric part (the Casimir number of the state on the cell's edge, up to a
real factor that only rescales beta), V = 1 - Re tr U / n is the magnetic part.  Neither is ever negative, so
each level by itself is passive in beta in the whole right half-plane (level_passive in Confine/Passive.lean),
as the impedance of a network of capacitors and inductors is in the frequency.  The gap is the difference of
two levels.  Where two levels meet at a complex beta the gap has a branch point, and it isn't passive there.

The script follows the two lowest even levels from real beta round an arc to the point where they meet.
Two known values test it: for light's cell, a pendulum, Mathieu's equation has this point at |q| = 2 |beta^2| =
1.4688, and for two phases at |q| = 8 |beta^2| = 6.9290, both at beta turned by 45 degrees.
Needs numpy.
"""
import cmath, math
import numpy as np

def light(N):
    A = np.zeros((N, N))
    for n in range(N - 1): A[n, n+1] = A[n+1, n] = 1
    A[0, 1] = A[1, 0] = math.sqrt(2)                      # even states only
    return np.diag([float(n*n) for n in range(N)]), np.eye(N) - A/2
def two(N):
    A = np.zeros((N, N))
    for n in range(N - 1): A[n, n+1] = A[n+1, n] = 1
    return np.diag([n*(n + 2)/4 for n in range(N)]), np.eye(N) - A/2
def three(N):
    st = [(p, q) for p in range(N) for q in range(N) if p + q < N]
    ix = {s: i for i, s in enumerate(st)}
    K = np.diag([(p*p + q*q + p*q)/3 + p + q for p, q in st])
    A = np.zeros((len(st),)*2)
    for (p, q), i in ix.items():
        for t in ((p + 1, q), (p - 1, q + 1), (p, q - 1)):
            if t in ix: A[ix[t], i] += 1
    V = np.eye(len(st)) - (A + A.T)/6
    B = []                                                # even under exchange of a phase and its reverse
    for p, q in st:
        v = np.zeros(len(st))
        if p == q: v[ix[p, q]] = 1
        elif p < q: v[ix[p, q]] = v[ix[q, p]] = math.sqrt(.5)
        else: continue
        B.append(v)
    B = np.array(B)
    return B @ K @ B.T, B @ V @ B.T

def follow(K, V, z0, z1, pair, steps=60):
    """follow two levels of K + z V along a straight line from z0 to z1"""
    for i in range(1, steps + 1):
        e = np.linalg.eigvals(K + (z0 + (z1 - z0)*i/steps)*V)
        a = int(np.argmin(abs(e - pair[0]))); rest = np.delete(e, a)
        pair = (e[a], rest[int(np.argmin(abs(rest - pair[1])))])
    return pair
def meet(K, V, z):
    """a zero of (difference of the two lowest levels)^2, a smooth function of z = beta^2, by the secant method"""
    def g(z):
        e = np.sort(np.linalg.eigvalsh(K + abs(z)*V))[:2]
        n = 40                                            # round the arc from the real axis, keeping both levels
        pair, w = (complex(e[0]), complex(e[1])), complex(abs(z))
        for i in range(1, n + 1):
            w1 = abs(z)*cmath.exp(1j*cmath.phase(z)*i/n)
            pair = follow(K, V, w, w1, pair, 1); w = w1
        return (pair[0] - pair[1])**2
    a, b = z, z*(1 + .01j); fa, fb = g(a), g(b)
    for _ in range(40):
        c = b - fb*(b - a)/(fb - fa)
        a, fa, b, fb = b, fb, c, g(c)
        if abs(b - a) < 1e-11*abs(b) or fb == fa: break
    return b, abs(fb)

if __name__ == "__main__":
    for name, make, N, z in (("light, a pendulum", light, 24, .7j), ("two phases", two, 24, .85j),
                             ("three phases", three, 13, .72j)):
        for M in (N, N + 4):
            K, V = make(M)
            z1, err = meet(K, V, z)
            e = np.sort(np.linalg.eigvalsh(K + abs(z1)*V))
            print(f"{name:18s} {len(K):4d} states: the two lowest even levels meet at |beta^2| = {abs(z1):.5f},"
                  f" beta turned by {math.degrees(cmath.phase(z1))/2:.3f} degrees"
                  f"   (difference^2 left {err:.0e}, at real beta the gap x beta there is {e[1]-e[0]:.3f})")
