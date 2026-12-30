# Audit "rules": what has to be put into a voxel and a wall, and what follows for the other particles

Read in the order asked: QUESTION.md, own work (own/own1 to own4, own_verdict.md), then test note and scripts, then result, then living document.
own5 and own6 were written after reading the result. All numbers at 3.5e-29 m.

## Answer to the main question
Both things are put in, by two separate rules, and neither brings the other.
- **Half unit.** "A lit wall holds a half on each side" + "a voxel holds whole units only" + "each half has its own place at its wall". An odd number of lit walls then leaves one half over. In the older row the parts were whole units and the half came OUT (known since 1987). Here halves are parts and "one more half is there" is the rule itself. What is gained is the leash, not the origin of the half.
- **Exclusion.** "Halves on one voxel trade with a minus" IS exclusion, said at one voxel. The older list had it at one voxel as well (9PJ: "two moves over walls of one and the same voxel count minus when they trade places"; 9CM: the port rule). Same rule, other words (own1).
- **Is the minus needed for the ring current? No** (fault R2). For exclusion: yes, or something equal to it: signs in the ring moves.
- **With plain parts** (Levin and Wen 2003; Chen and Kapustin 2018, whose "modified Gauss law" on each edge is exactly a ring term at each seam that also reads other walls). own1: one two-state part for each wall, no halves; ring term = XXX times signs of other walls. 0 clashes among 648 (Kelvin, 54 voxels) and 690 seams (no order); ends trade with -1 in 19,656 of 19,656 and 24,202 of 24,202 trios; with a plain ring term +1 in all. So the minus does come out of the ring term alone. Price: an order of ports at each voxel, and each ring reads 13 to 15 further walls on average, up to 31 to 35. The order is a convention (a swap of two ports is a local change of signs); the sign rule is not. Spin half is then a separate extra. A plain step in that vacuum puts 23 to 25 rings into the wrong step, so the ends have to follow the rings.

## Shortest full list
1 foam, walls lit or dark, even at each voxel. 2 tie: a half each side, one state. 3 own place for each half. 4 whole units only in a voxel. 5 minus (or signs in the ring moves). 6 no line without a tie. 7 ring current that hands on ONLY the tied state, strength from the strands. 8 its sign relative to the step. 9 step that keeps the half, pair half-turned, both equally strong. 10 price 14 steps, matched to 3 in 1e17. 11 strands, filling with pairs, up/down label, light's line, three families.
Older list: 1, whole unit on row voxels, wall hands it on, rolling, twisting firm, minus at a voxel, row that just pays, 9, 10, 11. Saved: firm twisting, the matched contact, 903 J a voxel. New: 2, 3, 4, 6, 7, 8.

## (b) Sign of a ring move (own3, own6)
One rule per wall, read from both sides and averaged:
| halves | line turned end for end | X, ring move, step | electron + positron pair | pair of two ends of one neutral kind | ends |
|---|---|---|---|---|---|
| minus | even | stay | stays | stays | exclude |
| minus | odd | gone | - | gone | - |
| plain | even | gone | - | (needs X) | share |
| plain | odd | **stay** | **stays** | gone | share |
Closed ring of three moved on one place: +1 always. Read the other way round: +1, -1, -1, +1 in the four rows.
So a ring current is possible whenever (sign of the tie) x (sign of the line) = +1, or if each wall has an arrow. What plain halves lose is only the pair of two alike neutral ends. *An argument for exclusion that does work with this table:* ends that share, with step = pair and price 14, have E^2 = m^2 - V^2 down to -13.9 steps^2, 5 in 100 waves run away; they need 16.07 steps (9PJ has the same 2.07 above 14).

## (c) Sign of the ring current (own2)
+ : Kelvin one light electron at 14, foams without order one (0.14 to 0.17 steps, next 5.4 to 6.8). - : Kelvin 8 steps heavy at 14, two light ones at 6; foams without order 8.1 to 9.6 heavy, and NO price gives one or two clean ones (at 3.5 steps 7 to 10 levels at once in 128 voxels). Only sign(ring) x sign(step) counts. The strands' field energy is least with no turn round a seam, so it fixes the ring's sign; the step's sign against the price stays put in. The minus of the halves does not fix it: with it both signs are allowed. The ends' own sea prefers + by 0.44 steps (85 J) a voxel on Kelvin, 0.37 to 0.49 on foams.

## (d) Line and tie one thing, and strands for the strength?
Not both. If a wall has only "nothing" or "tied pair", there is no strand on it, no color, and the strong push says nothing about its ring current. If the strands are there, a wall has very many states and a bare strands' line exists; the tie is a second thing locked to "odd". Locked that way (U -> U times tie in/out) all levels stay, so the strength survives, but then "no line without its pair" DOES need a reason. The note's own bill lists line (4,800 to 6,400 J) and halves (2,400 J) separately, so it treats them as two.
Kinds: small-swing sum for 15 strand waves on Kelvin with the note's own wall and seam numbers (own5): mean strand charge squared on a wall 14 to 27, against 1.9 for one line. So the strands' walls carry many lines, not none or one. The electric share is 50,000 (8 waves) to 93,000 J (15 waves) a voxel. *Estimate; the swings are not small, so good to a factor of about two.* Freedom of the ends is not endangered by it, the ledger is.
Wrong ring: cheapest odd turn on four strands is half a turn on the fourth and a sixth on each other (3.5 of 8), as in the note; 36.5 hops comes back. It assumes all turn stays on one seam.

## (e) Other particles
By count of lines: odd = half-odd turning and exclusion: electron, neutrino, quarks, muon, tau, proton, neutron. Even = whole turning, may share: W, light, gluons. Only odd/even follows. That a W has ONE unit (not 0 or 2), that light has one, that a proton has 1/2 and not 3/2, does not follow. Clash avoided only if light's own lines hold no ties (a W ends one). Light's line gives no leash, no spin at rest; the magnet 2 comes from steps and pairs if both carry light's phase. A thing with a half and a strand excludes with color counted as an ordinary label. Left-only weak force, families, neutrino weight: open, as the note says.

## (f) New light things
None found: odd/even has no wave; the tie's direction is nailed to the wall; an untied pair stops 4 to 6 seams, 31,000 to 50,000 J; wrong rings come only as closed strings. The 680 J pull at one voxel is a contact force some 1e-21 of the weak one.

## (g) What a measurement could tell
Strings, and one particle with the wrong pairing of line count and spin (also forbidden in the ordinary model). Neutrinoless double decay if pairs fill the vacuum (also in ordinary extensions). With the hold of 9PL kept on one seam a string has G mu/c^4 about 1e-11 at 3.5e-29 m (limit about 1e-10) and 1.5e-6 at 1e-31 m. 9CM has 1e-13 to 2e-12 and says 1e-31 m needs a vacuum that was never hot. 9PL quotes 1e-31 m without that.

## Faults
R1 high: "line and tie are one thing" cannot stand beside "the ring current is as strong as the strong push". Marked "my reading, not shown", but the clash is not named, and it is used to say that no-line-without-pair "needs no reason". Living document has it as a bold statement.
R2 medium: "Without that minus there is no ring current to begin with": wrong with an odd line (own3, own6). 9CU's "no way round" was worked for a bare lit wall, without a tie on it; the tie turns the sign.
R3 medium: "exclusion, for all ends everywhere -> a minus between two halves on one voxel": no gain, the old rule was at one voxel too.
R4 medium: the list of what is put in lacks "whole units only", own place for each half, equal step and pair.
R5 medium: ring sign "goes with / agrees with the minus": it does not. Two at 6 steps only on Kelvin.
R6 medium: line bill counts none or one line on a wall, not said.
R7 medium: "gives a W a charge and a whole unit ... with no new setting": only even/odd follows.
R8 low: 1e-31 m quoted without the strings' limit.

## Direct / inferred
Direct: own1 to own6, reading of rg_common, rg_corner, rg_reader, rg_tipping, sm_least and outputs. By argument: relabelling U -> U x tie, no light new thing, particle counts. Estimate: small-swing sum, string weight. Note: the four-voxel table (Q2123) could not fail once X moves commute; the script checks the bookkeeping. Q2124 failed as fixed (24 in 100); the 6 in 1000 is after a term was taken out later, and the note says so.
Not checked: tipping point, contacts, blind ring current, whether strands exist, foam that flows, box dependence of string weight.
Correction to own_verdict.md: "only the extra half's sign counts" is right for the trade, but tie halves plain with the extra half minus is no ordinary voxel (the minus would act between voxels).
