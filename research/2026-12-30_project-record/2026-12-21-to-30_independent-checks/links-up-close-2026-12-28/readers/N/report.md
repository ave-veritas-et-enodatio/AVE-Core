# Sheet N: do the numbers and the page hold?

Read: `N.md`, `setting.md`, `result.md`, `questions.md`, all six programs line by line, all outputs. My own programs and their outputs are in `my/` (n1 to n7). The copied files are untouched.

## Answers in brief
1. **The arithmetic is good.** Almost every number is in an output or comes out again by my own formulas. Three don't: "2 pi x to 1 to 2 percent", "ratio 1.00000", and "2.7 kg". What goes wrong is mostly what a number is said to *mean*.
2. **"None of them can strike links on a board" is contradicted by the page's own table.**
3. **"It counts by surface, so no state of rest" is not a reason.** The page's own grid (`s2`) counts by surface and has a state of rest. Flashes count by volume and have none.
4. **`s3` tests disorder made on one side, not links.** In its state the links can't rise at all. For real links both sides have to pay. A whole link costs at least about 4 times the page's price in my test, but the first small part of a link costs almost nothing.
5. **The voxel lead uses another meaning of "link".** 2.44 of its 2.49 nats is a number both sides know, not entanglement. By the page's own definition light gives 0.049 nats, 51 times less. "13 to 37" is the old size put in again. "3.2 Planck lengths" becomes 3.7 or 4.1 if the same cubes are cut at a slant.
6. **"At most 1/4" is a limit of the reading chosen.** A soft reading gives up to 1/2, and a reading that rarely fires comes as close to 1 as you like.
7. **The bridge is worked out where its formula doesn't hold.** The paper assumes d much smaller than l; the page takes d = 3.14 l. So "1.2 kg" is an order of magnitude at best (6.8 kg where the formula holds).
8. **Two of the page's own expectations are marked wrong though, as fixed beforehand, they held** (E5 on linking, E7). One is marked "holds" without a test (E8 on the state of rest).
9. **The ledger:** 4 of 10 rows don't balance as in = stored + out (matter in a ball, clean cut, horizon, bridge).

## Findings, ranked by how much they change what a reader thinks

### 1. "None of them can strike links on a board" (line 106). Wrong by the page's own table
- **Two masses, linked:** the table says this "strikes gravity as the heat of hidden local parts". That is gravity from hidden parts in a space that's already there, so a version of the board half (my reading of the table; I didn't open the paper).
- **Two masses, not linked:** the page says the board half "says nothing that smooth space doesn't". Smooth, in the setting, is Einstein's gravity *as a quantum law*, and that must link too. So either "not linked" strikes the board half as well, or the board half says *less* than smooth space. The second may be so: the paper behind it (1505.04753, abstract, through a summarizer) derives the *semiclassical* law, that is, for mean values. The page doesn't say which.
- **A drift of dark energy:** on a board the level is "one number left over", a constant. A steady drift strikes that unless a field is added.
- **Noise in space** far above one Planck length would strike it too, since the page gives one Planck length for ordinary gravity.
- *Better:* "No reading strikes it without also striking smooth space."

"**Not linked strikes everything without a board**" says too much as well. The page writes that this half "has no worked case" in our universe. Then it has no forecast here to miss. "Made of links, so it has to link" is a play on the word and no derivation. Soft spot 5 admits the inference, but the table and E7 state it as a result.

### 2. "No state of rest, because it counts by surface" (lines 41, 110). The reason fails both ways
- Surface *with* a state of rest: the page's own grid. My run: 0.135476 nats at length 20, 40 and 80, the same. Any quiet medium of this kind does it.
- Volume *without* a state of rest: Flashes, counted by space-time volume (from the setting; the theorem from memory).
- The page's own estimate counts *our* voxels by surface too (`s6`, nats a wall).
- On a board, "no preferred frame" is **put in** (line 3). So nothing explains it. What does the work is "the same finite count for everybody", and the page says nobody shows parts that do that.

### 3. The price of a link: `s3` doesn't test it, and the wording misleads
**What `s3` does.** It mixes noise into the right half only.

| | right half | left half | whole chain |
|---|---|---|---|
| rise in nats, noise 1 (my n2) | 1.43 | 0 | 1.54 |

Links can never be more than the smaller side's count. That stays put, so no link is made. The program confirms the *weight* 2 pi x (with tiny noise, "first law"), not a least price.

**A test on links** needs one whole pure state. Then both sides rise alike, and Casini's rule holds for each side by itself. So each side pays kT ln 2 at least: **twice the page's figure if both ends sit x away**. I searched all pure Gaussian states of the chain without x-p mixing (n4), pricing kT at the farthest place the chain allows:

| rise (nats) | 0.004 | 0.10 | 0.19 | 0.29 | 0.71 (one link) | 1.2 |
|---|---|---|---|---|---|---|
| least whole energy / (kT x rise) | 0.04 | 0.83 | 1.5 | 2.2 | **4.4** | 6.7 |

- One whole link, starting from rest: the "at least" holds, with a factor 4 to spare.
- The first small part of a link: far *below* the price. The rule binds energy *weighted by distance*, with negative energy near the cut counted, and not the net energy. "kT ln 2 each" isn't a unit price.
- The price goes to zero as x grows. It is also counted from *empty space* and includes what carries the link. Two electrons that already sit on both sides can be linked for nothing. "In short" 5 and the ledger leave that out, so they seem to contradict "a link at rest stores nothing".

**A wrong sentence:** "my chain gives 2 pi x to 1 to 2 percent" (line 72). The output compares with the *walled* curve 2 Lam sin(pi x/Lam), and is off 0.2 to 2.3 percent there. Against 2 pi x itself it's off by 2, 3, 5, 9 and 14 percent (second column: 2 to 16).

### 4. The voxel lead (line 111, `s6`)
- **The formula is right.** Spread 2.9460 comes back by a brute sum and by symmetry; 2.440 nats too. g^2 = 4 pi/137 is right. "Nearly all of it" is right as arithmetic: 98 percent.
- **It isn't links.** Both sides know how many field lines cross. That's a shared *list*, which no act on one side turns into entanglement. The page itself draws this line for Zurich ("a link and no list"). With the page's own meaning only 0.049 nats is left, and a cube is 0.44 Planck lengths wide. **So the page gives two counts for light through a square, 0.07 links (datasheet) and 3.6 links (here), 51 times apart, without a word on it.**
- **"13 to 37 nats" is not a second figure.** The program types in 7.3 and 12.2 and prints 7.3^2/4 = 13.3 and 12.2^2/4 = 37.2. So "2.5 against 13 to 37" and "3.2 against 7.3 to 12.2" are one comparison. Nothing in it is measured apart from gravity's strength, which only sets the Planck length.
- **It depends on how the cubes are cut** (my n5, same cubes, same light). A horizon has all slants:

| cut | walls per square | nats per square | cube, Planck lengths |
|---|---|---|---|
| along a face | 1 | 2.44 | 3.2 |
| slant (110) | 1.41 | 3.43 | 3.7 |
| slant (111) | 1.73 | 4.17 | 4.1 |

- **It's light alone.** The page's own 118 kinds, priced as in its rating, add 2.9 nats: 5.3 in all, 4.6 Planck lengths. Whole-number labels of the strong and weak force would add more (not worked).
- **The "second way" in the program can't fail.** The docstring promises "a small sheet, the real spread"; the code takes exp(mean ln C), which is the first way rewritten.
- **"The two together could fix it."** The logic holds only this far: the count gives the size, and the size then gives the bending strength. That's two equations for two unknowns, with no check left over. With today's numbers they don't meet. And the count does know one wall law, 1/137 at one wall.
- I made no estimate for the foam, since the page keeps that for Grant.

### 5. "B gets at most 1/4" (line 84, `s5`)
The program's B is as good as it can be *for that reading of A*. Other readings (n3):

| reading of A | k/h = 1 | k/h = 5 |
|---|---|---|
| the page's (sharp, X) | 0.162 | 0.245 |
| same, very soft | 0.333 | 0.490 |
| sharp, best direction | 0.301 | 0.454 |
| rarely fires, eps = 0.1 | 0.981 | 0.999 |
| rarely fires, eps = 0.001 | 0.9998 | 1.0000 |

- Why it goes to 1 (exact): the two parts are linked, so some act N on A does just what a turn V on B would do. If it fires, B turns back and gets *all* of it. If it doesn't, that costs only eps^2. "Never more than was paid" is general.
- "In this case" does hedge, but the reader takes 1/4 for a limit of links.
- **"B, whose own level ends 0.115 below rest" is wrong as worded.** B's own level ends 0.260 *above* rest. The tie between A and B ends 0.375 below. Only the sum is -0.115.
- The numbers have no unit (they're in units of h).

### 6. The bridge (lines 16, 90, 94; `s1` part 5)
- The program sets pi l = d, so d = 3.14 l. The paper: "Since we found that l ~ q^2 l_p and we had assumed that d [much less than] l" (eq. 5.23, through a summarizer that lost the sign and gave the meaning). For larger d it finds the way through longer by a factor "numerically of order 2.35".
- So at the page's point the energy formula is out of its range. At d = l/10 I get **6.8 kg and 0.12 J** instead of 1.2 kg and 0.66 J.
- "The trip through takes longer than the way round" is true in the paper. In the page's own numbers it's *exactly equal*.
- d = hbar c/173 GeV is also where the top quark's weight begins to count, so "weightless" is at its edge there too.
- "1.2 kg" and "at most 1.1 x 10^-18 m" belong to one chosen point and aren't the size of such bridges.
- "Held open by 0.66 J" is the *net gain*. The noise alone gives 1.33 J, half of which bending takes back.
- N = 54 is right (36 a family, times 3, over 2; the paper has it too). The three "ways" to 0.66 J are one formula put in three forms.

### 7. Expectations scored against other words than were fixed
- **E5.** Fixed: "Linking *far* things costs nothing by itself." The page drops "far" and marks it wrong. As x grows the price goes to zero, so the fixed sentence holds in that limit.
- **E7.** Fixed: a drift and noise, "*neither* can strike the whole kind". The page's table still says so. "Wrong" refers to a third reading that E7 never spoke of.
- **E8.** "Holds" for "count by surface is how it gets by without a state of rest": nothing was tested, and finding 2 speaks against it.
- **E2.** "Two more limits": the one for the Higgs' waves was already in E2 ("for the rest it's a conjecture").

### 8. "Gravity comes out at every small place" ("In short" 1)
- The table and E2 give limits that "In short" doesn't: first order only, exact for weightless waves only, a patch for others, a radio wave not covered.
- **The balance itself** ("empty space has the most links at a given volume") is put in, says soft spot 2. The row "Put in" and "In short" 2 leave it out.
- "One number, the count" also leaves out the level, which line 6 has "by hand".

### 9. "One part alone reads pure noise, whatever is kept" (lines 66, 109; `s4`)
- Shown for this one code only, and "200 cases" is one identity tested 200 times. It stands in the datasheet of *a link in general*.
- Counterexamples (n6, distance from pure noise): `s5`'s own rest state 0.35 (k/h = 1); a copy code a|000> + b|111> with a = 0.8, linked, 0.14; three parts in a random state 0.20.
- What does hold in general: nothing done at the far end can be read here. "Passes nothing" rests on that and not on `s4`.
- So "no part has a state of its own is built in" follows for such codes, not for the kind.

### 10. The cut and the maximum rating (`s2`, `s1` part 4)
- **Cheapest state without links: yes, really the cheapest.** Without links the two sides' mean places can only add energy, so both halves in their own rest state with ends tied is the least, also for mixtures and also for the whole plane. Both columns check out.
- **"Waves longer than w":** w is the *spacing*. The shortest wave on such a grid is 2w along an axis; by number of waves it's 1.6 w. If 0.1 micrometer is meant as a *wave*, 8.5 x 10^-7 J becomes 4 to 8 times more, and 0.07 becomes 0.18 to 0.28. "A factor of a few" covers it, barely; the ledger and "light down to 0.1 micrometer" don't mention it.
- **The share is sturdy.** It doesn't change with the meaning of w. Another grid law gives count +14 percent, price +29 percent, share -4 percent.
- **Light as two plain waves:** fair in smooth space, up to what sits right on the cut. That edge part is what `s6` counts, and there it's 50 times larger. So it's not fair once charge comes in whole steps.
- **"1 in 10^23":** text, table and output agree (0.55 and 2.1). But "about 1" is no result, only a middle. Since all kinds of waves exist, 2 is the one to quote. It holds only for a 1 m patch (2 in 10^19 at a micrometer), and the text's 3.0 x 10^-24 m is for light alone; for all kinds it's 1.2 x 10^-23 m.
- **The rule of thumb** is never stated: it closes when 2GE/c^4 reaches L/2 (a disc L across). With L instead the share grows by 1.6. Fine for a power of ten.

### 11. What is 1 by definition
- **Horizon:** hbar, k_B and H drop out. Both sides are 1.5 Om c^5/G (n7). The steps that do it: R = c/H, T = hbar H/2 pi k_B, the critical density, and the growth taken from Einstein's law. The page says "identity", rightly. "The books close to the last digit" in "In short" sounds like a check.
- "The same price holds at the horizon": also by definition, since T is hbar c/2 pi k_B R.
- "5.25 x 10^-10 back from 4.8 x 10^122": the same number twice.
- **Ball against round space:** G drops out of the balance. The check tests geometry only. It printed 1.00072, 1.00007, **1.00001**; the page says 1.00000.

### 12. The picture of the Earth (line 23)
"Some of the traces that cross belong to matter": for the Earth the 2 x 10^74 is what its energy could count for *at most*. The program's output says so, the page doesn't. The Earth's own disorder is about 5 x 10^50 nats (my rough guess: 5 an atom). The area figure 0.14 km^2 is right.

## Numbers
**In an output or worked out again, right:** 0.693; 7.24 x 10^-70; 1.67; 1.38 x 10^69; 0.14 km^2; 2 x 10^74; 3.5 x 10^-27; 0.07; 0.027; 8.5 x 10^-7; 3.0 x 10^-24; 3 x 10^43; 5.5 x 10^-24; 2 x 10^-23; 4.8 x 10^122; 5.25 x 10^-10; 1.71 x 10^52; 6.75 x 10^104; 2.54 x 10^-53; 0.707, 0.115; 9 x 10^-28; 1.1 x 10^-18; 2.2 x 10^17; 0.66; 54; 2 x 10^14; 3.5 x 10^17; 2.5; 3.2; 13 to 37; 3 x 10^-16.

**Right, but in no output:** 56 Earths (56.4); 118 kinds (28 + 90; typed in, no source); "a few Planck lengths" (light 0.8, all kinds 6.1); 0.592.

| Not right or not found | |
|---|---|
| "2 pi x to 1 to 2 percent" | another curve; 2 to 16 percent off 2 pi x |
| "ratio 1.00000" | 1.00001 at best |
| "2.7 kg" (soft spot 6) | in no output; my tries at that slip give 2.96 |
| "B gets at most 1/4" | only for that reading |
| "x from the surface" (ledger, ball) | the weight is (l^2 - r^2)/2l, mean l/5; the mean depth is l/4, so 25 percent too much if taken literally |
| "Four reasons and two sentences" (line 20) | the list at the end has five items; I can't match them. And it isn't the last section |

**From papers:** right by what I opened: 50 micrometers, 4 K, link only inferred (PMC9192708); chi^2 better by 1.3 only without z < 0.1 (2505.10662). **Not confirmed:** "mean 2.1 Hubble times" (the page I got of 2505.10662 doesn't give it; the abstract of 2406.02688 says only "significant evolution of dark energy is expected over a Hubble time"); "2 to 6 times", "multi-decade", 2027, 5 sigma: not opened.

## Energy ledger, row by row
| Row | in = stored + out? | Payer |
|---|---|---|
| Link at rest | yes | right |
| One more link | yes, but it's a least price from empty space, and both sides pay | right |
| Matter in a ball | **no**: in 0, stored E. It's a count in nats, not an energy row | "even" is no payer |
| Handed through | yes, 0.707 = 0.592 + 0.115 | right (A) |
| Clean cut | **counted twice**: "stored in the noise" and "runs off as light" are the same energy, one after the other | right |
| Horizon | **no**: in = stored = out, all 1.71 x 10^52 W. Stored at 2.54 x 10^-53 J a link clashes with "a link stores 0 J" | half the book: the horizon also sweeps in 2.57 x 10^52 W, so what's inside *grows* by 0.86 x 10^52 W |
| New cubic meter | yes | right, but "pull" here means tension, while elsewhere it means gravity |
| Light's noise | open, said so | |
| New links inside | open, said so | |
| Bridge | **no**: "out" is empty, 0.66 J is a gain and not a store | said so |

## Words that change their meaning
- **Link:** entanglement (definition), matched noise that may be a list (Zurich), disorder on one side (`s3`), a number both know (`s6`), all of a horizon's entropy.
- **Cut:** an imagined surface; a sawn board; and links destroyed ("can be cut before the place closes up", "clean cut").
- **Comes out:** gravity "comes out" of a balance that is put in.
- **Exact:** used for a sum on a grid, for an identity, and for "read at the edge".
- **Runs 12 of 13 / 8 of 13:** both match the line table, if "put in" counts as run and "by hand", "open" and "fails" don't. The rule isn't stated. On a board only lines 8 and 9 come out; without one, 4, 9 and 10.
- "Its datasheet has one line": the datasheet below has eleven.
- Soft spot 3 lists 1505.04753, on which the whole board half stands, under "only abstracts" and in brackets as "read whole earlier".

## The six programs in one line each
| | Does what it says? |
|---|---|
| s1 | Yes. Several "second ways" are the same formula. Horizon and ball are identities. Bridge outside its range. It still asks for `cut.py`, which is `s2` |
| s2 | Yes, the best of the six: truly two ways, and the least state is the least |
| s3 | Right sum, wrong name: energy counts *disorder on one side* |
| s4 | Yes, for one code. Three of the six lines of (3) follow from the others |
| s5 | Yes for that reading; "1/4" isn't general. "Without the signal" tries only one kind of turn |
| s6 | Formula right. Second way can't fail. Comparison is the size put in again. Meaning of "count" changed |

## What this rests on, and what I did not do
- **Exact or own computation:** findings 3 to 5, 9 to 11 and all numbers. **Reasoning on the page's own text:** 1, 2, 7, 8. **Paper through a summarizer:** 6, parts of 1.
- The least price of a link is searched over *Gaussian* states without x-p mixing, on chains of 12 to 32 places (all three lengths agree within 2 percent). Other states could be cheaper; the bound for each side holds for them too, as long as "energy" means energy weighted by its distance.
- Papers opened, all through a summarizer: [1807.04726](https://arxiv.org/pdf/1807.04726) (sections 5 and 7), [2505.10662](https://arxiv.org/html/2505.10662v2), [PMC9192708](https://pmc.ncbi.nlm.nih.gov/articles/PMC9192708/), and the abstracts of [1505.04753](https://arxiv.org/abs/1505.04753) and [2406.02688](https://arxiv.org/abs/2406.02688).
- The page-fetch budget ran out several times. I didn't open Casini, Carney, the galaxy papers or the edge papers.
- Not done: the price of cutting the *shared field lines*, the strong and weak force's share, anything on a foam.
- Sure: 1 to 5, 9, 11. Fairly sure: 6 (that it's out of range is sure, the better number is rough), 7, 8, 10. Least sure: 12's disorder of the Earth.
