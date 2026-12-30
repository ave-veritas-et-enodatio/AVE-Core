# My own notes, 16:42Z, before any reader (point 3, the burst)
- The paper (1303.4186, read in full from arXiv's dataset): polarized share above 60% at 68%, above 33% at 90%, 16% at 99%; 250-800 keV; z 0.57 to 2.10 at 90%, best 1.33.
- For two STRAIGHT waves that part, light at an angle to the axes loses only the piece at 45 degrees. A source that starts fully polarized keeps |cos 2 angle|. So after complete dephasing most angles (see evade.txt) still pass "above 33%". One burst with an unknown starting angle can't limit such a split with any confidence; it can for a HAND, which turns the angle. The page says "leans on the burst's polarization not lying along one of the two waves", which sounds like an odd accident. It's the usual case.
- Needed: several bursts, or a source whose own angle is known (Crab: along its spin axis), or the angle's drift with energy.
- S for Kelvin's cells depends on the direction of sight (nought along the cube's axes and diagonals?). Is 0.0083 the most, the mean, the rms?
- The pace law: phase uses (1+z)^2; right for a term in k^3 per path: k grows (1+z), dt = dz/((1+z)H), omega shift ~ k^3 so integral (1+z)^3/(1+z) = (1+z)^2. OK. Voxel width constant in time assumed.

16:43Z: the author agrees (own rework: 78.6 and 59.0 percent; 0.80 and 0.62 at the worst angle), struck the limit in result.md, page rev 31 and memory, and adds: 0.0083 is the largest split of any direction, it's nil along the axes and the body diagonals, so the net's own orientation is unknown too. New files: scripts/wash_out.py, out/wash_out.txt.
