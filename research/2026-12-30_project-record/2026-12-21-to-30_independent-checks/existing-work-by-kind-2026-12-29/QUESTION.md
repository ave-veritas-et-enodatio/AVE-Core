# What the readers were given

---- blind/SETTING.md

# Setting (for every reader)

A project asks which kinds of "hardware" for empty space could run the physics we know. One family: space is made of a net of parts that LAST. Call a part a voxel, and its width s. Light, electrons and everything else are waves or patterns on that net. Planck's constant, 1/137, light's speed, the strength of gravity and all particle weights are measured inputs. Nobody claims that there are voxels.

You are asked for a judgment worked out by yourself. You are NOT told what anybody else found, and you must not go and look.

## Rules
- Don't open anything under /mnt/project-files, /home/user/audit* (other than this folder's sheet and your own run folder), /home/user/ave-core, any memory tool, or any Claude Doc. Don't look for this project's own notes.
- Work on paper first. Small programs of your own are fine (python3 -I, OMP_NUM_THREADS=1, foreground, under 110 s each; no more than 20 minutes in all). Put them in your run folder.
- NOTHING IS STEPPED IN TIME. No simulation. Energy levels, closed formulas, eigenvalues of nets that stand still and averages over drawn nets are fine.
- KEPT FOR THE PROJECT'S OWNER, don't touch, not even "for interest": (a) any sum that would turn a measured number of known physics (1/137, a particle's weight, a mixing number) into a calculated one; (b) any sum that gets a voxel's size from the strength of gravity or from a count at a black hole's or the sky's edge; (c) a worked sum of an electron with its own field on a net whose parts MOVE or change neighbors. For (c) you may say in words, by head, what you'd expect and mark it so.
- You may read papers in print with WebFetch (load it with ToolSearch, "select:WebFetch,WebSearch"), but only AFTER you've worked your own answer, and keep it to at most 8 fetches. If arxiv.org/pdf fails try arxiv.org/abs or ar5iv. Say what you read by yourself, what came from a summarizer and what's from memory.
- Never send names or project details to any outside service.
- Say how sure you are of each point and what it hangs on. Look hard for ways OUT as well as for ways to rule out.
- Plain words. State every energy: in, stored, out, who pays.
- Your final text is raw data for the person who compares readers: complete, numbered, with the numbers.

---- blind/K1.md

# K1. A fast electron among parts that stand still in no order

First read SETTING.md in this folder.

The parts stand still for good. They lie in no order (as bubbles of a foam that has set, or balls poured into a box): no two places are quite alike, and nothing repeats. Nothing ever swaps or trembles in the pattern.
The electron is a wave on this net, far longer than a voxel. At high energy it is two nearly separate halves, left-running and right-running handedness; whether anything on a voxel turns one half into the other may be chosen by you (try both: a rule that ties them at each part, and a rule that keeps them strictly apart but for the electron's tiny weight). It has its charge and so its own field, of strength 1/137, carried by the same net.
A measured fact to use, check it yourself: the Crab nebula shines with electrons (and positrons) of about 2.3 PeV that go round in a field of about 112 microgauss. An electron that is thrown off its way by chance long before it has gone round doesn't do that. Machines on Earth give a second, weaker fact (LEP, 104.5 GeV round 26.7 km).

1. What can unevenness from place to place do to such a wave? List every kind of random term that symmetry allows for a wave with two halves (a push on the weight, a push on the level alike for both halves, a push on the level opposite for the two halves, a change of the speed, ...). Say for each: which exact symmetry would forbid it, whether electron and positron feel it alike, and how the distance it flies goes with the voxel's size s, with the energy, and with the size of the randomness (golden rule is enough, chance differences from voxel to voxel independent at long distance).
2. For each kind: how alike would the voxels have to be, in units of hbar c/s, for the Crab's electrons, at s = 3.5e-29 m, at 1e-31 m and at the Planck length 1.6e-35 m? How small would s have to be for a given randomness?
3. Can the BARE hop (no field of its own) be free of the worst kinds on a net with no order, exactly, by an identity? How?
4. The electron's own field: about how big are the random pushes it brings, first order in 1/137, for each kind, by an estimate you can defend? Does keeping the halves strictly apart take all the bad ones away? If you can, test the kind that is opposite for the two halves with a small program (for example how a number that turns round in a mirror differs from place to place on a set foam or a random packing, and whether its sum over a large box grows like the root of the number of voxels or more slowly).
5. So: does "the parts stand still, in no order" BY ITSELF rule such a vacuum out, for every s down to the Planck length and below? Write down every extra assumption that the verdict needs. Which of these assumptions concern the property (still, no order), and which concern one design?
6. Ways out. Look hard, name at least five and judge each: for example patterns without order whose unevenness evens out over distance (how fast would it have to even out?), parts that are each their own mirror image, a very fine net, an electron whose charge is spread, a net that is one quantum state of many patterns that don't swap. Which of them would still deserve the words "stand still, in no order"?
7. The same question put to (a) parts that stand still in neat rows and (b), by head only, parts that move past each other all the time. Does the thing that rules out or saves the still, uneven net touch these two? If somebody rules out the first and leaves (b) open, what has to be said about (b)?

---- blind/K2.md

# K2. A foam whose walls carry several kinds of waves: does it flow or set?

First read SETTING.md in this folder.

Space is a foam of voxels that LAST and are meant to flow past each other, like a liquid without friction at zero temperature. Neighbors touch along walls; walls meet in seams. On every wall and seam run lines of waves. One kind of wave is light: each wall is a small capacitor (area over gap), each seam or ring round a contact a small coil, so on any given pattern of voxels light has a set of modes and with them a noise energy at rest, half a quantum for each. That energy depends on where the voxels are.
The question is what happens if each wall carries not only light but n kinds of waves of the same sort, side by side (all known forces would be some twelve like light, plus a few plain waves and some two dozen filled seas of particles whose energy counts with the other sign).

1. A voxel may have no inertia of its own. Then what it has comes from the waves that have to follow when it moves. How do the spring that holds a voxel at its place and this inertia go with n? So how does its trembling at rest, as a share of the way to its nearest neighbor, go with n? (Solid helium melts when this share is about 0.29; check it.)
2. Is there a number of kinds at which such a foam sets? Give your own best estimate with its error, by a sum you can defend (a small program is fine: a foam of 8 to 54 cells in a periodic box, Voronoi cells round their middles, capacitor = wall area over gap, the light modes and their half quanta, how the sum changes when one middle moves, and the inertia by the usual formula for slowly moved oscillators). State which choices the answer leans on: the wall law, whether a voxel's room follows from the middles or is free by itself, which order the solid may take, inertia of its own, cutoffs.
3. Is it allowed to treat the voxels as slow and the waves as quick? Compare the pace of a voxel's trembling with the pace of the waves at a voxel. If they're alike, what is left of any verdict "it sets" or "it flows"?
4. The filled seas count with the other sign. What do they do to the spring and to the foam's holding together? What if the counts nearly balance?
5. Look at real stuff and at print: liquids at zero temperature whose parts have many inner settings or carry many kinds of waves (helium-3, spinor gases, atoms with SU(N) spin such as ytterbium and strontium, large-N fluids and others). Does more kinds of inner waves make a stuff set, in general? Or does it depend on how the waves' energy hangs on the places of the parts?
6. So: does the PROPERTY "parts that last and flow, with every known force carried on the contacts between neighbors" rule itself out? Or is it one design (this foam, this wall law, noise as the only spring) that sets? Write down exactly which assumptions are needed for "it sets", and which of them somebody could change without giving up "parts that last and flow" and "all forces on the walls". Look hard for at least three ways out and judge each.
7. And if the foam did set, or lost its hold altogether (voxels shrinking to nothing), would either be a space like ours? What rules a set foam out: name the measurement and the size.

---- blind/K3.md

# K3. Rows of parts that stand still, at a black hole's edge

First read SETTING.md in this folder.

The parts stand still for good, in neat rows, each row a ladder of coils and capacitors that loses nothing. A wave on it (light, or a wave of gravity) has a top rate, about 2c/s in a voxel's own time. Gravity here is nothing added from outside: near a mass the parts' own clocks run slow, by the measured law (redshift as outside a mass at rest), and near a black hole's edge their pace falls towards nothing. Nothing runs in, nothing on the links favors one direction.
Somebody says: such rows are a perfect mirror just outside the edge, and since a merger of black holes (GW250114) was searched for what a mirror there would send back, with nothing found down to a fraction of a percent, such rows are ruled out.

1. Where does a wave of a given rate turn round, counted from the edge in voxels, for any s? Work it out for a wave of some 250 Hz at a hole of 60 to 70 suns, for light in the picture of our galaxy's hole, and for gravity waves in general. How much comes back, and after what delay?
2. List everything the word "mirror" needs here (parts at rest, no loss, order, same law in both directions, small wave, one kind of wave, and so on). For each: what if it isn't so?
3. The wave carries energy. How much energy, as seen from afar, can sit that near to the edge before the edge itself (radius 2GM/c^2 with all the energy inside) lies outside it? Work it out for s = 3.5e-29 m, 1e-31 m and the Planck length, at 10 suns and at 65 suns. Compare with what a merger's last waves carry towards the hole, with a picture's light, and with one photon. What happens to a real merger's wave then: (i) if the field law is Einstein's outside, (ii) on rows that stand still and lose nothing, where clocks just stop? Is what comes back later the same thing as a mirror? After what time?
4. Which waves of all those that have ever been seen, or could be, would be small enough for the mirror to be a mirror?
5. Now read print (at most 8 fetches): whether anybody has worked question 3 for objects with a mirror just outside the edge (search for echoes of gravitational waves, exotic compact objects, collapse by the wave's own energy, back reaction), what they find, and whether anybody disputes it. Also whether a perfect mirror around a hole that turns is stable, and what absorption is needed.
6. What do the searches for such echoes take for granted (shape of the echo, one constant share, delay), and would a wave from such rows fit it?
7. Verdict: does the merger rule out "still, no loss, neat rows, gravity as their own slowing"? Fully, only with a further assumption (which?), or not? Is there another measurement that does it better (a hole that's lit by gas for years, a hole that turns, a star's size, light bending)? What is the cleanest true sentence one could write?

---- blind/K4.md

# K4. A chain that stands still and leans inward

First read SETTING.md in this folder.

Rows of parts that stand still for good and lose nothing. Gravity is put in on top: every link LEANS, so that waves run inward more easily than outward, as if a stream ran in while no part moves. One line of it, in units where a link's coil and capacitor are 1:
energy = sum over parts of pi^2/2 + sum over links of (d^2/2 + v d (pi_left + pi_right)/2), with d = phi_right - phi_left, and v >= 0 the lean of that link (inward = towards part 0). For long waves the pace is 1 - v outward and 1 + v inward. The black hole's edge is where v = 1. Part 0 is the middle of the hole and simply the chain's end; the chain has a fixed, finite number of parts inside.

Two shapes, edge at part 200: STEEP v = sqrt(210/(x+10)) (4.6 at part 0). GENTLE v = sqrt(200/x) outside the edge, not more than 1.5 inside, and falling to 0 in a straight line over the innermost 60 parts.

Somebody says: "a lean isn't enough for a black hole. On such a chain all of a wave that falls in comes back out of the middle, soon; with a steep lean even more comes back than went in, and it grows."

1. Work the waves of an even chain with constant v: rate against wave number, for v below and above 1. Which waves of a given small rate exist inside and outside, which way do they run, what sign has their energy? How can something get out over an edge that only lets waves in?
2. Without stepping in time: at a fixed rate w (say 0.02 to 0.5) solve the chain with an ideal line joined on at the outer end (v there small or nought, take care of it) and find what share of the energy current comes back, and the delay (from how the phase goes with w), for the gentle shape. Is "all of it" an identity here? From what exactly (no loss, one way out, finite number of parts, waves that don't act on each other)?
3. Steep shape: find the chain's own levels as eigenvalues. Are there growing ones (complex rates)? How fast? Where do they sit? Does it hang on how the chain ends in the middle, on the number of parts inside, on how the lean is laid on the links? Try two or three other shapes and endings, among them one that ends the chain just inside the edge, and the gentle shape with a maximum of 1.2 and of 3.
4. Has such a chain a lowest state at all, for v above 1? What does that mean for a quantum vacuum on rows that stand still (in words, with a sum if you can)? Is it different for electrons (a chain with exclusion)?
5. Three directions, waves that act on each other, energy that makes the hole bigger: in words and rough numbers, which of them could turn "all comes back soon" into "comes back later than anybody could see", as ash or heat? How many parts are inside a hole of 67.9 suns, and what does that number do for the time?
6. So: is "neat rows that stand still, with a lean put in on top" closed, open, or open with conditions? Name the conditions. What would the lean have to do, or what else would be needed at the middle?

---- blind/K5.md

# K5. What the noise of light on neat rows does to waves of gravity

First read SETTING.md in this folder.

Neat rows (cubes, width a) that keep their places for good. On their links runs light, two waves for each wave number, with half a quantum each at rest. The shape of space, as far as light sees it, is laid on the links as how strongly they carry: w^2 = (c/a)^2 * sum_i g^ii * 4 sin^2(k_i/2) for a shape g with no slant. Gravity isn't made by the rows: it's put in on top, with Einstein's strength for how sluggishly the shape changes. A wave of gravity is a stretch of the shape along x with a squeeze along y, with the volume kept.
Somebody says: "light's own noise resists such a stretch, so gravity's waves get a weight, whoever made gravity. On rows of 3.7e-31 m it's more than 40 powers of ten over what's measured, so gravity put in on top needs a setting by hand to more than 80 digits."

1. Work out the noise energy per cube and how it goes with such a stretch, to second order (a small program or by formula). Give the stiffness in units of hbar c/a^4.
2. From it the weight of a gravity wave for a = 3.5e-29, 3.7e-31 and 1e-31 m. Derive the factor between the stiffness and the weight from Einstein's law for weak waves yourself. Compare with the measured limit on a weight for gravity's waves (look the newest up, at the end).
3. Is it right to call that a weight? Think of: the first-order part (pressure) and what cancels it; whether a change of the shape that is only a change of coordinates would cost something here as well, and why that matters; whether the wave of gravity would have to be slow against light's waves on a part; what the answer is at a wave number q instead of nought; whether other terms (of second order in slopes) matter.
4. The slanted stretch (x against y): what does it cost, and why can the answer hang on how the slant is laid on the links?
5. The other known waves: electrons and their like count the other way. Can the sum be nought by itself? For which reason? Is it like the usual riddle of the empty space's energy, or worse, or the same?
6. Which kinds of space escape, and why: a liquid of parts, smooth space with a cutoff that respects its law, rows whose parts' places follow the shape, a net averaged over all patterns? Does the argument hit gravity that is the rows' own doing in the same way?
7. Verdict: does this rule out "neat rows that stand still, with gravity put in on top"? Or is it a bill (a number set by hand)? How many digits? Is there a cleaner true sentence?
8. After that, print: is this in print (for example lattice regulators and a mass for the graviton, Lorentz violation and fine tuning, Collins et al. 2004, massive gravity from broken coordinate freedom)?

---- blind/P1.md

# P1. Do the thirty strikes need nothing but the property they name?

You're a reviewer. Not blind to the sort, but you form your own judgment first and you aren't told what others suspect.
Material (read only, change nothing): /home/user/audit57/src/RULE.md, /home/user/audit57/src/tables/*.tsv (strikes.tsv lists 30 "strikes", each with a property and the row ids it rests on; the rows' words are in the other four tables, ids like c111, F58, .23785, clm-...). Behind the rows stand sections of the living document /home/user/audit57/tree/research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md and result notes in /home/user/audit57/tree/research/ (names say what they hold). The books' claims: the repo /home/user/ave-core (branch main as checked out, read only, no git writes), grep the claim id.
Read /home/user/audit57/src/result.md LAST, after you've judged the strikes.

The sort's own rule: "ONE DESIGN THAT WORKS SHOWS THAT ITS KIND CAN. ONE DESIGN THAT FAILS SHOWS NOTHING ABOUT ITS KIND ... A strike counts as narrowing only if it needs nothing but the property." and "When a row could go two ways it gets the weaker pile (design before a kind's property, none before limit)".

1. For each of the 30 strikes: (a) does it need only the property named? Name every further assumption that comes from one design (foam, wall law, how the electron hops, ...), from a small-signal sum, from "gravity is X", or from a number taken from another design. (b) Is the property the right and the weakest one? (c) Is "how_sure" right by the rows and sections it cites? (d) Is "reaches" (which kinds it hits) right? Verdict: stands as a strike on a kind / stands with a condition that has to be said / belongs to "one design" by the sort's own rule / wrong. Spend most time on 4, 5, 7, 9, 12, 13, 17, 18, 24 and on 16, 19, 21, 22, 28.
2. Then the five ways (result.md): 1 still, no order; 2 still, rows, gravity their own doing; 3 still, rows, gravity put in on top with a lean; 4 flowing, all forces on the walls; 5 flowing, light and little else. Is the list complete (can you name a way that fits none, or two at once)? Does each "closed" follow from its strikes? Are the open ways held to the same tests as the closed ones (does a strike that closes one way also touch an open one that hasn't been tested on it)? In way 2, is "as slowing" or "as stretching" all there is?
3. Where AVE-Core sits: check in the repo the lines and claims that result.md cites (clm-2bkp7v, clm-ir8h78, clm-x19btt, common/relative-offset-principle.md:21, common/statistics-under-ave.md:110, refractive-index-of-gravity.md) and whether "way 2, with three strikes" is fair by what the books say, word for word. Does the "bends light by half" strike touch the books' own gravity?
4. The count: does "139 rows = 30 strikes, 11 on the map, 19 new" hold? Do rows sit under the right strike?
Return numbered findings, each with file and line or row id, and your verdict table for all 30.
Nothing is stepped in time, no simulation, no edits, nothing under /mnt/project-files is written. Don't read /home/user/audit57/mine, /home/user/QUEUE.md or other readers' folders.

---- blind/P2.md

# P2. Sort these rows by a rule

Read /home/user/audit57/blind/RULE.md and /home/user/audit57/blind/P2_rows.tsv. Nothing else: no other file of the project, no memory, no web.
For each of the 89 rows give: need (one code), bite (one code), pile (software / narrowing / trait / one design / note, following the rule from need and bite), how sure (high / middle / low), and up to 15 words why. Take the rule as written, above all: "A strike counts as narrowing only if it needs nothing but the property", "When a row could go two ways it gets the weaker pile". A row is read as it stands. Table A = rules tracker, B = voxel branch findings, C = closed attempts (TRIED / OUTCOME), D = claims in the books.
Write your answers to /home/user/audit57/run/P2/answers.tsv (tab separated: row, need, bite, pile, sure, why) in ONE go after reading all rows, and return: the counts per table and pile, and the ten rows where the rule itself was hardest to apply, with the reason.

---- blind/R1.md

# R1. Run the saved sums again and check the numbers

You're the bookkeeper of a check. Copy scripts before you run them, never write under /mnt/project-files or into /home/user/audit57/src or /tree. Work in /home/user/audit57/run/R1. OMP_NUM_THREADS=1, python3 -I (if a script imports its neighbors, copy the folder and use "python3" from inside the copy). A foreground command may take 110 s; longer ones go in the background, in all at most 40 minutes. These are saved sums of approved paper work: run them with the SAME settings, change nothing. NOTHING NEW is computed: no new nets, no new settings, no simulation in time.

A. The sort: /home/user/audit57/src/scripts/ (build.py, hand.py, agree.py, count.py, strict.py, mkstrikes.py). Do they give the tables and counts of src/result.md (tracker 15 of 110, findings 28 of 215, closed attempts 93 of 592, claims 3 of 331; 139 rows = 30 strikes; second reader agrees on 43 of 75 and 51 of 75; 197 down to 139; "7 of my 29"; 1 in 7, 1 in 10)? Paths inside may point to other places: adapt copies.
B. Strike 4: folder /home/user/audit57/tree/research/2026-12-23_spherical-voxel-working-scripts/strain and .../lockfield (st_all.sh, lf_all.sh show the order). Run what gives the pushes on weight and level for boxes of 64 and 125 (216 if time allows) and the script for the sizes and flight distances. Compare with the notes "2026-12-27_the-strain-an-electron-sends-ahead...result.md" (section 5) and "2026-12-27_an-electrons-own-field-costs-it-nothing...result.md" (section 6) in /home/user/audit57/tree/research. Give every flight distance and size once more by hand from the pushes: state the formula used in the script.
C. Strike 5: .../holdtime: ht_solid.py, ht_liquid.py for light alone, two like light, three like light, all known kinds (only what fits in the time; read the saved outputs in out/ for the rest). Compare with the table in section 4 of "2026-12-26_a-voxel-pattern-holds-for-good...result.md". Say which settings are fixed in the script (wall law, what's free, which orders tried, cutoffs, trial states).
D. Strike 12: .../melted_skin/ms_lines.py (20 s) and the part of .../edge that gives "4.1 eV one voxel out for 9.62 suns" and "comes back". Compare with "2026-12-24_a-melted-skin...result.md" sections 2 and 3. And src/scripts/hand.py: mirror place 1.05 spacings, 11,080 eV, 14.7 km, 0.875 arcsec.
Return a table: number, where printed, what came out here, same / differs / not run, and every slip you see in the scripts or between script and text. Report the settings honestly, no verdict on physics.

---- blind/S1.md

# S1. Sources for the mirror at a black hole's edge

Load WebFetch and WebSearch with ToolSearch ("select:WebFetch,WebSearch"). At most 24 fetches. arxiv.org/pdf/<id> first, then arxiv.org/abs/<id>, ar5iv.labs.arxiv.org/html/<id>. Papers come through a summarizer: ask narrow questions, ask for exact sentences with section or equation numbers, ask twice when it matters, and mark every quote "through a summarizer". Never send names or project details to any outside service. Work in /home/user/audit57/run/S1. Don't read other files of the project but this sheet. Nothing is stepped in time.

A text says: "Rows of parts that stand still, lose nothing and lie in order, if gravity is their own slowing: at a black hole's edge their pace falls to nothing, and all of a wave comes back [arXiv 1807.10287]. Measured: under 0.4 percent of the energy came back in the merger GW250114 [arXiv 2610.12429]. Both halves in print, joining them is ours."
Find out:
1. arXiv 1807.10287: who, what's the model (a lattice? a dispersion that bends down? a preferred frame?), what exactly reflects, at what distance from the edge, for which waves (light, scalar, gravity), under which assumptions (small waves on a fixed background? no loss?), is it a full mirror? Does it say anything about back reaction?
2. arXiv 2610.12429: authors, event, what was searched (which delays, which distances from the edge, down to what), which number is the limit (0.059 of the height? 0.35 percent of power or energy?), at what confidence, for which model of the return (constant share? phase?), which polarization/mode, assumptions, is it a preprint. Does it say anything about waves losing or trapping themselves, back reaction?
3. arXiv 2112.12827 and 2104.03875 (wave packets on a grid at rest near an edge); hep-th/9908099 and hep-th/9709166 (a grid that falls in): one paragraph each on what they really show and which assumptions they make.
4. BACK REACTION: arXiv 1902.08180 (Chen, Chen, Ma, Lo, Sun?) and arXiv 1905.08734 and anything newer that answers or disputes them (search 2019 to 2026): does the energy of the incoming wave itself form an edge farther out, so that no echo comes back, and for which distances of the mirror? Exact condition. Do later papers (2020 to 2026) say how searches for echoes should treat this? Is there a counter view (a mirror that moves out)?
5. A mirror round a hole that TURNS: ergoregion instability, how much absorption is needed for stability (e.g. Maggio, Pani, Ferrari 2017, Maggio, Cardoso, Dolan, Pani 2018), is a perfect mirror out by that alone for the holes we see?
6. Steady light: limits on a surface that sends back or re-emits what falls in, for Sgr A* and M87* (Broderick and Narayan; Event Horizon Telescope 2022 paper VI, arXiv 2311.09484; Carballo-Rubio and others on lensing and delays): what is excluded, and what do they assume?
Return numbered answers with exact ids, equation numbers, quotes (marked) and how sure you are of each.

---- blind/S2.md

# S2. Sources: the lean on a grid, disorder, liquids with many inner settings

Load WebFetch and WebSearch with ToolSearch ("select:WebFetch,WebSearch"). At most 26 fetches. arxiv.org/pdf/<id> first, then arxiv.org/abs/<id>, ar5iv.labs.arxiv.org/html/<id>. Papers come through a summarizer: ask narrow questions, ask for exact sentences with section numbers, mark every quote "through a summarizer". Never send names or project details to any outside service. Work in /home/user/audit57/run/S2. Don't read other files of the project but this sheet. Nothing is stepped in time.

A. A text says: "Rows of parts that stand still, with gravity put in on top: waves have to run inward more easily than outward, on every link. Computers simulate black holes that way, on a grid that stays put [gr-qc/9607034]. Of two small grids in print one lets a wave through and one throws it back [2206.04138]. Nobody has light, one electron and gravity on it together." Also cited: 2604.16927, 2104.03875.
 1. For each of the four papers: what's the grid, does it stand still (fixed coordinates?), what's the "lean" (shift vector, tilted cones, one-way hopping), what passes and what comes back, which assumptions; is the text's sentence fair? In gr-qc/9607034 are there points inside the hole that are cut away, and is the grid's spacing a physical thing or just a computing aid?
 2. Has anybody put light, or an electron (Dirac field), or both, on a FIXED lattice near an edge with a lean: numerical relativity codes with Maxwell and Dirac fields, tilted Weyl semimetals, lattice fermions in curved space, quantum simulators? Is "nobody has light, one electron and gravity on it together" fair, or only true with a further word (as hardware, quantum, all three alive)?
B. Unevenness and waves:
 3. Dirac or Weyl waves with weak random potentials in three dimensions: is weak disorder "irrelevant" at long waves (Fradkin 1986 and later), how does the mean free path go with energy, do rare regions matter? Random mass, random axial (opposite for the two halves) potentials?
 4. Patterns without order whose unevenness evens out over distance ("disordered hyperuniform", "stealthy"): are they transparent to long waves (Leseur, Pierrat, Carminati 2016 and later)? Do foams or jammed packings have it, with which exponent? Are they called ordered or disordered?
 5. Field theory on random lattices (Christ, Friedberg, Lee 1982): fixed random net or averaged over nets? What about fermions?
C. Do more inner settings make a stuff set at zero temperature?
 6. SU(N) atoms (ytterbium-173, strontium-87), spinor gases, large-N fluids, helium-3 against helium-4: what happens to the solid or the liquid as the number of inner settings grows? 
 7. Any published foam, quantum liquid or string net whose PARTS FLOW and that carries several kinds of light-like waves (emergent gauge fields) at once?
D. 8. Pulsar J0437-4715, arXiv 2407.06789: radius, mass, error, confidence.
Return numbered answers with ids, quotes (marked) and how sure you are.
