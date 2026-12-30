"""Counting again: section 9CP (spin thread, Dec 26, 00:12Z), a line with two wires.
An end is four whole numbers (n1, m1, n2, m2): line ends n and partner ends m in wires 1 and 2.
Exclusion of a bundle: (-1)^(n1 m1 + n2 m2). Whole turns two bundles see of each other:
sum of n_i m_i' - m_i n_i'. Film backwards: n stays, m turns round, and with a swap the wires trade places.
A bundle b fills the vacuum: loose is what sees no turn of b, counted up to b. Written without looking at the
thread's scripts, from the words of its note."""
import itertools, math
def excl(a): return (a[0]*a[1] + a[2]*a[3]) % 2
def turns(a, b): return a[0]*b[1]-a[1]*b[0] + a[2]*b[3]-a[3]*b[2]
def film(a, swap): return (a[2], -a[3], a[0], -a[1]) if swap else (a[0], -a[1], a[2], -a[3])
neg = lambda a: tuple(-x for x in a)
def same(a, c, b):
    d = [x-y for x, y in zip(a, c)]
    i = next(i for i in range(4) if b[i])
    if d[i] % b[i]: return False
    t = d[i]//b[i]
    return all(x == t*y for x, y in zip(d, b))
R = range(-5, 6)
bundles = []
for b in itertools.product(R, repeat=4):
    if not any(b) or math.gcd(*[abs(x) for x in b]) != 1 or excl(b): continue
    f = film(b, True)
    if f != b and f != neg(b): continue
    if neg(b) in bundles: continue
    bundles.append(b)
print("bundles the film leaves as they are (two wires, up to 5 of a sort):", len(bundles))
res = {"line's end excludes": 0, "partner's end excludes": 0, "neither": 0, "both": 0}
small = []
S = range(-6, 7)
vecs = [a for a in itertools.product(S, repeat=4) if any(a)]
for b in bundles:
    loose = [a for a in vecs if turns(a, b) == 0 and not same(a, (0,)*4, b)]
    plus = [a for a in loose if same(film(a, True), a, b)]
    minus = [a for a in loose if same(film(a, True), neg(a), b)]
    # an excluding end exists among those that are their own film image / turned round by the film?
    l, p = any(excl(a) for a in plus), any(excl(a) for a in minus)
    res["both" if l and p else "line's end excludes" if l else "partner's end excludes" if p else "neither"] += 1
    if l: small.append((sum(abs(x) for x in b), b))
print(res)
print("smallest with a line's end that excludes:", sorted(small)[:2])
one = 0; tot = 0
for b in [(1, 0), (0, 1), None]:
    for a in itertools.product(range(-9, 10), repeat=2):
        if a == (0, 0): continue
        if b and a[0]*b[1]-a[1]*b[0]: continue
        fa = (a[0], -a[1])
        d = (fa[0]-a[0], fa[1]-a[1])
        if d != (0, 0) and not (b and d[0]*b[1]-d[1]*b[0] == 0): continue
        tot += 1; one += a[0]*a[1] % 2
print("one wire: own film image and excluding", one, "of", tot)
print("a part and its film image see an odd number of turns, two wires:", sum(turns(a, film(a, True)) % 2 for a in vecs), "of", len(vecs))
hbarc = 3.16152677e-26; e = 1.602176634e-19; d = 3.5e-29
hop = hbarc/(2*d)
print(f"one hop {hop:.0f} J = {hop/e/1e9:.2e} GeV; 56 to 82 hops = {56*hop:.0f} to {82*hop:.0f} J, {28} to {41} beats, {56*hop/8.187e-14:.1e} to {82*hop/8.187e-14:.1e} electrons")
