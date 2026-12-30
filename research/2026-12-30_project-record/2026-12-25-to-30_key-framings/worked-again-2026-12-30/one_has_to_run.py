"""Does something in the vacuum have to run? The sweep's pair rule (version 8, December 30, 2026) by another road.
Framings thread. Known physics' own symmetry read as a statement about a medium: consistency, no prediction.
Run: python3 -I one_has_to_run.py
"""
import numpy as np
rng = np.random.default_rng(1230)
pi = np.pi

print("1. FILM BACKWARD, IN TWO LINES. Light's law: d/dt (E, B) = J curl (E, B), J = [[0, 1], [-1, 0]] (c = 1)")
print("   A film run backward mixes E and B by a table M. It obeys the same law only if M J = -J M, so M = [[a, b], [b, -a]].")
J = np.array([[0., 1.], [-1., 0.]])
basis = [np.array(x, float).reshape(2, 2) for x in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
A = np.array([(m @ J + J @ m).ravel() for m in basis]).T
null = np.linalg.svd(A)[2][np.linalg.matrix_rank(A):]
print("   free entries left: %d. With the energy kept a^2 + b^2 = 1, so M is a mirror:" % len(null), end=" ")
worst = 0
for _ in range(1000):
    t = rng.uniform(0, 2 * pi); M = np.array([[np.cos(t), np.sin(t)], [np.sin(t), -np.cos(t)]])
    worst = max(worst, np.abs(np.sort(np.linalg.eigvalsh(M)) - [-1, 1]).max(), np.abs(M @ J + J @ M).max())
print("one mix of the two stays, the other turns (off by %.0e in 1,000 tries)." % worst)
print("   No magnet with one pole: div B = 0 has to stay so, so b = 0. Either E stays and B turns, or E turns and B stays.")
print("   What turns when the film runs backward is nought when nothing moves. So one of the two is a motion.")

print("2. DO HIDDEN PARTS HELP? Give light any number of hidden twins of the same beat, and let the film backward trade them")
def shares(n):
    """n waves of one beat, each with a strain q and a motion p. Any mix of them that keeps the law may be 'our' light."""
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); U = np.linalg.qr(Z)[0]
    e = np.concatenate([U[:, 0].real, U[:, 0].imag])                              # E as strains and motions
    g = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])  # the law: strain feeds motion, motion feeds strain
    b = g @ e                                                                      # B is what E turns into a quarter beat later
    return (e[:n]**2).sum(), (b[:n]**2).sum()
s = np.array([shares(n) for n in rng.integers(1, 9, size=10000)])
print("   10,000 media with 1 to 8 such waves: the standing share of E and the standing share of B add up to %.12f to %.12f" % (s.sum(1).min(), s.sum(1).max()))
print("   the most that both stand at once: %.3f and %.3f. So hidden parts can share the motion out, and never do without it." % tuple(s[np.argmax(s.min(1))]))

print("3. CONTROL, a medium with a motion built in: two kinds of charge that push each other round by gyrators")
n = 6; w = 1.0
q0 = np.array([1.0, 0.0]); G = w * J
def go(q, t, g): return np.array([[np.cos(w * t), g * np.sin(w * t)], [-g * np.sin(w * t), np.cos(w * t)]]) @ q
fwd = go(q0, 0.7, 1); print("   both fields are held charges (standing shares 1 and 1), and it swings: %.3f, %.3f after 0.7 of a beat's radian" % tuple(fwd))
back = go(fwd, 0.7, 1); print("   film backward with the gyrators left as they are: off by %.3f. With them turned round, too: off by %.0e" % (np.abs(back - q0).max(), np.abs(go(fwd, 0.7, -1) - q0).max()))

print("4. THE WEAK FORCE LEANS. It grips left-handed electrons and right-handed positrons")
grips = {('-', 'L'), ('+', 'R')}
for name, flip in (("the magnet's field runs", False), ("the charge's field runs", True)):
    out = {((q if not flip else {'-': '+', '+': '-'}[q]), h) for q, h in grips}      # turning and pace both turn round, so the hand stays
    print("   if %s, the film backward shows it gripping %s: %s" % (name, ' and '.join(sorted(a + b for a, b in out)), 'the same' if out == grips else 'the other ones'))
print("   (then a built-in motion has to tell left from right. What's left over in the first case: some 3 parts in 100,000, seen in kaons and B's)")

print("5. HOW MANY WAYS TO SWING, by what the medium minds")
def ways(squeeze, shear, turn):
    k = rng.normal(size=3); k /= np.linalg.norm(k); P = np.outer(k, k); T = np.eye(3) - P
    return int((np.linalg.eigvalsh(squeeze * P + shear * (np.eye(3) + P / 3) + turn * T) > 1e-9).sum())
print("   squeezed only: %d. Squeezed and sheared: %d. Turned only: %d" % (ways(1, 0, 0), ways(1, 1, 0), ways(0, 0, 1)))
def bend(h, k):
    tr = np.trace(h); kh = h @ k
    return 0.25 * (k @ k) * (h * h).sum() - 0.5 * kh @ kh + 0.5 * tr * (k @ kh) - 0.25 * (k @ k) * tr**2
sym = []
for i in range(3):
    for j in range(i, 3):
        m = np.zeros((3, 3)); m[i, j] = m[j, i] = 1.0 if i == j else 1 / np.sqrt(2); sym.append(m)
k = rng.normal(size=3); k /= np.linalg.norm(k)
Q = np.array([[0.5 * (bend(a + b, k) - bend(a, k) - bend(b, k)) for b in sym] for a in sym])
v = np.linalg.eigvalsh(Q); print("   bent only, the six ways to stretch space cost", np.round(v, 6) + 0.0, ": one under nought, three nothing, two left")

print("6. NUMBERS")
h, e, c, Gn = 6.62607015e-34, 1.602176634e-19, 299792458.0, 6.6743e-11
Je, Re = 5.861e33, 6.3781e6
print("   a phase goes round %.1f million million times a second for each volt" % (e / h / 1e12))
print("   the Earth's drag: %.2g m/s at the equator, %.2g J in it outside the Earth (J of turning %.3g kg m2/s, put in)" % (2 * Gn * Je / (c * Re)**2, Gn * Je**2 / (3 * c**2 * 6.371e6**3), Je))
