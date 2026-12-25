# Does exclusion come by itself? A vacuum of charges that count plain in every way, weighed against one whose charges exclude each other. Definitions and tests

**Date:** 2026-12-25, 06:37Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, Q471 to Q478. **None is worked by script at this commit; section 4 says what is known or expected by head.** Paper only: exact levels of small groups of voxels, added up for the endless net. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* charges that hop from voxel to voxel, and the way each voxel sits. *Where:* the rules are local, on a voxel and at a contact. What is read off belongs to the endless net (Q471 to Q476), or to one voxel with its four neighbors and to a closed block of four (Q477, Q478). *How fast:* at rest. *How strong:* large signal. *Depends on our net:* yes. It is made for four ports at fixed places.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes turning come in whole and half units, and it turns strengths into rates.
**Put in by hand:** four alike ports; two patterns in which a charge can lie on a voxel; how much the voxel's store holds; how strongly a charge hops and swaps; half a unit of turning on the voxel and on the charge; that two charges on one voxel are never in the same place.
**What is asked, and not put in:** whether the vacuum lies lower if its charges exclude each other.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed. Energies are counted in plain hops.

---

## 1. What was asked

The coordinator, another Claude, picked this step at 06:22Z on 2026-12-25. It was the option I had recommended. It is not *Grant's* choice, and *Grant* can redirect it.

It goes back to two questions of *Grant's*. At 19:13Z on 2026-12-24: "if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?" At 01:48Z on 2026-12-25: "What does standard physics say that we aren’t looking at through a physical vacuum lens?"

In standard physics it is a law that electrons exclude each other. Section 9CH of the living document has a voxel on which it comes from turning, and a vacuum that gains by it. But two rules were put in there. This step takes both away and asks whether the vacuum would rather have them.

## 2. Four vacuums

The voxel is the one of section 9CH: four alike ports at fixed places, two patterns for a charge, a store $M$, a plain hop of strength 1 and a steered swap of strength $s$. It has four places for charges and holds two on the average. The balance is $M=4$.

- **Rule between voxels.** Each time a charge crosses a contact both voxels turn a third of a turn about it, right if their count of charges becomes odd, left if it becomes even. Charges on different voxels then count minus if they change places (section 9CG).
- **Rule on one voxel.** Two charges on the same voxel count minus if they change places there. It is either put in, or it comes from a second half unit of the voxel that turns by a third about a direction that belongs to the place a charge takes (section 9CH).

| Vacuum | Rule between voxels | Rule on one voxel | Charges |
|---|---|---|---|
| **both rules** | yes | yes | exclude each other everywhere |
| **turning alone** | yes | no | exclude each other between voxels only |
| **own rule alone** | no | yes | exclude each other on a voxel only |
| **plain** | no | no | count plain in every way. They only keep out of each other's place |

**One thing is left open by the word plain.** If charges only keep out of each other's place, it matters what counts as one place. That depends on the direction along which a charge's half unit is read as up or down. I take two directions, along a cube axis and along a port, and go each time by the one that lies lower.

**By itself** means here: the vacuum lies lower that way. If the turn of a voxel at a crossing can give way, it would come to rest there. This does not say how fast, and not whether there is a hill on the way. Q477 and Q478 ask about the hill.

## 3. How the endless vacuum is weighed

No exact answer is known for the endless net if charges count plain. So its level is added up from small groups.

- **A group** is a set of voxels joined by contacts, cut out of the net. Its lowest level, with two charges for each voxel, can be worked exactly.
- **What a group adds** is its level less what all smaller groups inside it add. The endless net's level for one voxel is the sum over all groups, each counted as often as it occurs (*standard*: a linked-cluster sum).
- **How far I go.** All groups with up to four contacts, and at the main settings with up to five and the closed ring of six. Up to five contacts there are 36 to 115 different shapes, depending on the direction for up and down.
- **How good it is.** With both rules the answer for the endless net is known, because charges that exclude everywhere fill levels one by one. There the sum up to five contacts is 0.052 hop a voxel too high at the balance with a swap of 1.5, 0.033 at a swap of 1, 0.012 at 0.5 and 0.022 at 2. With all groups of six it is off by 0.014 at a swap of 1.5. At a swap of 3 the sum does not settle, so I do not go there. It does not settle at stores of 2 or less either.
- **What counts is a difference** between two vacuums, worked with the same groups. To second order in a weak swap that difference is known for the endless net too. Plain charges lie 0.157 times the swap squared above those with both rules, and the sums give 0.096 with four contacts, 0.101 with five and 0.111 with six. So the sums say too little there, not too much.

## 4. Known or expected by head before this note was fixed

- **Known from section 9CH, by script.** At the balance with a swap of 1.5 the plain case lies 0.03 hop above the one with both rules on one voxel with its four neighbors, and 4.76 on a closed block of four. Turning alone lies 0.67 and 2.09 above, the own rule alone 0.75 and 5.49. On these two systems the plain case lay higher at every swap from 0.5 to 3. For the endless net a strict floor puts the own rule alone at least 0.14 above both rules, and does not settle the plain case.
- **Known by hand.** Where the swap is weak, voxels that turn lie lower in the endless net, and the rule on one voxel plays no part to second order in the swap. If there is no swap at all and the ports win ($M<4$), plain charges lie lower (*standard*, a theorem for hops that all pull one way).
- **Why the two rules belong together** (*by head*). Two charges come to a voxel by two ports, in the one order and in the other. By the rule between voxels these two ways count opposite, and by the rule on one voxel they do so once more. With both rules or with neither the two ways add up. With only one of the two they cancel, and that costs the hops their gain.
- **So I expect two effects.** One is this cancelling, which punishes each rule alone. The other is the gain of excluding between voxels, which is all there is at a weak swap. For the endless net I take over from the block of four how the gain falls behind the square of the swap, and get some 0.28 hop a voxel at a swap of 1.5. The sum should show some 0.2 of that.
- **A hill** (*by head*). If both angles open together, the two ways of the last point but one cancel in part on the way, although they add up at both ends. Whether that makes a hill depends on which effect is larger. On one voxel with its neighbors the cancelling is, on the block of four the gain is.
- **A wall** (*by head*). Where a voxel with both rules meets one with neither, two charges that go through the same contact one after the other count minus on one side and plus on the other. That costs something at each such contact. So a single voxel that takes up both rules among plain ones may lose, even where the whole vacuum gains.

## 5. The lines, fixed before any is worked by script

- Q471: "plain charges lie higher: at the balance with a swap of 1.5 the sum up to five contacts and the closed ring of six puts the plain vacuum 0.1 to 0.4 hop a voxel above the one with both rules"
- Q472: "at every strength: at the balance the sum up to four contacts puts the plain vacuum above the one with both rules at swaps of 0.5, 1, 1.5 and 2, and the stronger the swap the more"
- Q473: "on both sides of the balance: with a swap of 1.5 the sum up to four contacts does so at stores of 3.5, 4.5 and 5 as well, and less at 5 than at 4"
- Q474: "the rule on one voxel pays: at the balance with a swap of 1.5 the sum up to five contacts and the closed ring of six puts turning alone 0.1 to 0.7 hop a voxel above both rules"
- Q475: "it pays at a weaker swap as well: at the balance with a swap of 0.5 the same sum puts turning alone 0.002 to 0.03 hop a voxel above both rules"
- Q476: "only the two together: by the sum up to four contacts at the balance each rule alone lies above the plain vacuum at a swap of 1.5, and at a swap of 0.5 turning alone lies below it"
- Q477: "a hill or none: if both angles open together from no turn to a third of a turn at the balance with a swap of 1.5, the lowest level of one voxel with its four neighbors first rises by 0.2 to 0.7 hop, and that of the closed block of four falls all the way"
- Q478: "it does not begin at one voxel: at the balance with a swap of 1.5 the first voxel that takes up both rules among plain ones costs at least 0.2 hop if it is the middle one of five, and costs in the closed block of four too"

**What each outcome would show.** Q471 to Q473 holding: on this voxel exclusion is not a law that has to be put in. It is how the vacuum lies lowest, near the balance and at every strength worked. Q471 failing: exclusion has to be put in at that strength, and holds by itself at best where the swap is weak. Q474 and Q475: whether the voxel's own rule comes by itself too, or has to be put in. Q476: whether the two rules can come one after the other. Q477 and Q478: whether a plain vacuum would slide into excluding, or would have to start with a patch of some size, as a bubble does.

**What it cannot show.** The sums are estimates. They are not a proof for the endless net, and their error is judged on the one case with a known answer. That charges keep out of each other's place is still put in: charges that could pile up would lie far lower (section 9CH). Where the half units come from, and what holds the store at the balance, is not touched. Light's own field is not in it.

## 6. Sources

From the branch:

- `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`:78: "Where the swap is weak there is a full answer for the endless vacuum"
- `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`:89: "Open: would a vacuum of plain charges take up both rules at stronger swaps?"
- `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`:126: "That no two charges share a place is really put in."
- `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`:136: "Does it do so at the strengths used here as well, and does it take up the voxel's own rule?"
- `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`:91: "The notch is put in, and the medium would rather do without."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:36: "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3559: "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"

*Looked up on 2026-12-25, as summarized to me and not read in full:*

- Charges that exclude can lie lower than plain ones if the hops frustrate each other, and never do if all hops pull one way: Nie, Katsura and Oshikawa, <https://arxiv.org/abs/1401.2090>.

*Standard, from memory:* linked-cluster sums; the way to write charges that exclude with plain ones and signs (Jordan and Wigner, 1928).
