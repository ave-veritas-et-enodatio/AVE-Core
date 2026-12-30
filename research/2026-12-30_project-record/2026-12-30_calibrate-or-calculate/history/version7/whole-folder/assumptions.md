# Baked-in assumptions, and the dark part as a response

Written 2026-12-30, 14:50 UTC, before any of it was run. By the thread "Build calibrate-or-calculate sweep of materials" (Claude).
Whose: Grant, typed 14:33 UTC: "What assumptions are baked in that we should challenge? Universal speed of light vs local? Ect", 14:33 UTC: "And what about dark energy/matter being a BEMF type back reaction?", 14:35 UTC: "Dark energy might be more mutual inductance? And add/update the sweep and effort as you see fit." How it's done below is mine, and Grant hasn't ruled on it.
Paper and scripts only. No try is spent: every form below is in print or is one line of a circuit, each number that has to be picked by hand is named, and no formula for one of the 26 is looked for. Nothing changes in AVE-Core.

## A. Assumptions as switches
The sweep took some things for granted. Each of them gets a switch. A switch is turned off for every kind, the same way, the sweep runs again, and the page says which boxes move. For each switch: where it's baked in, what moves on each kind when it's off, how well it's been measured, who pays.

A1 ONE SPEED OF LIGHT EVERYWHERE, or a local one. The sweep gave every setting one value for all places and times. Off: every setting may differ a little from place to place. Asked for each kind: in how many ways can the settings turn together so that nobody in that place reads anything new? What do those ways do to clocks, rulers and light's speed as seen from elsewhere? How many settings have to turn in step, and to how many digits?
A2 THE 26 ARE THE SAME IN ALL PLACES AND AT ALL TIMES. The other side of A1: for each of the 26, what has been measured.
A3 THE LIST OF 26 IS THE RIGHT ONE. Off: neutrinos may be their own twins, dark matter needs numbers, and so does the start.
A4 PARTS OBEY KNOWN PHYSICS' LAW. For kinds with parts the law was known physics carried down to one part. Off: only what the bench shows on the kind's own net counts.
A5 THE LAW STAYS THE SAME DOWN TO ONE PART. Nobody has looked below some 1e-19 m. Off: parts of any size from there down.
A6 THE QUANTUM RULES GO IN. Off: parts with a state of their own.
A7 THREE DIRECTIONS. Off: the bench in two and in four.
A8 EXACTLY LOSSLESS. Off: a small loss at each turn of a wave.
A9 GRAVITY READS A STEADY LEVEL. Off: only changes push back. This is where part B comes in.

## B. The dark part as a response
Dark energy went in as a level, one of the 26, like a battery whose voltage is given. Grant asks whether it answers to something instead. Each form is one circuit element with the growth of space as the current. Let H be the pace of growth.
B0 a battery: the level is steady (what the sweep had).
B1 a resistor's voltage: it goes as the pace, H.
B2 a motor's back-EMF at full strength, or the energy in a coil: it goes as the pace squared.
B3 a coil: it answers only to changes of the pace.
B4 mutual inductance with everything inside a horizon: with what light has reached so far, with what light will ever reach, or with the vacuum's own age.
B5 mutual inductance between the two dark parts: one hands energy to the other, as in a transformer.
B6 friction: the dark matter heats up as space grows.
B7 lumps: space grows unevenly, and the average feels it.
Asked of each, the same way: can it speed growth up? How many numbers have to be picked, and what are they (a component's value or a value at the start)? Does it know the future? How well does it fit DESI's 13 distances with three numbers of the early sky, and with each of three sets of supernovae on top? Who pays?
For every kind of vacuum: which of these forms comes with the kind, which can be put in, which can't.

DARK MATTER as a response instead of a stuff: a pull that sets in below c times H over 2 pi, a pull from ordinary mutual induction between moving masses, a response with a memory. Asked of each: the size of the effect in galaxies, in clusters, in the solar system, where two clusters have run through each other, and in the oldest light.

## What I expect
E1. A local speed of light changes no mark on any kind. On every kind with a law for the 26 there are four ways to turn everything in step that nobody on the spot can read, one for each unit, and two of them (clocks and rulers) are what gravity uses. So light's speed already is local.
E2. The kinds differ in who keeps the rest in step. On smooth space and on links laid on it, it comes with the drawing. On parts it's by hand, to many digits.
E3. The list grows: 28 if neutrinos are their own twins, and at least five more for dark matter and the start.
E4. With only the bench allowed, neat rows and our voxels keep only a few of their boxes.
E5. The size of the parts moves no mark.
E6. B2 only changes gravity's strength and can't speed growth up. B1 fits worse by more than 200 in chi squared. B3, answering to changes only, gives today's law with dark energy's level as a value at the start: it fits as well as a battery, and the number moves from the parts list to the start list. B4 with the past can't speed growth up, with the future it needs one number and fits worse than a steady level, with the age it needs one number and fits worse. B5 helps by less than 5 in chi squared.
E7. No form saves a number. At best it moves one to the start.
E8. For dark matter: c H over 2 pi lands inside the error of what galaxies show. Ordinary mutual induction is a million times too weak. Nothing without a memory of its own gets past the Bullet Cluster and the oldest light, and with one it's a stuff again.
E9. None of the 26 becomes a calculated one.

---

# What came (written 2026-12-30, 16:45 UTC, after build 77f4968b24dd)

Two more switches came in with version 3 of the rule: A10 EVERY PARTICLE HAS A SETTING OF ITS OWN, and A11 A SETTING STAYS WHERE WE PUT IT. Every switch now also says what it can't show. The page has all eleven, the numbers are in `switches.py` and `out/sweep.json`. How E1 to E9 came out stands at the end of `criterion.md`.

## Switch by switch, in the order in which they're worth challenging
A4 the borrowed law. Off: 64 of the 74 boxes to calibrate are left (version 7). With the particle circuits in its place 70. None calculated in any of the three. It takes a law away and puts none in its place, so it can't find a tie.
A9 a steady level. Off: a coil. Space grows exactly as before, the level is a value at the start (1008.1196; critics 1409.3573 say that it only moves the problem). It takes away a mismatch of some 108 digits on parts of 1e-31 m, because a coil doesn't feel the steady noise.
A10 one sort of part for all particles. Every weight is then the same small loss to the power of a whole count, 5.81 dB a stage. Ten of twelve weights are tied, nine can be tested, none hits, the worst is off by a factor of 1.38. The mean distance from a rung is 0.31, dice give 0.29. With 61 or 62 stages for the electron no hit, with 63 one, and luck gives 0.7. The counts cost 67 yes-or-no answers. It would be worth something only with a rule that gives the counts. Known physics has the same ladder without parts (Froggatt and Nielsen 1979; 2306.08026).
A11 settling. By reason: SIZE nowhere, every part of the energy goes as one over the size until a second length comes in (rock salt and sodium: the electron's weight; the proton: color). STRENGTH: light alone never rests in between. The lowest energy of any quantum network bends down along every single component value (tried at 400 points, never up), so it runs to an end. WITH CHARGED MATTER ON THE NET THAT CHANGES (version 7, endless cubes, light's own pace, leading order): one kind of matter still runs to the strong end, two stay undecided, three have to rest in between. Where isn't worked out, because it would be held against 1/137, and that's a try. Counter-case tried: coil against capacitor along light's own pace on a small circuit falls all the way. Strings hold theirs by whole counts of flux. ANGLE always somewhere: color's angle at nought (stiffness 76.0 MeV against 75.5 in print, half a turn costs 2.0e33 J in a cubic meter); the mixing angles would come out at nought for the quarks and at 45°, nought and one left open for the neutrinos (1306.5927), and 13.0°, 2.4°, 0.2° and 46.9°, 8.5°, 33.7° are read. LEVEL not without a trim (1502.05296, which takes what's at rest to be the same everywhere). SHAPE where the pulls balance.
A3 the list. 28 if neutrinos are their own twins, a 27th (color's angle) that reads nought, at least four more for the start and one for dark matter. Two of those readings are lines 15 and 16 of the spec since today, and stand apart from the 26.
A1 one speed of light. A setting with the dimensions m^a s^b kg^k C^q turns by (3k + b - a) times the depth near a mass. By algebra no pure number moves if every setting turns the way its units say, on every kind that has a law (the 4e-7 that earlier versions quoted is rounding in the program). Near the ground the slope is 2g/c², 2.2e-16 for each meter. What costs something is one top speed for all particles: at least 46 more numbers without it (hep-ph/9812418), none seen.
A2 steady numbers. Watched closely are 1/137, the electron over the proton, color, and the bias; most of the 26 have hardly been watched at all.
A5 the size of a part. From 1e-19 m to 1e-35 m no verdict moves. What grows is the trim: behind the bias 2 to 33 digits, behind dark energy 60 to 124.
A8 no loss. A7 three directions: in two, three and four directions light has one, two and three waves, and the push falls with the power one, two and three. A6 the quantum rule: off, what's left is parts like water molecules, and those are out unless something between them outruns light.

## The dark part
Table and numbers in `result.md`. What it rests on: Einstein's law of growth is borrowed for every form, matter thins out as space grows, the distances were read through the same law. The form that goes with the pace squared plus its change (called "leaky coil" up to version 6) shows how much hangs on that: it's out only because it needs a third more matter than is seen to clump. Since version 7 there are four forms more. The best of them is a second coil that remembers how fast space grew earlier, 6.3 to 11.6 better than a steady level with two numbers more: a candidate, no find, and nobody has named who pays.
DARK MATTER at the Bullet Cluster, taken over from the review in this project and its check (`/mnt/project-files/bullet-cluster-review/`, `/mnt/project-files/independent-audit/bullet-cluster-2026-12-30/CHECK.md`): a published map (astro-ph/0608408) has 2.05 ± 0.22 times as much lens on the small cluster's galaxies as on its gas. AVE-Core's halo rule comes out level at best. A response with a memory has to fly along with the galaxies and pull hard close to them (1 to 4.1 times the threshold of galaxies at 80 kpc: 1.0 by Clowe's map, 3.6 by Bradac's, 2.4 to 4.1 by two lenses from James Webb pictures). Its place there is put in by hand, it would hold 2 to 5 times the field energy of all visible matter, and the gas that left can't have charged it. One way out needs no memory at all: stars 8 to 74 times heavier than Clowe's team counted, which arXiv 2606.19454 argues for up to 46 times in the big cluster and 30 in the small one, from burnt-out stars. These strengths and star weights are the review thread's own sums of 17:06 UTC, and nobody else has read them yet.
RUNG: consistency, all of it. The best known case of a response with a memory is the axion, known physics, and nobody has found it.
