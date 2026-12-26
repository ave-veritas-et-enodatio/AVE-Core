# Half units that cancel inside a voxel cannot keep two electrons apart: one wall does not notice what crosses another. The rule needs a part of the voxel that every crossing turns

**Date:** 2026-12-26, 12:05Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited; who has read what is in section 11. Paper only: levels of small pieces of foam and sums over ports. No engine, nothing followed in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-26_does-the-tie-between-two-half-units-make-the-minus-that-keeps-two-electrons-apart-on-how-crowded-a-voxel-and-at-what-price-definitions-and-tests_prereg.md`
Prereg-commits: `fd9250c` (Q1854 to Q1862), `9de208b` (Q1863 to Q1867, fixed after I had found my deciding line to be blind)

**Tags.** *Kind:* lines that count only odd or even, with half units of turning; section 5 has lines with a direction, too. *Where:* what makes the minus is inside one voxel (local); that ends run free is a matter of the bulk, taken from section 9PL and its check. *How fast:* at rest. *How strong:* whole units. *Depends on our net:* sections 3 and 5 hold for any voxel with three walls or more; the numbers are for Kelvin's foam, 14 walls a voxel.
**Inputs, named as Grant's ruling asks.** Planck's constant. For joules, light's speed, the strong push and a voxel distance of $3.5\times10^{-29}$ m, through section 9PL.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*: worked on paper. *Added after*: not among the fixed lines.

**Where this stands with Grant.** Question 154: what in a voxel keeps two electrons from sharing a place? *Taking the ties between half units as the maker was my pick,* not *Grant's* and not the coordinator's.

## 1. In short

- **The idea is out.** Say that every wall which a line crosses has a half unit on each side, and that the halves in a voxel cancel in pairs. That looked as if it would bring exclusion by itself. For two electrons in a nearly empty voxel it does, if no pairs are made. It fails as soon as other lines pass, and an electron runs free only where they do.
- **No better pull will mend it. There is a short reason.** An electron can cross a voxel in two ways: in and then out, or the voxel throws one out first and the one that comes in fills the hole. If electrons exclude, these two count with opposite signs. But each wall only knows its own crossing. Two crossings that do not touch the same thing cannot tell which came first. So the signs are alike, whatever sits at the walls and however it is tied.
- **So this is what a maker has to have:** something that both crossings touch and that minds the order. *Two such things are known here.* A crossing may read which other walls are lit (section 9CL). Or the voxel has a part that every crossing turns and that comes home only after two full turns (section 9CG). *That second one is Grant's bond that "remembers the twist".* It serves four ports at the most, and a foam's voxel has about fourteen walls. A foam's corners have four seams each.

## 2. The picture

![Two rows of three frames. First way: an electron steps into a voxel and out on the other side. Second way: the voxel throws an electron out and keeps the hole, and the electron that steps in fills it. Below, a chart: how two electrons trade places by way of one voxel, from kept apart to shared, against the number of lit walls. Both curves start at kept apart and reach no rule at about four lit walls, which is where an electron begins to run free](2026-12-23_spherical-voxel-working-scripts/halfties/ties_do_not_keep_two_electrons_apart.png)

*For an electrical engineer:* two switches on separate circuits. Which one you flip first makes no difference. If the order is to matter, both have to act on one and the same part, as two inputs of one flip-flop do.

## 3. The reason, in two crossings

*By hand; added after the lines had run.* A dark voxel, an electron waiting beyond its wall $q$, and in the end one beyond its wall $p$. *First way:* in at $q$, out at $p$. *Second way:* the voxel makes a pair, sends the electron out at $p$ and keeps the positron; then the first electron comes in at $q$ and the two are gone. Either way both walls are crossed once, and nothing tells afterwards which it was, but for this: in the second way it is the other electron that is left.

- *If ends exclude,* the second way counts with a minus against ends that share (*standard*). That sign is what puts a plus under the root in cost² + pair² (section 9CU). An electron that is light and whose turning is tied to its motion needs it, or its vacuum runs away.
- *With halves at the walls* the crossing at $q$ brings its own two halves and the crossing at $p$ its own two. Neither touches the other's. While one wall is lit there is one half on the voxel and nothing to pull on: its two states are the electron's own. So after both crossings the halves stand the same, whichever came first, and what the voxel then does with them it does alike. **The second way counts as with ends that share.**
- *This holds* for any tie across a wall, also if steps and pairs have ties of their own; for any pull inside a voxel; for lines with or without a direction; and for anything else that is ordinary and sits at a wall, as long as one lit wall leaves the voxel nothing to choose.
- *Ties of the pairs cannot hide it.* That would take turns $A_p$ with $A_pA_q^\dagger=-1$ for every two walls. With three walls the first is minus the second and minus the third, and the second is minus the third.
- *One way out, and it is too small.* If each wall lets only one of the two spin states through, each another one, the second way can take the minus after all, but for four walls at the most (*by hand:* the two tables of overlaps have rank two each, and together they leave something only on the diagonal). A foam's voxel has fourteen. It would not bring exclusion anyway, only this one sign.
- *Checked* with 500 ties drawn at random, against ends that share and ends that exclude, set up by hand, and for the four walls (ht_dark.py): to $2\times10^{-16}$.

*I should have seen this first.* The nine lines of the test note have no pairs in them, only steps, and there the matter looks open.

## 4. In numbers: what a crowd does

*Added after, but for Q1866.* The trade of two electrons with like spins by way of one voxel: one on it, one beyond wall $b$. The first leaves by $a$, the second comes in by $b$ and leaves by $c$; or the first leaves by $c$ and the second by $a$. $-1$: they exclude, $+1$: they share. Other lines pass through the voxel meanwhile.

| other lines through the voxel | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| plain ties, all alike (A), exact | −1 | 0 | +0.20 | +0.29 | +0.33 | +0.36 |
| plain ties, near first (B) | −1 | −0.11 | +0.12 | +0.22 | | |

*(B) with one and two other lines is over all 120,120 and all 720,720 choices of ports, with three over 1,000 draws. Its moves shrink as well, to 0.59, 0.40 and 0.30 of an empty voxel's.*

- **Why, exactly, for (A)** (*by hand, and to $10^{-14}$ by script*). The trade is $S^2-1$, with $S^2$ of the other lines' halves in this voxel: nought if they cancel among themselves, two if they make a whole unit. So it is $-1$ in the first case and $+1$ in the second. After the trade two halves are left at $a$ and $c$. If the others cancel, these two have to cancel as well, and a cancelled pair changes sign when its two trade places. If the others make a whole unit, the two are alike, and a pair of alike ones does not.
- **The mean is fixed, whatever the ties** (*found by "Get electron spin from voxel bonds", 11:56Z; by hand, and I get the same*). If $k$ halves on a voxel cancel, the trade averaged over all pairs of them is $\frac12-\frac{3}{2(k-1)}$: −1 for two, 0 for four, +1/5 for six, +2/7 for eight. That is the row (A). So a crowded voxel can keep some pairs of walls apart only if it lets others share.
- **Over a whole vacuum,** walls lit at random: with 2 in 100 lit the trade is −0.98 (A) and −0.99 (B), with 10 it is −0.57 and −0.73, with 20 −0.12 and −0.32, with 27 +0.04 and −0.13, with 35 +0.14 and +0.01. An electron runs free only from some 27 in 100 on (the independent check of section 9PL). *So the rule has gone where the electron begins to run.*
- **Why two electrons alone look right.** Each half carries, besides its spin, a hidden label with two values, as of two colors. A lone pair has to cancel it, and then the spins are opposite, as with exclusion. In a crowd the label is free.
- **Turned ties (C) make electrons share,** with any number of other lines, +1.00 to +1.05.

## 5. No other pull does better

*Added after.*

- **Three lit walls are enough, if a line has no direction,** and here pairs are not needed. Write $[ab]$ for two halves that cancel. Then $a[bc]+b[ca]+c[ab]=0$, whatever the spins (*standard*). Let a voxel with an electron and three lit walls be in any state at all, and let $u,v,w$ be what it has in common with these three. So $u+v+w=0$. Two electrons that each come with a line of their own can trade places through this voxel in three ways, and these count $-uv$, $-vw$ and $-wu$. Together that is half of $u^2+v^2+w^2$, and never below nought. Exclusion asks for a minus in all three. *Checked* with 2,000 voxel states drawn at random, single ones, several at once and soft ones: the sum is right to $2\times10^{-15}$, and at least one of the three is a plus every time. For (B) that is so at all 364 choices of three walls.
- **Turned ties do not get round it.** With two lit walls the trade is $-\cos\theta$, where $\theta$ is how far a half is turned that goes round the three pairs. It is −1 for every three walls only if nothing turns, and then the ties are plain ones seen in other axes.
- **Ten more pulls, by numbers.** Seven plain ones: nearer first and farther first, gently and steeply, neighbors along an open or a closed thread through all ports, ports on a ring. With one other line the trade lies between −0.49 and +0.53, with three between −0.16 and +1.1. Three turned ones: +0.7 to +1.0.
- **A soft voxel loses it even when it is empty.** If two halves that do not cancel still count with weight $r$ against two that do, the trade there is $-(1-r^2)/(1+3r^2)$ (*by hand, and by numbers*).
- **Lines with a direction come close.** Let halves cancel first with those of like walls, two where lines come in or two where they go out, and let no more than two come in and two go out. Then electrons among themselves have just the signs of things that exclude: none of 826 moves clashes, on five, six and seven ports. *But with positrons 462 of 1,358 do,* by section 3. And three lines at once can never be done, since three halves cannot all cancel each other.
- **One line at a time,** the plainest way to keep three walls dark, gives a plain −1 for the trade above. But lines then never join and part, so two electrons on lines of their own never get to trade places at all (*by hand*), and section 3 stands against it as well.

## 6. The fixed lines and what became of them

Of fourteen, eight hold, one holds for one sign of the steps only, and five miss.

| line | what it says, in short | outcome |
|---|---|---|
| Q1854 | halves that exclude are the same hardware as halves that share | **holds,** all levels to $2\times10^{-14}$. *Only as long as halves come and go in pairs* (the second reader), so not in section 9PM |
| Q1855 | one line at a voxel: −1 with plain ties, +1 with turned ones | **holds,** to $10^{-15}$ |
| Q1856 | an extra minus lifts two electrons' lowest level | **misses,** in 5 of 396 draws, and on six voxels in 4 of 12 for (B). *And it is blind:* two ends that share are lifted as well |
| Q1857 | spins: nought as it is, one with the extra minus | **holds** |
| Q1858 | an electron held on one voxel has its two states lowest | **holds,** the next level is 0.09 to 0.29 of a ring move up |
| Q1859 | the ring moves pull the same way, (B) and (C) | **holds,** 0.951 or more of what all signs alike would give |
| Q1860 | at most 17 in 100 of the ring energy is left, under 10 in a crowd | **misses** for (A), 16.5 in the crowd; (B) and (C) have 5.6 |
| Q1861 | ties win only if they are 10 to 45 times as firm as 903 J | **holds,** 32 to 35, 20 to 22, 14 to 15 times |
| Q1862 | half of the ring energy is gone at a spread of 0.05 to 0.5 of a ring move | **holds,** 0.36, 0.29, 0.27 |
| **Q1863** | *it decides:* two electrons have one lowest state as it is and three with the extra minus | **misses.** (A) in 0 of 60 cases on five voxels and 4 of 8 on six, (B) in 17 of 60 and 4 of 16. *By my own words before the run neither is a maker of the rule* |
| Q1864 | with turned ties it is the other way round | **misses,** 57 of 60 and 6 of 16 |
| Q1865 | between plain and turned lies a point where the ring moves die | **holds,** 0.023 and 0.021 left, at two fifths of the way |
| **Q1866** | plain ties keep the rule in a crowd | **misses.** Four voxels with 2, 4 and 6 more lit walls at each: 7, 8 and 4 of 20 draws |
| Q1867 | one electron's own steps all pull the same way | **holds for steps of one sign,** 0.97 to 0.99; **misses for the other,** 0.80 to 0.93 |

*Two remarks.* The yardstick of Q1863 and Q1864 was a poor choice of mine: two electrons on so small a piece have other levels as near as that for either rule. The spins come out right in every one of those cases, but that proves nothing either, by the hidden label of section 4. *What decides is Q1866 and sections 3 to 5.*

## 7. What is taken back

- "That pairing brings the rule by itself", as I had it at 10:11Z: only for a nearly empty voxel, and without pairs.
- The test note's last paragraph of section 4 on turned ties (marked there since 10:57Z).
- Q1856 as a measure. A lifted level says nothing about sharing or not.

## 8. What a maker has to have

**Two crossings of one voxel have to touch one and the same thing, and that thing has to mind the order: the other way round, minus.** *Standard* as mathematics; what it means for our voxel is *mine*.

- *The crossing reads the other lit walls* (section 9CL: a minus for every lit wall that comes before this one in a fixed order). It asks for no part of the voxel's own, and it is exact on any net (*checked independently*). But a wall then has to feel up to thirteen others, and no part that does that has been named. *In a picture* (from that lane's remark of 11:56Z at question 154): whoever crosses turns the halves at all the walls that come before it once fully round. An end that does so excludes and keeps its half unit: the signs from the changed order of the walls undo themselves over a full turn of the voxel (*by hand; by script for all 16,384 ways to light 14 walls*). A road of the same kind is still owed: a yes or no on each seam that its three voxels read (point V10 of the independent check of section 9CU).
- *The voxel has a part that every crossing turns* (section 9CG, *checked independently*). In by one port and out by another is half a turn. Half a turn about one axis and then half a turn about an axis at right angles to it ends one full turn away from the same two in the other order. A thing that comes home after one full turn does not notice. **One that comes home only after two notices, and that is the minus.** It is *Grant's* bond: "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?" (18:39Z on the 25th). No crowd of lines spoils it, since the part does not ask which lines pass (at most one electron on a voxel at a time).
- *What limits it is the number of axes.* One such part serves four ports at the most (section 9CG). For a voxel with 14 walls the least is 64 states for each way its walls can be lit, six such parts that turn together, or seven if they have to tell odd from even by themselves (*by hand, standard;* that lane has the seven). That is a lot to ask of a voxel.
- *A foam has one place with four ways and no more:* its corners, where four seams meet, in any foam that has come to rest (*standard*; section 9GN has it for our four ports). There one such part would do. But then the second line runs along seams and ends at corners, while *Grant* leans to an electron on a voxel at one potential. **Whether both can be true at once is question 155,** and I take it next, on paper.

## 9. Energy in, stored and out

- *In:* nothing from outside. *Given off:* what the ties inside a voxel win when their halves cancel. *Lost:* 83 to 94 in 100 of what the ring moves of bare lines bring.
- *Who would pay:* the ties themselves, if they were 32 to 35 (A) or 20 to 22 (B) times as firm as the 903 J that a whole unit of turning costs, by the ring current of section 9PL as it stood, and 14 to 22 or 9 to 14 times by the lower one that its check leaves. **Nothing found is that firm,** and the vacuum of section 9PM breaks up at 3.2 times. *It would buy no exclusion anyway.*
- *The minus itself:* nothing in, nothing stored, nothing out. Signs belong to the hardware.

## 10. What is put in, and what this does not show

- *Put in:* the second line of section 9CM, which every electron ends; two ordinary half units with each wall that it crosses; a pull inside each voxel. In section 3 also that pairs are made at walls.
- *It does not show* that halves are wrong for spin. The half unit left over at a line's end stands as it did (sections 9PL and 9PM). It says that exclusion does not follow from it. *In section 9PM the minus between two halves on one voxel stays put in by hand,* and by this note it can not come from how that voxel holds its halves, firm or soft.
- *It says nothing* about halves that already exclude each other. That is the same rule, put in one level further down.
- Section 3 is about a light electron with pairs. For things that never make pairs, lines with a direction and two at most are not ruled out here.

## 11. Who has read it

- "Get electron spin from voxel bonds" read the first results as a second reader, with code of its own, and found the break in crowded voxels *before* my own runs showed it (11:00Z and 11:02Z). Its numbers for (B), −0.11, +0.13 and +0.25, agree with section 4. At 11:56Z it went through five plain parts of a voxel that turns easily, by hand, and none gives the minus (the living document, question 154). For the first of them section 3 here is the reason.
- *Sections 3, 5 and 8 have been read by nobody yet.* They go to that lane and to "Audit branch results independently". No person has checked any of this.

## 12. Sources and scripts

- *Standard:* loose halves in a liquid of ties and the arrow of a tie (Read and Chakraborty 1989, *from memory*; Hao and Tchernyshyov, <https://arxiv.org/abs/0902.0378>). That media of ordinary parts can have ends that exclude, by crossings that read their neighbors (Levin and Wen, <https://arxiv.org/abs/cond-mat/0302460>). Sites whose own states do it for four contacts (Ryu 2009, section 9CG). *Mine* is only the use of it here; I have not found it said for voxels, and it may well be known.
- Scripts and outputs: `research/2026-12-23_spherical-voxel-working-scripts/halfties/` (ht_all.sh, some twelve minutes on four cores; everything was run twice, the second time from nothing, and came out alike, but for the yardstick of Q1859: "all signs alike" hangs on how a voxel's states are written down, and for (A) and (B) I had put that in better order in between; (B) went from 0.973 to 0.967 at the least). ht_dark.py is section 3; ht_order.py is what section 8 says of the half unit; ht_crowd.py section 4; ht_three.py, ht_pulls.py and ht_arrows.py section 5; ht_same.py, ht_one.py, ht_two.py, ht_price.py, ht_count.py and ht_turn.py the fixed lines; ht_table.py reads them all out.
