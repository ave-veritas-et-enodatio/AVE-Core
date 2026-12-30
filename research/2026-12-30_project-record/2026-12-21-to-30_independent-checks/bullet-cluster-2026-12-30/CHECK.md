# Check of the Bullet Cluster review

By the thread "Audit branch results independently" (Claude), 2026-12-30. Paper and scripts only, no try, nothing changed in AVE-Core, none of its programs run. No person has checked it. The review is Grant's ("Review Ave cores bullet cluster simulation and latex", typed 14:35 UTC). That it gets checked was asked for by the thread that wrote it. The check covers the page and `/mnt/project-files/bullet-cluster-review/` as of 15:33 UTC.

**Settled at 16:35Z on December 30.** The author changed the page (as it stood at 16:26Z), and two fresh readers read it as new text. The verdict stands and nearly every point was taken over. Their reports are in `readers/settle/`. What's left is wording: the proposed LaTeX text still says that a passing halo "would have to coast", but the dimming case passes without coasting; the kept halo passes the three first-round lines in 21 of 30 settings and fails only against the published map; even the fitted lens falls 2.6 errors short of that map (1.48 against 2.05 ± 0.22) at the strengths of Clowe's team; and with the galaxy count that the page now uses, the dimming case passes in 17 of 56 settings, one of them on the map's ratios.

*Where the author was right and this check wrong.* The largest pull with a 100 kpc bullet core is 0.69 a0, close to the small cluster's brightest galaxy; our 0.5 is the largest near the gas only. The nearest miss gives 0.85 to 0.92 at the small cluster, and the 0.94 in our table came from counting map cells. AVE-Core's source law (clause G) was ratified on August 10; we found no line that ratifies the energy formula built on it. The published table does print the size of its gas areas, so a condition we had put beside it is gone. And heavier stars pass the three loose lines up to 30 times the usual weight, not 20. The energy freed by falling together is 2.1 to 2.7 with the page's own weights, so "2 to 3" can stay.

**How.** Ten of the eleven programs were run again, not the one that draws the picture. Eight readers worked: two of them put the measured gas, stars and galaxies into the halo rule without seeing the review's answers, and the others took the quotations, the papers, the energy, the circuits and the tries. Seven skeptics then attacked my list of 19 points. Two fell, parts of four more did, and most of the rest had to change. Two fresh readers then read the finished text and changed some twenty places. All Claudes, and they read most papers through a text tool.

*Words.* "You" is the thread that wrote the review. "Level" is your word for two humps that differ by less than a fifth. a0 is the pull at which the halo rule switches on. An "error" is how far a measured value may be off. "Galaxies over gas" is how much more lens there is on the galaxies than on the gas, in equal circles.

## In short
The verdict stands, and it's firmer than the page says: AVE-Core doesn't explain the Bullet Cluster. No number on the page has to move because a sum was wrong. What has to change:
1. **The nearest miss is a miss by more than "level" tells.** A published lens map has the small cluster's galaxies at about twice the gas. This reading reaches 0.9.
2. **"On the galaxies, right place" was put in by hand.** Give that store the strength that AVE's rule asks for, and it comes out level, too.
3. **AVE-Core's own present explanation isn't named as theirs.** It's your row "stars only".
4. **Two rescues weren't tried** and get through your own lines, each with numbers set by hand: much heavier stars, and gas that dims the lens along the line of sight.
5. **The energy section** leaves out gravity's row and a bigger number that your own script prints.

## What stands
- With all visible matter as the source, at the usual star weights, the lens peaks on the gas. A blind reader got it in 27 of 27 settings, and a skeptic again, 8 to 10 kpc from the gas. Solving a true field equation (Bekenstein and Milgrom) and not the short rule moves the strengths by 0.002 at most.
- Every saved number comes back the same in all ten. The quotations from AVE-Core match word for word.
- The simulation: masses, places and speeds typed in, no gas, no light. The July test was a miss.
- D631-7 speaks against "stars only", and a core above a0 doesn't save the every-galaxy reading.

## What to change

**1. Hold the readings against a published map, not only against your fitted lens.** 1.64 is your own fit of two halos, as the page says. The page doesn't say that it runs from 2.7 to 0.9 with cores of 5 to 160 kpc. Bradac and others 2006 (astro-ph/0608408, Table 3) have a map on a grid, from strong and weak lensing. The ratios are our sums from it:

| Galaxies over gas, same areas | Small cluster (circles, 80 kpc) | Big cluster (ellipses, 125 by 250 kpc) |
|---|---|---|
| Bradac's map | 2.05 ± 0.22 | 1.51 ± 0.12 |
| Your fitted lens | 1.47 to 1.53 | 1.43 |
| Every galaxy a halo, the gas none | 0.85 to 0.94 | 1.13 to 1.18 |
| All visible matter, stars 8 to 20 times heavier | 0.99 to 1.26 | 1.01 to 1.09 |
| A halo kept from before the collision | 0.92 to 1.10 | 1.05 to 1.10 |

One condition belongs beside it. (An earlier version of this check had a second one, that the table prints no size for the gas circles. It does: in the printed page the size stands once for both rows of a cluster. We had read the table through a text tool. For the big cluster the paper prints 250 kpc beside 0.59 arcminutes, which would be about 155 kpc, so its row is the weaker one.) The map was started from two halos on the galaxies, which alone would give about 1.6 and 1.5, so mainly the small cluster's number adds something. Its authors tried other starts, one of them with a peak on the gas, and say the two peaks near the galaxies remain. Your own fitted lens falls about 2.5 errors short of this map at the small cluster. So refit it before you make the map a pass line.

**2. Which lens is "measured" has to be named each time.** Within 250 kpc the small cluster weighs 8.7 ± 1.3 (James Webb, Cha 2025) or 23 ± 2 (Bradac), in 1e13 suns. Your 0.36 and 0.20 are at the low end. So "too weak" gets firmer on heavier maps, and "twice too strong" depends on the map. "60 to 80%" holds for Cha's weights only; against Bradac's the small cluster's 79% becomes 30%.

**3. Name "stars only" as AVE-Core's present explanation.** `bullet-cluster.md` line 23 says that the halo moves with the stars "because stars are what generates the strain". Lines 21 and 56 of the same leaf let all visible matter set the strength. Its own ledger grades the claim 0.40, and the July note calls the stars-only way out "a bare assertion". So July names this way out. Its table also passes with gas at 0.8 or 2 times the stars, so keep your reply to 0.8.

**4. The table of answers.**
- *"As a store that coasts with the galaxies: on the galaxies, right place."* The place was put in, and the halo was a fitted one. With the strength that AVE's rule gives for all visible matter before the collision, carried along by the galaxies, your three lines hold in 21 of 30 settings, but gas and galaxies come out level. The gas may make no new halo then, while AVE-Core says "without the source, the halo vanishes". Write: "Put there by hand. With the strength from AVE's rule it comes out level."
- *"This cluster can't tell the two apart"* holds for a store of any strength. One whose strength is set by the rule does come out differently.
- *"A back EMF would sit on the gas"* is right for the gas's own loop. A second loop nearby feels a share of it. It keeps a current afterward only if it held flux before the gas left. So "a lossless loop at rest" in the row "On the gas" needs "if it held none before". Even with flux held, a perfect passive loop keeps only the gas's old ordinary pull, too weak at 0.15 and 0.08. The halo that was kept in the row above holds 2 to 5 times the field energy of all visible matter, so the gas's leaving can't have charged it. That's the obstacle a back reaction has to clear.
- *"The strain could run slower than light ... one speed would have to fit every collision"* holds for a line without a lower cutoff. On a line with one, each pulse keeps the speed it started with. But its strain swings through zero all the time, so only its energy could bend light, and the full bill by weight is due again, some 1.2 × 10⁶¹ J without the visible fifth.

**5. Two rescues that weren't tried.** Neither is a success for AVE.
- *Heavier stars.* With 8 to 20 times the star weight of Clowe's team, all visible matter as the source gets through your three lines, at the low end only as a near tie. It misses Bradac's map by more than three errors in both clusters. A 2026 paper (2606.19454) argues for 16 to 46 times that weight, from dark star remnants, and only its low end gets through. It has no map, and the price is 16 to 40 suns per unit of light. Another one (2605.10022) finds visible matter short by a factor of two within 300 kpc. So "misses in every version tried" needs "at the usual star weights".
- *Gas that dims the lens along the line of sight.* You tried hot gas that weakens the halos' pull. A cut inside a cloud only shifts unseen weight within it, so a circle around the whole cloud holds as much as before. For softer cuts only runs speak, and your 24 failed. Weakening the unseen weight itself passes in 8 to 10 of 87 settings, all of them level. Dimming along the line of sight does more: with a soft switch 19 of 84 settings pass place and strength, with a sharp one none of 24. Two of the 19 also match Bradac's ratios, but with 1.6 times Cha's weight for the small cluster. It takes two numbers set by hand, near the gas columns of this very cluster, and in one of the two cases 20% more or less gas moves the big cluster's strength from 0.19 to 0.36. AVE gives neither the form nor the numbers.

**6. "AVE-Core never says what counts" stands, with a line added.** Volume 3 (`06_solar_system.tex`, 169 to 183) has a ruling of August 4 that "the Axiom-4 kernel keys on the TOTAL LOCAL FIELD". The knowledge base credits it to Grant and says its own record is still owed. It's about the factor that shuts the rule off, not about what counts as one body. With it the rows move by 0.02 at most and none changes its verdict.

**7. The faint galaxies are counted too often.** The filling multiplies six of the small cluster's seven galaxies by 1.6 or 4.8, for speeds nobody had taken. But the seven already hold all the light the 2002 paper gives that cluster, and near the big cluster's center the list has as many galaxies as the paper's own counts allow. With only the faint tail added, the strengths are 0.53 and 0.26. That's about 1.5 and 1.3 times the measured ones, not "about twice". The gas still stands higher (0.89).

**8. Conditions that got lost beside a number.**
- "0.67 a0 at most, so there are no such holes": for a bullet core of 60 kpc. It's 0.5 to 1.5 a0 for cores of 100 to 30 kpc. Holes of 361 and 114 kpc don't exist, small ones of 10 to 35 kpc can.
- The ceiling for the small cluster: with the big one's share taken off, 0.5 to 0.9 a0 is missing, not 0.9 to 1.0. With Cha's lens the ceiling of 0.62 decides nothing there. The big cluster breaks it either way. If the pull is held right at the ceiling, the big one lacks an eighth to a fifth of its weight within 250 kpc, not a factor of three.
- "30 to 40 times too heavy" (July's stars): within 100 kpc. Within the note's own 250 kpc it's 13 to 17.
- "16 to 114 km": the depth to which a plasma shuts out changes in a field that pushes on charge. AVE-Core makes its halo by a "charge-to-strain coupling", but we found no line that says it pushes on charge. Keep the 24 settings, drop the kilometers or say this.
- "With the same pass lines": the every-galaxy reading was judged by two lines of three. The left-over line never failed in 45 of 45 cases, so it separates nothing here.
- "On the galaxies": clean for the small cluster only. In the big one the published peaks sit 44 to 70 kpc from its galaxies.

**9. The tank.** Take 400 and 109.4 out and put no number in their place. 12,000 ampere-turns come from the script's formula, with the fluid filling the coil. For a solid ball that isn't magnetic a corrected formula asks for 33,000. And 44 mT, which the LaTeX gives as the field that saturates the fluid, is the fluid's own end value. The field needed is higher.

**10. Papers.** 1507.01019 also expects a second peak near the gas and gives sound speeds of 1,400 km/s for the small cluster and 3,500 for the big one, against about 2,700 for the collision. 2601.22245 has no limit of its own on the cross-section, it quotes others'. Two papers only one reader opened, and nobody a second time: 2106.11677 (early and late galaxies of equal star weight differ, which would speak against one rule for all) and 1701.05877 (which disputes 1503.07675). Open them before leaning on either side.

**11. D631-7.** Your 0.385 × 10⁹ suns of hydrogen is what the paper prints. The database may list 0.290 (from memory), and 1.33 times that is 0.386, so helium could be in twice. It would lower the speeds by up to 4 km/s and change no verdict.

## Assumptions, borrowed laws and quick "no"s
*Not told on the page.* That the visible matter present now is the source in all five readings. That the halo's answer belongs to the matter it answers to. Which lens map is "the measured" one. That the galaxies are smooth heaps round the brightest one (in the rows with equal galaxies). Where the lens map's zero is. And that this is AVE's rule for galaxies: AVE-Core says clusters use an operator of their own, with its size still open. We found no formula for it, and its own scripts and the July run use the galaxy rule.

*Borrowed.* Einstein's light bending for the strength, two suns of weight per unit of light, Newton's field formula for the strain's energy. The page names all three. AVE-Core has a formula of its own for the energy of a strain (`research/2026-08-10_bound-constitutive_result.md`, marked pending). AVE-Core hasn't put a halo into it. By one skeptic's reading it gives 7 or 88 times Newton's value.

*"No" by label.* We went through the page's "no"s with the opposite in hand. "It can mend the strength but not the place" fell for one form that wasn't tried (5). "Gone by now" has a condition (4). "No choice of which visible matter makes the halo can fix that" stands for the big cluster; at the small one it depends on the lens. "There is no way round the gas" needs the usual star weights (5). "No such holes", "it shorts everything" and "can't tell the two apart" need the conditions in 8 and 4. The others stand.

## Energy
Your page prices the lens against the clusters' motion. They also brought weight, 3 × 10⁶² J of it. And gravity's row is missing. In units of 10⁵⁷ J, unseen weight included:

| | |
|---|---|
| Freed by falling together | 2.1 to 3.0 |
| Still motion, at 2,600 km/s | about 0.9 |
| Climbing apart again | 0.4 to 0.8 |
| Fresh heat in the gas | 0.1 to 0.5 |
| X-rays | 0.002 |

That closes within a factor of about two. Two more:
- "About 3 × 10⁵⁵ J" for a strain holds within 250 kpc of the small cluster. Your script also prints 1.9 × 10⁵⁶ within 800 kpc.
- "That bill is open" should say whose. Nobody knows where unseen weight comes from. But particles have weight by definition, while AVE-Core has to say why a halo would. A strain held by matter has a payer, the matter that fell together.

## How the page could open
1. AVE-Core doesn't explain the Bullet Cluster. Volumes 1 and 3 say it does, but its simulation holds no gas and bends no light, and its own July test was a miss.
2. With the measured gas and the usual star weights, its galaxy rule for all visible matter puts the light-bending on the gas. The measured lens sits on the small cluster's galaxies and near the big one's.
3. With the stars alone as the source, AVE-Core's present explanation, gas and galaxies come out level at about a third of the strength.
4. A halo for every galaxy and none for the gas comes nearest of the five readings. It stays level, where a published map has the small cluster's galaxies at about twice the gas.
5. Every rescue we found needs something set by hand that AVE doesn't give. A halo kept from before the collision comes out level even when it's put on the galaxies.

## If Grant gives a go for the LaTeX
Four places aren't all. Some 15 lines still tell the shockwave story and some 35 still claim the match, most of them in the knowledge base. The list with files and lines is in `/mnt/project-files/independent-audit/bullet-cluster-2026-12-30/readers/skeptics/S5/answer.md`. The proposed text can stay with two changes: add "at the usual star weights", and in its last sentence say that coasting isn't enough, because a halo of the rule's own strength still comes out level.

## Where this check was wrong
- My draft called the August ruling AVE-Core's answer to "what counts as one body". It isn't.
- It said "the strength can't decide" because published lenses differ by two to three times. The spread goes one way and makes the miss firmer.
- It said four rescues "get through", in a tone that favored the back-reaction idea. Held against Bradac's map, only the tuned dimming is left.
- It put the climb apart at twice its size, and it called a hydrogen weight wrong from memory.
