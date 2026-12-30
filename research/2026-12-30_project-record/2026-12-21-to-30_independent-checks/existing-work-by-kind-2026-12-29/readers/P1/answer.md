# Reader P1: do the thirty strikes need nothing but the property they name?

Paper reading only. Nothing was simulated, stepped or edited. Files named here:
- `strikes.tsv`, `voxel-findings.tsv` (F rows), `voxel-closed-attempts.tsv` (c rows), `rules-tracker.tsv` (.nnnnn rows), `ave-core-claims.tsv` (clm rows): `/home/user/audit57/src/tables/`
- `RULE.md`, `result.md`, `scripts/`: `/home/user/audit57/src/`
- "LD n" = line n of `/home/user/audit57/tree/research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`
- "books" = `/home/user/ave-core/manuscript/ave-kb/` (HEAD 2c228c73)

## In short
- Of 30 strikes, 6 stand as they are, 18 stand with a condition that has to be said, 5 belong to "one design" by the sort's own rule, 1 is wrong as worded. Two of the 18 are split: in strike 6 the number is one design, and in strike 21 the second half is SOFTWARE.
- Ways 1 and 4 are called closed on one strike each (4 and 5), and both strikes rest on the branch's own design. By `RULE.md:55` they can't close a way. They are OPEN, WITH A LIMIT.
- Way 2 is not closed either. `result.md:46` says itself that waves "that come out some other way" stay open. "Slowing" and "stretching" are not the whole list. One case left out is the books' own gravity.
- Strike 17 is set against way 2, where the obvious case escapes it. It bites in way 3, which `result.md:17` calls open without testing it.
- "Bends light by half" does not touch the books. Of the "three strikes" on AVE-Core, one is a strike on a kind. Two strikes that do land on the books (3 and 28) are not named.
- 139 = 28 + 93 + 15 + 3 is right as a sum, but it adds up tables that the rule says are never added up. "19 new" is 16 at most.

## Verdict table
S = stands as a strike on a kind. C = stands with a condition that has to be said. D = one design by the sort's own rule. W = wrong as worded.

| # | Verdict | Further assumption, or what is wrong | Property | how_sure | reaches |
|---|---|---|---|---|---|
| 1 | C | what is asked is free (c257); no shortcuts between far parts | right | right | right |
| 2 | C | "nothing we tried does it", not a proof; exception LD 9014 | right | part checked only | right |
| 3 | C | light handed on by nearest neighbors; a second term hides the lag (LD 9596) | right | WRONG, not checked | "ours" only if it stood still |
| 4 | D | area-over-gap ties, count on one voxel, first order in 1/137, small boxes. For the kind: a LIMIT | right | right | "ours" only if it stood still |
| 5 | D | foam and walls; every wave with its own lines on every wall | should be "design" | right | ours only |
| 6 | C, number D | 0.56 is for foams as they fell; other packings 0.42 to 1.4 | right | right | number doesn't reach neat rows |
| 7 | C | gravity's strength read off the part's size; gravity put in on top is not touched | right | right | too wide |
| 8 | S | (a push inside each part is said) | right | half of it is unchecked (LD 8399) | flashes never worked |
| 9 | W | the pull does pay (LD 9664); only light's noise in a new part is unpaid | right | mixed | right |
| 10 | C | proof is for nets that repeat (LD 9125) | should be "rows" | right | not ours |
| 11 | S | two of its three rows are misfiled | "light as sideways swing", not "parts" | right | right |
| 12 | C | order, no loss, and an edge of the standard kind | should be "rows" + no loss | right, prints not opened by me | not "ours if it stood still" |
| 13 | D | two different mechanisms under one number | none | right | muddled |
| 14 | C | whole-step whirl, parts with weight, gravity's drift is real flow | right | right | NOT ours (LD 10165) |
| 15 | S | | right | understated (LD 10556) | right |
| 16 | C | a count HELD on one or few parts; the number is for another size | right | right | right |
| 17 | C | gravity's wave is a field of its own beside a pattern that can be felt; one beat a voxel | "rows" + separate gravity | right for the row | also glass; wrong way in result.md |
| 18 | C | rulers and room untouched. Mercury number needs one law more | not "still" | light half textbook | not ours |
| 19 | C | a medium at rest that a moving hole must push aside | "still" is nearer | right | flashes never worked |
| 20 | S, on a rule about heat | 1e29 belongs to the books' cell | right | right | right |
| 21 | first half C, second half SOFTWARE | nothing unknown up to the voxel's scale | second half: any | right | second half: all hardware |
| 22 | C | finite closed list, plain wall law, cubic net | not "parts" | right | too wide |
| 23 | C, limit and not a ban | a fast enough clock passes | right | right | right |
| 24 | D | voxels at one potential, foam or cube walls; no measurement | design | right | no kind |
| 25 | D for the number | hardness taken from another design; "if edges weigh" | right | right | right |
| 26 | C | masses carry the parts along | right | right | right |
| 27 | C | only if the flashes' places can be felt | right | right | right |
| 28 | S, weak | | right | understated (LD 8310) | right |
| 29 | C | only if a wall costs anything; one kind of face costs nothing (LD 8414) | right | right | right |
| 30 | S | strikes a law of proportion | right | right | right |

## Part 1. The strikes

**1. Strike 4 (`strikes.tsv:5`) is one design as worded. What is left for the kind is a limit.** "At any size of part" rests on:
- a tie and a line for light that both go by area over gap;
- an electron of two halves with its count on one voxel;
- first order in 1/137, and boxes of 64 to 216 voxels (LD 9504, 9553, 9561).

LD 9532 shows that a rule for the ties can make the bare unevenness cancel exactly on every foam. So the property "no order" does not force it. By hand, the way an electron gets before it is thrown off goes as s/(w²(ks)²), where w is how unlike the level is from part to part. Read that way, the strike says "w has to be under about 1e-12 of a beat at the Planck length, 5e-16 at 3.5e-29 m". Their design has 2e-6. That is `limit`, not `out`. Four of its eight rows don't support it: c332 (the plain hop), c111 (like contacts), c499 ("half"), F58 (light, a limit).

**2. Strike 5 (`strikes.tsv:6`) is one design.** Its own words are "foam" and "on its walls". `RULE.md:27` lists both as design. LD 10043 names the assumption that breaks: every known wave has lines of its own on every voxel's walls. More conditions:
- light's noise is the only spring and the only inertia;
- the melting mark 0.29 is borrowed from solid helium;
- the lowest states have 24 voxels, and only the voxels' middles can move (LD 10065).

`result.md:18` does say "not checked, two weak spots", but not that the strike can't close a way.

**3. Strike 9 (`strikes.tsv:10`) is wrong as worded.** LD 9664: with voxels of one size the pull equals the whole level, "so dark energy's bill is paid on the spot". So a new part does pay for itself as far as the level goes. "Within 8 percent" agrees with that. What nobody pays is light's noise in the new part, and only if that noise is booked (LD 9664, second half). `result.md:53` already has the narrower wording ("light's noise in each part, and new parts as space grows"). LD 9901 adds that on a skin the missing gap is put in. Better wording: "New parts: the pull pays for the level, nothing found pays for the noise in them." F305 is 17 wall laws, so design. c327 to c330 are ways to start a part and say nothing about who pays. c299, c301 and c365 have need `parts`.

**4. Strike 12 (`strikes.tsv:13`) stands with its conditions, and there is one more.** Order is needed: out of order, 94 percent is taken in (LD 7121). So "ours if it stood still" is wrong, because a foam has no order. The property should be `rows` plus "loses nothing", not `still`.

The extra condition is the shape of the edge. `scripts/hand.py` lets the pace fall straight to nothing with the distance (surface pull c⁴/4GM). I get its 1.05 spacings again. Strike 18's 17.9 for Mercury belongs to another law, Einstein's of 1912, where the pace falls as the square. By hand, the mirror is then still there, but at 3.5e-29 m the wave comes back after some 550,000 years one way. The 0.4 percent limit would not see it. So the cell "as their slowing" (`result.md:16`) uses two different laws of slowing, one for each strike. It has to say which one it means.

The measured limit rests on one event. I could not open 1807.10287 or 2610.12429 (the network refused arXiv). 1807.10287 is in none of the branch's notes, only in `src/`.

**5. Strike 17 (`strikes.tsv:18`, one row, c236) stands for one case only.** The row is about nets in good order in space AND time. The number needs "stretching costs one beat a voxel" and s = 3.5e-29 m. I get it again as (Planck length) x hbar c/s² x sqrt(16 pi) = 1.8e16 eV. So gravity's own measured strength goes in as a separate thing. The strike hits a gravity wave that is a field of its own, running beside a pattern it can feel. It does not hit a crystal whose gravity waves ARE its own shear waves: those have no weight in any crystal (textbook). It also spares a pattern that is soft (LD 7234). What presses on the shear-wave case is something else and isn't in the table: how the wave is polarized, and that pure stretching carries no curvature (from memory, not looked up).

**6. Strike 18 (`strikes.tsv:19`) has the wrong property.** It strikes "clocks and light slowed by the same share, rulers and room left alone". It doesn't strike "still". LD 7251 to 7253 has parts that stay, a straight pattern and rulers that shrink, and that is another case. The result note behind c348 lists law C, where voxels stay and steps slow twice as much as clocks. It gives the full bending and fails on 1/137 instead (`...gravity-can-be-a-sag...result.md`, table of laws). F7 says nearly the same as c348 and is filed as one design. The light half is textbook. "17.9" needs Einstein's law for the second order as well (same note, line 78). First order alone gives half the bending but not that number.

**7. Strike 13 (`strikes.tsv:14`) is two one-design strikes under one number.** c072 needs free fall without pressure into every mass. c356 needs a foam as stiff as light's noise makes it, 1.8e89 Pa, while masses hand voxels along (LD 10131). Neither is a property of a kind.

**8. Strike 24 (`strikes.tsv:25`) is one design.** The 1.41 is for voxels at one potential with thin foam or cube walls. It is 1.03 for thick ones. No measurement strikes it, and no kind on the map claims that its links are smooth vacuum.

**9. Strike 7 (`strikes.tsv:8`) needs "gravity's strength is read off the part's size"** (LD 9629; the span there is 320 to 1,400). c289 also needs walls that keep their tension. It says nothing against way 3, where gravity is put in.

**10. Strike 16 (`strikes.tsv:17`) names the wrong size.** 10.5 J is 0.0116 beat at 903 J a beat, which is s = 3.5e-29 m (LD 9507, 9562). At the 1e-31 m it names, the same sum gives about 3,700 J, or 4.5e16 electron weights. The strike also needs "the count is held on one or few parts". A wide lump isn't touched. c044 is about missing whole numbers and belongs elsewhere.

**11. Strike 19 (`strikes.tsv:20`): 17 to 1,435 Pa is what a moving hole ALLOWS** in a medium at rest that has to make way (LD 7164). It is not "the load at the edge". The loosest count, 8.6 million Pa (LD 7238), is left out. LD 7056 has a better reason that needs less: every local load at an edge gets smaller as the hole gets heavier, so no fixed breaking load can mark an edge.

**12. Strike 21 (`strikes.tsv:22`) is two strikes.**
- The first (174 GeV fills up at a part) needs "nothing unknown takes part between 174 GeV and the voxel's scale" (LD 8236). A second push would also save it (c251).
- The second (a balance by hand to 20 to 33 digits: F160, F161, F162, c275, c276, c277, c281, c282) reads the same for a smooth vacuum with any shortest length. By `RULE.md:13` it is SOFTWARE.

**13. Strike 22 (`strikes.tsv:23`) needs a list closed under doing one turn after another**, the plain wall law and a cubic net. Models with few settings and exact turns are in print (quantum link models, from memory), so "how much one part can hold" (`result.md:47`) is too wide.

**14. Strike 3 (`strikes.tsv:4`): "checked by another Claude" is not what the document says.** LD 9572 and LD 2752 say "read by nobody else yet" for the main section, LD 8762 for the one that ties it to gravity. What agrees is one lag on one foam (LD 9600). The size spans 2.2 to 7.3e-31 m, and 3.6e-30 m on the kindest reading. LD 9596: one number right to 1 in 9,000 takes the lag away on foams. On a liquid that trembles the sign isn't known (LD 8762).

**15. Strike 2 (`strikes.tsv:3`) has a known exception on neat rows.** LD 9014: things in good order, tied to their own past as firmly as to their neighbors, have one top speed "by rule" for slow waves. c210 says the same. Those nets fail for other reasons (LD 9007, 6980 ff.). F53 leaves a second door, an electron made of light's own wave. The sentence should be "nobody has found a reason, except on nets where a part holds on to its own last beat".

**16. Strikes 6, 10, 14, 20, 23, 25, 27, 29, in short:**
- 6: 0.56 is for foams as they fell (LD 10004). Other packings give 0.42 to 1.4 (LD 10007 ff.). In good order the sign hangs on the pattern (LD 10003).
- 10: "on any net that repeats" (LD 9125) means rows. On foam it was not shown.
- 14: LD 10165 lifts it for voxels that are all the space there is, which is our case. "Reaches: ours" is wrong.
- 20: the 1e29 is for the books' cell. At 1e-31 m it would be about 1e85 (by hand). c361 belongs elsewhere.
- 23: a clock whose turn costs 71 to 88 powers of 1/137 passes (9SA result note, line 87). It is a limit.
- 25: 1.3e-30 m uses a hardness from section 9EF. The 9UA result note (line 80) finds that a pattern as hard as its spacing suggests is out at EVERY spacing from the Planck length to 1e-28 m. So "weaker than 3" is wrong for natural rows. It is stronger there.
- 27: "if their places can be felt". The flashes weren't covered by the check of that note (9DT result note, line 175).
- 29: across a cube's face a wall costs nothing (LD 8414).

**17. "Reaches" is not used evenly.** Strike 12 says "ours if it stood still". Strikes 3, 4, 18 and half of 13 also need parts that stay, and they say plain "ours", though ours flows. "Every kind with parts" in 8 and 19 includes flashes, for which nothing was worked.

## Part 2. The five ways (`result.md:12-21`)

**18. Way 1 "closed" does not follow.** It rests on strike 4 alone. The right word is "open, with a limit on how unlike the parts may be". `result.md:49` admits that nobody checked it. Being unchecked is the smaller problem: a checked strike 4 would still be one design.

**19. Way 4 "closed" does not follow,** for the same reason (strike 5). Cases left out: light plus a few more kinds on the walls, and a flowing vacuum that is no foam or doesn't carry its forces on walls.

**20. Way 2 "closed" contradicts `result.md:46`,** which keeps "waves that come out some other way (0907.1203)" open. Forms that are neither plain slowing (18) nor a felt stretch (17):
- light slowed twice as much as clocks, or rulers that shrink on a straight pattern (this is the books' form, finding 25);
- gravity's waves as the crystal's own shear waves;
- missing angles or flaws as curvature (section 9EE);
- gravity out of the noise, which fits ways 2 and 3 at once;
- waves that come out together (0907.1203).

Strike 12 is the only one that covers several of these, with the conditions in finding 4.

**21. Way 3 "OPEN" is held to softer tests.** Strike 17 bites just here: gravity on top is a wave of its own beside a kept pattern. The way is open only if the pattern can't be felt or is soft, and the table doesn't say so. Also not said there:
- strike 3 (size) and strike 2 (top speed by hand; line 32 says it for the books only);
- strikes 7 and 25 together: rows that don't stretch have to take in new parts, and natural hard rows can't if edges weigh;
- LD 10106: a kept pattern, 1/137 as a count, and light's whole slowing can't all hold.

**22. Way 5 "OPEN" leaves out what presses on it.** The table does say gravity's pace is set by hand. Not said:
- strikes 2 and 26;
- the clash of sizes: gravity wants 6.7 to 12.2 Planck lengths or more, the hardest ray 0.34 to 2.6 if it was iron, so the two meet "only by hand" (LD 8782 to 8785);
- an electron's row of 28 waves does not fit on walls that bear one or two kinds (LD 10066).

**23. Ways that fit none of the five, or two:**
- parts at rest round stars that drain only into black holes (section 9ED);
- a hard pattern that lets go only where clocks have slowed enough (LD 7242 to 7244);
- patches, each in good order (LD 7231 to 7233);
- good order in space and time together (section 9DT), which is where strike 17's only row comes from.

## Part 3. AVE-Core

**24. The quotes are right.**
- `common/relative-offset-principle.md:21` says the lattice rest frame "exists". It adds that "the excitation does not inherit it", and the page is marked PROPOSED.
- `common/statistics-under-ave.md:110` has "nonlocal deterministic hidden-variable theory" (also line 77).
- clm-x19btt, the torn core under a crust, and the missing check against real stars are given fairly.

Way 2 is a fair PLACE: a crystal, a state of rest, gravity as its own strain.

**25. "Bends light by half" does not touch the books.** Their light index is 1 + 2GM/(c²r), twice the clocks' share, and their deflection is 4GM/(bc²), 1.75 arcseconds (`vol3/gravity/ch02-general-relativity/double-deflection.md:48` and the lines before it; `vol3/gravity/ch03-macroscopic-relativity/refractive-index-of-gravity.md`; `temporal-spatial-lattice-decomposition.md:28`, W2 note). They call it a consistency check that takes over general relativity's result (`einstein-lensing-deflection.md`, scope correction). They also disagree with themselves: `vol3/claim-quality.md:45` still says n(r) alone gives half, while the W1 note at `temporal-spatial-lattice-decomposition.md:26` puts the whole on it. `result.md:27-31` rightly doesn't list 18 among the three. But since line 16 closes way 2 by 18, a reader will take it as said of the books. One sentence should say it isn't.

**26. Strike 17 doesn't touch the books either.** Their gravity waves are the crystal's own shear waves (clm-07kd5v). What the branch does hold against their form is LD 7253 to 7254: a strain of 7GM/rc² is 7e-8 here, and light on such a surface would show it. `result.md` leaves this out. It rests on light riding the parts' surfaces, so it is one design.

**27. The three strikes, one by one:**
- **clm-2bkp7v** (`common/claim-quality.md:1615 ff.`): quoted fairly. To add: it is on a control net, and the books' own ratified net is marked BLOCKED-STRUCTURAL there. It says more than strike 2 (the speeds can't be matched by hand on that net). It needs the books' net, so by the rule its need is `book`.
- **clm-ir8h78** (`vol3/claim-quality.md:102 ff.`): quoted fairly, "retrospective, not validated" in their words. The cause is the books' law of saturation at 7GM/c², not a cutoff that falls to nothing. The mirror sits 5 hole masses outside the edge, so the range `result.md:23` quotes (a tenth of a mass length down to a Planck length) doesn't cover it. Their index is only 2 at the edge, so their pace doesn't fall to nothing. The sort's first reading had it as a kind strike (`still`, `out`), its last one files it as one design / book / out.
- **The heavy thread** (c259, clm-zuf7g1): the number is right (hbar pi c x 0.9458/a0 = 11,080 eV) and the formula is the books'. The books call it the energy of a mode on a thread between two particles made from one deformation. Helium's two electrons are our example. It is filed as one design and is not among the 30.

So "three strikes" is one strike on a kind (and that one is `book` by the rule) plus two on one design. `result.md:33` counts the books' three kind strikes as something else (clm-2bkp7v, clm-9gh0a1, clm-nu1ir7), which makes "three" confusing.

**28. Two strikes that land squarely on the books aren't named.** Their cell is the electron's own length, 3.86e-13 m (`vol4/falsification/ch11-experimental-bench-falsification/cleave-01-requirements-boundary-conditions.md:77`). Strike 28 is about just that grain. Strike 3's limit is passed 1e18 times over. Strikes 20 and 19 bear on them as well. I didn't search whether the books answer these.

## Part 4. The count

**29. The sum is right, the adding isn't allowed.** 28 + 93 + 15 + 3 = 139. Every row carries a strike number, none is listed twice, and the table at `result.md:36-41` matches the files. But `RULE.md:62` and the same `result.md:42` say the tables overlap and are never added up, and 139 is that sum. One result is counted two or three times: .64016/F323/c585, .56648/c577/c583, .26258/F214/c346, .17952/c341. "197 rows down to 139" (`result.md:43`) has the same fault.

**30. "11 on the map, 19 new" is 16 new at most.** 11 is strikes 1 to 11. The other 19 include 13 ("only as a condition") and 25 and 28 ("weaker than 3"). I haven't seen the map. "30 separate" is loose too: 13 and 21 hold two each, 9 holds several, and 6 is strike 2 said of gravity. Eleven strikes rest on one row each (17, 18, 19 and 23 to 30).

**31. Rows under the wrong strike or in the wrong pile.**
- Wrong strike: c075, c263 (under 11); c083 (under 9, belongs to 20); c299, c301, c365, c327 to c330 (9); c361 (20); c044 (16); F163 (21); c332, c111, c499, F58 (4); c333, c498 (3, one electron or one net).
- One design by `RULE.md:55` and `:61`: .26258, F214, c346, .23785, .56648, c577, c583, c332, F305, c289, c072, c356, c487, c331, c498, c333, clm-2bkp7v, clm-nu1ir7.
- SOFTWARE: F160, F161, F162, c275, c276, c277, c281, c282.

That is 18 and 8 rows, so the narrowing pile is nearer 113 than 139, with the overlap left in. The second reader's stricter answers (`result.md:43`) point the same way.

## What I would change first
1. Ways 1 and 4: from "closed" to "open, with a limit" and "our foam fails here".
2. Way 2: "closed for plain slowing", with the rest listed. Move strike 17 to way 3 as a condition.
3. AVE-Core: say that 18 and 17 don't touch it, that one of the three is a strike on a kind, and name 3 and 28.
4. Strike 9's wording, strike 16's size, strike 3's "checked", and "ours" in 12, 14 and 18.
5. Drop 139, or give it by table.

## How far to trust this
- One reader (Claude), reading only. No person has checked it.
- By hand, mine: the limit on w in finding 1, 3,700 J in 10, 1e85 in 16, the 550,000 years in 4, 1.8e16 eV in 5.
- From memory: polarization in 5, quantum link models in 13.
- Not opened: every paper in print, because the network refused arXiv.
- Not checked: the second reader's 43, 51 and 7 of 75, the map itself, and the Pa figures behind 19.
- `result.md` was to be read last. One line of it (59, the list of sources) turned up in a search before that. My verdicts were on file before I opened it (`/home/user/audit57/run/P1/work/draft_before_result.md`).
