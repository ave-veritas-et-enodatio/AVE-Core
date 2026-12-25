# What an independent check corrects in the two steps on the pointer and the field lines

**Date:** 2026-12-25, 20:34Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** correction note, hypothesis level. *Mine*, on faults found by another session of this project. Paper only: lowest levels of small fixed pieces under fixed rules. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**What it covers.** Two sections of the living document: 9CJ, a pointer on each voxel, and 9CL, an electron's own field lines as the pointer. Section 9CM leans on both, so it is looked at too (section 6). It goes on from the note on sections 9CG, 9CH and 9CI: `research/2026-12-25_what-an-independent-check-corrects-in-the-three-steps-on-exclusion_note.md`.
**Whose choice.** The project's coordinator picked the check. *Grant* has not chosen it and can redirect it.
**What kind of check.** Another Claude session wrote its own code from the test notes before it opened mine, ran all saved scripts again, and gave its faults to a second pass, with code of its own again, that tried to refute them. No person has checked these steps. I ran the second pass's programs again for eight of the figures below, and where my own script of section 9CM asks the same question it gives the same number to six digits.
**Tags.** *Kind:* charges that hop from voxel to voxel, with a pointer on the voxel or with lines on the contacts. *Where:* one voxel among its neighbors, and once a small net with closed rings. *How fast:* at rest. *How strong:* large signal. *Depends on our net:* the numbers do. That the rule for lines is exact does not.
**Inputs, named as Grant's ruling asks.** Planck's constant. Nothing new is put in.
**Energy in, stored and out.** Everything here is a lowest level of something at rest, so nothing flows in or out. Where one rule lies lower than another, that is a comparison of two media. No light and no heat is counted, and nothing twice.
**Nothing is said of what is inside a voxel.** Energies are in units of a hop, and the swap is 1.5 hops throughout.

## 1. In short

- **What stands.** The rule itself: a crossing counts minus if the lines at the ports before it are odd in number, at both of its voxels. It gives exclusion exactly, on any net, in any order of the ports, with two contacts between the same voxels and with odd rings (then with a quarter turn). All eight fixed lines of section 9CL hold, all 98 of its outputs came back to the last digit, and so did the exact part of section 9CJ.
- **What does not: that a voxel settles on it "by itself".** I had taken that back already, with 0.11 hop as the most that a freer crossing gains. It is far more, up to 1.17 hops (section 2). Exclusion is not even a resting place among such rules.
- **In favor** (section 3): on a net with two closed rings, voxels that read only their own lines end on exclusion as well, and voxels that read only their own number of charges do not. So among rules that only count a phase it is the lines that do it.
- **"What keeps two electrons apart is not on the electrons. It is in the lines" says too much** (section 4). That no two share a place, that two on one voxel count minus, and half a unit of turning are put in on the charges. What the lines add is the sign between voxels.
- **What it means for the next step.** All that an electron needs for exclusion on its own voxel is still put in by hand. A thing that is two ends at once would bring it along, and that is what comes next.

## 2. What lies lower than exclusion

One voxel, its four neighbors, ten charges, two charges on one voxel count minus already. Level against charges that exclude each other ($-44.184169$), in hops:

| what a crossing may do | reads how many lines there are | reads only odd or even |
|---|---|---|
| count a phase by the lines | 0 | 0 |
| the same, and by the place on the neighbor | $-0.018$ | |
| the same, and by the place on the middle voxel | $-0.170$ | $-0.111$ |
| the same, and by both places | $-0.748$ | $-0.468$ |
| move the charge among its four places, by the lines | $-1.169$ | $-1.022$ |
| the same, kept alike under all twelve turns of a voxel | $-1.167$ | |
| move it without reading the lines | $+0.654$ | |

- **My 0.111** (section 9CM) is the third row, right-hand column. The figure is right. It is not the most.
- **Of the 0.748, 0.443 is a better contact,** which charges that exclude get as well. The other 0.305 comes from leaving exclusion.
- **Symmetry does not save it** (row six). And a turn of a hundredth of a radian already lies 0.033 hop lower, so exclusion is no resting place among these moves.
- **It takes the lines, though.** Moves that do not read them stay 0.654 above.
- **For the pointer of section 9CJ** the check has 0.015 to 0.06 hop, for moves that also know how the charge lies on the voxel. Without the voxel's own rule for two charges no pointer comes at all.
- *Open:* whether any of this lies lower in the endless vacuum. By head it does not, where rings are held as firmly as in section 9CM: then a crossing can read the lines only as the rings do.

## 3. With closed rings

- **The net.** Two voxels, each joined to the same three others, so two closed rings; ten charges, lines counted odd or even, 739,024 states. Here a line no longer says how many charges the neighbor has, as it does on the small star. *The check's; I read its program and did not run it again.*
- **Voxels that read only their own lines** end on exclusion from four of five random starts, within $2\times10^{-6}$ hop. The fifth stops 0.037 above. None goes lower.
- **Voxels that read only their own number of charges** stay 0.175 above.

## 4. What is put in on the charges

- **Three things go in with each charge:** that no two share a place, that two on one voxel count minus if they change places there, and half a unit of turning. Without the second none of my own 14 starts took up the minus. I had named it as a condition, and yet written that what keeps two electrons apart is not on the electrons.
- **So the belt is not decided either.** I had written that section 9CL "shows one thing that can decide" whether one full turn counts plus or minus: the electrons that fill the vacuum. But half a unit on each of them is put in, and with it the minus of a full turn. It can not come out as a result.
- **Nothing in the model lets a voxel change its phases.** A computer lowers them. "Settles", "takes up" and "went over" say what lies lower, and not what a voxel would do.

## 5. Smaller things

| what I wrote (section 9CL) | what holds |
|---|---|
| a lone electron lies 0.995 hop higher if light's ring currents do not carry the signs | That is the cage of ten voxels. In the endless net it is at least 2 hops if light is stiff, in any order of the ports (*by hand; I went through it*): a crossing leaves the rings alone only if its port comes first at both voxels or last at both, so the free contacts lie in single files. *My conclusion gets stronger* |
| with room for three or more lines on a contact electrons move there | Read off the cage. In the endless net it takes some four to six (*a guess of the check's*) |
| 192 levels of two charges, each exactly once | They come out without the rule as well. The number for eight charges is the one that tests it |
| with 5, 6, 7 or 9 charges on the five voxels something else lies lower | With 8 as well, by 0.00001, if a crossing reads how many lines there are |
| all 12 starts that read the number of lines end within $10^{-11}$ hop | One of them $1.4\times10^{-11}$ away |
| "Left to itself, a voxel that can read the lines takes up this rule" (picture) | "Of all rules that read only the lines, this one lies lowest". Drawn anew |
| the count that all of matter ends | It brings strings with half a turn round them, which neutrons and neutrinos would feel. That stood in the note and not in the section. *Since worked in section 9CM* |

## 6. What it means for section 9CM

- **One sentence there uses such a crossing:** the 0.11 hop. It is now given with the rest of the table.
- **Its main results do not lean on it.** That matter's loose ends are odd in number, that the vacuum may let go of ends in even numbers only, and how firmly the rings hold, all go without "by itself". And its theorem goes further than any of the figures above: with all signs free the plain vacuum lies lowest, on any net, with no minus and no half unit.

## 7. What I ran

- The second pass's `run.py`, `near.py` and `stat.py`, eight runs, compiled anew. All figures came back. Their outputs are in `research/2026-12-23_spherical-voxel-working-scripts/checked/out/lines/`. The programs are the check's and stay in its folder.
- Not run again by me: the net with two rings, the moves kept alike under twelve turns, the place on the neighbor.
- The picture, `research/2026-12-23_spherical-voxel-working-scripts/fieldlines/lines_are_the_pointer.png`, with one heading changed.

## 8. Sources

- The check's reports, project files: `independent-audit/field-lines-2026-12-25/CHECK.md`, then `challenge/CHALLENGE.md` there, and for the pointer `independent-audit/exclusion-higgs-2026-12-25/challenge-pointer/CHALLENGE.md`.
- The two notes corrected here:
  `research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`,
  `research/2026-12-25_an-electrons-own-field-lines-can-do-the-whole-job-of-a-voxels-pointer-and-a-voxel-settles-on-the-minus-by-itself-but-neutrons-and-neutrinos-ask-for-a-line-that-every-piece-of-matter-ends_result.md`.
