"""Lines Q819 and Q820 (section 9HB): how many strands, and which charges. Counting only. Writes out/count.json. Run as: python3 gr_count.py"""
import itertools, json, os
from collections import Counter
from fractions import Fraction as F
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
# one wave on a strand: label up or down, spin up or down; weights in halves
ONE = [(a, b) for a in (1, -1) for b in (1, -1)]


def weights(n, alike):
    """Weights of one wave from each of n strands. alike: the strands come in the one combination that treats them all the same, so label and spin come in the fully even one."""
    it = itertools.combinations_with_replacement(ONE, n) if alike else itertools.product(ONE, repeat=n)
    return Counter((sum(x[0] for x in c), sum(x[1] for x in c)) for c in it)


def kinds(w, a, b):
    """How often label a/2 and spin b/2 come up, from the counts of weights."""
    return w[a, b] - w[a + 2, b] - w[a, b + 2] + w[a + 2, b + 2]


ways = {n: dict(alike=kinds(weights(n, True), 0, 0), unlike=kinds(weights(n, False), 0, 0)) for n in range(1, 9)}
partners = {}
for N in range(1, 10):
    y = [F(-1, 2)] + [F(1, 2 * N)] * N
    w = weights(N, True)
    partners[N] = dict(share=str(F(1, 2 * N)), charges=[str(F(1, 2 * N) + F(1, 2)), str(F(1, 2 * N) - F(1, 2))], adds_to=str(sum(y)), ways_to_end_together=kinds(w, 1, 1), plain_terms=sum(y[i] + y[j] == 0 for i, j in itertools.combinations(range(N + 1), 2)))
good = [N for N, r in partners.items() if r['ways_to_end_together'] and not r['plain_terms']]
load = lambda ys: sum(2 * v * v + F(1, 2) for v in ys)


def sets(n, shares):
    """Sets of n strands with an electron's in them, shares that add to nought and no two that a plain term can join."""
    for rest in itertools.combinations_with_replacement(shares, n - 1):
        ys = (F(-1, 2),) + rest
        if sum(ys) == 0 and not any(a + b == 0 for a, b in itertools.combinations(ys, 2)):
            yield ys


whole = [F(k, 2) for k in range(-9, 10, 2)]
W = {n: sorted(sets(n, whole), key=load) for n in (2, 4)}
twelfth = [F(k, 12) for k in range(-30, 31)]
T = sorted(sets(4, twelfth), key=load)
show = lambda ys: dict(shares=[str(v) for v in ys], charges=[[str(v + F(1, 2)), str(v - F(1, 2))] for v in ys], load=str(load(ys)))
res = dict(Q819_ways=ways, Q819_partners=partners, Q819_even_count_and_no_plain_term=good, Q820_whole_two_strands=len(W[2]), Q820_whole_four_strands=len(W[4]), Q820_whole_first=[show(v) for v in W[4][:3]], Q820_twelfths=len(T), Q820_twelfths_first=[show(v) for v in T[:3]])
json.dump(res, open(os.path.join(HERE, 'out', 'count.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
