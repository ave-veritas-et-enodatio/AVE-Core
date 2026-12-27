# The flip rule still costs the vacuum least on an uneven foam, by as much as on an even one, if a very short seam is not much stronger than its triangle asks. And a corner's four ports end at right angles to each other however crooked its seams are

**Date:** 2026-12-27, 11:26Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level. *The part worked by hand has been worked again by another Claude, with a script of its own (told 11:45Z): it holds, with one term missing in section 5, now put in. ***All of it was checked blind on 27 December, 21:00Z, by a third Claude (thread "Audit branch results independently"), by no person: the main result holds, eight points, all taken over; what they change is marked, and section 13 lists them.*** Paper only: algebra at one corner, and linear algebra on small boxes of voxels at rest. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

Test note: `research/2026-12-27_does-the-flip-rule-still-cost-the-vacuum-least-at-uneven-corners-whose-seams-pull-by-their-triangles-definitions-and-tests_prereg.md`, lines Q2477 to Q2486, fixed at 08:55Z (`a1225c92`), before any level on an uneven foam with these pulls was worked.

**Tags.** *Kind:* which way of counting trades the vacuum picks where corners are crooked, and whether an electron stays light there. *Where:* the rule is a matter of one corner, the vacuum's choice one of the bulk. *How fast:* levels at rest. *How strong:* a dear electron by hand, a light one in full. *Depends on the net:* that is the question. Four foams without order, three stretched Kelvin foams.
**Inputs, named as Grant's ruling asks.** Planck's constant; light's speed; for joules a voxel distance of $3.5\times10^{-29}$ m. *Section 9QD has since found that voxels which stand still can be $3.7\times10^{-31}$ m wide at most. There every number of joules here is 95 times as large (*96 until the check*); what is higher or lower stays as it is.* *Working assumption (Grant, 2026-12-25): no voxel has a state of its own.* All else that is put in stands in section 8.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*: worked on paper. *Added after*: not among the fixed lines.
**Unit.** One *pair* on an even foam of Kelvin's kind, 1,769 J. Levels are for one corner and one kind.

**Where this stands with Grant.** Question 157q, my own step on question 154 (what in a voxel keeps two electrons from sharing a place?), not Grant's pick and not the coordinator's, who can both redirect it. It goes on from *Grant's* words of 26 December, 17:26Z: "our walls meet at junctions, and they are the ports right? Maybe it's a rule around which ports can line up/meet and if it flips one they all flip or something?" and of 27 December, 04:36Z: "it's just a port condition that has to be able to losslessly propagate". Everything before was worked at corners whose four seams are alike. A foam without order has none such.

![A crooked corner, how much its ports share before and after, and what the next best rule costs](2026-12-23_spherical-voxel-working-scripts/corners/the_ports_of_a_crooked_corner_end_at_right_angles.png)

*Picture:* left, one corner of a foam as it fell, its four seams drawn as thick as they pull. Middle, how much each two of its ports share, before and after the vacuum has turned them: crosstalk, 1 for ports that do the same, 0 at right angles. Right, how much more the next best rule costs for each corner and kind.

## 1. In short

- **The ports square themselves up.** Left free, with nearly no turn to begin with, the four ports of every corner end at right angles to each other, on all four foams, with either law for the steps: 100 corners in 100, eight runs of eight. The level is the flip rule's own to $10^{-8}$. *The crooked seams don't matter for it* (*put right 11:51Z:* with very many kinds of particle, as here, or if a step goes by the triangle; section 5). Held at a third of a turn about their crooked seams instead, they cost 279 to 482 J more.
- **So the flip rule needs no even corner.** Section 9QB had found that with clicks about a corner's own seams only 54 corners in 100 keep the minus. With ports that give way all of them do.
- **Its lead is as large as on an even foam, if a step goes by the triangle.** The next best way to count costs 325 to 341 J more for each corner and kind, on four foams (285 to 376 J on even nets). Three stretched voxels, worked in full, say 344 to 359.
- **If a step goes by the triangle over the length, the lead is 31 to 139 J.** Short seams are strong then, and that makes every end dearer. The stretched voxel with the shortest seams, in full, keeps 60 J. *So this is a condition on the step, and nobody knows what the step goes by.* At one single seam that passes an electron on four times as strongly as the others, its two corners lose a fifth to six tenths of their lead, at thirteen times half of it to all. ***Milder since the check:*** *that was one voxel closed on itself and sums over pieces. On whole foams no single corner of 858 gains by the wrong third sign, light electron, step over the length. At three of some 90 very short seams the two corners together do, as long as positrons are held alike (section 13).*
- **What a strong seam puts at risk first is the positron's sign.** There the vacuum would rather have positrons step the other way round than electrons. Then the positron alone would weigh. If the turn is the port's own (section 9MB), positrons have no choice and nothing happens. *That is a condition, too.*
- **Four of ten lines hold and six miss as worded.** Of the three that were to decide two hold, and the third holds with one of the two laws. By the rule fixed beforehand the flip rule stands on an uneven foam, with that condition on the step.
- It rests on the same things put in as before: half units with footprints, never two alike at one corner, ports that give way.

## 2. By hand: a dear electron at one uneven corner

Put $\mathbf P=\sum_e g_et_e\mathbf n_e$, $R=\sum_e g_e^2t_e^2$ and $Q=\sum_{e<f}g_e^2g_f^2$ for a corner's four seams, with $g$ the pull, $t$ the step and $\mathbf n$ the direction of each. For a price $x$ that is alike everywhere the ways lie above the flip rule, positrons alike, by this much, over $x^3$:

| | positrons alike | positrons other |
|---|---|---|
| $(---)$, the flip rule | 0 | $R-2P^2$ |
| $(--+)$ | $2Q-P^2$ | $2Q+R-P^2$ |
| $(+--)$ | $3Q+R-P^2$ | $3Q-P^2$ |
| $(+-+)$ | $Q+R-2P^2$ | $Q$ |

*Checked against levels in the fourth order:* twelve sets of pulls, steps and directions drawn by lot, seven ways each, off by $7\times10^{-14}$ at most (Q2477).

**What is new at an uneven corner is $\mathbf P$,** the uneven part of the pulls once each is weighed by its step. At an even corner it is nought. It comes from a pair made on one seam and a step on another that end with electron and positron at the same corner: they add up or cancel, by direction. An uneven corner is safe if (A) $2P^2<R$ and (B) $P^2<2Q$.

How often a corner breaks them, on boxes of a thousand voxels, 6,545 and 6,494 corners (Q2478):

| corners in 100 that break | (A) | (B) |
|---|---|---|
| step by the triangle, evened foam | 3.1 | 0.15 |
| the same, foam as it fell | 2.8 | 0.22 |
| step by the triangle over the length, evened foam | 46 | 37 |
| the same, foam as it fell | 46 | 37 |

*My proof that the first two rows are nought was wrong* (test note, section 3). It took it that a corner's four pulls cancel. The triangles do, to $10^{-15}$. The pulls are taken over the rooms of a seam's two corners, and corners differ in room, so they miss by 6 in 100 of their sum in the middle. *That is no fault:* the longest wave is larger at a roomier corner by just as much. The corners that break (A) have a neighbor with a seventh of their own room, in the middle, and one seam of a quarter of the usual shortest length.

## 3. The flip rule by itself, exact

- **Ring signs** (Q2479, holds). With all ring signs as the longest wave wants them the flip rule lies lowest. The cheapest single seam to turn over costs 0.0105 to 0.081 pairs in all, 19 to 143 J, by foam and law.
- **Positrons** (Q2480, misses). Turning over the positron's sign at one seam gains something at 1 seam of some 156 by the triangle, where I had said none, and at 7 to 9 over the length, all of them shorter than the mean. *Over at all seams that gain, one after the other:* 1 or 2 seams and 0.2 to 1.3 J a corner by the triangle, 7 to 15 seams and 20 to 37 J over the length. Over at *all* seams it costs 0.097 to 0.141 pairs, 171 to 250 J.
- *Why, by hand.* A pair made on a short, strong seam has its electron and its positron sit on both of its corners at once. If both step alike the two ways to make it cancel, since the pull points out of the one corner and into the other. With the other sign they add up.
- **What it would mean** (*added after*). One more electron at rest would still cost nothing. But its energy would go with the square of its wave number, 0.0015, 0.0061 and 0.0235 pairs where it was 0.030, 0.059 and 0.119: it would creep instead of run. And the positron alone would weigh, 0.52 pairs on the foam with 15 such seams and 0.04 on the one with 2. *Nature shows neither, so this vacuum may not win.* In section 9MB the vacuum itself wants the turn to be the port's and not the particle's, and then a positron can't choose. That was a remark there. It is a condition now.

## 4. Against the rivals

**All pieces of up to three seams** (Q2481, Q2482). The half-way sum is the mean of the sums up to two and up to three seams; on Kelvin's even foam it came within 0.01 pairs of the sum run on, against the closest rival. Light electron, pairs above the flip rule:

| foam, law of the step | $(--+)$ alike | $(--+)$ other | $(+-+)$ alike | $(+-+)$ other | the closest, J |
|---|---|---|---|---|---|
| evened 1, triangle | 0.288 | 0.322 | 0.240 | **0.193** | 341 |
| evened 2, triangle | 0.287 | 0.320 | 0.238 | **0.192** | 339 |
| as it fell 1, triangle | 0.280 | 0.308 | 0.230 | **0.184** | 325 |
| as it fell 2, triangle | 0.285 | 0.317 | 0.236 | **0.189** | 333 |
| evened 1, over the length | **0.046** | 0.123 | 0.052 | 0.058 | 81 |
| evened 2, over the length | 0.047 | 0.117 | **0.046** | 0.054 | 81 |
| as it fell 1, over the length | 0.095 | 0.156 | 0.082 | **0.079** | 139 |
| as it fell 2, over the length | **0.018** | 0.100 | 0.023 | 0.046 | 31 |

By the triangle all four are above the 0.05 that the line asked for, over the length one of four is. For a dear electron, up to three seams: 0.031 to 0.034 by the triangle, 0.002 to 0.010 over the length, where the line asked for 0.01. *The third rival, $(+--)$, is not in these sums:* by hand it lies above $(--+)$ at every corner, crooked or not, and in whole voxels it does so in full (below).

**Why it is thinner over the length** (*added after*). An end costs what its steps give back, or it isn't light. Strong short seams make it dear: 5 to 9 pairs in the middle, where it is 3.3 by the triangle and 3 on an even foam. *By hand* every lead falls with the cube of that price. On even nets an end at twice the price left 0.034 and 0.025 pairs of the lead, 60 and 44 J. So most of the loss is a dear electron and nothing that crooked corners do. On these same foams, by a corner's shortest seam:

| shortest seam, in sides of a voxel | corners | by the triangle, $(+-+)$ other | over the length, $(--+)$ alike | over the length, $(+-+)$ alike |
|---|---|---|---|---|
| under 0.02 | 41 | 0.199 | -0.082 | -0.067 |
| 0.02 to 0.05 | 35 | 0.201 | -0.059 | -0.044 |
| 0.05 to 0.1 | 75 | 0.200 | 0.011 | 0.022 |
| 0.1 to 0.2 | 66 | 0.183 | 0.085 | 0.085 |
| 0.2 to 0.3 | 55 | 0.182 | 0.148 | 0.131 |
| over 0.3 | 39 | 0.167 | 0.170 | 0.142 |

*By the triangle no corner of the 311 is below 0.131 against any rival.* Over the length the shortest seams come out below nought. Part of that is the sum's own fault, since a very strong seam takes one of its three places. So I looked at one such seam by itself.

**Two corners with a strong seam between them** (*added after*). The even net of four ports with one seam that passes an end on more strongly, as where two voxels are about to swap neighbors. All pieces of up to three other seams, and the strong one comes along for free. Half-way sums at one of its two corners, pairs above the flip rule. In the last two columns what the flip rule itself would gain (minus) or lose at each of the two corners if positrons stepped the other way round at this one seam, by the same pieces and exact:

| step on that seam | $(--+)$ alike | $(--+)$ other | $(+-+)$ alike | $(+-+)$ other | flip rule, positrons other there, by pieces | the same, exact |
|---|---|---|---|---|---|---|
| 0.75, like all others | 0.236 | 0.257 | 0.186 | **0.151** | -0.003 | +0.032 |
| 3 | 0.156 | 0.212 | 0.132 | **0.122** | -0.047 | +0.026 |
| 10 | 0.087 | 0.194 | **0.075** | 0.114 | -0.111 | -0.021 |
| 30 | 0.056 | 0.190 | **0.046** | 0.114 | -0.149 | -0.055 |
| 100 | 0.042 | 0.187 | **0.034** | 0.115 | -0.167 | -0.072 |

- **Positrons alike everywhere:** up to a step of 3, four times the usual, the lead is still 0.12 or more. At 10 it is 0.075, at 100 some 0.03.
- **Much of what gets lost is in the positron's sign.** The two rivals that come close, $(--+)$ and $(+-+)$ with positrons alike, have a plus for an electron and a positron at one corner, and with it the pair on the strong seam adds up. The flip rule gains the same if its positrons step the other way round at this one seam. Against that the closest rival lies 0.15 to 0.20 higher at any strength, both by pieces.
- **How good are such sums?** *For the flip rule I can ask the exact level, and there they are too rough.* By pieces the other sign pays at once. In truth it costs until the step is some 6, eight times the usual, and at the strongest it gives less than half of what the pieces say. The rest sits in closed rings through that seam, of six seams and more, which the pieces leave out, and a light electron runs far. *So the pieces overstate what a plus on a strong seam gives,* for the flip rule by 0.03 to 0.1 pairs a corner. By how much for the rivals nobody knows. With the flip rule's exact level and the rivals' pieces the closest still lies 0.10 to 0.15 above it at any strength.
- **So I took one whole voxel with one such seam,** the even one closed on itself, one of its twelve seams stronger. All 128 sets of ring signs for every way of counting, as told below; mean over the eight ways to close the voxel, pairs above the flip rule with positrons alike, for each of its six corners:

| step on that seam | $(--+)$ alike | $(--+)$ other | $(+-+)$ alike | $(+-+)$ other | flip rule, positrons other there |
|---|---|---|---|---|---|
| 0.75, like all others | 0.256 | 0.300 | 0.201 | **0.191** | +0.007 |
| 3 | 0.202 | 0.249 | 0.163 | **0.153** | -0.003 |
| 10 | 0.155 | 0.212 | **0.123** | 0.124 | -0.026 |
| 30 | 0.136 | 0.197 | **0.105** | 0.114 | -0.042 |
| 100 | 0.128 | 0.192 | **0.098** | 0.112 | -0.049 |

- *In the voxel the flip rule stays lowest at any strength,* best against best, too, by 0.158 at least. **But this one seam in twelve takes half of the lead of all six corners.** If all that is lost is booked on its own two corners, a step of 3 leaves them 0.08 of their 0.19 and a step of 10 nothing. The pieces had it milder, 0.12 and 0.075. *So four times the usual is about what a corner bears. Beyond that the rest of the foam has to hold it.* ***It does*** (*the check, section 13*): *turned over at one corner of a whole foam the third sign never gains for a light electron.*
- **If positrons may step the other way at that seam,** the closest rival lies 0.15 higher for each of the six corners at any strength, and the seam's own two corners keep 0.02 at least.
- *Is the voxel too dark a picture?* Perhaps. For the flip rule's other sign, the one thing that can be asked of a net without end, it gives 0.146 for each of the two corners at the strongest seam, where the net of four ports has 0.072.

**Three stretched Kelvin voxels in full** (Q2483, decides, holds). One voxel closed on itself, six corners, all 2.7 million states. It has 128 sets of ring signs: sixteen for its walls, and for each of these eight ways to close it on itself. *Every rival had all 128, as the flip rule had.* First a quick look at all of them, with up to four pairs in the voxel (at most 0.0013 too high), then the four lowest in full. Pairs above the flip rule. First number: best against best. Second: the mean over the eight ways to close, each side with the walls it likes best.

| voxel, law of the step | $(--+)$ alike | $(--+)$ other | $(+-+)$ alike | $(+-+)$ other |
|---|---|---|---|---|
| Kelvin's even one | 0.291, 0.256 | 0.421, 0.300 | 0.325, 0.201 | 0.285, **0.191** |
| 1, triangle | 0.295, 0.264 | 0.418, 0.307 | 0.324, 0.208 | 0.274, **0.194** |
| 2, triangle | 0.330, 0.271 | 0.458, 0.315 | 0.367, 0.215 | 0.314, **0.198** |
| 3, triangle | 0.323, 0.275 | 0.465, 0.322 | 0.370, 0.219 | 0.330, **0.203** |
| 1, over the length | 0.193, 0.148 | 0.344, 0.216 | 0.262, 0.132 | 0.202, **0.120** |
| 2, over the length | 0.074, **0.034** | 0.273, 0.140 | 0.185, 0.056 | 0.155, 0.049 |
| 3, over the length | 0.245, 0.200 | 0.409, 0.259 | 0.344, 0.183 | 0.272, **0.146** |

- **The line holds, at every set of ring signs that there is.** The third rival, $(+--)$, never comes closest: by the mean it lies 0.342 to 0.363 higher by the triangle, 0.205, 0.067 and 0.268 over the length (*added after*).
- *Which number to read.* Best against best flatters the flip rule: one way to close such a small box suits it by far the best, and a wide foam has no such thing. The mean is the one that tells about a wide foam. On Kelvin's even foam it is 0.191, where the foam without end has 0.202.
- **By the triangle:** 0.195, 0.198 and 0.203, as on the even foam, and as the sums over pieces have it on foams without order.
- **Over the length:** 0.120, 0.034 and 0.146. The second voxel has the shortest seams of the three, two of 0.033 of a voxel's side, which hand an end on with a step of 12.7. There 60 J are left.
- *The same voxels many times side by side without end, over the length* (*added after*), all pieces of up to four seams, the last two sums. First: $(--+)$ alike 0.117 and 0.134, where the voxel in full has 0.148; $(+-+)$ other 0.102 and 0.116, in full 0.120. Second: -0.012 and 0.020, in full 0.034; 0.034 and 0.055, in full 0.049. Third: $(--+)$ alike 0.135 and 0.205, in full 0.200. *The two ways leave out different things,* the one all longer pieces, the other all that is wider than a voxel, and with the last sum they agree to 0.015.

## 5. Ports that can give way

As in section 9MB, with uneven pulls and prices: very many kinds of particle, one twist for each port, from nearly no turn drawn by lot (Q2484, it decides, holds).

| foam, law of the step | corners | flip rule, exact | ports end at | largest overlap left | from nearly no turn, J given off | held at a third about their own crooked seams, J higher |
|---|---|---|---|---|---|---|
| evened 1, triangle | 79 | -1.57269 | -1.57269 | $4\times10^{-7}$ | 1,697 | 465 |
| evened 2, triangle | 78 | -1.55185 | -1.55185 | $2\times10^{-7}$ | 1,915 | 433 |
| as it fell 1, triangle | 76 | -1.49887 | -1.49887 | $2\times10^{-7}$ | 1,806 | 351 |
| as it fell 2, triangle | 78 | -1.57652 | -1.57652 | $7\times10^{-8}$ | 1,972 | 482 |
| evened 1, over the length | 79 | -0.96430 | -0.96430 | $1\times10^{-7}$ | 1,247 | 339 |
| evened 2, over the length | 78 | -0.95666 | -0.95666 | $3\times10^{-6}$ | 210 | 313 |
| as it fell 1, over the length | 76 | -1.03903 | -1.03903 | $2\times10^{-7}$ | 1,050 | 279 |
| as it fell 2, over the length | 78 | -0.86605 | -0.86605 | $2\times10^{-7}$ | 1,050 | 316 |

- **All corners of all eight runs end at right angles.** *For an electrical engineer:* the four ports are four windings on one core that can turn. Any crosstalk between two of them costs flicker, whatever their strengths, so they turn until there is none.
- *Why, by hand, for a dear electron* (*put right 11:51Z, one term was missing*): two ports that overlap by $s$, on seams at an angle $\theta$ to each other, with pulls $g,g'$ and steps $t,t'$, lose for each of $K$ kinds of particle

$$s^2\Big[(4K-1)\,g^2g'^2-2\,g\,t\,g'\,t'\cos\theta\Big].$$

  I had written only the first part, and that the seams' own directions don't come into it. That is so for very many kinds, as in the table, where the first part outgrows the second. Four ports have room for no overlap at all among four channels. So as long as every bracket is above nought the lowest state has none.
  - *By the triangle* it always is: with $t=\frac34g$ it is never below $1.875\,g^2g'^2$. So right angles win at every corner, whatever its seams do and however few the kinds, *at one price everywhere* (*added after the check:* with each corner's own price two ports of one dear kind would lean at 7 corners of 626 on one foam, at none on two others).
  - *Over the length* it is not. On two foams of 1,000 voxels some two ports would rather share a channel at 20 corners in 100 with one kind of particle, 14 with two, 11 with three, 5 with twelve and 4 with twenty-four. *So the first condition of section 8, that a very short seam stays tame, covers the ports as well.*
  - *Who found it:* another Claude (thread "Document the key vacuum framings"), by operators at one corner with one and two kinds of particle, 20 corners in 100 on a foam of its own. *Tried again by me another way,* with the half unit written out as two states and exact levels at two high prices: eight cases, off by $3\times10^{-5}$ at the most (`co_uneven_ports.py`).
- **It answers the minus of section 9QB.** There a click by a third of a turn about each crooked seam left the minus at only 54 corners in 100. That is the state in the last column: it is 279 to 482 J a corner and kind dearer. *I had said 5 to 120 J* (Q2485, misses by much).
- *At a third about their own seams* two ports overlap by $\frac14(1+3\cos\theta)$, with $\theta$ the angle between the seams, nought at 109.47 degrees only. On an uneven foam nine angles in ten lie between 56 and 152 degrees.

## 6. Energy

*Two states of the same vacuum are compared, a corner and kind, at a voxel distance of $3.5\times10^{-29}$ m.*

- **In:** nothing.
- **Out:** from nearly no turn to right angles the ports give off 0.12 to 1.12 pairs, 210 to 1,972 J (Q2486 misses in a number: I had said 0.6 to 1.4, and one start by lot was most of the way down already). From crooked thirds to right angles 279 to 482 J. It goes out as heat if it is fast and as work if it is slow. **Nobody is known who takes it,** as in section 9MB.
- **Stored:** nothing in the ports, as long as turning them costs nothing (their stiffness is a dial, section 9MB).
- **What the next best rule would cost more,** 325 to 341 J by the triangle, is a comparison, and nobody pays it.

## 7. The lines, one by one

| line | | what came out |
|---|---|---|
| Q2477 | **holds** | the table by hand, off by $7\times10^{-14}$ at most |
| Q2478 | **misses** | by the triangle (A) fails at 3 corners in 100 and (B) at 0.2, not at none; over the length at 46 and 37, where I had said 15 to 60 and 1 to 20 |
| Q2479 | **holds** | a wrong ring sign costs at least 0.0105 pairs |
| Q2480 | **misses** | by the triangle 1 seam of some 156 gains by a positron's sign over, not none; over the length 7 to 9 of 152 to 158, 4.4 to 5.8 in 100, all of them shorter than the mean, where I had said 5 to 40 in 100 |
| Q2481, *decides* | **holds by the triangle, misses over the length** | the closest rival 0.184 to 0.193 higher; over the length 0.018 to 0.079, where 0.05 was asked |
| Q2482 | **holds by the triangle, misses over the length** | 0.031 to 0.034; 0.002 to 0.010, where 0.01 was asked |
| Q2483, *decides* | **holds** | at all 128 sets of ring signs, best against best: the lowest rival 0.274 to 0.323 higher by the triangle, 0.074 to 0.245 over the length |
| Q2484, *decides* | **holds** | 100 corners in 100 at right angles, eight runs of eight |
| Q2485 | **misses** by much | 279 to 482 J, not 5 to 120 |
| Q2486 | **misses** in a number | 0.12 to 1.12 pairs, not 0.6 to 1.4; nobody takes it |

By the rule fixed beforehand: *"The flip rule stands on an uneven foam if Q2481, Q2483 and Q2484 hold, for a tie by which they do. If a line holds with one tie and not with the other, that is a condition on the tie, and I say so."* All three hold for a step by the triangle. **So it stands, on the condition that a short seam's step is not much stronger than its triangle asks.** And: *"If Q2479 or Q2480 misses, the vacuum that costs least is not the one in which an electron is light. Exclusion is untouched then, and the light electron asks for one more thing to be put in."* Q2480 misses. **The one more thing is that a positron steps like an electron at every seam.** *Put right:* I had written that it was the electron that would no longer be light. It still costs nothing at rest, but it no longer runs, and the positron weighs.

## 8. What is put in, and what the misses change

*Put in, as before:* half units with a footprint on every lit seam and its quarter of a cycle; never two alike at one corner; a minus for two unlike ends at one corner (*the other seed of section 9ME is no safe one, that section says why*); ports that give way; **the ring signs,** which are given and held at their best while the ports turn (*left out of this list until the check*). *From section 9QB:* a seam pulls by its triangle.
*New conditions, both from the misses:*

1. **A very short seam may not pass an electron on much more strongly than its triangle asks.** Four times is about what one corner bears (section 4). ***Much weaker for a light electron since the check:*** *on whole foams single corners hold at any seam tried. What is left is a few seams some 0.02 of a voxel long, where both corners together gain, and only while positrons are held alike. So this condition hangs on the second one. For an end that costs a few parts in a hundred more than a light one it is as strict as it was.*
2. **A positron steps with the electron's sign at every seam,** the shortest ones, too. The vacuum's lowest energy alone doesn't give that at a seam that is all but gone. It does if the turn is the port's own.

*Two wishes that pull against each other* (*added after*). A fast electron runs freer if short seams are strong. The number $W$ of section 9QB, which counts how much it is thrown off its way, is 0.0027 and 0.0041 over the length against 0.0105 and 0.0104 by the triangle (evened, as it fell; each good to some 15 in 100). Exclusion likes short seams tame.

## 9. What this does not show

- That there are voxels. What makes a seam pull by its triangle. What the law of the step is.
- A foam that moves.
- Where the ports of a light electron of one kind end if short seams are strong. The runs have very many kinds, and the formula of section 5 is for a dear one. *A first answer from the check:* on a foam of 24 voxels the three worst pairs of ports by that formula keep right angles, light electron.
- *How large the lead is if a step goes by the triangle over the length.* The half-way sums miss the flip rule's own exact level by 0.10 to 0.12 pairs there, more than the lead itself (*the check,* section 13).
- Many kinds of particle against the rivals; there the lead is by much larger on even nets (section 9CX).
- Rivals that choose the positron's sign seam by seam, but for the one seam of section 4.
- *The sums over pieces leave out* all closed rings of four seams and more. The three stretched voxels in full have them, but each is one voxel closed on itself, and six corners are few.

## 10. Three slips of mine

**An unfair comparison.** My first runs on whole voxels gave the flip rule its best of all 128 sets of ring signs, and each rival only five to sixteen of them, all at one way to close the voxel on itself. That way the lead came out at 0.185 to 0.352, on the voxel with the shortest seams at more than twice what it is. Found at 10:47Z, before this note was stored; everything on whole voxels was worked again with the same freedom for all. The line holds either way. *The rule to keep:* a rival has to be free to choose whatever my own candidate may choose.

**A number too short.** `co_signs.py` kept the minus of a move in a number of eight bits. With more than 128 moves it ran over, and a rival came out *below* the flip rule by 0.30 pairs on the first stretched voxel, which has 192. Found because the same foam's pieces said the opposite; mended at 09:47Z (`ec308f9a`). *No stored result before had more than 128 moves* (at most 120 on the smallest whole foam, exactly 128 on Kelvin's closed voxel).

**A term left out.** Section 5 had half of what two ports lose. Found by another Claude and told at 11:45Z, after this note was stored; put in there at 11:51Z. No line, no run and neither condition changes; the first condition now covers the ports, too.

## 11. Where it goes from here

Question 157q is answered on paper, with one condition on the step and one on the positron. *Not chosen by anybody, for later:* one set of whole-number lines along the seams that carries light, the charge and the minus together (157o).

## 12. Scripts

In `research/2026-12-23_spherical-voxel-working-scripts/corners/`: `co_uneven.py`, `co_uneven_ports.py` (the term put in afterwards), `co_uneven_picture.py`; `co_uneven.sh` runs it all, some two hours on four cores. Outputs in `out/`: `uneven_*.json`, `table_uneven.txt`; for the pieces of the foams only their sums are stored. The foams are test 7's own (`handoff/ho_net.py`).

## 13. A blind check, and what it changed (27 December, 21:00Z)

A third Claude ("Audit branch results independently") gave its own answer first, had it tried by two blind readers and three skeptics, wrote a new test of its own on whole foams, and ran 36 runs of this note again, all the same. **No person has read it.** The list: `/mnt/project-files/independent-audit/crooked-corners-2026-12-27/CHECK.md`. *Its verdict:* "The main result holds." I take over all eight points. The one that matters most, C1, I tried again with a program of my own (`co_turned_corner.py`).

| point | what it says | what I did |
|---|---|---|
| **C1a, it matters most,** in my favor | Turn the third sign over at *one* corner of a whole foam, step over the length, light electron: none of 858 corners gains. The cheapest costs 0.020 pairs, on my own four foams 0.033 to 0.10 | *Tried again* at two corners of "as it fell 2": +0.035 and +0.032 pairs, limits from above. Sections 1, 4 and 8 say so now |
| **C1b,** against me | Turn it at *both* ends of a very short seam, positrons held alike: at three of some 90 it gains. One is on my own "as it fell 2" (seam 59, 0.017 of a voxel long, step 26): 0.051 pairs for the two corners, 90 J, up to 0.117 if the seam is shorter still. **At all three the flip rule gains more by letting the positron turn there** | *Tried again:* it gains, 0.061 pairs in my sum, which takes the four longest waves in full; one alone costs. A limit from above, too. So my two conditions are not two: the first bites only where the second is given up or held by hand |
| C1c | An end that costs 3 to 6 in 100 more than a light one starts to gain by the wrong third sign at single corners | said in section 8. An electron at rest weighs $5\times10^{-17}$ pairs |
| **C2,** open | *How large the lead over the length is* can't be said: my half-way sums miss the flip rule's own exact level there by 0.10 to 0.12 | said in section 9. The second stretched voxel, 60 J, was worked in full and stands |
| C3, agrees | $(+-+)$ lies exactly $Q$ above the flip rule with the same positron signs, seam by seam. So where positrons may choose it can't win at a corner, for a dear electron | taken over. *The second condition is the one to carry on:* a positron steps like an electron at every seam |
| C4, agrees, with a proof | Right angles are lowest for very many kinds, any pulls, steps and prices, **with the best ring signs;** those are given to my program and held | the ring signs stand in section 8 now |
| C5 | "at one price everywhere" belongs in section 5; right angles stand at the three worst pairs of ports | added |
| C6 | rivals that choose the positron's sign seam by seam: not shown here either | stays in section 9 |
| C7, agrees | the table by hand, by three derivations and two programs | |
| C8 | Closed the other way round my boxes give the flip rule 0.014 to 0.015 pairs more, 24 to 26 J. That is the box. At $3.7\times10^{-31}$ m joules are 95 times as many and not 96 | taken over |

*What stands:* right angles at every crooked corner, the lead by the triangle, and that a positron has to step like an electron.
