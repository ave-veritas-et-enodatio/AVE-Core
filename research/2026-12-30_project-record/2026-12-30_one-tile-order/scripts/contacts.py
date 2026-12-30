"""Kinds of contact and neighbors a side in the one-shape order (Chair44), counted on 4,096 parts grown by the rule."""
import sys; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from chair import *
import collections
T = grow(4); own = {}
for q, (G, t) in enumerate(T):
    for c in map(tuple, cells(G, t)): own[c] = q
one, two = set(), set(); rel = lambda a, b: tuple((a[0].T @ b[0]).ravel()) + tuple(a[0].T @ (b[1] - a[1]))
nb = [set() for _ in T]; inside = [True] * len(T)
for c, q in own.items():
    for d in range(3):
        for s in (1, -1):
            c2 = list(c); c2[d] += s; r = own.get(tuple(c2))
            if r is None: inside[q] = False
            elif r != q:
                nb[q].add(r)
                if s == 1: a, b = T[q], T[r]; one |= {rel(a, b), rel(b, a)}; two.add(min(rel(a, b), rel(b, a)))
cnt = collections.Counter(len(nb[q]) for q in range(len(T)) if inside[q]); n = sum(cnt.values())
print('kinds of contact seen from one side', len(one), ', counted once for each pair', len(two))
print('neighbors on a side, inner parts:', dict(cnt), 'mean', sum(k * v for k, v in cnt.items()) / n, 'of', n)
