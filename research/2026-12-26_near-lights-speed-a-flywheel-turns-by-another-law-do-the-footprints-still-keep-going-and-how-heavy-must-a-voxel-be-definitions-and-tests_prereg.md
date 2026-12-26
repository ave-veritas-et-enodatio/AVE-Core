# Near light's speed a flywheel's energy grows by another law than the one I used. Do the footprints still keep going, and how heavy must a voxel be? Definitions and tests

**Date:** 2026-12-26, 13:41Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine* and un-audited. Five lines, Q2140 to Q2144. **None is worked by script at this commit;** section 3 says which numbers I knew. Paper only: levels of waves on a foam and sums over a foam. No engine, nothing followed in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* lines that count only odd or even, and a voxel that turns. *Where:* the bulk. *How fast:* at rest, but a voxel's rim runs at up to light's speed. *How strong:* whole units. *Depends on our net:* the numbers do (Kelvin's foam, three foams without order).
**Inputs, named as Grant's ruling asks.** Planck's constant. The electron's weight, a measured number. That 24 kinds of particle with half a unit are known. Light's speed.
**Put in by hand:** all that section 9PN puts in, with a voxel's *weight* in the place of its inertia.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *By hand*: worked on paper before this commit. *By head*: an estimate. Energies are in *pairs* on the mean wall (194 J with walls alike, 199 J by area, at $3.5\times10^{-29}$ m) or in *beats* $\hbar c/d$, 903 J, 4.67 and 4.53 pairs.

## 1. What is asked, and why now

Section 9PN bounds a voxel's inertia from below by light's speed: its rim, half a distance $d$ from its middle, must not outrun light. **That step has a hole, and I found it myself at 13:36Z.** I had taken the energy of a flywheel as $J(J+1)\hbar^2/2I$ right up to where the rim runs at light's speed. That is the law for slow ones. A ring of weight $M$ and radius $r$ has (*standard*)

$$E(J)=\sqrt{M^2c^4+J(J+1)\hbar^2c^2/r^2},$$

and its rim never reaches light's speed, *however light the ring is.* **So light's speed alone sets no least inertia.** What it sets is the most that turning can cost, $2\sqrt{J(J+1)}$ beats, for a ring without weight. That is twice what section 9PN took at its bound. *Grant* was told at 13:16Z that 24 kinds are enough "if nothing outruns light, however short its wave". The part about electron waves stands. The part about the flywheel needs a weight.

**So: how heavy must a voxel be, with the right law, for the footprints to win?** *Whose choice:* mine. I had told the coordinator at 13:30Z that I would ask for the electron alone; that comes along as the last line.

## 2. Words, defined

- **Kind, step, pair, price, footprint, dark vacuum, vacuum full of footprints, cap, the two ways of adding up:** as in section 9PN. Steps are at the cap of Kelvin's foam, 0.850 and 0.849 of a pair. The electron's price is set from its own level.
- **Weight $m$:** a voxel's rest energy in beats, all of it at the rim, half of $d$ from the middle. *Its cost of turning* is $F(J)=\sqrt{m^2+4J(J+1)}-m$ beats. Slow, that is $J(J+1)\hbar^2/2I$ with $I=m/4$ of $\hbar d/c$. The rim of a ring is the easiest case: a shell of the same weight has 2/3 of that inertia, a solid ball 2/5.
- **How a voxel is counted now:** its walls' halves in full as before, with $F$ in the place of the slow law, and with the halves of the ends that sit there drawn by chance, an even number of all halves together. An end's and a half's own cost is what one more half costs on such a voxel on the mean.

## 3. What is known already, and which numbers I had seen

- *Section 9PN,* slow law, 24 kinds, steps at the cap: the lead is 3.04 pairs a voxel at an inertia of 1.045 $\hbar d/c$ with walls alike, 1.98 at 0.8, $-0.47$ at 0.5, 4.77 at 2, where the two ways differ by 1.8, 3.8, 13 and 0.3. By area 3.55 at 1.028, 2.63 at 0.8, 0.44 at 0.5, 5.25 at 2.
- *A quick look without lines,* 13:24Z to 13:28Z: fewer kinds are needed the harder a voxel is to turn. The two vacua are level with 8 to 9 kinds at 2 $\hbar d/c$, with 4 at 5, with 2 at 10, and with the electron alone at some 21. For one kind 8 to 15 in 100 of the time integrals were missing. *Another lane's simpler sums* (13:31Z) put that at some 30.
- *Section 9WC:* a voxel that sways drags along 0.91 beats of light's inertia for each kind of wave like light, and 0.06 for each kind of two halves with a tie of 1. With twelve and twenty-four of them that is 12.4 beats.

## 4. By hand, before the lines were fixed

- *The full vacuum.* $F$ bends down as $J(J+1)$ grows. So it lies under each straight line that touches it, and the vacuum full of footprints lies under the one with the slow law of that line, plus what the line has at $J=0$. A ring without weight touches at the same inertia as in section 9PN, 1.05, and the constant is half of its whole cost, some 9.5 pairs.
- *The dark vacuum* loses too. Its pairs make one whole unit on both voxels three times in four, and each unit costs 2.83 beats without weight, against 0.96 there. That is some 6 pairs a voxel.
- *By head,* the lead with walls alike: some 0.3 without weight, 2 at 0.9 beats, 3.4 at 4.2 beats, give or take 1.

## 5. The lines, fixed before any of it is worked by script

- **Q2140, it decides:** "with the right law for a flywheel, for every weight from 2 beats up, 24 kinds keep the vacuum full of footprints under the dark one on Kelvin's foam, by more than the two ways of adding up differ for the slow law that touches it there, with walls alike and by area". *If it fails, the yes of section 9PN holds only from the weight on where this begins to be true*
- Q2141: "with no weight at all the two vacua lie within 2 pairs of each other, with walls alike and by area", *so that light's speed alone does not decide it*
- Q2142: "with the slow law put in, the new way of counting gives the numbers of section 9PN back to 0.05 of a pair; and on the four voxels round a corner, with all states counted, it misses the exact level by less than 5 in 100 of what the lit walls cost, without weight and at 2 beats"
- Q2143: "a voxel with the 12 beats that all the known waves make it drag along (section 9WC), spread over a shell, has a lead of over 4 pairs and over five times what the two ways differ on Kelvin's foam, and of over 3 on three foams without order, with walls alike and by area"
- Q2144: "with less than 1 in 1,000 of each time integral missing, the electron alone, with its positron and no other kind, keeps the footprints going on Kelvin's foam from an inertia between 15 and 40 $\hbar d/c$ on, with walls alike and by area"

*Could hardly fail:* the first half of Q2142, and Q2143 on Kelvin's foam. *Open to me:* Q2140, Q2141, the second half of Q2142. *Order:* Q2142 first, then Q2141 and Q2140.
**Q2140 goes to a second reader, who gets the question and not my numbers.** What *Grant* was told is put right whatever comes out.

## 6. What it can not show

That a voxel's unit is a turning of its body. If it is an inner label, it has no rim and no such law, and what one unit costs is a free number. What a voxel weighs. That what it drags along when it sways is what it turns with. What makes the minus (question 154).

## 7. Sources

- Sections 9PN, 9PM, 9WC and 9UE of `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`, question 259.
- *From memory, not opened for this note:* the energy of a ring that turns near light's speed, textbook special relativity.
