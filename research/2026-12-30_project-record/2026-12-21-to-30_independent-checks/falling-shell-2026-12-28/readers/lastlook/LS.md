# LS: last look at the note on the falling shell (out/CHECK.md)

By one Claude, no person. Read in full: the note, draft1.md, K1, K2, A1, B1, B2, P1, the blind sheets, proof_check.py, check-taken/. In part: result.md (all lines on the shell, N2, N3, the files), the first list's CHECK.md (N2, N3), the page (lines 90 and 91). Web: 3 fetches of 2508.03106, again only through a page reader. Own programs in run3/LS_work: ls_nums.py, ls_proof.py, ls_formula_match.py, ls_floor.py, ls_text.py, and K1's three programs run again. Percent = how sure I am.

## Verdict
The main claim stands. I did the proof by hand and tried to break it, and couldn't. All the counts in rows 1 to 3 agree with their files. Five sentences must change (M1 to M5), eight should (S1 to S8). None touches the theorem.

## Must change

**M1. "At an extra weight as small as the data still allow (0.012) it's 0.944 to 0.950."** The condition is turned round. As written, the data forbid anything smaller than 0.012. In fact 0.012 is three times 0.004 +- 0.0013 (result.md, N1), the middle of a hint near 3 sigma, and result.md says "A HINT, NO FINDING". Zero isn't ruled out. The words came from K1. K2 had it right ("the size that the newest reading on the growth of space hints at"). 97 percent.
Same place: "For one start and four free choices ... between 0.7 and 2.5" lost K2's "three extra weights". The span comes mostly from c_theta itself: 0.91 to 1.02 at 0.3, 0.77 to 2.46 at 5, 0.66 to 0.95 at -1. 98 percent. And the four choices are only four: with other multiples (10 and -3) I get 0.938 to 0.951 at 0.012, and 0.535 at -1. So the numbers aren't limits.
> For one start and four free choices the time left came out between 0.7 and 2.5 Gm/c³ (c_theta −1, 0.3 and 5), and at −1 the shell could fly out again. At the size that the newest data hint at (0.012) it's 0.944 to 0.950.

(45 words for 44.)

**M2. "In short" contradicts itself.** "With pace 1 inside the shell, as in your sums, the slices don't stop." Three sentences later: "the trouble then sits behind the place where the slices stop." Both can be meant rightly (inside clocks, far clocks), but the reader gets "don't stop" and "where they stop" in one paragraph. 92 percent.
> As you write, the trouble then sits behind the last slice that reaches out. So it's hidden, and not cured.

(20 words for 20.)

**M3. Row 7: "We found no sentence on how space or pace goes on far away (80 to 85 percent sure that there's none)."** Our own P1 has such a sentence, twice the same: "we do not know the asymptotic structure of the solution, even prior to the collapse". K2 (M5) asked for it, and it was left out. My fetch gave the same words in Section 6, and a second place: "the asymptotic structure can only be determined after solving for the metric". So the paper says openly that it doesn't know, and the note makes it look like an oversight. On the pace far away I found nothing, either. 93 percent.
> They "do not know the asymptotic structure of the solution", and we found nothing on the pace far away (85 percent sure).

(22 words for 21.)
Also in row 7: "By point 1 the outside has by then shrunk to a sliver ... with no room for a second shell" lost its 82 percent (A1, K2). The sum itself is safe. What's unsure is if their setup is the one we read. Add "(82 percent sure that this is their setup)", if there's room.

**M4. "What stays open" lost two conditions and one result.**
- The theorem and all runs are for the law without a tie between the paces of neighbors. The note never says so. "Simplest form" stands only in the page text. The author's own law carries that tie as one of its two numbers (N2 (a): 1e-7 or 3e-9). K2 asked for this under "small", B1 has it as assumption 6. With a tie the rules on a slice change, so the proof doesn't cover it. 93 percent.
- "would settle it" doesn't say to what. K1 wrote "down to the point". I ran his program again: with that rule the shell goes on to R = 0.02 m at c_theta = -1, 0, 0.012, 0.3 and 2 (own time 0.666, 0.946, 0.949, 1.013, 1.312). At 5 it stops at 0.027 without an answer. So behind the edge the point comes back, and with it the paper's trouble (that last step is my own reasoning, 80 percent).
- "So it's a milder hole than the paper's" gives one side. K1 had both: this one opens earlier, on a smooth slice, but only for whoever falls in. And "hole" means a black hole everywhere else in the note. 88 percent.
> One more rule, a finite pace along the tube, would settle it: on to the point (88 percent sure). So this gap opens earlier than the paper's, but only for whoever falls in. *Also open:* a tie between neighbors' paces (zero here), other shapes and matter, a closed world that shrinks again.

(52 words for 42. The ten are the lost conditions. I have no shorter one that keeps them.)

**M5. The page text.** True in its parts, but:
- "In a universe much larger than the shell, a round shell of dust stays wider than a quarter of the black hole ..." has lost "as seen from far away". Taken by itself it's false: whoever falls with the shell sees it get smaller. 85 percent.
- "So nobody far away ever meets that trouble. Somebody falling with the shell would: ..." makes two troubles into one. "That trouble" on the page is what comes after the point. What the faller meets first is a smooth last slice, before the point. 85 percent.
- It's 102 words in place of 24. This one has 97 and keeps every condition:
> In the simplest form of this law it never does, as seen from far away: a round shell of dust stays wider than a quarter of the black hole that its weight would make, if the universe is much larger than the shell (proved by hand by another Claude, checked by no person). Seen from far away it flies apart, or it slows down for good (computer runs). Somebody falling with it gets past that after a finite time on their own watch, and from there the law needs one more rule to say what comes next.

It follows well on "It leaves open if a shell ever gets that far." The old sentence is quoted word for word, its stamp included.

## Should change

**S1. Row 1, "Three of us got there by three different proofs."** Two kinds, not three. A1's step is B - A = e(e - 2s) >= 0 with e = m cosh(x)/R. Ours is p(p - 2 root(1+Q)) >= 0 with p = m cosh(x)/R. That's the same line. Only B1's is another road. K2, who gave the wording, says himself that the two are "close kin". 90 percent. (proof_check.py holds the claim and a number test, no written proof.)
> Three of us got there, by two kinds of proof.

**S2. Row 1, the proof lacks the step that makes it one,** and "space shrinks right outside the shell" can be read as shrinking in time (K2 said so). 90 percent.
> If p ≥ 2√(1+Q), r falls going out from the shell, and for s ≤ 1 the third term is never under the fourth. So r'² ≥ 1 down to r = 0.

(33 words for 28.)

**S3. Row 1, "the surface of a nearly closed ball can still shrink to nothing".** B1's sum is for one slice. Nobody followed such a ball in time. "Can still shrink" says that it happens. 88 percent.
> but a nearly closed ball can have as small a surface as you like

**S4. Row 1, "even swelling".** In an open, saddle-shaped universe the law doesn't give it, it's asked for on top. The first list says so (N3), and so does result.md (N3). My fetch gives the paper's own words: "We therefore take the viewpoint that the theory is viable only when K is restricted to be constant on each slice." The note calls the far pace "a condition put in" but not this one. 88 percent.
> an empty inside and even swelling (asked for on top here, N3)

**S5. Row 6: M isn't explained, the formula gives 0/0 at m = M, and "without the extra weight" is narrower than what we have.** With M the hole's weight at the end, the formula fits all 40 followed runs, c_theta from -1 to 5, to 7 parts in 10 million (own sum). A1 found the same within 0.1 percent for every c_theta tried. Also "every shell lighter than 2M ends" takes in the ones that fly apart. 97 percent.
> there's a formula for where every shell that gets stuck ends (M = the hole's last weight, m < 2M, all 40 runs, with the extra weight, too): ... It gives 1.30 for a very light shell, 23/16 as m nears M, 1.77 as m nears 2M.

**S6. Energy, "in our youngest runs".** Wrong runs. The largest drifts (5.5, 25 and 48 percent at 0.3, -1 and 5) are all from the start at age 10, radius 8. The youngest, age 5, gives 2.0, 7.4 and 26. 98 percent.
> by up to 6 percent at c_theta = 0.3 and by up to half at 5, in our runs.

**S7. "For your files" can't be acted on as it stands.** `readers/A1.md` isn't in out/ (K2 said so, too), so it has to be sent along. "Where they differ from this note, this note is newer" leaves the author to find where. I compared them, and it's two places. 90 percent.
> Two changes there: "whatever the extra weight over −2", and "by clocks inside the slices don't pile up".

**S8. Row 3, "because the first test comes late".** Two causes: two of the four wait because the script only tests at R < 4M, two because the first test comes after the first step (A1, and K1 asked for it). The author needs both to mend the script. 95 percent.
> because the first test comes after a step, or waits for R < 4M

## The proof, by hand (99 percent)
Units G = c = 1. W = root(1+Q), Q = (R/a)², u = m/R, p = u cosh x, so p >= u > 0. Just outside the shell r' = W - p.
1. B = p² - u² >= 0 and A = 2pW - u². The line is r'² = 1 + Q s² + B/s⁴ - A/s. At s = 1 it gives 1 + Q + p² - 2pW = (W - p)², as it must. I got the whole line again from the two rules (difference zero).
2. Let p >= 2W. Then r' = W - p <= -W < 0: r falls going out from the shell.
3. B - A = p² - 2pW = p(p - 2W) >= 0.
4. For 0 < s <= 1: 1/s⁴ >= 1/s and B >= 0, so B/s⁴ >= B/s >= A/s.
5. So r'² >= 1 + Q s² >= 1 for all s from 1 down to 0. r' can't get to zero, so it can't change its sign, and r gets to 0 within a length of R at most.
6. A second shell further out, of weight over zero, makes r' still smaller. To end in a second empty ball it would need r' = -root(1 + Q s²) behind it, so r'² < 1 + Q s² before it, against step 5. So no second shell of any weight closes it.
7. Turned round: a slice that reaches out has p < 2W. With m/R <= p that gives m/R < 2 root(1 + (R/a)²), so R root(1 + (R/a)²) > m/2, which is Gm/2c². In words: a quarter of 2Gm/c² when a is much larger than R.
8. For R toward 0 the left side goes to 0. So for m > 0 and a finite swelling R can't be 0. The extra weight sits only in 1/a² = (1 + c_theta/2)K²/9, which is over zero for c_theta over -2.
"Never a point ... for any extra weight over −2" is right, for a slice that reaches far away, dust (or anything whose energy is at least its momentum), even swelling, an empty inside and no tie. 300,000 random states with p >= 2W: the line never falls under 1 + Q s².

## The other sums
- FLOOR: R² = a²(root(1 + m²/a²) - 1)/2. For a far under m it's root(a m/2). At a = 0.01 m: 0.0704 against 0.0707. At a = m: 0.455 against 0.707, so "about" is good only for a very young one, as the note says. It rises with a. RIGHT.
- ROW 6: q = 0: 1.2990. q to 1: 23/16. q = 4: 1.7691. It's an exact root of B2's end equation. RIGHT.
- 856 + 442 + 522 = 1,820. 855 + 525 = 1,380, and 858 + 522 = 1,380 by good and bad starts. 418 + 29 + 75 = 522, and no start is in both the 418 and the 29. Counted from A1's files. RIGHT. (Of the 856, 854 ended when the pace could no longer be solved and 2 ran out of steps. The note's last paragraph covers that.)
- Some 210,000: 2,348 + 3,817 + 204,538 = 210,703. 1,086 = 475 + 611. 3,300: 2,029 + 1,298 = 3,327. RIGHT.
- 40 runs: 0.968 to 1.943 in m, 1.370 to 1.663 in M. RIGHT.
- "They've run on without end by then" (clocks far away, pace 1 inside): RIGHT, 96 percent. Run again: pace far away times time left settles in all six runs. By hand: near a neck that's about to open into a tube the sum over the neck goes as 1 over the opening, and the opening closes at a steady rate, so the pace goes as 1 over the time left, and the sum of that has no end.
- The three outputs in rerun/ are byte for byte the author's.

## Quotations
Compared by program. Word for word: "NONE gets to a point", "the slices always pile up first", "no slice reaches far away from the start", "piles up", "1.31 to 2.0 GM/c^2", "in their own model", the page's sentence, and the three bits of the paper against P1. "By hand ...: 23/16 = 1.4375" is right with its gap. "speaks against the law" is the author's heading, there in capitals. No em dashes, no arrows, US spelling.

## Was every correction of K1 and K2 taken over?
K1:
- Size of the saddle, "over −2", floor for young ages, counts of tests, clouds, stacks: YES.
- Closed world and cosmological constant: in part (second shell and shrinking yes, the constant not). Can stay out.
- "Pile up" right by far clocks: YES, in "In short" and in row 2.
- 0.8 to 0.7, "nothing does", the added rule: YES, but with the three faults in M1 and M4.
- "Never stuck for good": YES. Energy: YES, but see S6. Row 4, digits: dropped, fine. Row 6, "ends": YES. Row 7, two ways named: YES. Row 3, two causes: NO (S8).
K2:
- M1 page condition: YES, but see M5 above. M2, M3 (but for "three extra weights"), M4: YES.
- M5 paper: IN PART. The boundary sentence and the two options are in, "do not know the asymptotic structure" is out (M3 above), the 82 and 70 percent are out.
- M6 fairness to the author: YES. The words "as seen by slices that reach far away" aren't quoted in row 6, but "In short" carries the sense.
- M7 heading and N2 line: YES. "Einstein's law has a gap, too, but only at the point itself": NO. It would be fair, but it can stay out if M4 is taken.
- M8: YES, but for the endless density at the center (small) and S3. M9, M10: YES. M11: YES, but see S6. M12: YES, but see S1.
- Small ones not taken: the tie between paces (now M4), M explained and 0/0 at m = M (now S5), "shrinks right outside" (now S2), 92 percent on "two different histories".

## Where the note holds
- The theorem, its line, its floor, and the step to "a quarter".
- Row 2 as a whole, row 3's numbers, rows 4 and 5.
- The tone toward the author is fair: it says first that the author is right, takes back our own point, and names what the author found and we had missed. The first list's N2 indeed has only "leave open if finer terms mend it".
- "What we did not do" is honest about the leading question on the first sheet and the pace given on the second. Both agree with the sheets and the file times (09:42:54 before 09:43:19).

## Not checked
The paper itself (page reader only). A1's far-pace program and B2's surveys: I counted their outputs, I didn't run them again. Nothing under /mnt/project-files was opened, so I don't know if readers/A1.md is already there.
