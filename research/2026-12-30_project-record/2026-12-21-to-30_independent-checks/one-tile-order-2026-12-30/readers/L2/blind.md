# L2, own sum before opening any script (written 2026-12-30, 16:51 UTC; read so far: SHEET.md, result.md, questions.md)

## What symmetry fixes
Expand the squared pace of light, (w/k)^2, in powers of ks. The term with (ks)^p is a form of power p+2 in the direction. It has a skew part (scalar) and a split part (the two sideways waves). Free numbers left by the point group (own count by characters, own/t6.py):
| group | power 0 | (ks)^2 | (ks)^4 |
|---|---|---|---|
| cubes, all mirrors | 0 skew, 0 split | 1, 1 | 2, 2 |
| tetrahedral with a mirror point (dry ice) | 0, 0 | 1, 2 | 3, 4 |
| sixfold | 1, 1 | 2, 2 | 4, 4 |
| icosahedral, one hand or two | 0, 0 | 0, 0 | 1, 1 |
So an icosahedral order has neither skew nor split at (ks)^2, exactly, whatever the links, PROVIDED the strengths follow the order's own symmetry (strength set by the kind of surroundings, not by direction) and the box is not strained. Every crystal is ALLOWED a skew at (ks)^2. Allowed is not forced. "Every repeating order keeps one" is false as a law: the skew is one number, and with two kinds of link that number can pass through nought.

## Counter-cases, worked
1. Voltage wave on Kelvin's cells, by hand: 8 hexagon links give g_h (a^4/2)(3k^4 - 2 sum k_i^4), 6 square links give 2 g_s a^4 sum k_i^4. Nought exactly at g_h = 2 g_s.
2. Light on the same net, equal coils (own/t1.py): skew and split BOTH nought at exactly 2 to 1; lag 0.0220 in (w/k)^2. Area over gap gives 3 to 1, not 2 to 1: there skew 0.0055, split up to 0.00827 (on the face diagonal). So two to one is a setting picked by hand, not what the geometry gives.
3. At (ks)^4 Kelvin's two to one still has a skew (100: +0.00032, 110: -0.00019, 111: +0.00017).
4. Both powers nought on a repeating order: YES.
   - Voltage wave on the cube lattice, plain positive links to neighbors (100), (110), (111), (200) with strengths 16:8:2:1: no skew at (ks)^2 nor at (ks)^4 (exact, linear equations). Lag stays, 0.1.
   - Light on plain cubes, coils and links that feel the next ones in line (g_i = 1 + y_i/12 + y_i^2/90, y_i = 4 sin^2(k_i s/2); coil matrix g_i, link matrix 1/(g_j g_k); positive everywhere, so lossless and stable): no skew, no split AND NO LAG through (ks)^4. Any finite power can be had this way. Never all powers on a finite reach.
   - Light with plain links only, one strength each: 6 conditions (2 at (ks)^2, 4 at (ks)^4), so at least 7 to 8 kinds of link needed; search on a 16-cell net running (see answer).
## Turning (own/t3.py, t3b.py: cubes with lopsided parts, links up to 4 to 1)
- Power 0: unevenness of the pull in a box of L cubes. Chair rule 0.0042, 0.00048, 0.00006, 0.000007 for L = 4, 8, 16, 32. Random corner turns 0.044, 0.015, 0.006, 0.0016. Random axis turns 0.18, 0.067, 0.019, 0.011. Rows turned by hand (2x2x2, corners in) 0 exactly. Rows axis = (x+y+z) mod 3: 0.021 and stays. So turning does it, also at random, slower (box to the power -3/2). But not every turned row does it: the turned order has to have cubic or tetrahedral symmetry (or balanced counts).
- Skew at (ks)^2, in (w/k)^2: cubes 1/18 = 0.0556; chair rule 0.0591 (2 to 1), 0.0694 (4 to 1); rows 0.065, 0.086; random corners 0.054, 0.051. All near cubes, because the parts still sit on a cube lattice and turn by quarter turns.
- Split at (ks)^2 on the face diagonal (on 100 and 111 symmetry hides it): plain cubes 0, chair rule 0.0006 to 0.003 (2 to 1), 0.0098 (4 to 1), rows 0.014, 0.046, random corners below 0.001. Turning by quarter turns does NOT force it to nought. Random turning averages it away here.
- Lag: turning never touches it (it has no direction). Lopsided links raise it: 0.067 to 0.147 against 0.050. With plain positive links and lumped parts it cannot be nought; with coupled links it can (4 above).
## Worry about units, to check in the scripts
result.md: "SKEW: the pace differs", "lag b (ks)^2 of the pace". Cubes: 0.0556 = 1/18 and 0.050 = 1/20 are parts of the SQUARED pace. In the pace itself they are half: 1/36 = 0.0278 and 0.025. Also s: "side of a cube with one part's room"; a part of the one-shape order is seven cubes, so per part (ks)^2 is 3.66 times larger and its skew 0.0556/3.66 = 0.015. Which s was used?
