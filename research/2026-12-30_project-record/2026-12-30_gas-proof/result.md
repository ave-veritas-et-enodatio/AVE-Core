# Gas from particles: what the proof of Deng, Hani and Ma teaches a vacuum made of parts

By the thread "Review the gas-from-particles proof", 2026-12-30. Grant asked for each recent proof to be reviewed in a lane of its
own (typed 15:08Z and 15:11Z). Reading, paper and small scripts. No try spent, nothing of AVE-Core, the map or the sweep changed.
Version 3, 18:55Z. CORRECTED after an independent check by another Claude thread
(`/mnt/project-files/independent-audit/gas-from-particles-2026-12-30/CHECK.md`), and again after two fresh readers read the new text
(17:52Z, `readers/settle/SETTLE.md` there): the numbers held, nine points on the words, all taken in. My short proof in `two_waves.md`
came after that and NOBODY ELSE HAS READ IT. No person has checked any of it.

To read it in plain words with all links: https://claude.ai/artifact/TNLx1nuvFauGMpR1cvFjfs

## In short

1. **One-way time can grow out of parts that lose nothing.** Told are a great many balls that scramble each other's motion, and an
   uneven start in which no ball knows of another. The start picks no side: the gas evens out toward the future and toward the past
   (arXiv 1612.03722). One direction is left only if nothing came before.
2. **The gas road does not lead to light.** A gas has one push wave, light is two sideways waves, and no size of ball changes that.
   The push wave would fade too soon as well: hard balls 1e-31 m wide that still flow lose green light within 13 light years, at the
   best filling of 27 percent. Packed into a crystal they do carry sideways waves, and lose green light within 19 to 39.
3. **Voxels that flow are not out because of that.** What light needs is something that restores a sideways shake: a grip, or lines that
   are never cut. Liquid helium-3 flows and carries a sideways wave whose direction turns in a magnet (cond-mat/9902129), so far seen
   only in a narrow band of frequency. Nobody has a limit for voxels that flow.
4. **A lead from the check: ask what two voxels keep when they meet.** Number, push and energy leave a gas one push wave. Electric and
   magnetic lines that are never cut would add light's two, if moving one kind makes the other. In print since 1992 (hep-th/9210154,
   1412.5148), and worked out for a net at rest whose parts follow a quantum rule for their neighbors only (cond-mat/0407140).
   What is kept comes first. An order that lasts, how one kept thing moves another, and the shape count as well: cubes with coils on
   one sort of square keep their lines and have one wave.
5. **What carries over is the way of stating a claim:** what gets small, what is held, how it starts, until when it holds, how it is
   shown. Of the map's 18 boxes in the bulk (settled list of 18:10Z) 14 claim growth, 11 were judged here. One has a theorem in print for its
   growth (light on neat rows). One more has it for some flat-walled nets at rest (light on ours): the proof of 2003 wants every angle
   below 90 degrees, and Kelvin's cells reach exactly 90. The count measures how far mathematics is, not a kind.
6. **Two light-like waves on Kelvin's cells, too: a short proof of my own** (`two_waves.md`). For any foam at rest that repeats, with flat
   walls square to the line between two middles and values by shape, long waves come as exactly two, both sideways, at one pace in all
   directions. A net at rest holds a steady field along three directions, and a wave turns the one along its way into a slope of charge
   levels. So two are left, however many walls a voxel has. Consistency: the three directions, 377 ohm and the walls' values are told.
7. All of it is CONSISTENCY. No number of the vacuum came out, only a limit known since 2013 (1309.7296): if light is a wave of the
   vacuum's parts, they hardly rub. For a gas 5/3 comes out, long known (compression, for a gas, with "no spin" told).

## The proof itself

| When | Who | What | Standing on 2026-12-30 |
| --- | --- | --- | --- |
| 1975 | Lanford | Boltzmann's law from hard balls, short times | proved |
| Aug 2024 | Yu Deng, Zaher Hani, Xiao Ma, arXiv 2408.07818, 192 pages | the same for as long as the law has a well-behaved solution, whole space, two or more directions | accepted by the Annals of Mathematics 2025-10-31, not printed yet |
| Mar 2025 | the same, arXiv 2503.01800, 48 pages | the same in a box with wrap-around, then a slow flow with friction from a weak stir (theorem 2), and a flow without friction from a strong and smooth stir (theorem 3) | preprint, no journal found |
| Nov 2026 | Yu Deng, Ning Jiang, Yulong Wu, arXiv 2611.20208 | Boltzmann's law for balls with a soft push at short range, long times | preprint, abstract read |

Put in: hard, round, smooth balls that lose nothing; each ball starts independent of the others; balls ever smaller and more numerous
with the distance between two bounces held (Grad's limit of 1949), so the share of space they fill goes to nought.
In the box all has to stay below the root of log log (1 over the size of a ball), times a constant that isn't given.
The first for balls over long times, leaving aside gases that are almost empty (Illner and Pulvirenti) or almost even already.
Three laws out of the same balls: the gas law runs one way, the flow without friction runs both ways while it stays smooth, the slow
flow with friction runs one way. Only the last has no line for the heat of its own friction.

## Files

- `questions.md`: seven questions and seven checks, with what I expected and what would sink each, written before any sum. What the
  check changed about them stands at its end.
- `two_waves.md`: the short proof of point 6 with its premises, its counter-cases, and what it doesn't say.
- `limit-cards.tsv` and `limit_cards.py`: 18 draft cards, one for each box of the map that sits in the bulk, from the list of 18:10Z
  with the settled marks (`local-bulk-as-of-1810Z.tsv`). "Claims growth" is taken from the map's own words. The script stops if the
  boxes in the bulk are no longer the same. `UNSEEN` means that I didn't open what stands behind the map's word. The rounds before
  (lists of 16:42Z and 17:39Z) are in `older/`.
- `scripts/`: one script for each check, with its output beside it.

| Script | Question | Outcome |
| --- | --- | --- |
| `limit_numbers.py` | how far from the proof's limit is a real gas? | allowed bounces stay far below 1.8 (argon in a room) and 2.2 (balls of 1e-31 m in the visible universe), times a constant nobody has worked out. Real argon: 1.4e7 for each meter flown |
| `sound_all_losses.py` | how far would light get as sound? | friction, squeezing and heat together, hard balls of 1e-31 m, best at 27 percent filling: green light 13 light years, a 12 TeV ray 5 nanometers. Needed: under 1.0e-40 m and under 3e-65 m. At that filling the balls go at 0.44 of light's pace, and a ball under 5e-11 kg smears wider than it is |
| `crystal_fade.py` | how far would light get in a crystal of such balls? | green light 18.6 to 39.2 light years at 54 to 73 percent filling, from other people's tables (2311.00757; 2312.11697 agrees within 1 percent in pace and 3 in fade) |
| `leak.py` | how rarely must lines be cut? | each wall once in 6.9 billion years, if only one kind is cut: 4e-29 siemens a meter across the capacitors, or 6e-24 ohm a meter in series with the coils. Both kinds alike: once in 13.7 billion years |
| `sound_as_light.py` | the first version, friction only | 36 light years at 36 percent filling. SUPERSEDED by the line above. A sideways wave in an ordinary liquid: neighbors kept for 6.9e9 years (stands) |
| `two_waves.py` | does the short proof hold on real foams? | Kelvin's cells, A15, 24, 60 and 200 random cells: closing sums to 1e-15, two waves on all five, pace off by 1 to 3 in 10,000 at 63 cells a wave. `two_waves_lag.py`: on Kelvin's cells it gives the exact lag that the sphere packing thread found by another road. Values off by 10 percent, middles moved, coils left out: it misses, as it should |
| `foam_balance.py` | does an uneven foam at rest scatter light? | hardly by its shape: with flat walls square to the line between two middles, and values by shape, a steady field passes exactly (leftover 1e-14). By a rough sum a 12 TeV ray would run 3e37 m. If the values differ at random, a 12.2 TeV ray that comes 1.8e25 m allows about 1 part in 100,000 at 1e-31 m |
| `foam_angles.py` | which foams do the proofs of 1998 and 2003 cover? | the later one wants angles below 90 degrees. Weaire and Phelan's foam passes (A15, 53 to 78). Kelvin's cells have 60 and exactly 90, just outside. Cells at random: 10 to 33 percent of the pyramids are fine. What the one of 1998 wants I couldn't see |
| `waves_on_nets.py` | how many light waves does a net have? | two on cubes, diamond, srs, body-centered, closest packing and Kelvin's foam, with 0, 0, 0, 1, 3, 4 heavy ones. Cubes with coils on one sort of square: one |
| `loops.py` | the first version, by counting loops | 2, 2, 2, 3, 5, 6 loops a cell. NO TEST FOR LIGHT: the counts differ, the light waves don't |
| `cable_echo.py`, `cable_miss.py` | does a lossless cable look like a resistor? | 400 lumped stages, small signal: 376.73 ohm. From step 180 to 760 the largest miss is one part in 3 million, from step 60 it is one in 400,000. In 1.983441 J, stored 1.983441 J. Turned round at step 600 all comes back. With 0.2 percent of 377 ohm a stage: 36 percent back, 24 still on the way, 40 heat |
| `kac_ring.py` | one-way out of a rule that runs both ways? | order 0.352 after ten steps (law 0.356), the same ten steps back from the start. 60 on and 60 back restores all. A ring of 2,000 is home at 4,000 |
| `round_parts.py` | which numbers come from being round? | 5/3 and 0.6607, for hard balls. How sticky a gas is needs the size of a ball |
| `gas_golden.py` | is thin argon a real material for the sweep? | yes, as one that HAS TO MISS: heat conduction 2.1 percent off a direct reading (17.61, methods good to 1 or 2 percent), stickiness 13 percent off at 500 K and 25 at 1,000 K when set at 300 K. 5/3 and sound hold. Needs `SWEEP=<copy of the sweep's folder>` |
| `one_free_electron.py` | how fast does one free electron on neat rows come right? | halving the step cuts the miss 4 times with the extra copies left in, 2 times with them lifted. Light's miss: 4 times |

Python 3 with numpy and scipy runs them all in seconds.

## What it rests on, and by which letter

- T (a proof, with its premises): everything said about the proof. Light on standing nets (Nicolaides and Wang 1998; Chung, Du and Zou
  2003, sharp angles only). My own short proof: flat walls square to the line between two middles, values by shape, a box that repeats,
  long waves. An endless net of springs evens out toward both sides (math-ph/0210039). Bell's limit, if nothing outruns light.
- M (measured on the question): argon's heat conduction and stickiness, helium-3's sideways wave, spins turned round in a solid, the
  weak force's own one-way piece (1207.5832).
- R (measured, read through a law): how far green light and the 12 TeV ray came.
- B (borrowed): the plain laws of dense gases for the fade, tested on real gases and carried down to 1e-31 m, without a quantum rule,
  which is fair only for balls well above 5e-11 kg. The plain law of haze. Computed tables for a crystal of hard balls (2311.00757).
- P (my pick): the pace of sound put equal to light's. In a thin gas the balls would then outrun light by a third, at 27 percent
  filling they go at 0.44 of its pace.
- N (nobody has it): a limit for voxels that flow and hand on light's lines uncut.

## Opposites that were tried

- "One-way time needs a lossy part": no. Turning round all motions, spins and outside magnets brings everything home.
- "The start sets the direction": FALLS, it was mine. It evens out on both sides. If tidy voxels keep coming in and never leave, that is
  a one-way law and no start.
- "Light can't be a sideways wave in something that flows": too strong. Helium-3 does it, cold, in a narrow band.
- "It's the size of the ball": no, the kind of wave comes first. A crystal of hard balls has the right kind and still fades.
- "Light needs parts in step": that was a label. It needs something that restores a sideways shake.
- "A bulk law of lossless parts always runs one way": no. The average of all (Dobrushin 1979), a grip without randomness, and a smooth
  strong flow run both ways. With weights that differ at random a grip gives a one-way law, too (math-ph/0505075).
- "Growth needs a nearly empty space": no. One ball between fixed posts spreads (Bunimovich and Sinai 1981), if the posts stand so
  close that no lane stays open. With open lanes it spreads faster than that law (1404.3293).
- "An uneven foam scatters light": hardly by its shape, if its walls are flat and square to the line between two middles. The SPICE
  thread found the same.
- "The number of a voxel's walls decides how many light waves there are": no. The three directions of space do (`two_waves.md`).

## Not checked

The proofs themselves (read: statements, premises, outlines). The old papers of 1975 to 1993, known through later ones. Of the proofs
of 1998 and 2003 an abstract and a reader's report. My short proof has had no second reader. Most of the map's sources, by their abstract only. An announced proof for balls that
also attract (OpenAI Math Release preprint no. 364, known to me only through a remark in another paper) and one for shock waves (Zenodo
25736539): not opened. The lead on what voxels keep: Claudes only.

## Slips

Found by the check: the first reason why a gas has no light was missing. 36 light years counted friction only. The start doesn't choose
a side. "Grows in bulk" on our voxels isn't shown. Argon's "measured" heat was theory. The count of loops is no test. Two cards named the
wrong source (1406.4088 is neutron minus proton, the weight is 0906.3599) or the wrong support (dark energy on readings is fitted).
Found by the second reading, all in the words: the leak holds per wall and has a twin on the coils. The older proofs don't cover Kelvin's
cells. What is kept doesn't settle the waves alone. Light needs one kind of line to move the other. "Not by its shape" was "hardly". "No, on any
kind" was "hard balls show it". Weights and springs bring a push wave as well. 0.44 of light's pace and 5e-11 kg at the best filling. The
500 K value for argon (34.03) is run on by hand from a paper on mixtures, and the waves of 2023 are a preprint.
Found before: two "measured" numbers had 5/3 inside them already. The pace of sound in argon is now the one measured at 300 K. The 5/3
of argon is read from sound (NIST 1988) with Boltzmann's constant from a resistor's noise (2017), because the constant fixed in 2019
leans on sound in gases with 5/3 put in. A lone electron's miss on neat rows falls in step with the spacing, not with its square.

## Energy

In: the balls' energy of motion at the start. Stored: all of it, as motion. Out: nothing. No energy is lost, so nobody has to pay for
energy. The order of the start is used up, and nobody knows what paid for that order. A flow pays with its own motion for the heat it
turns into. The cable: the source lends 1.983441 J and gets it back after the echo. Light's own noise is not paid by any of this and
stays an open bill.

## Suggested, waiting for a word

For the map: a limit card on every box in the bulk, a note on one-way time beside the spec, no line of its own, two older proofs, and the
short one once somebody has read it. For the sweep: thin argon as a real material that has to miss, and six tests (turn it round, how far light gets, until when, the start is a
setting, work out the waves, no answer inside the reading). The sweep has taken argon in and found a place for the tests.
