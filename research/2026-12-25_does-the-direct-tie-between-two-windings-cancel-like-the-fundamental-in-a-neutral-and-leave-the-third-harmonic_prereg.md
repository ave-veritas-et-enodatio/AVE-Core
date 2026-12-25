# Does the direct tie between two windings cancel like the fundamental in a neutral and leave the third harmonic? Definitions and tests

**Date:** 2026-12-25, 21:59Z by the clock (first written as 22:20Z, corrected) · **Branch:** `analysis/voxel-pitch-kill-tests` · **Lane class:** test note, lines fixed before any script of this step. Paper only.
**Whose idea.** *Grant's,* typed on 2026-12-25 at 21:39Z: "think through neutral current from single phase supplies, the harmonics cancel right?" and "that could explain the weak coupling for the electron". The coordinator asks: is there a reason in the foam for the first-order tie to cancel exactly, how big is the third-order part, which swing would it need, what would muon and tau need, and does it agree with the Higgs measurements.
**Known before the lines were fixed.** The power engineer's rule: with three balanced phases the fundamental cancels in the neutral and the harmonics that are multiples of three add. The number for the smoothest pattern (0.0098) and its slow-down (0.011) I have worked by hand, not by script. Everything about window-shaped patterns is a guess.

## Words

- **Phase of a wall:** an angle that a wall adds to a wave when it turns a left half into a right one. It is an angle in place, fixed. It is not a swing in time.
- **One step:** one such crossing. **Three steps apart:** the left half and the right half of the electron are joined only through three crossings, left of winding 1, right of winding 1, left of winding 2, right of winding 2.
- **Swing $x$:** root mean square of the tie in beats (one beat: 5.64e12 GeV at a spacing of 3.5e-29 m; Planck's constant is an input).
- **The electron's share:** weight over the 174 GeV field, 2.94e-6. Muon 6.07e-4, tau 1.02e-2. All three are measured inputs.
- **Labels:** winding 1 carries the weak label on both its halves, winding 2 on neither. The middle crossing carries the 174 GeV field.

## The lines

- (Q1678): "a tie that is $n$ steps long survives the average only if $n$ is a multiple of the number of phases. That is exact at every order if two things hold: the law does not care about the absolute phase, and some move of the pattern carries each phase into the next. With plus and minus the third harmonic cancels with the first, and the second adds. So *Grant's* neutral needs three phases"
- (Q1679): "voxels can not be in three-phase balance at every seam: four voxels meet at a corner and all touch, so at most half of the seams are balanced. Walls can, but only if every window has an even number of sides. Kelvin's foam has that, a foam with five-sided windows does not"
- (Q1680): "in Kelvin's foam the balance of all its walls is not protected, because it has two sorts of window. Protected is 0, 120 and 240 degrees on the windows that face along x, y and z: a turn by 120 degrees about a body diagonal carries each phase into the next. A plain preference for opposite neighbors does not choose it. Plus and minus lies lower there, by one half of the preference at every corner"
- (Q1681): "on that pattern halves one or two steps apart stay weightless to rounding, and halves three steps apart weigh $C\,x^3$ beats with $C$ = 0.0098 for the smoothest pattern and 0.003 to 0.02 for window-shaped ones"
- (Q1682): "so the electron needs a swing of 0.067 beats (0.05 to 0.1 for windows), the muon 0.40 (0.3 to 0.6), the tau 1.0 (0.8 to 1.5). Its 111 dB shrink to about 24 dB of swing. The small number is made larger, not explained"
- (Q1683): "the three can not share one swing on a ladder of 9, 6 and 3 steps: a longer chain brings halves that are weightless at rest, the three-step tie joins those first, and every weight on the chain goes as the cube"
- (Q1684): "a ripple of the 174 GeV field moves the weight one for one if the swing is the voxels' own. That agrees with muon and tau. If the field also made the swing, the weight would answer four times as strongly, and that is out"
- (Q1685): "the pattern slows the halves by 0.011 $x^2$ (smoothest pattern), the same in all directions: electron 5e-5, muon 2e-3, tau 1e-2. Measured is that they run as fast as light to about 1e-19, 1e-11 and 1e-8. So each of the three needs its own trim by hand, and this is the heaviest price"
- (Q1686): "a misfit of the three phases ties halves one step apart in proportion to swing times misfit. To stay under the electron's weight the balance has to be right to about 1 part in 1e15. So it has to come from a move of the pattern and can not come from careful building"
- (Q1687): "a law without a preferred phase has one more weightless wave, all phases turning together. It grips the electron with three times its weight over a stiffness of 0.2 to 1 times the swing, 4e-15 to 2e-14 at 3.5e-29 m. Red giants allow 1.3 to 1.6e-13. So it passes there"
- (Q1688): "the two halves in the middle stay weightless, so the two partners are not helped. A swing in time leaves nothing either, since a third harmonic in time averages to zero"
