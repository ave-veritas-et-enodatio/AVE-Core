# First pass: seven kinds of hardware against the 13 lines

**History since 2026-12-30.** The map has 16 lines now and goes by meter readings: `graded-by-readings/result.md`. `cells.tsv` holds today's marks and no longer the ones that are counted below; those are in `graded-by-readings/cells-before.tsv`.

Written on 2026-12-28, 03:39 to 03:55 UTC (evening of December 27, Pacific), by the thread "Document the key vacuum framings". Paper and reading only. CHECKED BY ANOTHER CLAUDE at 05:55 UTC (`/mnt/project-files/independent-audit/hardware-map-2026-12-28/CHECK.md`, ten points), by no person. All ten are taken over in this file and in `cells.tsv` since 06:09 UTC. The section "What the check changed" lists them. It is step 1 of the plan that Grant approved at 04:00 UTC on a card ("Yes, with the suggestions"), done ahead while the card was open. The matrix, what it says and the five strikes have been on the page since 04:08 UTC: https://claude.ai/artifact/ETwmhtFEDzUKDuuJcZnPZR#92879cb1-868c (tab "Hardware map").

Tables: `cells.tsv` (91 boxes, each with a mark, a reason and a source), `count.py` (draws the matrix and counts), `reach.py` (how hard a wave has to be, and the counting argument).

## The matrix
BY ITSELF = it comes out. put in = it works once a rule or a number is put in. by hand = in part, or only with something trimmed or hidden by hand. FAILS = conflicts today. open = nobody has shown it. - = we haven't looked.

```
line     smooth       ours       rows    flashes   readings      links    strings
   1     put in    by hand    by hand    by hand          -     put in     put in
   2     put in     put in     put in       open       open     put in     put in
   3     put in    by hand    by hand  BY ITSELF       open     put in     put in
   4     put in     put in     put in       open     put in  BY ITSELF     put in
   5     put in     put in     put in       open     put in     put in     put in
   6    by hand    by hand       open    by hand    by hand      FAILS       open
   7     put in    by hand    by hand       open          -     put in       open
   8  BY ITSELF    by hand  BY ITSELF       open          -          -          -
   9     put in    by hand       open       open    by hand  BY ITSELF  BY ITSELF
  10     put in     put in     put in       open     put in  BY ITSELF     put in
  11     put in      FAILS       open       open       open       open     put in
  12     put in    by hand     put in       open       open       open     put in
  13     put in       open     put in       open          -       open    by hand

   smooth: BY ITSELF 1, put in 11, by hand 1 | runs (by itself or put in): 12
     ours: put in 4, by hand 7, FAILS 1, open 1 | runs (by itself or put in): 4
     rows: BY ITSELF 1, put in 6, by hand 3, open 3 | runs (by itself or put in): 7
  flashes: BY ITSELF 1, by hand 2, open 10 | runs (by itself or put in): 1
 readings: put in 3, by hand 2, open 4, - 4 | runs (by itself or put in): 3
    links: BY ITSELF 3, put in 5, FAILS 1, open 3, - 1 | runs (by itself or put in): 8
  strings: BY ITSELF 1, put in 8, by hand 1, open 2, - 1 | runs (by itself or put in): 9
```
(That's the first pass. Today's marks stand in `cells.tsv`, and `python3 -I count.py cells.tsv` prints them. Neat rows run 8 lines and not 7 since 20:08 UTC on December 29: line 7 went from by hand to put in with step 14.)

## What it says
1. LINE 11 PARTS THE KINDS WITH PARTS FROM THE ONES WITHOUT. A force that grips only left halves runs on the two kinds without parts (smooth, strings). On all five kinds with parts it fails or is open, and no other line cuts just there. It is also the one conflict on our own scorecard. But "open" mostly says that nobody has worked it out, and step 2 found that it strikes out no kind. IT DOESN'T SPLIT THE KINDS BEST, as this file said until 06:09 UTC. Pairs of kinds told apart, out of 21 (`check-taken/split.py`): lines 9 and 3 have 18 and 17, line 11 has 14. Counted only as runs or doesn't, lines 1, 3, 9 and 12 have 12 and line 11 has 10.
2. LINE 3 SPLITS THE KINDS WITH PARTS: parts that last (ours, rows) have a state of rest and have to hide it, flashes and links don't. That one is settled on paper (see "Counting").
3. LINE 6 IS NOBODY'S. No kind explains why a level that's the same everywhere weighs next to nothing. Flashes give the leftover about the right size, and it wobbles.
4. NEAT ROWS RUN MORE OF THE LIST THAN OUR VOXELS TODAY: 7 lines by themselves or put in, against 4. BUT THE TWO COLUMNS ARE JUDGED BY DIFFERENT YARDSTICKS: ours is one design with all its faults, the other six are the best version in print. Count "by hand" as running, and ours have 12 and rows 10 (11 until 2026-12-29 18:00 UTC, when line 13 for ours went from open to by hand: an even yardstick with readings and strings, no new result). Two blind readers have rows ahead either way (9 and 8 lines against 2 and 3). Computers run light, electrons, color and even the magnet on such nets. Missing there: gravity, and any reason why the rows shouldn't show a direction. Ours have a picture for gravity, by hand, and no direction.
5. THE KINDS THAT EXPLAIN MOST ARE FURTHEST FROM OUR UNIVERSE. In links first three lines come out by themselves (whole charge, gravity, links; the last two are close calls), but the best-worked case is a universe whose empty space pulls together. Ours pushes apart. The column joins two theories that nobody has joined, holography and, on lines 5, 11, 12 and 13, Finster's.
6. THE SMOOTH KIND RUNS EVERYTHING AND EXPLAINS ALMOST NOTHING: 11 lines are put in, one comes out.

## Parts like water molecules: six strikes
Grant's picture of 19:05 was water molecules. Six results stand against parts that are just like them, and every kind on the list is a way round some of them.
| Strike | Kind of result | Who gets round it, and how |
|---|---|---|
| Parts with a state of their own that only talk to neighbors | measured (Bell tests, PMC10172133) | all kinds on the list: only the whole has a state |
| Lasting parts always have a state of rest | our own count (below, checked). In print close to it: nets with finitely many nodes and links in each region (1504.06070). gr-qc/0605006 is about random points and says nothing on parts that last | flashes, readings, links, strings, smooth. Ours and rows have to hide it |
| Waves of the parts themselves bring a push-pull wave, and light has none | textbook, and derivation 1 | everybody: light is a phase between parts, not their motion |
| On a plain net each left half brings a right one | proof (Nielsen and Ninomiya) | smooth and strings. For nets three ways are being tried, below |
| Gravity's waves can't come out of a medium in a fixed space, if it has no state of rest and its energy flows from place to place | proof (Weinberg and Witten, as told by Carlip, 1207.2504) | ours and rows by having a state of rest, flashes, readings and links by making space itself |
| The whole of Einstein's gravity can't come out of parts that each have readings of their own and share one clock: everything inside would have to stand still | proof (Marolf, 1409.2509). It holds on a grid or not, with a state of rest or without. It speaks about the exact law | links, strings, smooth. Everybody who puts the law in from the start, as ours do. Weak waves of gravity. Open: flashes, readings, a net that makes its own space |

## Counting: lasting voxels have a state of rest even if none has a state of its own
The proof in print is about a net that is simply there, and it says nothing about sums over many nets. Grant's working assumption (no voxel has a state of its own) could have been a way round it. It isn't, for voxels that last. Their number flows like a current: J = (n, flow). An observer with four-velocity u counts n(u) = J.u in each cubic meter. If that has to be the same for every steady observer, J.(u - u') = 0 for all pairs, and five observers are enough to force J = 0, no voxels at all (`reach.py`: rank 4 of 4). At half of light's speed one counts 15 percent more. It holds for any state with an average count, a quantum one too. Still helium is the example from the lab: no atom has a place of its own, and the liquid has a state of rest all the same.
Ways out: parts that can't be counted through time (flashes: so many per cubic meter AND second, which looks alike to all), parts that are only readings, or plus and minus voxels that come and go in pairs, so that only their difference lasts and is zero. The last one is flashes again.
Worked by hand here, textbook in spirit (in a vacuum without a state of rest no vector can have an average). CHECKED at 05:55 UTC by another Claude: it holds, with its condition. ADDED BY THE CHECK for parts with definite paths: they don't have to last for good, and if the odds are alike at every place a finite number in each region is enough, no average is needed. Tried here, and it stands: the finite set of directions of the paths that pass near one event would have to look the same after one push, twice that push, three times and so on. A finite set can't fill endlessly many such drawers evenly. WITHOUT definite paths (Grant's working assumption) the finite average stays, and there the parts do have to last.
More ways out, from the check: no fact at all about how many are here, as in ordinary fields. An endless number everywhere. A count that goes by a region's surface. Parts that differ from one observer to the next. A net that makes its own space, where "the same place" has no meaning yet. For readings it's disputed (Henson, gr-qc/0604040: a sum over nets doesn't get rid of a state of rest; an argument, no proof).

## Left halves only on a net: where it stands in print
- Plain nets: each left half brings a right one. Uneven nets don't help by themselves. The extra ones fade for a lone electron, and come back once light is on (Griffin and Kieu 1992 and 1993, flat nets, by computer: hep-lat/9211022, hep-lat/9307011). The same worry hangs over the claims that a sum over nets makes them fade (2205.12208), because light isn't in there.
- With time as a row, too, there's a construction for the electroweak force, with whole families, proven for all cases without net magnetic flux (Kadoh and Kikukawa 2007, 0709.3658). That's a grid for computing in imaginary time, not a medium.
- With space as a grid and time running on: a design from November 2026 (Grabowska, 2611.13886). Left halves sit on one wall of a slab with one more direction, their twins on the far wall, and the slab in between screens the force like a dielectric, so that the twins feel next to nothing. Tested on small grids in fixed fields. Not proven.
- Against one of the routes: Golterman and Shamir 2026 (2603.15985).
CORRECTED 04:55 UTC: this file first called that slab with a screen "a lead for our own conflict, not worked". That was wrong. The weak force thread read the paper on December 25 and put it aside: its inside is given by hand and has no motion of its own, a really stiff inside lets light, color and the weak force through, and a loose one brings twins into every sheet.
THE ANSWER ON THIS LINE (step 2 of the plan, 04:55 UTC) is in `../left-halves/result.md`: no proof forbids left halves on parts, neat rows have a recipe for color, the weak force and hypercharge, without the Higgs, since December 21 (2612.33953, its heavy twins proven only at a force of 10^-424), uneven nets have a part of one (2601.04304, light's sort of force), and nobody has one for parts that swap or for flashes. No mark in the matrix changes.

## Flashes, since 05:20 UTC (step 3 of the plan)
The answer is in `../electron-on-flashes/result.md`: an electron can't sit on a single flash (by hand: a fixed number of switches for half a unit of turning asks for a state of rest), perhaps on the steps between flashes, and nobody has tried. Flashes that are really there jolt whatever crosses them. No mark in the matrix changes, but seven reasons in `cells.tsv` do. Two of those are about links first: the version that has left halves picks a direction in time at every point (2111.05556), so no version of that kind has lines 3 and 11 both.

## Is a kind missing? Yes, at least one: strings in smooth space
One kind of cable, and every particle is one of its notes. Space is smooth and has extra directions, rolled up small. Gravity's wave is among the notes, and nobody put it in (0708.1917). At least a quadrillion versions have the right one-sided particles in three families (Scientific American on 1903.00009). So many versions that no measured number has come out. The extra directions and partner particles it needs haven't been seen, and whether it allows a universe with our dark energy is disputed (1808.09440 says yes and answers those who say no).
It would show in gravity at short distance: by one conjecture one direction is 0.1 to 10 thousandths of a millimeter wide (2205.12293), and tests leave 30 at most (2002.11761).
Others looked at, and where they went: 't Hooft's machine under quantum theory is "everything fixed beforehand" (a way round in the choices table); superfluid vacuums are "parts that last and flow"; Finster's causal fermion systems are "links first" (the filled sea of electron-like waves, and space is what they have in common; one group claims the known forces, left halves and gravity, with eight kinds of three families put in and plain fields only, 1409.2568).

## A likeness worth telling Grant one day
In loop gravity a particle like the electron, without its weight and its charge, is the loose end of a line in the net (gr-qc/9401011, 1994). The line is gravity's there, not the electric field's. Grant picked just that on December 25: "The end of a field line".

## How far from reach
| Size | Energy of one quantum that short | Against the hardest cosmic ray (51 J) |
|---|---|---|
| Our voxels, 1e-31 m | 316,000 J | 6,200 times |
| 3 Planck lengths | 650 million J | 13 million times |
| Cubes at our own limit for parts that stand still, 3.7e-31 m (test 11, not checked) | 85,000 J | 1,700 times |
| Rows with 24 equal grips at theirs, 5.4e-30 m if the hardest cosmic ray was iron (framing 65). No rule tried lets an electron live on them (framing 71) | 5,900 J | 115 times |
| A rolled-up direction of 1 to 30 thousandths of a millimeter | 1e-21 to 3e-20 J | within reach of a tabletop |
These are Planck's constant / 2 pi x light's speed over the size, a wave 2 pi parts long. A wave just one part long has 6.3 times as much, 2 million J at 1e-31 m. Until 06:09 UTC this table had rows at 2e-27 m, 16 J and "a third": that's where the spectrum of cosmic rays ends (1210.1847), and our own limits are far harder.
So "hidden" comes in two sorts: hidden for good (smooth) and hidden by size (ours, flashes, readings).

## What this changed on the page (done, 04:08 UTC)
1. A seventh row, strings.
2. First steps: line 11 before "can an electron live on flashes?". By the draft's own rule the next test is the one that best splits what's left. Flashes are one kind of seven, line 11 parts five from two.
3. "Do the parts last?" stays the widest fork among kinds with parts.

## Soft spots, for whoever checks
1. "By hand" against "put in" is a judgment. Point 4 above hangs on it. The blind readers agree with "runs" or "doesn't" in 82 and 84 of the 91 boxes, on the exact mark in 57 and 49.
2. "Textbook" boxes have no page behind them here: links 1, 3, 7; strings 1 to 5, 10; rows 13.
3. Most papers were read through a summarizer in its own words, partly cut off. Exact sentences weren't compared.
4. The Bell strike has its two ways round (links with no speed limit, everything fixed beforehand).
5. Counting assumes that an average number of voxels exists, or, for parts with definite paths, a finite number in each region.
5b. "Smooth runs line 11" holds as far as anybody can calculate. Without a net nobody has a full definition of a force on left halves only, and that is known as an open problem (2611.13886 says so in its introduction). So smooth isn't quite safe on that line either. Since then: a grid with time as a row gives one, if its proof holds (Craig, 2610.09093, October 2026), and Witten's version keeps the waves in smooth space and puts only the force on the grid (2611.05051, November 2026).
6. Seven kinds is still one evening's list.

## What the check changed (05:55 UTC, taken over 06:09 UTC)
1. Line 11 isn't the best splitter (point 1 above).
2. A CHOICE WAS MISSING: IS ANYTHING BENEATH THE QUANTUM RULE? Nothing. A hidden guide that steers every particle and never shows (set aside on December 25 with Grant's yes, for our voxels). Everything fixed beforehand. Or a leak: now and then a state picks one outcome by itself, and a little energy comes in from nowhere (framing 25 has it as open). The leak shows in faint x-rays from still matter. XENONnT (2506.05507) shut out the strength proposed in 1986 and pushed the limit down some 135 times, for noise that's alike at every frequency. Another group shut out one version with gravity as the cause (2601.00651). And IS GRAVITY QUANTUM LIKE THE REST? If it's a second hardware that isn't, it has to jitter, and one version is out (2403.08912). Both are choices and not kinds here, because they go with several kinds. Gravity that isn't quantum doesn't go with readings, links and strings, where gravity is made of the same stuff.
3. A sixth strike, Marolf's proof (table above). TRIED TO BREAK IT HERE: *only the whole has a state* is no way out, because the proof is about readings and not about states. Neither is a law whose level isn't read (the number of voxel-beats given): the leftover is the same number everywhere, so the edge can read it. Projecting on slow states is no way out if nothing outruns light. WHAT'S LEFT IS A LAW THAT ONLY NEARLY HOLDS, OR GRAVITY'S SYMMETRY COMING OUT AS WELL (2108.06582, no full model). MY REASON FOR THE FIRST WAS WRONG (the check, 07:17 UTC, worked again here): I had said that a far meter drowns in noise because gravity's tie is so weak (`check-taken/farmeter.py`). One meter at one spot does. But the meter in the proof is a closed shell of them, and in an exact law that shell reads the energy without any noise, however weak the tie, as it does with charge. Noise at the shell comes in only as far as the law itself fails. SO "NEARLY" HAS A LEAST SIZE. Two lines of algebra: say the energy inside is H = E + D, with E what the edge reads and D its miss. A reading A inside doesn't feel E, so its change is i[D, A]. If A swings in full between two levels a step apart, the miss on one of the two has to be at least half the step. For a strontium clock that's 1.4e-19 J, and if a whole collision of 13.6 TeV counts as one step, a millionth of a joule. Nobody was found who has built such a law, and the simplest breach in print, a small weight for gravity's wave, gets the solar system wrong (1207.2504).
4. The count holds, with additions (above).
5. Rows against ours: two yardsticks (point 4 above).
6. FOUR MARKS: line 3 links and line 4 readings from "by itself" to "put in", line 13 links to "open", line 13 strings to "by hand". Links run 8 lines now, strings 9. Rows stay at 7, ours at 4, readings at 3.
7. Rows' size and joules (table above), and framing 65's rule in the box for line 3.
8. Craig's recipe: its way round the proof is a zero where the twin would sit, not the long reach. The Higgs isn't in it.
9. The proton: a limit on the tie and no strike, see `../left-halves/result.md`.
10. Reasons and sources of 25 boxes.
For step 5 the new signs were run against the fixed rules, see `../closest-sign/result.md`. The pick stays.

## Energy
A comparison moves none: nothing in, nothing stored, nothing out. Open bills, by kind: light's noise on every kind we've worked (3.7 million J for each voxel of 1e-31 m, no end on a smooth line). New parts as space grows, for ours and for rows, and nobody pays. In flashes a particle may pick up energy from nowhere: an electron at most 6.4e-28 J a second by the one that was watched in a trap, or 4.2e-45 J a second if flashes jolt the electrons in matter the same way (`../electron-on-flashes/result.md`, F1). The 0.1 eV since the beginning that stood here is what an old neutrino gets at most. Nobody pays for any of it. A leak beneath the quantum rule would heat matter a little out of nothing, and a gravity that isn't quantum would shake what it pulls on. No payer found for either.

## Put on the pages already
- Draft, table of kinds: "An electron on it has only been proposed" with a link (flashes), and "in the best-worked case" (links first).
- Framing 58: the counting argument, marked as worked here and not checked.
- Datasheet, smallest circuit with lumps: the published design in superconducting parts carries light only, no electron.
