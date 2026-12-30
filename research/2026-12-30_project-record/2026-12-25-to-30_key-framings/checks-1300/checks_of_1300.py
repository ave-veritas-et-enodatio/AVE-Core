#!/usr/bin/env python3
"""Simple numbers of the two checks that ended at 13:00 Pacific on December 27, worked again.
Small part at a corner (9MI) and crooked corners (9MF).   python3 -I checks_of_1300.py"""
hbc = 1.054571817e-34 * 299792458.0
G, c4 = 6.67430e-11, 299792458.0**4
WIDE, OURS = 3.5e-29, 1e-31
P = {WIDE: 1769.0, OURS: 1769.0 * WIDE / OURS}
def J(p, what):
    a, b = p * P[WIDE], p * P[OURS]
    print("  %-62s %.3f pairs = %6.0f J at the widest, %8.0f J at 1e-31 m" % (what, p, a, b))
print("a pair: %.0f J and %.0f J" % (P[WIDE], P[OURS]))
print("the small part, one kind of particle")
for p, w in ((.065, "window for the first half unit, lower end"), (.12, "upper end"),
             (.10, "the price that was tried"), (.05, "a full turn, as tried"), (.111, "stored"),
             (.33, "two kinds at that price: stuck at a whole unit, higher by"),
             (.175, "two kinds, one price a port for all: lower end"), (.205, "upper end"),
             (.20, "two kinds end right at (first half unit)"), (.15, "and stick at"),
             (.030, "without a quarter of a cycle: beside the exact rule by up to"),
             (.017, "among plain neighbors, beside it even with the quarter"), (.019, "their own run")):
    J(p, w)
for g in (.963 / .368, 1.28 / .41):
    print("  the flicker's gain with two kinds: %.2f times" % g)
print("  a line of wrong walls, as a cosmic string, G x pull / c^4:")
for kinds in (1, 24):
    print("    %2d kind(s): %.1e to %.1e at 1e-31 m, %.1e to %.1e at the widest" % (kinds,
          *(kinds * G * x * P[s] / s / c4 for s in (OURS, WIDE) for x in (.108, .163))))
print("crooked corners, step over the length")
for p, w in ((.020, "cheapest single corner"), (.033, "cheapest on the author's own foams"), (.21, "mean, low"), (.35, "mean, high"),
             (.051, "two corners of one strong seam gain"), (.038, "second seam"), (.027, "third seam"),
             (.117, "the first one at a thousand times the step"), (.066, "the positron turned instead, first seam"),
             (.43, "second"), (.19, "third"), (.018, "lead, low"), (.079, "lead, high"),
             (.001, "ring signs the wrong way, low"), (.08, "high")):
    J(p, w)
n = 311 + 361 + 186
print("  corners tried one by one: 311 + 361 + 186 = %d" % n)
print("  joules at 3.7e-31 m against the widest: %.1f times" % (WIDE / 3.7e-31))
print("  an electron at rest: %.1e pairs at the widest, %.1e at 1e-31 m" % (8.187e-14 / P[WIDE], 8.187e-14 / P[OURS]))
