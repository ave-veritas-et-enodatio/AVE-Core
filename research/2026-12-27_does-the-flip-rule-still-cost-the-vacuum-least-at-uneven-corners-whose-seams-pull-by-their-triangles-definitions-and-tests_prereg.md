# Does the flip rule still cost the vacuum least at uneven corners, whose seams pull by their triangles? Definitions and tests

**Date:** 2026-12-27, 08:55Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine,* written before any level on an uneven foam with these pulls was worked. Paper sums only: algebra at one corner, linear algebra on small boxes of voxels at rest. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* which way of counting trades the vacuum picks, and whether an electron stays light in it. *Where:* the rule is a matter of one corner, the vacuum's choice one of the bulk. *How fast:* levels at rest. *How strong:* a light electron in full, a dear one by hand. *Depends on the net:* that is the question.
**Inputs.** Planck's constant; light's speed; for joules a voxel distance of $3.5\times10^{-29}$ m, the widest that measurements leave. *Working assumption (Grant, 2026-12-25): no voxel has a state of its own.*

## 1. What is asked

*Grant's* flip rule at a foam's corner is exclusion, and the vacuum picks it by lowest energy (sections 9CX, 9CY, 9MC). All of that was worked at corners whose four seams pull alike. A foam without order has none such. Test 7 of the plan (section 9QB) has since found what an electron asks of an uneven corner: each seam has to pull by the triangle that it pierces, or a fast electron is thrown off. It also says that with clicks about a corner's own crooked seams only 54 of 100 corners keep the minus.

**Question 157q: on an uneven foam, with the pulls that let an electron run free, does the flip rule still cost the vacuum least? Do the ports still settle at right angles among each other, or do they follow the crooked seams?**

*My own step on question 154, not Grant's pick and not the coordinator's, who can both redirect it.* It goes on from *Grant's* words of 26 December, 17:26Z ("our walls meet at junctions, and they are the ports right? Maybe it's a rule around which ports can line up/meet and if it flips one they all flip or something?") and of 27 December, 04:36Z ("it's just a port condition that has to be able to losslessly propagate").

## 2. Words, defined

- **Seam, corner, triangle, room:** as in section 9QB. A seam's triangle is the one between the middles of its three voxels, a corner's room the block between its four middles.
- **Pull** $g_e$ of a seam: the strength with which a pair is made on it, half the triangle's area over the root of the two corners' rooms, in units of an even foam's pair (Kelvin's, with voxels of the same room; 1,769 J). It points along the seam, $\mathbf n_e$ out of the corner.
- **Step** $t_e$ of a seam: how strongly an end is handed on without turning. Nobody knows the law, so two are tried. **Tie by area:** $t_e=0.75\,g_e$. **Tie by area over length:** $t_e=0.75\,g_e$ on Kelvin's foam and else larger as the seam is shorter, the law of sections 9UB and 9QB.
- **Light:** an end at a corner costs what its steps give back in the longest wave, $x_i=\sum_e t_e\sqrt{V_j/V_i}$, so that this wave costs nothing. **Dear:** twice that.
- **Ways to count,** three signs $(abc)$: two ends at two corners, two of one charge at one corner, electron and positron at one corner. The flip rule is $(---)$, the rivals are $(--+)$, $(+--)$ and $(+-+)$. **Alike:** positrons step with the electron's sign. **Other:** with the other one.
- **Foams:** *evened,* middles moved three times to the middle of their voxels; *as they fell,* thrown at random, no two nearer than 0.8 of the mean spacing; *skewed Kelvin foams,* one voxel that repeats on a lattice stretched and sheared by lot, still 6 corners, 12 seams and 7 walls a voxel.

## 3. By hand, before the runs: a dear electron at one uneven corner

Put $\mathbf P=\sum_e g_et_e\mathbf n_e$, $R=\sum_e g_e^2t_e^2$ and $Q=\sum_{e<f}g_e^2g_f^2$ for a corner's four seams. In the fourth order, for a price $x$ that is alike everywhere, the ways lie above the flip rule with positrons alike by this much, times $x^3$ and for each corner:

| | positrons alike | positrons other |
|---|---|---|
| $(---)$ | 0 | $R-2P^2$ |
| $(--+)$ | $2Q-P^2$ | $2Q+R-P^2$ |
| $(+--)$ | $3Q+R-P^2$ | $3Q-P^2$ |
| $(+-+)$ | $Q+R-2P^2$ | $Q$ |

*Where it comes from.* Each two seams lose their share of $Q$ as in section 9CX. A pair and a step on two different seams bring the terms with $R-P^2$. A pair and a step that end with electron and positron at one and the same corner add up to $2\mathbf P$ or cancel; at an even corner $\mathbf P=0$, so nobody saw them. With seams alike it is the table of section 9CX ($Q=6$, $R=4t^2$, $P=0$).

**So an uneven corner is safe if two things hold:** (A) $2P^2<R$, or positrons would rather step with the other sign; (B) $P^2<2Q$, or the rival $(--+)$ lies lower.

- *Tie by area:* $\mathbf P=0.75\sum g_e^2\mathbf n_e$. With pulls that cancel, $\sum g_e\mathbf n_e=0$, no seam can pull harder than the three others together, and even there $2P^2$ is 72 against 84 for $R$ (over $0.75^2$), and $P^2$ is 20 against 60 for $2Q$. Safe at every corner.
- *Tie by area over length:* a seam much shorter than its neighbors has a large step, and then $P^2$ is about its own $g^2t^2$. (A) goes wrong once that one seam outweighs the others, (B) once its step is some 2.5 times its pull or more. *Short seams are where two voxels are about to swap neighbors.*

**One seam by itself** always favors the other sign for positrons, by $2\big[\sqrt{(x-t)^2+g^2}+\sqrt{(x+t)^2+g^2}-2\sqrt{x^2+g^2}\big]$ (*by hand; seen by numbers before the lines*). On that seam alone the flip rule with the other sign lies below every rival, at $x=t=0.75$ by 0.32 pairs. *So exclusion itself is not what a short seam puts at risk. What it puts at risk is that positrons step like electrons, and with it the light electron, whose longest wave asks for that.*

**Ports.** Each two ports of a corner lose with the square of their overlap, whatever the strengths, and four ports can have no overlap at all at once: right angles on the two states of half a unit. So right angles are lowest at every corner for a dear electron, however crooked its seams. At a third of a turn about two seams that stand at the angle $\theta$ the overlap is $\frac14(1+3\cos\theta)$, nought at 109.47 degrees only.

*Known beforehand, too:* on the two even endless nets the lead of the flip rule, summed over pieces up to so many seams, swings: 0.303, 0.095, 0.227, 0.180 pairs for two to five seams against $(+-+)$ on Kelvin's foam at price 3. The mean of the sums up to two and up to three seams is 0.199, that of the last two 0.203. For the ways $(--+)$ and $(+--)$ the same two means are 0.248 and 0.216, and 0.323 and 0.310. I call the first of these means the **half-way sum**.

## 4. The lines

*One corner*

- **Q2477.** The table of section 3 holds at corners drawn by lot, with any four pulls that cancel and any steps, to 1e-9.
- **Q2478.** Read off the corners of uneven foams: with the tie by area (A) and (B) hold at every corner. With the tie by area over length (A) fails at 15 to 60 of 100 corners and (B) at 1 to 20.

*The flip rule by itself, exact, whole foams*

- **Q2479.** With all ring signs as the longest wave wants them the flip rule lies lowest: turning over the sign of any one seam raises the level, on every foam, with either tie, for a light electron.
- **Q2480.** Turning over the positron's sign at one seam raises the level at every seam with the tie by area. With the tie by area over length it lowers it at 5 to 40 of 100 seams, and at least nine of ten of these are shorter than the mean.

*Against the rivals*

- **Q2481, it decides.** Light electron, two evened foams and two as they fell, either tie: the flip rule with positrons alike lies below each of $(--+)$ and $(+-+)$, each with its better sign for positrons, by at least 0.05 pairs a corner in the half-way sum.
- **Q2482.** Dear electron, the same foams and ties, sums up to three seams: below both by at least 0.01 pairs.
- **Q2483, it decides.** Three skewed Kelvin foams, one voxel closed on itself, in full, light electron, either tie: the flip rule with positrons alike, at its best ring signs, lies below $(--+)$ and $(+-+)$ at every set of ring signs tried.

*Ports that can give way*

- **Q2484, it decides.** Very many kinds of particle, the same four foams, either tie: ports that start with nearly no turn end at right angles at every corner, and the level is that of the flip rule to 1e-4.
- **Q2485.** Held at a third of a turn about a corner's own crooked seams, the vacuum lies 5 to 120 J a corner and kind above that.

*Energy*

- **Q2486.** In: nothing. The turning of the ports from no turn to right angles gives off some 0.6 to 1.4 pairs a corner and kind on these foams, all out as heat or work, and nobody is known who takes it; from crooked thirds to right angles 5 to 120 J.

## 5. How each is worked

`corners/co_uneven.py`. Foams from test 7's own `handoff/ho_net.py`, boxes of 12 to 16 voxels that repeat. The flip rule by free ends, exactly. Rivals by all connected pieces of up to three seams at every corner, each in full, prices as in the whole foam, each closed ring of three at its better sign for each way. Skewed Kelvin foams in full, 2.7 million states, for the rivals at the ring signs that lie lowest on the even one and at others next to them; the flip rule at all of them. Ports as in section 9MB, with uneven pulls and prices.

## 6. What could fail, and how it is decided

- *Could hardly fail:* Q2477, the tie by area in Q2478, Q2486's first clause. They can still show a slip of mine.
- **The flip rule stands on an uneven foam if Q2481, Q2483 and Q2484 hold,** for a tie by which they do. If a line holds with one tie and not with the other, that is a condition on the tie, and I say so.
- **If Q2481 or Q2483 misses,** exclusion by lowest energy is an affair of even corners, and the four sections it rests on need a remark in their first lines.
- **If Q2479 or Q2480 misses,** the vacuum that costs least is not the one in which an electron is light. Exclusion is untouched then, and the light electron asks for one more thing to be put in.
- *What it can not show:* that there are voxels; what makes a seam pull by its triangle; what the tie is; a foam that moves; what happens at the very moment of a swap, when a seam's length is nought; many kinds of particle against the rivals.
