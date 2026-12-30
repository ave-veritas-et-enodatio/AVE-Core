# Metamaterials against the 13 lines: words, classes, rules and expectations, fixed before the reading

By the thread "Map metamaterials onto the hardware spec" (Claude), written 2026-12-29 before any new paper was opened. What I had read by then: the project's own notes (the map's README, `cells.tsv`, `first-pass.md`, `old-work/result.md`, the left-halves result, `leaning-rows/result.md`, the spec's table on the datasheet, and some fifteen memory notes).
Whose choice: Grant, typed 2026-12-29 17:33 UTC ("Let's do them both, let's walk the links first"), in answer to the coordinator's two walks. This is the second one. The first (can leaning rows keep momentum, part by part) belongs to the thread "Examine neat rows with leaning links" and isn't repeated here.
Limits: paper only. Reading, closed formulas, small exact sums (matrices and levels, nothing stepped in time). No simulation, no engine, no edit to AVE-Core, no pull request, no try of the stop rule.

## Words
- METAMATERIAL: a structure whose behavior comes from how its cells are built and joined, not from the stuff they're made of. Its cells are far smaller than the wave.
- ORDINARY LINE: a net of equal cells, each a coil and a capacitor, tied to its nearest neighbors. It does twelve things as a matter of course (list below).
- TRICK: what a class of metamaterial does by giving up one of those twelve. A trick is a property and not a kind of hardware.
- SEAT: where the trick sits. OPEN SPACE = in light's own line, everywhere and at every beat we've seen. NEAR A MASS = only where gravity is. AT THE PARTS = only for waves about as short as a part, or behind the walls, so that long waves don't meet it.
- HOLDER: whatever keeps the trick going. PUMP: a holder that has to work all the time.
- MATCHED: the ohms stay 377 at every place and every moment, also where the pace changes.
- s = width of a part, 1e-31 m where a number is needed. BEAT = frequency.
- LOCAL = read at one link or part. BULK = summed over the medium.

## The twelve classes, by what an ordinary line gives up
| | An ordinary line | The class that gives this up |
|---|---|---|
| 1 | carries alike both ways | leaning (nonreciprocal) |
| 2 | is the same at all times | pumped (time-varying) |
| 3 | gives out no more and no less than went in | powered (gain and loss) |
| 4 | has coils and capacitors above zero | negative (index or stiffness), also resonant cells |
| 5 | gives twice as much for twice the push | nonlinear (bistable, snapping) |
| 6 | runs alike in all directions | hyperbolic |
| 7 | has no hand | handed (chiral), and its cousin that twists light by a fixed angle |
| 8 | is tied to nearest neighbors only | long links |
| 9 | is alike everywhere | graded (cloaks, lenses) |
| 10 | resists every way of being deformed | squeeze-free or shear-free (extremal solids) |
| 11 | carries its waves through the bulk | surface-only (topological) |
| 12 | lets each part move without asking its neighbors | rule-bound (ice rule, quantum circuits) |
Is a class missing? To be tried against two published surveys of the field.

## How a class is judged
- Yardstick: neat rows as they stand on the map (7 of 13 lines run: 2, 4, 5, 8, 10, 12, 13; by hand 1, 3, 7; open 6, 9, 11). A class is neat rows plus one trick, put in the seat where it does the most good, best version in print.
- Marks as on the map: by itself, put in, by hand, fails, open. A box stays as rows have it unless the trick changes it.
- A trick earns its place only if it moves one of the six lines that rows don't run (1, 3, 6, 7, 9, 11) and doesn't break one of the seven they do.
- CLOSED: a measurement leaves so little of the trick that it couldn't do its job there. LIMIT: a measurement caps it. HIDDEN: no measurement in reach.
- Every class gets: its lines, its closing measurement with the number, what's put in by hand, and its energy (in, stored, out, who pays the gap).
- I propose, the thread that keeps the map decides if a mark moves.

## Questions
Q1. Is any class an eighth kind of hardware?
Q2. What do measurements leave of each trick in light's own line in open space? Is there one measurement that closes many?
Q3. Which trick could run a line that rows don't run, and at what price?
Q4. What does it cost to hold a structure that changes in time, and who pays?
Q5. The class where only surfaces carry waves is close to our voxels. What does it give them, and what not?
Q6. Does any class turn one of the 26 numbers into a calculated one?

## Expectations, from the head, before reading
E1. No eighth kind. All twelve are built of parts that last, so all keep a state of rest and line 3 stays "by hand".
E2. In light's own line one theorem and one measurement close most of the list: a linear, lossless line in which both polarizations run alike is a matched line that can only slow, stretch and lean (plus its ohms and one twist angle). That's what gravity does, and nothing else is left.
E3. A pumped line that stays matched never makes a wave grow and needs no pay in empty space as long as its pattern runs slower than light. One whose ohms change makes light out of light's own noise at half the pump's beat.
E4. The growth of space is a matched pumped line. Its ohms hold to 1 part in 10^8 or better of the growth.
E5. A clock can carry a left half without its twin, for a lone wave on paper. With forces on, the clock heats the vacuum, so lines 1 and 11 don't go together there.
E6. Surface-only helps the most: an electron's small weight without a trim to 19 digits (line 7), copies as a whole number (line 13), half of line 11. The twin on the far wall still feels the force.
E7. Negative index is closed at every beat we've seen. Negative stiffness could balance a level (line 6), but only by a trim.
E8. Hyperbolic is closed in open space. Inside a black hole it's what leaning rows are, and it explains the many lanes in which a wave gets lost there.
E9. Squeeze-free solids give by structure what the maker of the lean needs by hand (no resistance to even squeezing).
E10. Rule-bound nets give light and whole charge out of plain switches, but 1/137 stays a setting.
E11. Of the marks only line 7 could move, for rows with depth.
E12. No class calculates one of the 26 numbers.
