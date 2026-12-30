"""Does superfluid helium-3 (phase A) carry waves of ONE hand only? A small exact model, not linearized near the points.

One atom's wave and one hole's wave, mixed by the pairs (Bogoliubov). Units: atom's mass = 1, p_F = 1, hbar = 1, so mu = 1/2.
    H = (p^2/2 - 1/2) t3 + c (p.e1) t1 - s c (p.e2) t2        l = e1 x e2 is the axis of the liquid
The axis is slowly turned from place to place: e2 = y, e1 = (cos a, 0, -sin a), a = B y. The waves feel that as a magnet of
strength B along z (their "vector potential" is p_F l). A half of one hand has one branch that crosses zero energy, and it runs
one way only. So the direction in which a branch crosses at each point tells the hand times the charge.
  phase A:       both spins have s = +1
  planar phase:  one spin has s = +1, the other s = -1 (textbook), both hands at each point
Asked: how many branches cross at each of the two points p_z = +1 and -1, and which way?
Then: the two points in A, are they two things or one thing counted twice?
Run: python3 -I left_only.py     (numpy)
"""
import numpy as np

def H(px, pz, B, c, s, L=160.0, n=640):
    y = np.linspace(-L/2, L/2, n); h = y[1]-y[0]
    a = B*y
    D = (np.diag(np.ones(n-1), 1) - np.diag(np.ones(n-1), -1))/(2*h)      # d/dy
    lap = (np.diag(np.ones(n-1), 1) + np.diag(np.ones(n-1), -1) - 2*np.eye(n))/h**2
    xi = 0.5*(px*px + pz*pz - 1)*np.eye(n) - 0.5*lap
    pe1 = np.diag(px*np.cos(a) - pz*np.sin(a))
    py = -1j*D
    top = np.hstack([xi, c*pe1 + 1j*s*c*py])      # a t1 - b t2 has upper right corner a + i b
    bot = np.hstack([c*pe1 - 1j*s*c*py, -xi])
    return y, np.vstack([top, bot])

def branches(pz, B, c, s):
    """levels near zero that sit in the middle of the block, away from its walls"""
    y, M = H(0.0, pz, B, c, s)
    w, v = np.linalg.eigh(M)
    n = len(y); out = []
    gap = c*np.sqrt(2*B)                         # first step of the ladder in that magnet
    for i in np.where(abs(w) < 0.8*gap)[0]:
        d = abs(v[:n, i])**2 + abs(v[n:, i])**2
        if d[abs(y) < 40].sum() > 0.9: out.append(w[i])
    return out, gap

if __name__ == '__main__':
    B, c = 0.01, 0.1
    for name, s in (('s = +1 (phase A, both spins)', 1), ('s = -1 (the other spin of the planar phase)', -1)):
        print(name)
        for p0 in (1.0, -1.0):
            rows = []
            for dp in (-0.009, -0.006, -0.003, 0.0, 0.003, 0.006, 0.009):
                e, gap = branches(p0+dp, B, c, s)
                rows.append((p0+dp, e))
            print('   near p_z = %+.0f, first step of the ladder %.4f:' % (p0, gap))
            for pz, e in rows: print('      p_z = %+.3f  levels in the middle: %s' % (pz, ', '.join('%+.4f' % x for x in e) or 'none'))
            one = [(pz, e[0]) for pz, e in rows if len(e) == 1]
            if len(one) > 2:
                P = np.polyfit([o[0] for o in one], [o[1] for o in one], 1)
                print('      one branch, slope %+.3f, crosses zero at p_z = %+.3f' % (P[0], -P[1]/P[0]))
    # the two points: one thing counted twice? The map psi(p) -> t1 psi*(-p) turns H(p) into -H(-p) for opposite spins, up to a sign of c.
    rng = np.random.default_rng(1)
    t1 = np.array([[0, 1], [1, 0]]); worst = 0
    for _ in range(2000):
        p = rng.normal(size=3); th = rng.uniform(-1, 1)
        def h(p, s=1):
            x = 0.5*(p@p - 1); a = 0.1*(p[0]*np.cos(th) - p[2]*np.sin(th)); b = 0.1*s*p[1]
            return np.array([[x, a+1j*b], [a-1j*b, -x]])
        A = t1 @ h(-p).conj() @ t1
        worst = max(worst, abs(A + h(p)).max())
    print('largest entry of  t1 H*(-p) t1 + H(p)  in 2,000 random places: %.1e' % worst)
    print('nought means: what sits at one point is the antiparticle of what sits at the other (with the other spin)')
