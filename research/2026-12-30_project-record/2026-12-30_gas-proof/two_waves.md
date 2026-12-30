# Why a standing foam carries exactly two light-like waves, at one pace in all directions

By the thread "Review the gas-from-particles proof", 2026-12-30, 18:09Z. MY OWN SHORT PROOF, put together from textbook pieces.
NOBODY ELSE HAS READ IT. Paper and two scripts (`scripts/two_waves.py` and `two_waves_lag.py`, outputs beside them). No try spent, nothing changed in AVE-Core, the
map or the sweep. It came up because the proof of 2003 (Chung, Du and Zou) leaves out Kelvin's cells, whose angles reach 90 degrees.

## In plain words
A net at rest can hold a steady electric field along each of the three directions of space, and nothing pushes back. That makes three
patterns, whatever the voxels look like. Let the field vary as a wave, and the pattern along its way turns into a mere slope of the
voxels' charge levels. Two are left, and both are sideways. So light has two waves because space has three directions, and the number of
a voxel's links or walls has no say in it.

The pace is alike in all directions because of shape alone. A voxel's walls close, so a steady field that flows in flows out again. And
wall area times gap, added up over all walls, is the volume, so the net stores just what empty space would.

## What is told
- Cells around given middles, in a box that repeats, as large as you like. Flat walls, each square to the line between two middles.
- Across each wall a capacitor eps0 x area / gap. Round each seam a coil mu0 x (area of the triangle of the three middles) / (length of
  the seam). Lumped parts, nothing lossy, small signal, nothing moves.

## Statement
In each direction exactly two waves have a pitch that goes to nought with one over the wavelength. Both are sideways. As the wave gets
long, their pace goes to 1/root(eps0 mu0) and their impedance to root(mu0/eps0), 376.73 ohm, alike in all directions. Everything else is a
charge that rests, or has a pitch that stays above some floor.

## Proof
E = voltages on the links, d0 = differences from cells to links, d1 = the sum round a seam, each with the wave's phase from box to box
(d1 d0 = 0). The circuit's law: C E'' = - d1* (1/L) d1 E.
1. **The count.** Middles, links, triangles and pyramids fill a box that closes on itself in three ways, a 3-torus. (Where more than four
   cells meet in a corner, as with cubes, the pyramid is another body with flat faces, and nothing else changes.) For a steady pattern,
   d1 E = 0 has the slopes of potentials (n - 1 of them, n = cells in a box) and three more, because the first cohomology of a 3-torus has
   dimension 3. With a phase that isn't a whole turn it has dimension 0, so only the n slopes are left. So (n - 1 + 3) - n = 2 patterns
   leave nought once there is a wave. All other pitches are above nought at the start and stay there while the wave is long.
2. **Steady fields fit exactly.** For a steady field e take E = e.link. Its flow through a wall is eps0 e.(area vector), because wall and
   link point the same way. The area vectors of a closed cell add up to nought, so no charge piles up. For a steady field b the current
   round a seam is b.(seam vector)/mu0, and the seams round a wall close, so nothing is left there either.
3. **They store the right energy.** For any closed body, (outward area vector) times (position), summed over its faces, is volume x 1.
   Two cells share each wall, and their middles differ by the link. So the sum over walls of (area vector)(link) is volume x 1. The same for
   pyramids, whose inner points are the foam's corners: the sum over triangles of (area vector)(seam vector) is volume x 1. So a steady
   field stores exactly eps0 e^2/2 and b^2/(2 mu0) for each cubic meter.
4. **The pace.** To second order in k, pitch^2 of a pattern that rests at k = 0 is the smallest coil energy of d1(k)E + d1(0)w over all w,
   divided by its capacitor energy. For a steady e with the wave's phase, d1(k)E is the flux of the steady field k x e. By step 2 no w can
   lower its energy. By step 3 this gives pitch^2 = |k x e|^2/(eps0 mu0 e^2): light's pace for both sideways e, nought for e along k. Slopes of
   potentials only add to the divisor. The next term is smaller by at least one power of (box over wave). End of proof.

## What the script shows (five foams: Kelvin's cells, A15, and 24, 60 and 200 middles at random)
- Steps 2 and 3 hold to 1e-15. The count is 3 for steady patterns and 0 with a wave, on all five.
- The pace is off by 1 to 2 percent when a wave is 8 cells long, by 1 to 3 parts in 10,000 at 63 cells, falling with the square.
- At the same wave 24, 60 and 200 random cells miss by the same amount. So it looks as if the cell sets the miss and not the box. That is
  evidence and no proof.
- For Kelvin's cells the thread "Review the sphere packing proofs" has the share of pace squared that a short wave loses, exact and by
  another road: 5/384, 7/384 and 19/1152 of (2 pi A / wave)^2, A = the edge of the cube. My code gives the same, to 2 parts in 10,000.
- Counter-cases. Values off by 10 percent at random: still two waves, their paces spread by 1.5 percent. Middles moved by a tenth of a
  cell with the walls left in place: 0.3 to 1.2 percent off. Cubes with coils on one sort of square: one wave, and one pattern that stays still.

## What it does not say
- Nothing about waves as short as the box. So nothing about haze in an endless foam that never repeats.
- Nothing about cells that trade places, and nothing about curved walls, as settled soap films have them.
- Nothing about where eps0 and mu0, 376.73 ohm or 1/137 come from. They are told. All of it is CONSISTENCY.

## What it is good for
- The map, line 2 on our voxels: a proof for any flat-walled foam at rest that repeats, Kelvin's cells among them.
- The sweep, in place of my count of loops: **waves that start from nought = coils that a slow wave drives, less coils that a steady pattern
  drives** (the rank of d1 at k, less its rank at 0). Light needs 2, and no pattern that stays still beyond the charges.

## What went before
The foam note of December 25, 2026 (`/mnt/project-files/foamcell/`) computed two waves of one pace on every foam
it tried, and the SPICE thread found that values set by shape let light by. This gives the reason for both.

## Marks
Bulk and emergent (two waves, one pace, 376.73 ohm over the whole net). Local and told: each wall's capacitor, each seam's coil.
Rests on T (cohomology of a torus, the divergence theorem, perturbation theory for matrices) and P (flat walls, values by shape, a box that
repeats). Nothing is borrowed about size. Energy: a wave brings in eps0 e^2/2 a cubic meter for the walls and as much for the seams, all of it is
stored and passed on, nothing gets lost, so nobody has to pay. Light's own noise stays an open bill.
What would sink it: one flat-walled foam that repeats, on which part 2 of the script gives other counts, or part 3 doesn't go to nought.
