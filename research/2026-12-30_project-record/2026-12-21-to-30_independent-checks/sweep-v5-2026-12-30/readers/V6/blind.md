# V6 blind, written before opening any file of the sweep (only SHEET.md read)

## The person's question, worked by me first
"Which material properties would we logically need to calibrate, vs. calculate, geometrically justified."

Think of a material made of parts on a drawing. What geometry can and can't give:
1. A drawing has no units. A pure shape gives pure numbers only. So at least as many readings are needed as there are
   independent units in play: length, time, mass (action), and charge if it's counted apart. So for a mechanical/electrical
   net: a cell size, a wave speed, an action (or stiffness) = 3 readings that only set the ruler, clock, scale. These are
   not physics numbers, they're units. With c, hbar taken as units one length is left (gravity's strength or cell size).
2. Geometry gives RATIOS once the law on each link is stated: ratio of stiffnesses (bulk/shear), Poisson's number,
   anisotropy, percolation thresholds, how many wave kinds, sign and power of dispersion, index of defects, count of
   zero modes, g=2 like numbers, number of dimensions.
3. Geometry doesn't give a strength of coupling (fine structure constant): a free multiplier in front of the law on the
   link, unless something fixes it (a fixed point, quantized count, a self-consistency condition, a boundary).
4. Weights of particles: each needs a ratio to the cell's scale. A bound state's ratio can be calculated if the coupling
   is known (proton from strong scale); the electron's, muon's etc. need a number each unless a drawing gives defects of
   different kinds; then the ratios are calculable in principle.
5. The 26 numbers: 12 weights of matter (6 quarks, 3 charged leptons, 3 neutrinos), 3 strengths, Higgs weight and its
   level (2), 4 quark mix, 4 neutrino mix = 25, + dark energy level (or gravity) = 26. The 27th: color's angle.
   On an honest accounting I expect: calibrate all 26 for a smooth space; on a drawn net the honest answer is
   "calibrate, unless a defect's weight can be computed from the net", which nobody has shown.
6. So I expect that the bulk of the sweep's boxes say "calibrate", and that this is forced by rule 1 and 3 and not found.
   A stranger should be told: the table's a consequence of the rules put in, the information is in the few boxes which
   move.

Forced count: with K vacua x 26 numbers, if a rule reads "a multiplier in front of a term that the drawing's symmetry
allows is free", every box is decided by a mark on the drawing (allowed / not allowed), so passes in the tester which
compare the box with the mark can't fail except by a program slip.

## What a tester has to do before "402 passes" means something
- A pass that compares an output with a constant typed in by the same hand (a copy) guards against a later slip only: "guard".
- A pass that compares two routes in the same program from the same input can fail only if a route has a slip.
- A pass that compares with a number from outside (measured, printed) can fail for a reason in the world.
- Breaks should hit: the rule, the map (marks), the outside numbers, the reader of the text, the direction of an
  inequality, a unit, a missing row, a swapped row. A break which the suite doesn't catch shows an unguarded place.
My guess before looking: of 402, a small minority (under 40) hang on something from outside; about half are "table says
what table says".

## Six breaks I'd make (named before seeing the code; to be fitted to what's there)
R1 regime: flip the direction of one comparison of a limit with a predicted size (reach > needed to reach < needed).
R2 regime: change one bound or the exponent of a beat power by 1 (linear to quadratic).
A1 atrest: change a sign of the second derivative test (minimum to maximum).
A2 atrest: drop one term of an energy (the pull), so the size has no minimum, or change a power.
M1 map: change a mark of one vacuum for one number (not a headline one) and see whether anything but a copy catches it.
D1 data: change one measured value by about 3 errors.
Extra: remove one test wholesale: does the count guard notice?

## My ten lines to the person, blind
1. A shape has no units. So first read three things to set ruler, clock and scale. No drawing saves you these.
2. After that geometry gives you pure ratios: how stiff against squeeze vs. shear, how many kinds of wave, which
   directions differ, at which filling it stops hanging together, how light bends with the beat (sign and power).
3. The strength with which charge grips the net is a multiplier in the law on the link: read it, unless a second
   condition fixes it.
4. Weights of the particles: read, unless you can show the knot (defect) and work out its energy.
5. Weights of composite things (proton) can be calculated once the strength is read.
6. Angles: read, unless a symmetry of the drawing sets them; the special ones come out at neat values and the read ones
   aren't neat, but for one.
7. Dark energy: a level is read. A response would need one strength and maybe one time: read those.
8. Of the 26 numbers of today none is shown to be calculated from a drawing. That mostly follows from the rules, isn't
   a search that came up empty.
9. What a drawing buys you is new numbers (fingerprints) that smooth space doesn't have: these are where it can be wrong.
10. So: calibrate the 26 plus the cell, calculate the ratios and the fingerprints, and test with the fingerprints.
