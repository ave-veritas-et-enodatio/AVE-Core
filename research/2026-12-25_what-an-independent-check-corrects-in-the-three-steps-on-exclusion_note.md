# What an independent check corrects in the three steps on exclusion

**Date:** 2026-12-25, 18:18Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** correction note, hypothesis level. *Mine*, on faults found by another session of this project. Paper only: exact levels of small fixed blocks, small closed nets averaged over a phase, sums over the levels of fixed nets, tiles whose neighbors act by their averages, published pages. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**What it covers.** Three sections of the living document: 9CG, a voxel that turns a third of a turn each time a charge crosses; 9CH, one kind of voxel; and 9CI, does exclusion come by itself. The same check is still at work on section 9CJ, on the pointer. What it finds there will be added here.
**Whose choice.** The project's coordinator picked the check, and asked at 17:24Z for these corrections before the next step, which builds on the same voxel. *Grant* has chosen neither and can redirect both.
**What kind of check.** Another Claude session wrote its own code from the test notes before it opened mine, ran saved scripts again, and gave its larger faults to a second pass that tried to refute them. Thirteen faults on these three steps were tried again: eight held, four were narrowed, one fell. In the end it called none of them large. No person has checked these steps. I tested each fault with the scripts of the steps themselves before I changed anything, and all hold. Where I did not redo a figure it says so.
**Tags.** *Kind:* charges that hop from voxel to voxel, and the way each voxel sits. *Where:* on one voxel with its neighbors, on closed blocks of 4 to 10 voxels, on tiles, or on the endless net, as said each time. *How fast:* at rest. *How strong:* large signal. *Depends on our net:* yes, on four ports at fixed places. Section 3 does not.
**Inputs, named as Grant's ruling asks.** Planck's constant. Nothing new is put in.
**Working assumption (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.** Blocks and closed nets are worked as one state, in line with it. The tiles of section 5 act on each other by their averages, so that part goes against it, as an estimate.
**Energy in, stored and out.** Everything here is a lowest level of something at rest. Nothing flows in or out. A gap between two vacuums is a difference of what they store: a vacuum that went from plain to excluding would give off 0.14 to 0.17 hop a voxel, and where there is a hill something has to pay for it first. Light's field is not in these models, so no field energy is counted, and none twice.
**Nothing is said of what is inside a voxel.** Energies are in units of a hop.

## 1. In short

- **The main results stand.** Voxels with four fixed ports and half a unit of turning, with a third of a turn at each crossing and at most one charge on a voxel, give the levels of charges that exclude, exactly. One kind of voxel gives one light electron on top of that. Its vacuum lies at least 0.14 hop a voxel lower than any whose voxels do not turn. And a vacuum whose charges exclude lies 0.14 to 0.17 hop a voxel under one whose charges count plain, by two estimates. Every number that was worked again comes back, and the verdicts on the 26 fixed lines stand.
- **Seven sentences do not stand as I wrote them:**

| section | what I wrote | what holds |
|---|---|---|
| 9CG | "The medium keeps its kind as it grows" | Only if new voxels come one at a time and each settles before the next one comes. Two at once that touch already lie lower on some blocks, and a patch does on all (section 2) |
| 9CG | "It is not the limit of one charge to a voxel that does the work" | It is needed, and it is put in. Without it charges pile up (section 3) |
| 9CG | "any turn from about 85 to 165 degrees" | 90 to 150, on every block of eight that was tried (section 4) |
| 9CH | "Light asks for the turning only where the steered swap is stronger than the plain hop" | Light gives no reason for the turning at any swap, as far as tiles of four voxels can tell (section 5) |
| 9CH | "On a block of four the first voxel that turns gains 1.04 hops, and the last one that does not costs 1.92" | The numbers are right, and most of each comes from short ways round that block that the endless net does not have (section 6) |
| 9CI | "On a closed block of four it falls all the way", "in a closed block it gains 1.04" | The same short ways. Rightly compared the block has a hill as well: the first voxel costs 1.2 to 1.6 hops, and opening all four together climbs 1.2 to 1.5 (section 6) |
| 9CH | "So the rule spreads by itself" | Two vacuums were compared. That a voxel's turn can grow is assumed (section 7) |

- **What follows for the chain.** On this voxel exclusion rests on what the vacuum gains, and on nothing that light asks for. And whatever comes next has to start from voxels that hold at most one charge, or that have a rule of their own for more.
- **Section 9CK, on the halves left over, leans on none of this.**

## 2. New voxels of another kind (section 9CG)

What voxels that do not turn cost among voxels that do, with room for one charge on a voxel and the block half full:

| closed block | one that does not turn | two that touch | none turns |
|---|---|---|---|
| six voxels | +0.64 | −0.23 to +0.76 | −0.59 |
| eight voxels | +0.53 | +0.16 | −1.38 |
| ten voxels | +0.32 | −0.15 | −1.93 |
| twelve voxels (*the check's; not redone*) | +0.46 | +0.23 to +0.29 | |

- **The 0.53 of my note is the figure for eight voxels.** For one newcomer it holds in sign on every closed block. Without any closed ring, on one voxel with its four neighbors, even the first one that does not turn lies *lower*, by 0.45.
- **So the sentence holds in one reading only.** If each new voxel comes alone and takes its lowest level before the next one comes, it turns. If two come side by side at once, or a patch, they may do better without turning. That fits what the same section says further down: with room for one charge this medium would rather not turn.
- **With room for four charges, as in section 9CH, it is different.** On the block of four each further voxel that does not turn costs something: 1.92, 1.18, 1.35 and 1.04 hops for the first to the fourth. So it is not true that each costs more than the one before, but none of them pays. The check found the same sign on blocks of six, on groups without rings of up to eight voxels, and at a weak swap from 54 voxels on. At a weak swap on 16 voxels the second one does lie lower. The endless net at swaps of 1 to 2 is open. *That part is the check's own; I redid the block of four.*

## 3. At most one charge on a voxel has to be put in (section 9CG)

I had let any number of charges share a voxel at no cost, on the block of eight, and found two and four charges near the levels of charges that exclude. From that I wrote that the limit does not do the work. My own saved block of four says otherwise, and I had left it out:

| lowest level | 2 charges | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| four voxels, notch, no limit | −5.66 | −7.58 | −11.31 | | |
| charges that exclude | −5.66 | −4.00 | 0 | | |
| plain charges, no limit | −8 | −12 | −16 | | |
| six voxels, notch, no limit | −5.84 | −7.95 | −10.00 | −12.30 | −14.65 |
| charges that exclude | −6.00 | −7.29 | −6.00 | −4.00 | 0 |
| plain charges, no limit | −8 | −12 | −16 | −20 | −24 |

- **What the notch does** is to keep two charges from meeting on a voxel by two *different* ports, since their two orders cancel. Two can still come in by the *same* port, one after the other. The more charges, the more they do.
- **So "at most one on a voxel" is an input,** and it is itself a good part of what exclusion says. It stood in the note's list of what is put in. In the living document's section it did not.
- **One more thing was put in and not said.** For two charges with half a unit each on one voxel my script takes the pair as "up and down, less down and up". That minus is a rule of its own. Without it the levels are off by 1.94, 1.21 and 1.78 hops for two, three and four charges. The main result, with at most one charge on a voxel, does not need it.

## 4. How exact the notch has to be (section 9CG)

How much of the lowest state is still the one of the exact notch:

| turn at each crossing, in degrees | 85 | 90 | 100 | 140 | 150 | 165 |
|---|---|---|---|---|---|---|
| the block of eight of my note | 0.50 | 0.61 | 0.87 | 0.91 | 0.74 | 0.50 |
| a second one | 0.43 | 0.57 | 0.89 | 0.93 | 0.75 | 0.34 |
| a third | 0.62 | 0.72 | 0.91 | 0.91 | 0.73 | 0.45 |
| a fourth | 0.82 | 0.88 | 0.96 | 0.95 | 0.80 | 0.05 |
| a block of ten | | 0.45 | 0.83 | 0.70 | 0.44 | |

- **85 and 165 degrees belong to one block.** From 90 to 150, the range that was fixed beforehand, more than half is left on all four blocks of eight. The check had a fifth, with the same result.
- **On ten voxels** the share is 0.45 at 90 degrees and 0.44 at 150. That does not say that exclusion fades there: a whole state always overlaps less, the more parts it has. A window of 100 to 140 degrees stands on every block that was tried.
- **How often the notch may miss** goes with it. For 100 to 140 degrees, not turning may be up to 0.23 times as strong as turning right, and turning left up to 0.18 times. I had 0.45 and 0.31.
- **The block of four can not show exclusion.** Plain charges with the same signs on its contacts have there the same levels as charges that exclude, to $10^{-14}$, for every number of charges. The block of six can: plain charges are off by 0.78 to 0.86 there for two to four charges. What I had shown on the block of four only, that voxels of both hands may be mixed, holds on the block of six too, for three choices of hands and one to three charges, to $10^{-13}$.
- **Other fillings.** Half a turn through every ring of six lies lower than rest between about one charge for five voxels and one for three, by up to 0.053 hop a voxel, at one for four. I had named two places and not the worst one. The charges exclude either way.

## 5. Light gives no reason for the turning (section 9CH)

I had asked at which strength of the swap charges on voxels that keep their own rule, but do not turn, run in step through the whole net. Then light would stop. I had taken one voxel at a time, with the others by their averages. Here are tiles of one, two and four voxels, worked exactly inside. The figure is what runs in step in a tile for each unit that runs in step around it. Above 1 it keeps itself going:

| swap | 0.5 | 1 | 1.25 | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 | 6 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| one voxel | 1.00 | 1.00 | 1.12 | 1.25 | 1.63 |  | 2.45 |  |  |  |  |
| two voxels | 0.98 | 0.87 | 0.90 | 0.91 | 0.96 |  | 0.98 |  |  |  |  |
| four voxels | 0.95 | 0.80 | 0.82 | 0.83 | 0.92 | 0.97 | 0.98 | 0.98 | 0.94 | 0.78 | 0.65 |

- **With a single contact kept exact it is gone.** At no swap from 0.5 to 10 does a tile of four keep itself in step. At a swap of 3 it is close, 0.985, so "as far as tiles of four can tell" has to stay.
- **By energy as well.** With every voxel in step on its own the level is −8.05, −8.25 and −8.86 hops a voxel at swaps of 1.5, 2 and 3. Tiles of four with nothing in step between them have −8.73, −9.19 and −10.32. The state that my sentence was read from is not near the lowest one.
- **So voxels that do not turn let light by here,** and light is no reason for turning, not even at a strong swap. I had called it the weaker one of two reasons. It is none, as far as this goes. What the vacuum gains is the one that is left.
- **This does not touch section 9CE.** There ends of lines without the minus do run in step, on another medium.
- I had met the same effect for plain charges in section 9CI, and had not carried it back.

## 6. What the block of four gains, and where it comes from (sections 9CH and 9CI)

On the closed block of four two neighbors are always joined by two contacts. A charge can go out by one and come back by the other. The endless net has no such short way. Voxels that turn are free to choose the sign that such a way counts with. Voxels that do not turn are not. That choice makes most of what I had put down to the turning:

| eight charges on the closed block of four | all rings at rest | the best signs |
|---|---|---|
| charges that exclude, as on voxels that turn | −37.166 | −42.332 |
| the voxel's own rule only, no turning | −36.839 | −40.396 |
| plain charges, up and down along a cube axis in the plane of the double contacts | −37.573 | −42.332 |
| plain charges, up and down along the cube axis of my note | −37.573 | −41.728 |
| plain charges, up and down along a port | −37.387 | −42.067 |

- **For section 9CH.** The gain of 1.37 hop a voxel sets the best signs on one side against rest on the other. With all rings at rest on both sides it is 0.08, and with the best signs on both 0.48. The 1.04 for the first voxel and the 1.92 for the last come from the same source.
- **What stands without it.** One voxel with its four neighbors has no closed way and gains 0.75. In a row of four the first inner voxel that turns gains 0.14 hop and the second 0.17. So one voxel's turning does help its neighbor's, at a tenth of the size that I gave. And the strict floor for the endless net stands.
- **For section 9CI.** With the best signs plain charges reach the very level of both rules on this block. From there the first voxel that takes up both rules costs 1.60, 1.17 or 1.40 hops, by the direction along which up and down are read. To open both turns of all four voxels to 60 degrees costs 1.54, 1.22 or 1.36. So the block has a hill like the one voxel with its neighbors. The fixed line Q478 had said that the first voxel costs something on this block too. By the letter it failed, since the line was about signs that are all alike. In substance it was right.
- **In the endless net the hill grows with the number of voxels that open together.** On closed nets of four, averaged over the phase that a charge picks up on its way round, it is 0.06 hop for each voxel at 60 degrees, with up and down read along a port (the check has 0.07 to 0.10, most of it with fewer phases, and along a cube axis as well). So the vacuum can not change all at once, and a patch has to begin it, as section 9CI says for other reasons.

## 7. "Spreads by itself" is a comparison (section 9CH)

The turn at a crossing is a number that I set, the same all the time. Nothing in the model lets it grow. What I compared are vacuums with different turns. "Downhill from no turn at all" says which way is down *if* a voxel's turn can give way. That it can is an assumption, and it belongs on the list of what is put in. The same goes for "takes the rule over from its neighbors" and for a vacuum that "takes up" exclusion: they say what lies lower, and not how a vacuum would get there. Question 124 of the living document asks *Grant* just that.

## 8. Smaller things

| what I wrote | what holds |
|---|---|
| "the sum misses it by 0.012 to 0.055 hop a voxel" (9CI) | For swaps of 0.5 to 1.5 at the balance. It is 0.133 at a swap of 2, and 0.087 at a store of 3.5. Next to the gap of 0.18 at a swap of 2 that is a lot. There the answer was open already |
| "By closed nets the gap goes from 0.145 to 0.136 from four voxels to six" (9CI) | The nets of six were averaged over two phases each way. With four phases, as for the nets of four, the check has 0.148 (*not redone*). So the gap does not shrink with size |
| At a swap of 2 plain charges "could gain about as much, 0.18 hop, as they lie higher without it" (9CI) | The two are not of one kind: the first is counted from a tile by itself, the second between closed nets. They can not be set against each other. That such charges run in step there, by tiles of four, stands, and so does "open" |
| "light runs" (9CH) | The charges give light no rest rate, on both sides of the balance and at it. Light's own field is not in this model. The note says so near its end, the title does not |
| The stiffness of the charges' phase, given as positive (9CH) | All of these figures are negative: half a turn across the block lowers the level by that much. What counts is that it goes to nought |
| "Three fail, each in one figure or one part" (9CH, on its fixed lines) | Two do. The third, Q467, a ceiling for the swap, fails as a whole: there is none. The section said so in the line itself |
| "At a swap of 1.5 each rule alone costs, and only the two together gain" (9CH, for blocks) | True for one voxel with its neighbors. On the block of four turning alone lies 2.7 hops under neither |
| "vacua of plain parts with light electrons that exclude have been published since 2011" (9CH) | Since 2003: Wen. In 2005 Levin and Wen had both on one net of plain parts, light and light electrons that exclude |

## 9. What stands

- One swap, one full turn, exactly for four ports; exclusion for every number of charges, with at most one on a voxel, to 13 figures; voxels of both hands.
- One light electron at the balance; the gain of 0.75 by one voxel among its neighbors, most at a third of a turn; the strict floor of 0.14; 0.157 times the swap squared where the swap is weak; that half a unit is needed and a whole one does worse.
- That a vacuum of charges that exclude lies lower than a plain one, by two estimates that agree to 0.03 hop. The check has 0.13 to 0.18 by its own code, and no other order that could undo it. "Comes by itself" stands as worded, with what is put in named beside it.
- What stood against these steps still does. The notch, the half unit and the balance are put in, and nothing here is a support for voxels.

## 10. What I ran

- `research/2026-12-23_spherical-voxel-working-scripts/checked/ck_exclusion.py`, with the routines of the three steps, so an error in those would not show here. That is what the other session's own code is for, and the two agree to all digits that both give. Outputs in `checked/out/exclusion/`, named by command. The figures above are filled in from them by `ck_exclusion_mknote.py`.
- **Two pictures are drawn anew.** In `notch/one_swap_one_turn.png` the window is now 90 to 150 degrees, and the words under the middle part say that it holds for a few charges only. In `byitself/exclusion_by_itself.png` the block of four now starts from the best signs, and shows its hill.
- **Not redone by me:** blocks of twelve voxels, voxels with room for four on more than four voxels, closed nets of six with four phases, the fifth block of eight.

## 11. Sources

- The check's reports: project files, `independent-audit/exclusion-higgs-2026-12-25/`, first `challenge-exclusion-and-weights/CHALLENGE.md`, then `voxel-turns-a-notch/`, `one-kind-of-voxel/`, `exclusion-by-itself/`, `room-for-four/` and `reruns/`.
- The three notes corrected here:
  `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`,
  `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`,
  `research/2026-12-25_on-this-voxel-exclusion-comes-by-itself-a-vacuum-whose-charges-exclude-each-other-lies-lower-than-one-whose-charges-count-plain-by-two-ways-of-weighing-but-that-no-two-share-a-place-is-put-in_result.md`.
- Wen, 2003, <https://arxiv.org/abs/hep-th/0302201>, "Quantum order from string-net condensations and origin of light and massless fermions"; Levin and Wen, 2005, <https://arxiv.org/abs/hep-th/0507118>, "Quantum ether: photons and electrons from a rotor model". *Both looked up on 2026-12-25, as summarized to me and not read in full.*
