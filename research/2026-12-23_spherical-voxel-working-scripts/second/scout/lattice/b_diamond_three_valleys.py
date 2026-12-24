"""Diamond net with a two-state unit that turns about the normal of the corner it goes round
(a plain hop on each contact, plus a two-step hop with a turn: the Fu-Kane-Mele form).
No half turn through any ring.  Fixed 4x4 matrix H(k).  Checks:
 1. at half filling the levels meet at the three X points and nowhere else (four-fold, linear);
 2. the rest rate each meeting gets from the strengths of the four kinds of contact;
 3. the one-speed condition on the two-step hop; 4. a level on the two colours."""
import itertools
import numpy as np
np.set_printoptions(precision=5, suppress=True, linewidth=160)
d = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 4.0
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
I2 = np.eye(2)

def H(k, t=(1, 1, 1, 1), lam=0.125, stag=0.0):
    f = sum(t[n] * np.exp(1j * k @ d[n]) for n in range(4))
    u = np.zeros(3)
    for m in range(4):
        for n in range(m + 1, 4):
            u += -2 * 16 * lam * np.sin(k @ (d[m] - d[n])) * np.cross(d[m], d[n])
    us = sum(u[i] * sig[i] for i in range(3))
    top = np.hstack([us + stag * I2, f * I2])
    bot = np.hstack([np.conj(f) * I2, -us - stag * I2])
    return np.vstack([top, bot])

X = [2 * np.pi * np.eye(3)[i] for i in range(3)]
for i in range(3):
    print("levels at X^%s:" % "xyz"[i], np.round(np.linalg.eigvalsh(H(X[i])), 12))

# 1. where else do the middle levels meet?  E^2 = |f|^2 + |u|^2; scan the zone on a grid of the conventional cube
def gap(k, **kw):
    e = np.linalg.eigvalsh(H(k, **kw))
    return e[2] - e[1]
n = 40
ks = np.linspace(-2 * np.pi, 2 * np.pi, n, endpoint=False)
small = []
for a, b, c in itertools.product(ks, repeat=3):
    g = gap(np.array([a, b, c]))
    if g < 0.15:
        small.append((g, np.array([a, b, c])))
# refine each to a local minimum, and reduce modulo the reciprocal lattice to X^x, X^y, X^z
def refine(k):
    step = 0.1
    for it in range(400):
        best = (gap(k), None)
        for s in itertools.product((-1, 0, 1), repeat=3):
            kk = k + step * np.array(s)
            g = gap(kk)
            if g < best[0] - 1e-15:
                best = (g, kk)
        if best[1] is None:
            step /= 2
        else:
            k = best[1]
        if step < 1e-9:
            break
    return gap(k), k
found = {}
for g, k in small:
    g2, k2 = refine(k)
    if g2 < 1e-6:
        # classify: k/(2 pi) should be integer vector with odd sum of ... X points: one odd-type coordinate
        v = np.round(k2 / (2 * np.pi), 4)
        par = tuple(int(round(x)) % 2 for x in v)
        ok = np.abs(v - np.round(v)).max() < 1e-3
        found[(par, ok)] = found.get((par, ok), 0) + 1
    else:
        found[("nonzero minimum", round(g2, 3))] = found.get(("nonzero minimum", round(g2, 3)), 0) + 1
print("zero-gap places found (parity pattern of k/2pi, on integer point?):", found)

# linear, and the speeds
for i in range(3):
    for j in range(3):
        q = np.zeros(3); q[j] = 1e-5
        e = np.linalg.eigvalsh(H(X[i] + q))
        print(f"  at X^{'xyz'[i]}, slope along {'xyz'[j]}: {abs(e[-1]) / 1e-5:.5f}  (lam = 0.125)")
# speed across is proportional to lam: find lam for one speed
q = np.array([0, 1e-5, 0])
v_perp = lambda lam: abs(np.linalg.eigvalsh(H(X[0] + q, lam=lam))[-1]) / 1e-5
print("speed across at lam=1:", v_perp(1.0), " -> one speed needs two-step hop over plain hop =", 1.0 / v_perp(1.0))

# 2. links from the four kinds of contact
rng = np.random.default_rng(0)
print("\nrest rates at X^x, X^y, X^z from contact strengths 1 + delta_n:")
for trial in range(3):
    dl = 0.01 * rng.normal(size=4)
    t = 1 + dl
    m = [abs(np.linalg.eigvalsh(H(X[i], t=t))[-1]) for i in range(3)]
    pred = [abs(dl[0] + dl[1] - dl[2] - dl[3]), abs(dl[0] - dl[1] + dl[2] - dl[3]), abs(dl[0] - dl[1] - dl[2] + dl[3])]
    print("  computed", np.round(m, 8), " formula |d0+d1-d2-d3| etc.", np.round(pred, 8))
# clean? check E = sqrt(v^2 q^2 + m^2) near X^x with lam tuned for one speed
lam1 = 1.0 / v_perp(1.0)
dl = np.array([0.004, 0.001, -0.002, 0.0005]); t = 1 + dl
m = [abs(np.linalg.eigvalsh(H(X[i], t=t, lam=lam1))[-1]) for i in range(3)]
worst = 0
for trial in range(50):
    q = rng.normal(size=3); q *= 2e-3 / np.linalg.norm(q)
    for i in range(3):
        e = np.linalg.eigvalsh(H(X[i] + q, t=t, lam=lam1))
        worst = max(worst, abs(abs(e[-1]) - np.sqrt(m[i] ** 2 + (2e-3) ** 2)) / m[i], abs(e[-1] + e[0]), abs(e[3] - e[2]))
print("with one speed: three rest rates", np.round(m, 6), "; largest miss from sqrt(v^2q^2+m^2), relative:", f"{worst:.1e}")

# the vector reading: delta_n = u . d_n * 4 (the two colours displaced against each other by u)
u = np.array([0.001, 0.02, 0.3]) * 0.01
dl = 4 * d @ u
m = [abs(np.linalg.eigvalsh(H(X[i], t=1 + dl))[-1]) for i in range(3)]
print("contacts changed in proportion to u.d_n with u =", u, ": rest rates", np.round(m, 8), " = 4 |u_x|,|u_y|,|u_z|:", np.round(4 * np.abs(u), 8))
# u along a cube axis: the other two exactly linkless?  (finite size, exact matrix)
dl = 4 * d @ np.array([0, 0, 0.05])
print("u along z, size 0.05: gaps at X^x, X^y, X^z:", [round(abs(np.linalg.eigvalsh(H(X[i], t=1 + dl))[-1]), 10) for i in range(3)])
# is there still a zero somewhere near X^x (does the meeting move rather than open)?
g, kk = refine(X[0] + np.array([0.01, 0.02, -0.01]))
tt = 1 + dl
def gap_t(k): 
    e = np.linalg.eigvalsh(H(k, t=tt)); return e[2] - e[1]
gap_save = gap
gap = gap_t
g, kk = refine(X[0] + np.array([0.01, 0.02, -0.01]))
print("  least gap near X^x with u along z:", f"{g:.2e}", "at k - X^x =", np.round(kk - X[0], 5))
gap = gap_save

# 4. level on the two colours (breaks the inversion through a contact's middle)
for i in range(3):
    print(f"two-colour level 0.01 at X^{'xyz'[i]}:", np.round(np.linalg.eigvalsh(H(X[i], stag=0.01)), 6))
q = np.array([3e-3, -2e-3, 1e-3])
print("  near X^x with two-colour level 0.01:", np.round(np.linalg.eigvalsh(H(X[0] + q, stag=0.01, lam=lam1)), 6), " sqrt(m^2+q^2)=", round(np.sqrt(1e-4 + q @ q), 6))
