# S2: check of the draft, D5 to D8, "In short", "Your eight questions", "What stands", "Energy", "Seen before", page texts A3, A4, A5, A9, B3, B6, C3

December 28, 2026, 12:18 to 12:34 UTC. Own sums are in `S2_work/` (`thr.sh` throws nets with the author's program, `noi.py` is my own noise program, `q.py` compares quotations). Eight page fetches, all through a summarizer.

## What must change, ranked

### 1. D5: "0.52 instead of 1.18 for each corner, or 2.70 the other way round" is a slip of units (99 percent)
Draft: "If the capacitor goes with the sides of a wall it's 0.52 instead of 1.18 for each corner, or 2.70 the other way round, though the pull towards few corners stays about half."
- run/C set C = sides and C = 1/sides without scaling them back. So every capacitor became some five times larger or smaller, and all beats slowed down or sped up together. 1.1835 / sqrt(5.1043) = 0.524 and 1.1940 x sqrt(5.1043) = 2.698. That's the whole difference.
- With the mean capacitor kept, my program gives 1.1835 and 1.1940 on Kelvin's foam. With light's speed kept it's 1.17 and 1.23 (by hand).
- The author did this already ("blocks" in `noise_out.txt`: 1.1835). So the draft holds against the author what the author's own second run answers. It also clashes with the sentence before it, where the same kind of capacitor gives 646,000 J for threads.
- The halving does hold: 0.495, 0.539 and 0.482 (three corners against Kelvin, for the three capacitors).

**New:** "How a wall's capacitor goes with its sides hardly matters: 1.17 to 1.23 for each corner at the same speed of light, and the pull towards few corners stays about half."
Then "*As a price it's weak*" rests on two things only: the shortest waves, and light alone. I'd write "*As a price it has two limits:*".

### 2. D7, "In short", A3, A4, B3: the draft drops half of what an instant looks like (95 percent)
Draft: "One instant of it isn't an ordinary space. `result.md` has it ("only 1.5 by how signals spread, so it's frayed")". The sentence in `result.md` reads: "One instant of it **counts as 3 by its room and** only 1.5 by how signals spread, so it's frayed." The first half is cut. In "In short", "not at one instant" is then wrong by the count of room.
- hep-th/0505154 (opened): a thin slice has about 3 by room and 1.56 ± 0.1 by a random walk. A slice one step thick has 4.01 ± 0.05 and 2.0 ± 0.2.
- The authors add in footnote 18 that "slices of constant time are in no way physically distinguished in a theory of pure gravity", so their shape isn't tied to anything measured. In that theory the history is all that counts. The draft has to say so, or it's unfair to the rule in time.
- "Isn't an answer yet for voxels that are there at each moment" stays fair, because our voxels last.

**New D7, first part:** "**Right for the history as a whole. One instant of it is frayed:** three by its room, and 1.56 ± 0.1 for whatever wanders in it. `result.md` has both, the page has neither. For the authors an instant is nothing that could be measured, so the history is what counts. But our voxels are there at each moment, and for such parts "or a rule in time" isn't shown yet."
**New "In short", last sentence:** "And the universe that grows from a rule in time has three directions as a whole history, while one instant of it is frayed (D7)."
**New A3:** "Einstein's law goes in there, and each block already has three directions and time. That holds for the whole history. One instant of it is frayed: by its room it has three directions, but whatever wanders about in it spreads as if there were only one and a half."
**New A4, last sentence:** "A rule in time works in print for a whole history. For voxels that are there at each moment nobody has shown it."
**New B3:** "Einstein's law goes in there. That holds for the whole history. One instant of it is frayed, with three directions by its room and about one and a half for whatever wanders in it."
"Finds about one and a half" in the old A3 isn't clear to a reader. One and a half of what?

### 3. D5, Energy, A5, B6: for THROWN threads the 30,000 J holds only at equal corners (90 percent)
run/C's threads weren't thrown at the author's settings. They're rings cooled down until each voxel had 14 neighbors. run/G has one thrown net, without its setting. So I threw some with the author's program and used my own noise program:

| Setting (well 0.005) | voxels | corners a voxel, foam then threads | noise a corner, foam then threads | set free in all, a voxel |
|---|---|---|---|---|
| g 0.3, b 0, kc 1.9 (3 foams, 2 threads) | 432 | 6.29, 5.96 | 1.179, 1.172 | 219,000 J (5.9 percent) |
| g 0.3, b 0, kc 0 (threads: 1 seed; the foam's noise a corner is taken from kc 1.9) | 432 | 6.50, 6.24 | 1.179, 1.170 | 183,000 J (4.8 percent) |
| g 0.1, b 0.1, kc 0 (1 seed each) | 432 | 6.45, 6.22 | 1.177, 1.174 | 147,000 J (3.9 percent) |
| g 1, b 0, kc 0 (`rerun/k8_g1_20000` and `_400000`) | 1,024 | 6.24, 6.09 | 1.180, 1.170 | 121,000 J (3.3 percent) |

- Against Kelvin's foam at equal corners the threads store 24,000 to 37,000 J less. So "some 30,000 J" is right there.
- But the foam that swaps sits above six corners, and the soft well lets them slip when it turns into threads. That's four to seven times as much. "Next to nothing" and "hardly at all" are too strong.

**New D5:** "*But* the threads that your dice run out into keep about six corners. At equal corners the pull is then some 30,000 J a voxel, less than one percent. In your runs the soft well lets some corners slip as well, and in all 120,000 to 220,000 J would come free, 3 to 6 percent."
**New Energy, "Out":** "1.75 to 1.79 million J a voxel if the corners went from six to three, 120,000 to 220,000 for the threads of your dice."
**New A5, third and fourth sentence:** "The threads that our dice ran into keep about six corners, and there some 200,000 J at most would come free. Whatever keeps the layout has to deal with both, and nobody has shown what does."
**New B6, last sentence:** "Threads like those of our dice, with about six corners, would free some 200,000 J at most."

### 4. Missing: "at most 0.34 percent off" is the one-sigma edge (95 percent)
`numbers.py` takes 0.0023 + 0.0011. That's one sigma. Reader D has 0.45 to 0.50 percent at two sigma, and up to 1.9 percent without DESI. The draft doesn't pass that on. The other paper that `result.md` cites there, 2609.22470, doesn't say that space is flat. Its abstract gives +0.22, +0.33 and +0.26 (± about 0.12) and says it mildly favors an open universe. "Radius over 2e27 m", the 117 digits and "a few parts in a thousand" stand.
**Add to D6:** "*"At most 0.34 percent off"* is the one-sigma edge. At two sigma it's 0.45, and without DESI up to 1.9. The other paper cited there (2609.22470) leans towards open space. "A few parts in a thousand" can stay."

### 5. "In short", A2 and B2 lose a condition of D1: which threads? (90 percent)
Draft: "beyond some strength the foam may be what the voxels prefer". D1 says itself that a foam wrapped long and thin costs the same to the last digit. run/B: the price prefers "not branching", never "three long directions" over "one long direction".
**New, "In short":** "A price on crooked walls is the better candidate, because beyond some strength the foam may win over threads that branch. One long wrapped thread still costs the same (D1)."
**New A2, third and fourth sentence:** "If crooked walls cost enough, the foam may win over such threads. Nobody has shown that." In B2 the same: "and from some price on the foam may win over such threads."

### 6. D2: the draft's own runs don't say their setting, which is what D3 asks of the author (99 percent)
`mine/life.sh` has kc = 0 throughout. The author's lifetimes with the wish alone have kc = 1.9. I ran g = 0.7 with 1.9: 157,500, 342,700 and two over 400,000 on 128 voxels (the first is the author's number exactly), 35,600 to 49,700 on 432 (four throws), 66,700 and 64,200 on 1,024 (two throws). So the finding holds, but the author can't get "55,000 to 256,000".
**New:** "*Wish alone, g = 0.7, with your program and kc = 0:*", and at the end "With your kc = 1.9 the picture is the same."

### 7. Fairness: the author says it (85 percent)
- "In short" and D1 read as if the author had claimed that the wish holds for good. `result.md` says "THAT IT HOLDS FOR GOOD ISN'T SHOWN" and "WHICH STATE WINS IN THE VERY LONG RUN ISN'T SETTLED". **Add after "The third is weaker than it reads.":** "You say yourself that it isn't shown for good."
- D6: `result.md` says of the 117 digits "That's no new mystery". **Add:** "(you say yourself that it's no new mystery)".
- D8: `result.md` already has "at the end of a line of jumps may have a dimension near 3 (hep-lat/9802021, preliminary)". The draft gives this as news. **Add after "still preliminary":** "(you have this from hep-lat/9802021)".
- D8, flashes: the reason in `cells-line14.tsv` already says "scattered over a space that's given". **New:** "Yours can stay. For flashes your own reason already says why it's "put in"." The line on flashes under "Also" in the page texts can go.

### 8. D8 and question 7 don't agree (85 percent)
- Question 7: "near relatives, two of them in the papers that you cite". D8 names one, hep-lat/9712011. The second seems to be 1210.3372 (a remark that 12 neighbors would go with three directions, by reader E). **New, question 7:** "but near relatives, one of them in a paper that you cite (D8)."
- "That fits D1": reader E warns against just this step. **New:** "That fits D1. But sheets have six on average whatever they want, so it doesn't carry over by itself."
- "On the last nobody has shown anything": too strong. For smooth space inflation gives a reason why it's small (reader D). **New:** "On the last no kind has flat as a result."

### 9. Small ones
- D6, "Two of your wishes pull against each other": right on paper, without effect. At g = 0.1, b = 0.3 (432 voxels, 2 seeds) I get 14.51 and 14.49 neighbors with 5.1043, and 14.51 and 14.51 with 5.142857. `result.md` gives no reason for 14 but the start, and soft spot 4 says that it isn't derived. **New:** "*Two of your wishes aim a little apart:* 14 neighbors go with 5.143 sides, and the price on crooked walls wants 5.1043, that's 13.4 neighbors. On the nets we saw no effect."
- Question 6, "Right": the row says "for the history as a whole". **New:** "(6) Right for the history as a whole, and right that it's shown with two directions of space only (D7)."
- "Matter counts with a minus sign": reader C has it for matter of the electron's kind only. **New:** "Matter like electrons counts with a minus sign."
- "the one-block capacitor" isn't a name that the author uses. **New:** "with a capacitor that goes with the sides ("blocks" in your output)". "Within a tenth" is right for nets of 50 voxels and more.
- Page texts, "Also": four more places say that step 8 isn't checked. First tab: "waits for its check" twice (the newest step, and the eighth step). Framings: "not checked; Claude's own pick" in the opening of the last part, "The independent check has read all of it but step 8", and "The independent check is asked" in 94.
- "No net ever came back": reader B's tempering at g = 0.05 saw 4 and 5 changes of state in two runs, and the report doesn't say which way. **Safer:** "no net came back while its settings stayed the same".

## What nobody looked at (for "What we did not do")
- "If the layout let go somewhere, a region of space would turn into threads and grow. We'd not be here to see it." Nobody measured a front.
- The two papers behind the mark for readings (1901.09870, 1506.07588), and 1604.02745 with 4.1 ± 0.3 (one reader had it from memory).
- Soft spot 9, the clash with "no state of its own".
- The rule against pinches: one run for each size, by reader G.
- The ball at 5,488 voxels. The other programs stopped at 2,000.
- "The same long number as dark energy's level": I did it by hand, and it's right. 1.1e-114 against 1.8e-117 is a factor of 600, as 3 x 0.69 / 0.0034 asks.
**Add:** "We didn't look at the papers behind readings, at what happens when a region lets go, or at soft spot 9."

## What I tried to break and couldn't
- D5: 593,000 J a corner, 3.56 million a voxel, 646,000 J, 1.75 to 1.79 million, 150,000 / 100,000 / 300,000 J, "one voxel of 136 neighbors", the count of beats. All match run/C, run/G and `noise_out.txt`. My own program gives 1.1817, 1.1786 and 1.2866 as well.
- "Nearly all of it sits in the shortest waves": waves longer than four voxels carry 0.7 percent (by hand).
- D6: 5.142857 and 14, "between 4.5 and 6" (ends not included), 118 digits. "Directions by count" can't tell flat from curved.
- D7: 3.98 ± 0.10, 4.02, 2.85 to 3.00, "conjecture".
- D8: hep-lat/9712011 does have the logarithm of the corners at each voxel, and `result.md` does cite it for the ball. "Approximately three" and "still preliminary" are in hep-lat/9710017. hep-th/9601069 finds no flattening at any finite coupling, exactly solved. cond-mat/0311073 has the sum of (q - 6)², freezes with 13 percent defects and sees no phase transition. (The two 1997 papers put the end of the line at different places, 2 to 4 and 0.65 to 0.80.)
- Marks: five of eight the same, 60 percent and "open" next for ours, "nobody" in both.
- The ball by three programs: 2.62 to 2.65 at 432 voxels in A, C and the author's.
- Quotations: each one that's meant word for word stands in its source. The only faults are the two cuts named above (points 2 and 7). All "now" texts match the page.
- "Seen before": five of six readers report the accident, F doesn't.
- C3 and A9 can go out as they are. "What stands" is fair. It could add that the count of 3.1 to 3.4 while the foam is laid out comes from four programs.

## Limits
Threads: one to three seeds a setting, 432 and 1,024 voxels. The joules in point 3 are single nets times averaged corner counts. I didn't open cond-mat/0008039, hep-th/9208032 or 1307.5469. D1 to D4 only where "In short" leans on them.
