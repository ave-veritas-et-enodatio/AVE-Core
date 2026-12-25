# What an independent check corrects in the step on what sets the vacuum's bias

**Date:** 2026-12-25, 17:32Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** correction note, hypothesis level. *Mine*, on faults found by another session of this project. Paper only. No engine, nothing stepped in time, no file on `main` edited, no claim minted.
**What it covers.** Section 9KA of the living document, lines Q1100 to Q1113: `research/2026-12-25_noise-at-a-voxels-edges-can-hold-the-vacuums-bias-on-or-off-but-not-make-it-small-only-a-push-that-feeds-itself-can-for-electric-charge-the-vacuum-is-locked-for-the-weak-label-linked-and-the-electron-gets-no-small-mismatch_result.md`.
**Whose choice.** The project's coordinator asked for the check at 16:50Z. *Grant* has not chosen it.
**What kind of check.** Another Claude session wrote its own code from the test note before it opened mine, reran my seven scripts, and gave its six larger faults to a second pass that tried to refute them. All 1,054 stored numbers come back. One fault was refuted, the other five stand in whole or in part. No person has checked this step. I tested each point again with my own code (`bias/bi_audit.py`), and all hold.
**Tags and inputs:** as in the note that is corrected. **Planck's constant** is an input. *Working assumption (Grant, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.*
**Nothing is said of what is inside a voxel.**

## 1. In short

- **The answer stands.** At one voxel's edges noise is a switch for the vacuum's bias and no dial. To land on 174 GeV it would take a balance to 20 digits with voxels $3.5\times10^{-29}$ m apart, 18 to 19 at $5\times10^{-28}$ m, and 33 at the Planck length.
- **The title said too much.** "Only a push that feeds itself can" should read: *of the ways looked at, only that one stands with what is measured.*
- **"Noise holds the bias off on four ports"** is so for equal hops, and for the square term alone (section 2).
- **One source did not say what I cited it for:** the speed of the W and the Z (section 3). The verdict has better ground.
- **1 in 27 has a second trim beside it, 1 in 19.** Together they are 1 in 485, or 763 at the Planck length.
- **A weight that is there** is multiplied by 1.018 and not by 1.82 (section 4).
- **Two slips in the scripts** move figures by up to a fifth and no verdict (section 5).

## 2. Four ports: the hops, and a term that I dropped

**The ratio of the hops.** A contact of the four-port net has a straight hop and a crossing one, which joins the part of a wave that is alike at all ports to the part that carries the port's direction. I had them equal, since a contact then joins just what comes out of its two ports. I did not say that the side which noise takes hangs on it.

| crossing hop over the straight one | the sea's answer over a plain wave's |
|---|---|
| 0.5 | 0.106 |
| 1 | 0.281 |
| 2 | 0.552 |
| 4 | 0.925 |

To push the bias on, it has to pass 0.54, 0.56 and 0.78 at the three spacings. It does so from a ratio of 1.94, 2.06 and 3.16 on. So the side is a matter of how a contact is made, as the note says in general, and not of four ports as such.

**The first-order term.** On that net the filled sea leans toward one sign of weight before there is any, by 1.694 for each voxel. For a bias that makes weight, its energy then has a term that is not square but straight. At 174 GeV it is $6.3\times10^{10}$ times the square one at $5\times10^{-28}$ m, $8.5\times10^{11}$ times at $3.5\times10^{-29}$ m and $1.3\times10^{18}$ times at the Planck length. I had left it out and did not say so where it counts. With it, noise pushes the bias on, for one sign, to the voxel's own level.

A weak label on one half forbids that term. But it forbids the net's own level of four hops as well, on which the single electron wave rests. **So this net can not carry the weak label.** The row "four ports, holds the bias off" is about the square term alone, and a net that could carry both is not known on this branch (section 9HD).

*What does not move:* off, on or a balance to many digits. That holds for any energy that is smooth in the square of the bias.

## 3. The W and the Z in a crowd of loads

I wrote that the W and the Z keep to light's speed "within 4 parts in $10^{13}$" and cited <https://arxiv.org/abs/hep-ph/0403116>. That paper has no measurement on the W or the Z. The figure comes from antiprotons against hydrogen ions and is carried over to the bias's own field by a change of coordinates. The frozen words of Q1103, "known to better than 1 part in $10^9$", have no source either. I take both back.

**The plainer ground.** When a top quark decays, seven in ten of the W's are long ones ($0.693\pm0.014$, <https://arxiv.org/abs/2005.03799>). They leave with some 68 GeV of momentum. If long parts ran at 0.577 of light's speed, those W's would seem to weigh 47 to 58 GeV, by what one holds fixed, and not 80. So the crowd stays out.

## 4. Smaller corrections

- **Q1113** holds only with a clause that I had left out: "and stands with what is measured". By its letter the crowd passes too, with a trim of 1 in 21 to 39. *The count is now:* ten of the fourteen lines hold, two more with a restriction (Q1103, Q1113), and Q1100 and Q1105 fail in one clause each.
- **What I did not look at, and did not name:** a likeness that forbids the square term (supersymmetry), a level that runs down by itself (relaxation), very many kinds of particle. Two balance points that merge fall under my own definition of a push that feeds itself. They ask for 1 part in 482, 688 and 2,878 at the three spacings, so at the Planck length they break the rule of 1 in 1,000.
- **Noise and a weight that is there** (Q1112). 1.82 is what the sea leaves on a voxel for each unit of weight. A push of a hundredth of a hop multiplies the weight by one and a hundredth of that, 1.018. That nothing is added stands. The push itself is put in and not worked from the noise.
- **Linked or locked.** For the weak label the two are one phase: one can go from one to the other without any sharp change (*published, Fradkin and Shenker*). My result note says so, the living document did not.
- **"One electron stands out from the vacuum only because the bias is on"** was attacked and stands as marked, by head. Worth adding: that charges come in whole counts does not hang on the bias.

## 5. Two slips in the scripts

- `bi_more.py`, part 4: the second step of the growth law takes 49/6 for each kind of load, and I had 49/3. The push's strength at the voxel in the usual counting is 0.043 to 0.046 at $3.5\times10^{-29}$ m, and not 0.045 to 0.048.
- `bi_pull.py`: the short formula for lines had lost a half. The trims are 1 in 397, 447 and 721, and not 335, 377 and 607. A full sum at one point gives 114, the formula with the half 112, without it 95.

The scripts and their stored outputs stay as they were, so that the note can be filled again from them. The right figures are in `bias/out/audit.json`.

## 6. Energy ledger of the corrected step

*Added after. At rest, voxels $3.5\times10^{-29}$ m apart, counted from the vacuum with the bias off (`fade/fa_ledger.py`).*

- **In:** nothing. The noise is the vacuum's own, and no power can be drawn from it.
- **Stored:** half a quantum in every wave, $6.6\times10^{12}$ GeV a voxel for each kind of plain wave. In the bias's bowl $-1.0\times10^{-30}$ GeV a voxel, if it has the textbook's shape.
- **Out:** nothing at rest. The bowl's share went off as heat when the bias came on.
- **What pays for the gap:** of the noise, $5.0\times10^{-10}$ GeV a voxel hangs on the bias at 174 GeV, $4.9\times10^{20}$ times the bowl's share. *That gap is the balance to 20 digits.* With a plain bias the voxel's own make has to pay it, set by hand. The pairs of a push that feeds itself keep it from opening. The push of a hundredth of a hop in Q1112 is $4.2\times10^{10}$ GeV put in by hand, and I did not work where it would come from. The noise of one kind of wave is 97 digits over what is measured of the vacuum as a whole, and nobody knows what pays for that (*standard*).

## 7. What changed elsewhere

The living document in sections 1, 6 and 9KA, in rows and questions that quote them. The step that rests on this one (section 9KB) was worked with the corrected figures.
