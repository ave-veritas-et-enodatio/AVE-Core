# Question for a blind second reader (section 9PP, line Q2146). 2026-12-26, 15:10Z. None of my numbers is in here

**Setting.** A foam of voxels. A wall is dark, or it holds two half units of turning, one on each side, tied in one fixed state (half-turned about the wall's line, as in section 9PL; the two do NOT cancel). An end (electron or positron, two states of turning each) steps over a wall or is made there in a pair with its opposite. Each time that wall's tied pair comes or goes. No two ends in one state.
**The new thing.** A voxel here only asks that all half units on it, its walls' and its ends', are even in number. Nothing that they do costs anything: not how many they are, not which way they point.

**Part 1, by hand.** Is it true that then every wall's switch (dark to tied and back) commutes with all that happens, so that the levels are exactly those of free ends, with each wall open (+), turned over (-) or shut (0, two halves that are not tied), on any net? Is anything lost or doubled? Does "shut" ever pay?

**Part 2, it decides.** Which pattern of signs lies lowest for ONE kind (an electron with its positron), all levels below nought filled?
- One-particle table: h = [[A, B], [-B, -A]], or the same as singular values of q = A + B, with
  A = E - r * sum over walls of s_w t_w (step over w, both ways),
  B = sum over walls of s_w t_w (sigma . n_w) for a pair made over w, less its adjoint (so B is anti-Hermitian),
  n_w from voxel to voxel, s_w = +1 or -1 the wall's sign, t_w = 1 (walls alike) or the wall's area over the mean area (by area).
  Level of the box = 2 n E - (sum of the singular values of q), n voxels.
- Steps r = 0.850 with walls alike, 0.849 by area. Price E: the one at which an electron at rest costs nothing with all signs +. On Kelvin's foam E = 14 r. On a foam without order one price for all voxels, the lowest dip of the smallest singular value.
- Nets: Kelvin's foam (each voxel 14 neighbors: 8 along the cube's diagonals, 6 along its edges), and foams without order.
- Three walls meet at a seam. A seam is right if s1 s2 s3 = +1. Only seams count; whole sheets of walls turned over round the box change none.
**The question:** does a pattern with wrong seams lie lower than the one without? Please look for one as hard as you can: small repeats in full, chance starts on larger boxes, and patterns that you would bet on.

**If you like, part 3:** the same on the net of a foam's corners (four seams each, r = 0.75, E = 3), where the rings are the walls (4 and 6 corners on Kelvin's foam).

Please say what you find before you look at the branch. The test note is `research/2026-12-26_does-a-voxel-have-to-turn-as-one-piece-..._prereg.md` (commit c7a1b77f1); it has my reasons and my guess, so better read it last.
