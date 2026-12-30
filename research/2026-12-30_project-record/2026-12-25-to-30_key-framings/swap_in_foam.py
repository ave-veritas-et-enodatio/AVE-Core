"""One rearrangement in foam that fills space (Dec 25, 10:42 Pacific). Counting only.
A seam (edge) joins two corners. At a corner 4 voxels, 4 seams and 6 walls meet. Shrink the seam to a point."""
from itertools import combinations
around=("A","B","C"); ends=("top","bottom")
corner1=set(around)|{ends[0]}; corner2=set(around)|{ends[1]}
print("voxels at each corner:",len(corner1),"walls:",len(list(combinations(corner1,2))))
allv=corner1|corner2; print("voxels that meet when the seam is a point:",len(allv))
walls_before={frozenset(p) for c in (corner1,corner2) for p in combinations(c,2)}
# after: the three voxels round the seam no longer share it; a three-sided wall top|bottom opens, with three new corners
corners_after=[{"top","bottom",a,b} for a,b in combinations(around,2)]
walls_after={frozenset(p) for c in corners_after for p in combinations(c,2)}
print("walls before",len(walls_before),"after",len(walls_after),"gained",[tuple(sorted(w)) for w in walls_after-walls_before],"lost",[tuple(sorted(w)) for w in walls_before-walls_after])
# every pair that touches the changed wall is still joined through the three others
for a in around: assert frozenset(("top",a)) in walls_before&walls_after and frozenset(("bottom",a)) in walls_before&walls_after
print("top and bottom stay joined through each of",around,"whether their own wall is open or shut")
# a line left on a wall whose area shrinks: energy goes as gap/area
for f in (1,.1,.01,.001): print("wall area x%-6g -> energy of a line left on it x%g"%(f,1/f))
# an electron turning in a magnet
e=1.602176634e-19; me=9.1093837e-31; from math import pi
print("electron in 1 T turns %.1f billion times a second"%(2.00231930436*e/(4*pi*me)/1e9))
