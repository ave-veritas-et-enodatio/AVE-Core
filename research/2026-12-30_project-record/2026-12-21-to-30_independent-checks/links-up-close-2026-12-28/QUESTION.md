# What the readers were given

---- blind/setting.md

# Setting (for every sheet)

*Software* is known physics as it is measured. *Hardware* is whatever the vacuum is made of, that this software runs on. It may have parts or not, and it may be perfectly hidden. We want to understand which kinds of hardware could run known physics, what each costs, and where each would show. We don't defend any kind.

The kinds:
- **Smooth**: space without parts, and all particles are waves in it (the standard model plus Einstein's gravity as a quantum law without a cutoff; asymptotic safety is its best-worked candidate at the shortest lengths)
- **Strings** in smooth space, six extra directions rolled up
- **Links first**: linked parts without any place, space is what the links look like (holography, "it from qubit")
- **Rows**: a crystal; parts that last, all in line (lattice field theory taken as real, with running time)
- **Readings**: parts that are only readings, sizes come in whole steps when measured (loop quantum gravity, spin foams)
- **Flashes**: space and time are a random throw of single events, nothing in it lasts (causal sets)
- **Voxels** ("ours"): an uneven foam of cells that last, swap neighbors and flow

Known physics takes 26 numbers that only a measurement gives: 1/137; the electron's weight; the 174 GeV; dark energy's level; color's strength; the weak force's strength; the Higgs' weight; eleven more weights (muon, tau, six quarks, three neutrinos); eight numbers for how the families mix (four for quarks, four for neutrinos). (Light's speed, Planck's constant, the electron's charge and gravity's strength only set units.)

Two words for this set of sheets: a **link** is one pair's worth of quantum entanglement between two parts (an ebit, ln 2 of entropy), and not a wire. A **cut** is an imagined surface that parts the vacuum in two.

Rules for you
- Work on your own. Open nothing under /home/user/audit* except the files named to you, nothing under /mnt/project-files, no project memory, no project docs. Papers and web pages are fine.
- arxiv.org is closed to the shell; use WebFetch (arxiv.org/abs, arxiv.org/pdf, ar5iv) and WebSearch through ToolSearch, "standard" mode first. Budget: about 14 page fetches. Never put a person, a project or an email of ours in a query.
- Say for each answer what it rests on: exact, own computation, a paper you opened (link; extract or whole text), or memory. Quote the sentence that matters.
- "Nobody has..." needs the searches you did. Say what you did NOT do, and how sure you are.
- Run python as `python3 -I`, from your own folder.
- Plain words where you can. Report to the file you were given (Markdown), "Answers in brief" on top. Aim at 30 minutes, stop at 50.

---- blind/spec.md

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

---- blind/marks.md

**The marks.** For each kind and each of the 13 lines of spec.md give one:
- **itself**: comes out, with nothing to set
- **in**: works once a rule or a number is put in
- **hand**: in part, or only with something trimmed or hidden by hand
- **fails**: conflicts today
- **open**: nobody has shown it
Judge what has been SHOWN by anybody up to today (December 2026), not what one may hope for. Judge each kind by its best worked-out version, and say which one you took.

---- blind/L1.md

# Sheet L1: what does a link cost?

Flat empty space with its known waves, one imagined plane that parts it in two. Work from exact statements (Bisognano and Wichmann, positivity of relative entropy, Casini's form of the Bekenstein bound and what came after it), and from small sums of your own where they help.

1. Starting from empty space: what's the least energy that goes with ONE more link across the plane, if whatever carries it sits a distance x from the plane? Is it a bound on the whole energy, or on the energy on one side? If the whole state is pure, does each side have to pay? Give the number for x = 1 m.
2. Now matter is already there: two electrons, one on each side, each 1 m from the plane, at rest. Compare the pair with linked spins and with spins that aren't linked. Does the link cost anything more? So is there a "price for each further link", or only a bound on the whole count by the whole energy? What happens to the price as x grows?
3. The entropy of one side can go up because it's linked across the plane, or because it's just in disorder on its own (a classical mixture, made on that side alone). Which of the two does the bound count? How would you test the claim "energy E at a distance x counts for at most 2 pi E x / (hbar c)" for links and not for disorder?
4. The same with taking links away. Can the count across the plane go below that of empty space, and what does it cost? What do the known statements on negative energy say?
5. The horizon of our universe today. Take kT of the horizon times the growth of its entropy (area/4 in Planck units) and compare it with the energy that goes out through it. Which horizon, which temperature, which energy have to be taken for the books to close? Is the agreement exact, first order, or by definition? What does it test, and what doesn't it?
6. Is the vacuum's entanglement itself, near a plane, made of links that somebody could take out and use (distillable)? How many of them can be had by detectors of finite size, and at what distance? What has been measured of it?

---- blind/L2.md

# Sheet L2: how much energy to cut empty space in two, and when does gravity stop you?

Take empty space with light in it (and then with all known particles), and an imagined flat patch L wide. "Cutting" means: bring the waves into a state in which the two sides of the patch share no links any more, for all waves longer than some length w, and leave the shorter ones alone.

1. By your own sums (a lattice, or a formula): how many links of light go through a square meter, counted for waves longer than about w? How sure is the pure number, and what does it hang on (kind of cutoff, light's two polarizations, edge terms)? Cross-check against known numbers in print (for example the area term of a plain field on a cubic lattice).
2. How much energy per square meter does it take at least to have none of these links? Show which state you take as the cheapest, and why no other one is cheaper (think of mixed states without links, too). Pure number times hbar c / w^3.
3. Is a sharp cut the cheapest way to get rid of a given NUMBER of links with a given energy? Try others: a soft cut, long waves only, only some of the waves. What's the best rate of links lost per joule, on a patch L wide?
4. Gravity: when does the energy of the cut close the patch up into a black hole? Use the usual rule of thumb. Work out for L = 1 m how thin the cut can get, the energy in it, and which share this is of all the links that a square meter would have, if a horizon's entropy (area/4) were all links. Do it for light alone and for all known particles.
5. How firm is "no cut can be cleaner than that"? Look for ways around it: the energy runs off before the next cut is made; the cut is made slowly, or by matter that gains energy by it; the patch is cut in strips; the energy is spread over a thick slab; a round shape or a sheet instead of a ball in the rule of thumb. Which of them change the answer, and by how much?
6. What does a real mirror do? Does putting in a real metal sheet cost or give energy as far as light's noise goes? Say who pays.

---- blind/L3.md

# Sheet L3: a bridge in flat space

Source: Maldacena, Milekhin, Popov, "Traversable wormholes in four dimensions", arXiv 1807.04726. Open it (pdf or ar5iv; as much of the whole text as you can get) and work the numbers out yourself.

1. What does the paper need, and what does it put in? Which universe is it for (flat, pulling together, pushing apart)? Which particles, how many of them, which force's magnetic charge? What do they say of the known particles (the standard model), and with which numbers? Quote.
2. Derive (don't only copy) the radius of a mouth, the length of the throat, the energy that holds it open, as functions of the magnetic charge, the coupling and the count of fermions. Which approximations: how must the distance d between the mouths compare to the throat's length, and to the size of the mouths?
3. Count the fermion waves for the known particles with hypercharge. Work out: the largest distance between the mouths, the charge, the radius, the weight of a mouth in kg, the energy that holds it open, the time through compared with the way round. Say at each step what you assumed (which coupling, at which scale; what if the distance is as large as the condition allows: do the formulas still hold there, and if not, what changes?).
4. Must the mouths be so close that ALL known particles count as weightless? Would the lightest charged ones alone do, over a larger distance? What do the authors say about that? Give the numbers for such a version, or the reason why it doesn't work.
5. What keeps the mouths apart, how long does that last, and what does the paper say on stability, on how such a thing could form, and on what falls in? What's the largest thing that could go through?
6. Is anything in print since then (to December 2026) that finds it wrong, unstable or better (for instance larger ones with unknown particles, 2008.06618)? Which of these need something that isn't known to exist?

---- blind/L4.md

# Sheet L4: does gravity come out of links, and in whose universe?

1. List the ways in print in which Einstein's gravity comes out of entanglement or of entropy (Jacobson 1995 and 2015 and what followed: Casini, Galante, Myers; Speranza; Varadarajan; Faulkner and others 2013, 2017; Verlinde 2010, 2016; others you find). For each: what's PUT IN (space itself? the waves? one top speed? a finite count per area, the same for everybody? a balance or a maximum? an edge? a symmetry?), what COMES OUT (full Einstein's law, first order, second order), for which matter (weightless waves only, weights, a Higgs-like wave, a radio wave), and for which sign of empty space (one that pulls together, flat, one that pushes apart like ours).
2. Is it fair to say that these fall into two kinds, one where space is already there and one where space itself comes out? Is anything in print between the two or outside of both? Does "gravity comes out" hold for the first kind, or is it put in under another name? Give the strongest argument for each view.
3. In the versions with space already there: what about a preferred frame? Is a finite count of links per area the same for every observer, and has anybody shown parts that do it? "A count that goes by surface picks no state of rest, a count that goes by volume does": true, false, or by itself no reason? (Think of an ordinary lattice, whose ground state has a count that goes by surface as well, and of a random throw of events in space-time.)
4. Our universe's empty space pushes apart (5.25e-10 J/m3). Which versions of "space from links" cover that today (up to December 2026)? Go through what's in print: a level that rolls down; a bubble of one kind of space inside the other; a horizon with a finite number of states; closed universes; de Sitter holography; others. For each: what's put in, how far it's worked out, what's against it, and what it would show.
5. "Empty space with our sign is the state with the most entropy": who has shown it, with what put in?
6. Marks: take the version with space already there and mark lines 3, 6, 9 and 10 of `spec.md` with the marks in `marks.md`; the same for the version where space comes out. Reasons in one line each.

---- blind/L5.md

# Sheet L5: can the count of links through a voxel's wall fix a voxel's size?

A vacuum of cells that last ("voxels"), s wide, wall against wall. Light runs on them: each wall holds a whole number of electric field lines, both sides of a wall know that number, and the coupling is 1/137. Gravity's strength is measured. The idea: a black hole's or horizon's entropy is area/4 in Planck units. If ALL of it is what neighboring voxels share through their walls, then the count per wall fixes s in Planck lengths.

1. Work the count out for an even net of cubes in its state of rest, with H = (hbar c/s)[ (g^2/2) sum E^2 + (1/(2 g^2)) sum B^2 ] and g^2 = 4 pi/137.036, E = whole lines through a wall: what do the two sides of a large flat sheet of walls share, in nats per wall? Split it into (a) the part that comes from both sides knowing the whole numbers, and (b) the rest. What size s would follow?
2. Which of (a) and (b) are links in the strict sense (pairs that somebody could take out by working on each side alone), and which is only a shared list? Look into print on entanglement in lattice gauge theories (edge or center terms, distillable entanglement).
3. Is "a horizon's entropy is all shared through the surface" a law, a reading, or known to be false in some cases? Think of: a bare 1/G, the number of kinds of waves, waves that are tied to the bending of space by a term in their law (a coupling like xi R phi^2), and gauge fields. When such a tie is there, does the area law's strength 1/(4G) agree with the count of links? What's the "contact term"? Look for the literature (Jacobson 1994; Frolov, Fursaev, Zelnikov on induced gravity; Kabat; Solodukhin's review; Cooperman and Luty; Donnelly and Wall).
4. An earlier attempt got the size from how light's noise on the walls resists bending (induced gravity). It came out as 7 to 12 Planck lengths, and was spoiled by one number that had to be set by hand: how the walls' law is tied to the bending of space. Would the count of links be a second, independent equation that fixes the size without that number? Or does the number come back in it? Argue it through, for a case that can be worked exactly if you find one.
5. A medium with a state of rest and parts that last: is there a reason why its horizons should obey area/4 at all? What's known (analog black holes, theories with a preferred frame)?
6. How would the answer change on a foam in place of cubes, if a horizon meets more walls per area?

---- blind/L6.md

# Sheet L6: which readings could strike out "space made of links"?

Take two versions. ON A BOARD: ordinary smooth space is there, with its waves, and gravity follows from a balance in the count of links between neighboring places. WITHOUT A BOARD: there are only linked parts, and space and gravity are what the links look like from far off (holography and relatives).

1. The proposed experiment in which two small masses, each in two places at once, get entangled by their own pull (Bose and others, Marletto and Vedral, 2017). If the experiment is done well and they do NOT get linked, which theories of gravity are out? Is the whole version WITHOUT A BOARD out? Look for versions of "gravity or space out of information, links or entropy" that would predict no link, or a weaker one, and for those that say they would predict one (Verlinde 2010; Carney and others 2025, arXiv 2502.17575; Oppenheim; Jacobson's balance; holography; others). What else could explain a null result?
2. If they DO get linked, what's out, and what isn't? What does it say on the version on a board?
3. Where does this stand (December 2026): what's the best estimate of when, and what's the largest obstacle?
4. Dark energy: which versions of space from links need a level that sinks? What would a steady level strike out, and at which confidence, and what does DESI say today? What does the fit hang on?
5. Noise in space (Verlinde and Zurek; the GQuEST instrument at Caltech): what's predicted, how disputed is it, and what would a null result strike?
6. The 2016 version of gravity from entropy that's made for our sign of empty space (Verlinde): how does it do against lensing by galaxies, clusters, and the rotation of galaxies?
7. Is there any reading at all that could tell the version ON A BOARD from plain smooth space with Einstein's law put in?

---- run/S1/S.md

# Sheet S1/S2: do the sources say this?

`statements.md` lists sentences of a page, each with the paper it leans on. For each one: open the paper (WebFetch on arxiv.org/abs, arxiv.org/pdf, ar5iv, or the publisher's page; the fetch tool summarizes, so ask narrow questions and ask for word-for-word sentences), and say:
- **holds** / **holds with a change** (give the new wording) / **doesn't hold** / **couldn't check**;
- the sentence or the number in the paper that decides it, and how you read it (abstract, extract, whole text);
- anything in the paper that the sentence leaves out and that would change what a reader thinks (an assumption, a limit, another number).
Watch for: numbers copied wrongly, "shown" where the paper says "conjecture" or "suggest", a claim for a universe or a kind of matter that the paper doesn't cover, wrong authors or years, a paper that has been answered or corrected since. Search once for replies to the ones that carry the most weight.
Budget: about 35 page fetches. Rank the misses at the top by how much they change what the page says.

---- run/S2/S.md

# Sheet S1/S2: do the sources say this?

`statements.md` lists sentences of a page, each with the paper it leans on. For each one: open the paper (WebFetch on arxiv.org/abs, arxiv.org/pdf, ar5iv, or the publisher's page; the fetch tool summarizes, so ask narrow questions and ask for word-for-word sentences), and say:
- **holds** / **holds with a change** (give the new wording) / **doesn't hold** / **couldn't check**;
- the sentence or the number in the paper that decides it, and how you read it (abstract, extract, whole text);
- anything in the paper that the sentence leaves out and that would change what a reader thinks (an assumption, a limit, another number).
Watch for: numbers copied wrongly, "shown" where the paper says "conjecture" or "suggest", a claim for a universe or a kind of matter that the paper doesn't cover, wrong authors or years, a paper that has been answered or corrected since. Search once for replies to the ones that carry the most weight.
Budget: about 35 page fetches. Rank the misses at the top by how much they change what the page says.

---- run/N/N.md

# Sheet N: numbers, scripts, and whether the page agrees with itself

Files here: `result.md` (the page), `questions.md` (questions and expectations, fixed before), `scripts/` (six programs and their outputs in `scripts/out/`; they've been run again and come out the same, byte by byte, so don't just run them).

1. Go through every number in `result.md` and find it in an output or work it out yourself. List each that's missing, rounded wrongly, or stands for something else than the page says.
2. Read the six programs line by line. For each: does it compute what its headline and the page say? Look for conditions built in (a check that can't fail, two "ways" that are one way, a formula used outside where it holds). In particular:
   - s2: is the "cheapest state without links" really the cheapest? What does "waves longer than w" mean for a grid of spacing w? Is light = two plain waves fair for the count and for the cost?
   - s3: does it test links, or disorder made on one side alone? What would a test on links be, and does the claim hold there?
   - s4: is "one part alone reads pure noise, whatever is kept in the whole" shown for anything but this code?
   - s5: is "at most 1/4" a limit of the way of reading chosen, or a general one? Try other ways to read A and to act on B.
   - s6: check the formula for the spread of lines from the start, the count, and "nearly all of it because both sides know the whole number". Is the comparison with 13 to 37 nats one with something measured, or only the size put in again?
   - s1, bridge: the formulas are used at the largest distance; do they still hold there? The black hole limit: which rule of thumb, which L, and is "about 1 in 10^23" the same thing in the text, in the table and in the output?
   - s1, horizon: which steps make the ratio 1 by definition?
3. Does the page contradict itself? Compare "In short", the tables, "What I expected and what came", "Soft spots" and "For the map". Sentences that say more than their table does, words that change their meaning (link, cut, comes out, put in, exact, price), reasons that don't carry what they stand for. Look hard at: "Why this kind has no state of rest and ours has one: it counts by surface, ours counts by volume"; "None of them can strike links on a board"; "One more of them across a cut costs at least kT ln 2"; "strikes everything without a board"; "This count doesn't know how a wall law is tied to bending, so the two together could fix it"; "12 of 13" and "8 of 13" against the line-by-line table.
4. The energy ledger: does each row balance (in = stored + out), and is the payer named right?
Rank what you find by how much it changes what a reader thinks.
