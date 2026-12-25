# Can anything slow electron, muon, tau and light alike, or does each swing's cost always land on its own particle? Definitions and tests

**Date:** 2026-12-25, 22:16Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` · **Lane class:** test note, lines fixed before any script of this step. Paper only.
**Whose choice.** The coordinator's pick, not *Grant's*. It follows from *Grant's* neutral (21:39Z): the third harmonic can carry the electron's weight, but every swing slows its own particle (Q1685). The coordinator asks three things: does that cost always land on its own particle; where do the 111 dB come from; and are the electron's two halves still pure left and right.
**Known before the lines were fixed.** Worked by hand and not by script: the split of the 111 dB, the loads on a beat and on a crossing for the smoothest pattern, the 0.0103 below, and why the symmetry should leave the speed alone. From the purity step: a pattern at rest never lets a wave run faster than $(2+g)/3$ of light's speed, $g$ being the purity of its hand. New by script are large swings, the beat-by-beat way, walls that act too long or too short, and the shares at large swings.

## Words

- **Beat:** the time light needs for one spacing. As an energy 5.64e12 GeV at 3.5e-29 m; Planck's constant is an input.
- **Swing $x$:** root mean square of the tie between a left and a right half, in beats. **Crossing:** one use of that tie.
- **Pattern at rest:** the tie differs from place to place and never changes. **Load:** by how much the detour over the other half makes a half hold on to its last beat (load on the beat) or to its neighbor (load on the crossing). Speed is crossings per beat, so it changes only if the two loads differ.
- **Wrong-hand share:** the share of the light left half that sits in the right half next to it.
- **The sum:** all ways in which things can run, each with its weight; time counts in it as a fourth direction (section 9PC). A rule in the sum is not a swing in time.
- **A wall that acts once a beat:** in the sum, a square window ties the two halves only near one moment of each beat, midway between the beats of its two voxels.
- **Round:** as short in time as it is wide in space, a beat counted as a spacing.
- **Inputs:** the three weights over 174 GeV (2.94e-6, 6.07e-4, 1.02e-2), Planck's constant, light's speed.

## The lines

- (Q1689, by hand) "the electron's 110.6 dB are 70.4 dB of swing (three times 23.5) and 40.2 dB of geometry. Of the 40.2, twice 17.7 come from the two in-between waves: they have to change with the pattern, so they can not be longer than it and need 7.7 beats each. The last 4.8 are the pattern's shape. Nothing is put in for the 40.2, it runs from 39.6 to 43.1 with the shape of the windows, and the voxel's size drops out. What is put in is the swing, the 174 GeV, three phases, and a law that is blind to the absolute phase"
- (Q1690) "with a pattern at rest the light left half has a wrong-hand share of 0.017 $x^2$: electron 1 in 13,000, muon 0.3 in 100, tau 1.5 to 2 in 100. The weak force still grips the left half fully and the right half not at all, to rounding and at every swing, because the label sits on both halves of winding 1 and only the 174 GeV field leads out of it. So the mix's trouble does not come back. The partner of winding 1 stays, weightless and labelled"
- (Q1691) "for any pattern at rest the cost lands on its own particle. For small swings the slow-down is two thirds of the wrong-hand share, for any swing at least two thirds. Six window shapes and twenty random patterns: none slows two particles of different swing alike"
- (Q1692, by argument) "two other ways to slow all alike do not help. One shared swing puts the ratio 1 to 207 to 3,477 into the middle crossing by hand, and light still needs a trim of its own. And light's own noise pulls all top speeds together, by a factor of 2 with the known charges and some 250 at most; 5e14 is asked for"
- (Q1693) "let every square window of Kelvin's foam tie once a beat, midway between the beats of its two voxels, corner and middle voxels beating in turns, with 0, 120 and 240 degrees for x, y and z as before. Then one and two crossings still cancel to rounding and three add, with 0.0103 $x^3$ for the smoothest pattern. The swings stay about the same: 0.066, 0.39 and 1.0"
- (Q1694) "then every half runs at light's speed, to 1e-11, at every swing from 0.05 to 1.6 and in every direction. Beat and crossing get the same load, 0.0063 $x^2$ each for small swings. So nothing is slowed alike, because nothing is slowed"
- (Q1695) "this is a rule and no vibration. Taken beat by beat it is symmetric and positive, so its levels are real and it gives nothing off. Worked that way, in ordinary space and with thin slices of time, slow waves run at 1 to 1 part in 1e4 at a swing of 1, where the pattern at rest gives 0.989, and the weight comes out the same to 1 in 100"
- (Q1696) "if the part of the tie that changes with time is off by a share $\varepsilon$, the speed is off by 0.0084 $x^2\varepsilon$. The electron allows 3e-15, the muon 8e-9, the tau 1e-6. At $\varepsilon=-1$ the pattern at rest is back. So it has to be a rule and can not be a trim"
- (Q1697) "a window that is not round in this sense can be trimmed in its duration, so that slow-downs vanish for small swings. The same trim leaves the tau off by more than 1e-8. Only the round one serves all three"
- (Q1698, geometry) "in Kelvin's foam with corner and middle voxels beating in turns every voxel has 24 neighbors at one and the same distance: six across the squares at the same moment, eight across the six-sided windows half a beat before and eight half a beat after, its own last beat and its own next one. The windows act at the 24 corners of a voxel's cell in space and time, eight for each phase. The move that carries 0 into 120 into 240 swaps the three sorts of corners"
- (Q1699, by argument) "light is served by the same moves: they carry all six planes of four directions into each other, so its electric and its magnetic side get the same load. The price is one demand and no number: a voxel must treat its own next beat like a wall, exactly. That is question 253, and nothing found makes voxels do it. If it can not be had, the third harmonic is out as the source of all three weights"

## What would sink it

A speed that is off at large swings, levels that are not real, or a third harmonic that cancels as soon as walls act in beats.

## Not touched

Why the swings are 7, 39 and 100 in 100. What lends the energy of the pattern. Voxels without order.
