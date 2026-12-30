"""Rough sums for one lead of the literature table: how the families mix, from the four voxels at a corner.
No try under the stop rule: nothing here is a result. The group theory is textbook (C. S. Lam, arXiv 0809.1185).

Use: python3 -I corner_patterns.py
Four voxels meet at a corner. Only their differences count, and that leaves three patterns.
A turn round a seam passes three voxels on in a ring. A swap across a wall trades two.
The overlaps of the seam's patterns with a wall's pattern are the squares in one column of the neutrinos' mixing table.
"""
from cmath import exp, pi
from itertools import combinations
from math import sqrt

S13, S13E = 0.02212, 0.00055           # sin^2 of the third angle, global fit, normal order, arXiv 2612.18488
MEASURED = {                           # sin^2 of the first angle
    "JUNO alone, 207 days (arXiv 2609.37895)": (0.3036, 0.0064),
    "global fit of December 2026 (arXiv 2612.18488)": (0.3033, 0.0057),
    "NuFit 7.0 (arXiv 2612.27390)": (0.3039, 0.0054),
}

w = exp(2j * pi / 3)
seam = {                               # patterns that a turn round the seam of voxels 2, 3, 4 leaves alone but for a phase
    "one against three": [3 / sqrt(12)] + [-1 / sqrt(12)] * 3,
    "three-phase, forward": [0, 1 / sqrt(3), w / sqrt(3), w * w / sqrt(3)],
    "three-phase, backward": [0, 1 / sqrt(3), w * w / sqrt(3), w / sqrt(3)],
}


def overlap(a, b):
    return abs(sum(x.conjugate() * y for x, y in zip(map(complex, a), b))) ** 2


print("swaps of two voxels (one wall)")
for i, j in combinations(range(4), 2):
    p = [0.0] * 4
    p[i], p[j] = 1 / sqrt(2), -1 / sqrt(2)
    print(f"  voxels {i + 1} and {j + 1}:", " ".join(f"{overlap(s, p):.4f}" for s in seam.values()))
print("two swaps at once (two walls that face each other)")
for p in ([1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]):
    p = [x / 2 for x in p]
    print(" ", " ".join(f"{overlap(s, p):.4f}" for s in seam.values()))

print("what each gives for the first angle, sin^2, with the third angle as measured")
for name, first, second in (("wall of the odd voxel, as the lightest", 2 / 3, None), ("two walls at once, as the middle one", None, 1 / 3)):
    c13 = 1 - S13
    s12 = 1 - first / c13 if first else second / c13
    d = abs(s12 - (1 - (first or 0) / (c13 - S13E) if first else second / (c13 - S13E)))
    print(f"  {name}: {s12:.4f} +- {d:.4f}")
    for who, (m, e) in MEASURED.items():
        print(f"    {who}: {m} +- {e}, {abs(s12 - m) / e:.1f} sigma off")

# Going from corner to corner along a seam, three voxels stay and the fourth is new, so it has to take the free label.
# In print for any such net: M. Joswig, arXiv math/0102186 (all come back if every wall has an even number of sides).
print("handing the four labels along: once round a wall with n sides, the labels of the voxels around it come back")
for n in range(3, 9):
    labels = [3, 4]
    for _ in range(n):
        labels = [labels[1], labels[0]]
    print(f"  {n} sides:", "in place" if labels == [3, 4] else "swapped")
