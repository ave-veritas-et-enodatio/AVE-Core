# The message from the author

## 2026-12-28, 11:18Z

Step 8 of the hardware map is worked and ready for your check: what keeps space laid out in three directions if nothing stands behind the voxels? My own pick, not Grant's and not the coordinator's, and the last until Grant picks. No try spent.

Files: /mnt/project-files/key-framings/three-directions/ (result.md, questions.md from before the work, cells-line14.tsv, scripts/ with nets.c and all runs). On the page: Hardware map, "What keeps space laid out in three directions?", its In-short line and step 9; framing 94; first tab, question 4 and news.

Please try to break these first:
1. nets.c itself: moves, counting factor, the soft well on corners. Does the wish for 14 neighbors hold three directions, or only slow the fall into threads?
2. "For a while": lifetimes on 128 and 432 voxels only, nothing fitted. Does it last longer or shorter as the net grows?
3. Light's noise goes by corners (580,000 to 600,000 J each at 1e-31 m), so it pulls towards fewer corners. Is "1.6 to 1.8 million J a voxel from flat foam to threads" fair, when my own threads kept six corners? Is 150,000 J for a wrong neighbor right?
4. 5.1043 corners round a wall, right to some 117 digits.
5. The eight marks: "by hand" for ours, readings, links and strings, "put in" for rows, flashes and a liquid.
6. "A rule in time, no shared clock needed" rests on 1307.5469, two directions of space only.
7. "We found nobody who tried a wish for 14" is two searches. Papers were read through a summarizer.
8. Are the answer to question 4 (yes, but not free) and the suggested line 14 fair, and marked as not ruled?

# Question sheets for the readers

---
## A.md

# Sheet A: dice on nets, from scratch

Write YOUR OWN program (C or C++) that throws dice on closed nets of tetrahedra with the 2-3 and 3-2 moves at a fixed number of voxels, starting from Kelvin's foam (sizes such as 128, 250, 432, 1024, 2000 voxels). Get the proposal factors right (detailed balance) and prove it by a test against something exact (a net small enough to list all of its states, or an exact identity).

Weight exp(-S) with
S = g * sum over voxels (neighbors - 14)^2 + b * sum over walls (sides - 5.1043)^2 + e * (corners - 6 * voxels)^2.
The last term is a soft well that keeps the number of corners near six a voxel; take e so that the number of corners scatters by some tens, and say which e you took. (You may also try e = 0.)

1. g = b = 0: what becomes of the net? How far apart are two voxels, for several sizes?
2. g > 0, b = 0 (say 0.1, 0.3, 1, 2): what becomes of it? Same question with a crumpled or otherwise disordered start, not only from Kelvin's foam. Directions by count, and by a random walk if you can.
3. Is Kelvin's start forgotten? At g = 1 (and a firmer one), follow how many of the original walls (pairs that touched at the start) are still walls as the rounds go by, compared with the number expected if everything is forgotten. Is the net a crystal with a few swaps that go back and forth, or does it flow? How many rounds until a typical voxel has changed half of its neighbors?
4. What is the value of the g-term and of the b-term per voxel in each kind of state that you find at the SAME g and b? Which state does the price prefer, if any?
5. Do the states last? If one gives way to another: when, at which sizes and which g, from several seeds.
6. What part does the soft well (e) play? Is the number of corners held by the g-term alone if e = 0?
7. The move set keeps the net's overall shape in the sense of topology (here a box wrapped round in three directions). What does that put in from the start, if anything, and does it matter for the answers above?

---
## B.md

# Sheet B: does it last, and for whom?

Take the dice of the setting with
S = g * sum over voxels (neighbors - 14)^2 + b * sum over walls (sides - 5.1043)^2 + e * (corners - 6 * voxels)^2 (soft well on the total number of corners).

A net that starts as Kelvin's foam may stay in one kind of state for a while and then change to another. In print such nets (without the g-term) have two: a crumpled one, and one of thin branching threads, with a jump between.

1. By argument first: which kind of state should win in the very long run at large g, or at large b? Can threads satisfy the g-term (every voxel exactly 14 neighbors) and the b-term as well as a foam laid out in three directions does? Build examples, or prove they can't exist. What does this say on whether such a price PREFERS three directions, or only makes the way out harder?
2. How should the time until a laid-out net lets go depend on the number of voxels, if the change starts at one spot and spreads? And for nets too small for that? How should it depend on g?
3. Test it with a program of your own (C or C++; get detailed balance right): time until the net lets go, for at least three sizes (say 128, 250, 432, 686, 1024 voxels) and a few settings where it does let go within your patience, several seeds each (8 or more). Count rounds (one try per corner). Say how you decide that it let go, and check that the threshold isn't what makes the difference between sizes.
4. Which state has the larger weight at one size (say 128 voxels) and firm settings? If you can, do it by a method that goes both ways (umbrella sampling, tempering between settings, or integration along a path), and say how far to trust it.
5. If a net as large as the seen universe (some 1e173 to 1e174 voxels, some 1e57 beats, if voxels are 1e-31 m wide and a beat is the time light takes to cross one) had to last, what would follow for the setting from your numbers? How would the rate of swaps go down along the way?
6. What would a proof that it lasts for good, or never does, need?

---
## C.md

# Sheet C: light's own noise on such nets

The model of light on the net: every WALL is one capacitor C between its two voxels (more exactly: carries one line variable), every SEAM closes a loop of three walls and carries one coil L. That is lattice electrodynamics: with B the seam-by-wall matrix of signs, the beats are w = w0 * sqrt(eigenvalues of B^T B), w0 = 1/sqrt(L C), all walls alike and all seams alike. Each beat that isn't zero carries half a quantum of noise, h-bar w / 2.

On Kelvin's foam the long waves must run at the speed of light, with voxels of volume (1e-31 m)^3 each.
1. Get w0 in units of c/(1e-31 m) from the long waves on Kelvin's foam, and the noise per voxel and per corner in joules. Do it with a program of your own.
2. How does the total noise go with the net? Count the beats that aren't zero on any such net (exactly), and give the noise per corner for: Kelvin's foam; a net disordered by swaps; a small closed net (5 voxels; 8 voxels as the 16-cell; 120 voxels as the 600-cell); a net of threads (make some: stack voxels one by one with the 1-4 move, or glue small balls along seams). How constant is it?
3. So if light's noise were a price on nets with a fixed number of voxels, which nets would it favor, by how much per voxel, against Kelvin's foam? What is the smallest number of corners a voxel can do with on a closed net? Take care with what is held fixed: the size of a voxel, the total volume, the speed of light on the new net, L and C.
4. Is it fair to use a lattice sum of h-bar w / 2 as a price at all? What speaks for and against it? Does it matter that its size is set by the shortest waves?
5. Suppose each voxel "wants" 14 neighbors with a cost in joules of K * (neighbors - 14)^2. How large must K be so that the noise doesn't pull the average down by more than one neighbor? And does such a K already keep the net from going over to threads that have 14 neighbors at each voxel?
6. Suppose threads have as many corners as the foam. Is there a pull then?

---
## D.md

# Sheet D: how well do we know "three", and how flat?

Papers: open them (arxiv.org, inspirehep, pdglive.lbl.gov); up to December 2026.
1. From which size to which size is it MEASURED that space has three directions? Separate: gravity (inverse square), an extra direction that light and matter can enter, waves of gravity over cosmic distances. Numbers with their confidence levels and sources.
2. How flat is space: the newest combined limits (Planck, ACT, SPT, DESI DR2 and later, supernovae)? Sign, size, error, is any of them away from zero by more than two sigma, and which data drive that? What radius of curvature is allowed at least (at two sigma)?
3. A space filled with equal regular tetrahedra ("equal blocks"): how many of them round each edge, on average, for flat space? Which average number of neighbors does each point have then? If space is as flat as measured and the edge is 1e-31 m, how many digits of that average are fixed? Derive it.
4. Is that a demand on EVERY net of tetrahedra that is to be flat space, or only on equal blocks? Kelvin's foam: what are its averages? Between which values can the average number of corners round a wall lie for foams that fill flat space, if voxels may have different sizes and shapes? So for a foam of voxels with unequal sizes, does flatness fix such a number at all?
5. What else fixes how flat a net is at large, if it has no sizes? Does "directions by count = 3" know anything about flat or curved?
6. Is there a sense in which "space is flat" is one more number to put in by hand, or does known physics have a reason (inflation; the law itself)?

---
## E.md

# Sheet E: who has tried it, in print?

Search the literature (arXiv, INSPIRE, journals; up to December 2026). Open what you cite; quote the sentence that matters.
1. Nets of tetrahedra thrown with dice in three dimensions ("dynamical triangulations", 1991 on): which states are there, what kind of jump, which numbers for how distances grow (Hausdorff dimension) and for the random walk (spectral dimension)? Is there any setting with a smooth three-dimensional state?
2. Who has added a term on the number of neighbors (or of tetrahedra) at each POINT, or on the number of tetrahedra round each EDGE, to such nets in three or four dimensions? Any form counts: powers of the vertex order (measure terms), squares of the deviation, curvature squared. What did they find, exactly? Is there a "wish" for a certain number of neighbors among them?
3. The same for nets in two dimensions (froths, cells, triangulated sheets, graphs that want six neighbors each): who, when, what did they find (does it lie flat, freeze, become a glass, fall apart)? Look among physicists of froths and glasses as well as among people who work on quantum gravity.
4. Graphs in general whose points want a fixed number of neighbors or whose Ricci-like curvature costs something (Conrady; Chen and Plotkin; Trugenberger; Kelly; Biggs; Kleftogiannis; others): does a three-dimensional space come out for anybody? With what put in?
5. The most recent state (2024 to 2026) of all that.
End with a list "nearest to: each voxel wants 14 neighbors, in three dimensions, with neighbors that swap", best first, with what is the same and what isn't.

---
## F.md

# Sheet F: a rule in time, and the other kinds of hardware

Search and open papers (up to December 2026); quote the sentence that matters.
PART 1. Blocks in layers of time ("causal dynamical triangulations").
1. What comes out for a universe with three directions and time, and with two directions and time: how many directions, by which measure, at which settings, how large in blocks? How do single instants of it look (their own Hausdorff and spectral dimension)?
2. What is put in (block shape, layers, Einstein's count, topology, number of settings tuned)?
3. Is the common clock (layers) needed? Which rule does the job without it, in which dimensions has that been shown, and what is the state for three directions of space?
4. Blocks without any rule in time: has anybody got four large directions that way, with what tuned, and is it settled?
5. "Causal sets" (events scattered at random, links to the past): do three directions come out, or what most sets look like, and what has been added to weigh that down? Does the number of directions go in?
PART 2. Marks. One demand: "Space has three directions, from the smallest sizes measured up to the horizon, and is flat to a few parts in a thousand." For each kind of hardware below give one mark, by its best worked-out version in print, with a reason and a source, and say how sure you are and which mark would be next best:
- "comes out": three large directions follow from the parts' rule, shown in print, and "three" isn't already in each part
- "put in": the room or the rule has it
- "by hand": it's in each part, and at large it only comes out with a setting or in one model
- "fails": it's been worked and gives another number, with no version in print that avoids it
- "open": nobody has shown it
The kinds: (a) smooth space without parts; (b) voxels that last, swap neighbors and flow, with nothing behind them, four at each corner; (c) neat rows (a fixed lattice); (d) flashes: point events, scattered, nothing between them; (e) parts that are only readings (nets of relations or matrices of numbers, no parts in a space); (f) links first: entanglement on an edge from which the inside comes out (holography); (g) strings, matrix models included; (h) a flowing quantum liquid like helium-3 in a vessel or a room.
Say also where the marks don't fit well (is "by hand" against "put in" clear for each?).

---
## setting.md

# Setting (for every sheet)

A thought about space: what if the vacuum is made of parts ("voxels") and NOTHING stands behind them, no room they sit in? Then all there is, is who touches whom: a netlist, without a layout. The question of the day is what that means for space having three directions.

Our picture of a foam: voxels fill it like cells. Two voxels meet at a WALL, three at a SEAM, four at a CORNER. By who touches whom that is a closed net of tetrahedra: point = voxel, line = wall, triangle = seam, tetrahedron = corner. (Simplicial complex: no two voxels share two walls, no two corners the same four voxels.) "Sides" of a wall = the number of corners (tetrahedra) round that line. "Neighbors" of a voxel = lines at that point. In such a net, neighbors = corners at the voxel / 2 + 2.

SWAPPING NEIGHBORS: the 2-3 move (two corners that share a seam become three round a new wall) and its reverse, the 3-2 move. Number of voxels fixed. A NEW VOXEL: the 1-4 move and back.

KELVIN'S FOAM (body-centered cubic grid, wrapped round in three directions, L x L x L cells, 2 L^3 voxels) has 14 neighbors and 6 corners a voxel; it's flat.

"Thrown with dice" = Metropolis Monte Carlo: a net gets the weight exp(-S). One ROUND = one try (2-3 or 3-2, half and half) for each corner. This is not a run in time; the dice only sample nets.

"How far apart" = the number of walls crossed between two voxels, averaged over pairs. "Directions by count" = d in (average distance) ~ (number of voxels)^(1/d), from size to size. There are other ways to count directions (e.g. how a random walk spreads).

Rules for you
- Work on your own. Don't open anything under /home/user/audit* except the folder you were given, nothing under /mnt/project-files, no project memory, no project docs. Papers and web pages are fine where your sheet says so.
- Say for each answer what it rests on: exact, own computation (with size, seeds, number of rounds), a paper you opened (link, and whether you saw the text itself), or memory.
- Give numbers with their scatter. Say what you did NOT do.
- Everything you say about life in general ("nobody has...") needs the searches you did.
- Plain words where you can.
- Computer: 4 cores for several people. Use one process at a time (two at most, short), OMP_NUM_THREADS=1, `nice -n 10`. Foreground commands stop after 120 s: start longer ones with nohup in the background, write to a file and look later. Stop only your own processes, by number. Total time: aim at 45 minutes, stop at 70.
- Write your report to the file you were given (Markdown), with a short list "Answers in brief" on top, and keep your scripts beside it.

---
## spec.md

# Known physics as 13 demands on whatever the vacuum is made of

| Line | What it must do | How closely that is measured |
|---|---|---|
| 1. Lossless | In = stored + out, and nothing turns into heat | Less than half of the oldest light is lost in 13.8 billion years |
| 2. Matched | 377 Ω for light’s two sideways waves, and nothing comes back, at any frequency and near any mass | Light of up to 3.7 PeV gets through. Near a mass 377 Ω moves by less than 4 parts in a trillion for a full unit of offset |
| 3. No preferred frame, and one top speed for everything | The same at any steady speed, at every strain that anyone has measured, and inside a particle at any strain. Nothing at a port can tell how fast it moves through the vacuum. (Excused: fields strong enough to tear pairs out of empty space, behind a black hole's edge, and waves as short as one part of the vacuum, if it has parts.) | Light and electrons: 1 part in 10¹⁹ or better. Light and gravity’s waves: 3 parts in 10¹⁵ |
| 4. Whole charge | What can stand alone carries a whole count, and no count gets lost | Nobody has ever found a loose third |
| 5. Two turns, and never two alike | An electron comes home only after two full turns, and no two of them share a state | No exception has been seen |
| 6. Reads only differences | A level that’s the same everywhere drives nothing. One exception: how space grows shows 5.25 × 10⁻¹⁰ J/m³ | The growth is measured. That gravity skips the rest is an assumption |
| 7. Weight and motion | 511 keV at rest, and E² = (pc)² + (mc²)² for every observer. Pairs from 1,022 keV up | The weight to 3 parts in 10 billion |
| 8. Hydrogen and the magnet | 13.6 eV to pull hydrogen apart, and a magnet 0.116 percent stronger than double | The magnet to 0.13 parts in a trillion |
| 9. Gravity | Everything falls alike, light slows by twice the offset, and gravity has two waves of its own | Falling to a few parts in 10¹⁵, the slowing to a few parts in 100,000 |
| 10. Links | Electrons made together stay linked, however far apart: 85 matching answers in 100 | Any list fixed beforehand ends at 75 |
| 11. The weak force | It grips only the left half, and the vacuum rests at 174 GeV | Measured |
| 12. Color | Charges in thirds, never loose, and eight color waves | Measured. That they’re never loose is computed as well, and not proven |
| 13. Three families, and neutrinos | Everything three times over, with other weights | Measured |
