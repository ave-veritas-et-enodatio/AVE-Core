# By counting: do the flip rule's own switches leave anything over, and what does a half unit at each corner add?
# A net: V corners, E seams, 4 electron states a corner. Rule at each corner: lit seams plus ends is even. Counted one by one on small nets, against electrons that exclude by decree times the signs of the rings.
import itertools
nets = {"two corners, four seams": (2, [(0, 1)] * 4), "three corners, six seams": (3, [(0, 1), (0, 1), (1, 2), (1, 2), (2, 0), (2, 0)])}
for name, (V, E) in nets.items():
    switches = 0
    for lit in itertools.product((0, 1), repeat=len(E)):
        odd = [sum(l for l, e in zip(lit, E) if v in e) % 2 for v in range(V)]
        n = 1
        for o in odd: n *= sum(1 for s in itertools.product((0, 1), repeat=4) if sum(s) % 2 == o)
        switches += n
    electrons = sum(1 for s in itertools.product((0, 1), repeat=4 * V) if sum(s) % 2 == 0)
    rings = 2 ** (len(E) - V + 1)
    print(f"{name}: states of the switches {switches}, electrons that exclude {electrons} times ring signs {rings} = {electrons * rings}; with a half unit at each corner {switches * 2 ** V}, that's {switches * 2 ** V // (electrons * rings)} times too many")
