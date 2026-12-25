# Closing the loop: what is the least count of waves at which the charged waves hold light's line up and stay light on it? What is put in, and which count would be a miss. Definitions and tests

**Date:** 2026-12-25, 19:56Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eight lines, Q1344 to Q1351. **None is worked by a script at this commit;** section 6 says what is known by head, from print or from the steps before. Paper only: levels of fixed nets, sums over them, one small ring solved exactly, chance draws of a field that stands still. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* light's line, the waves that load it, and the light half of an electron. *Where:* the count is a number at one port. Whether a wave is light, and whether the line is free, exists only in the bulk. *How fast:* the vacuum at rest, with noise at all beats. *How strong:* large signal, because at the least count the noise is as large as the balance on a voxel can take. *Depends on our net:* worked on four ports. If voxels fill space as foam, as *Grant* leans to, read corners for ports.
**Inputs, named as Grant's ruling asks.** **Planck's constant.** It makes the noise. Also: charge in whole units, the known charges of the 24 known kinds, the electron's weight against the coat's 174 GeV, equal top speeds of electron and light. **Not put in: the strength of light or of any other force, and the voxel's size.** Those two come in only at the end, in the count that the loop is held against.
**Working assumption** (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one. Needed here twice, since a light half is one wave over all voxels and the noise at a port is the whole vacuum's. *Against it, as an estimate:* the draws give every port an angle of its own that stands still.
**Put in by hand, and by whom.** Four ports (*Grant*, working assumption). Lanes with room for one line each, open to every wave (*Grant*'s choice of 16:28Z), and no price on a line. The row of waves at a port with its dials (section 9DL to 9DP): what it costs a wave to sit on a voxel, four hops; how strong a step along the row is; how much it favors one hand; how strongly a crossing ties the spin to its way. That all three forces' lines are held by these waves and by nothing else (section 9TA). That the vacuum would use the least count that works (*mine*).
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*'s question behind this walk, 16:10Z: "No, we need to keep drilling in on the 68:1 ratio." The four steps before found that 68 can be a count of loads, and that nothing yet picks the count (sections 9TA to 9TD). I offered to close the loop, and the project's coordinator picked that at 19:38Z. It is not *Grant*'s choice, and *Grant* can redirect it. The coordinator's words: "The weight lane's newest step (living document 9DP) finds that 1/137 asks for 13 to 18 waves on each side of a port and that one sort of barrier loses nothing to the noise, so start from its figures. Say beforehand what count would be a miss, and state which of the loop's numbers are put in."

**The loop, for an electron.** An electron can be light only while its two halves hardly meet, and that hangs on a balance on every voxel. The noise of the line that it ends shakes this balance. What keeps the line quiet is its stiffness, and the stiffness is made by the waves themselves, the electron's among them. Few waves, soft line, much noise, no light electron. So there should be a least count. If the vacuum used just that count, 68 would follow from the loop.

In circuit words: the loads are the only thing that holds the supply rail, and the rail's ripple decides whether the loads can run. The question is the least number of loads at which that comes up and stays up.

## 2. What I found while reading, before any test

- **The textbook's own version of this question has an answer in print.** Take light on the usual net with no stiffness of its own at all, and only electron waves on it. With fewer than about 30 kinds of electron they all turn heavy. With more they stay light and the line stays free, and the change is sudden (*published*, 1989: Phys. Lett. B 232, 235, abstract read). For three colors in the place of light it takes 52 ± 4 (*published*, 2012, arXiv:1208.2148). There the clock runs in steps as long as a contact, and that takes the place of a store of the line's own.
- **Noise does kill light halves at the end of a row** (*published*). In the theory of quarks on a coarse net, about 1 GeV to a step, more waves in the row no longer help, and a rest of the weight stays (arXiv:hep-lat/9909049).
- **The weight lane's figures** (sections 9DO and 9DP). Two sorts of row. *Even:* both hands' steps have one sign, and the noise takes nothing from the isolation until the balance is off by 1.25 hops. *Twisted:* opposite signs, and the noise eats the isolation from the start. 1/137 asks for 13.5 to 14.4 waves a side in the even sort and 17.2 to 17.9 in the twisted one, for steps of one hop.
- **What it had put in:** the measured strengths of all forces. That is what closing the loop has to replace.

## 3. Definitions

- **Count, $N$:** waves of each kind on each side of a port, one behind the other. Not both sides together.
- **Loads:** the 24 known kinds, three families, with their true charges. On the voxels' own net run the left halves, on the net of the gaps the right ones. Each net's line is held by its own waves (section 9DO).
- **Strengths from the loads alone.** With $w$ for what one wave of charge one adds to one over a force's strength, a half feels a noise in proportion to $J/(Nw)$, and $J$ follows from the charges only (*by head*): **left quark 7/12, right up 1/2, right down 11/24, left electron and neutrino 1/4, right electron 1/8.**
- **Slow noise:** what is left of a contact's noise when the lane's own fastest trembling, a quarter one line, a half none, a quarter one line back, is taken off. That part weakens every crossing alike and is in the hop already.
- **Miss:** how far the balance on a voxel is off, in hops.
- **The loop closes at $N$** if (a) light's line is free, (b) every one of the 24 kinds keeps one light half at the far end of its row in the noise, and (c) a small extra jitter comes back smaller after one trip round the loop.
- **Least count:** the least $N$ from which on the loop closes.
- **How (b) is read.** *First order:* the miss that the noise makes, with moving waves and the push between charges, is smaller than what a row can take: the sum of its two steps for the even sort, their difference for the twisted one. *Draws:* a closed net of 54 voxels, a noise as the loads' own line has it, drawn by chance and standing still, twelve draws. The least count is where half of the draws still have the light half.
- **Steepness** is set at each $N$ so that the row gives the electron's weight, 12.74 nepers in all.

## 4. What counts as a hit. Fixed now

1. **What is read:** the least count for all 24 kinds, with the wave's store at four hops as in all rows so far, nothing trimmed.
2. **The main case** is the even sort with most of a step through the ports, steps of one hop. Both come from the other thread's work, before this question came up. 1/137 asks there for 13.6 waves a side. **Hit: 11.5 to 15.6,** which is 15 per cent either way. **Miss: everything else.**
3. **The twisted sort** at one hop, where 1/137 asks for 17.3: 14.7 to 20 would be a lead and no hit, because that sort gives quarks some 270 times too much weight beside leptons (section 9DP).
4. **To set the count the match has to last.** The strength of a step is put in by hand. If the least count and the count from 1/137 agree at one strength only, and part by more than 15 per cent elsewhere between half a hop and two, the match is an accident of that dial. By head there is such a place in the even sort, near half a hop, with 10 against 11.
5. **Allowed counts:** the whole number itself, for the loads as they are known. No multiples. **Not allowed, by name:**
   - *both sides together.* By head I expect about 6.8 a side in the main case, and twice that is 13.6;
   - *fewer families,* or electrons only. By head these give 16 for one family, 11 or 12 for two, and 10 or 11 for electrons alone;
   - *the published 30,* which is twice 15. It counts kinds of electron on another net;
   - *another store or another step* chosen afterwards.
6. **Odds of an accident.** If the least count lay anywhere between 2 and 40, evenly on a log scale, the main window would be met in 10 of 100 cases, one of the two sorts' in 20.

## 5. The lines, fixed before any is worked

The textbook net, as a test of my rule of thumb:

- Q1344: "on the usual net with a clock in steps and nothing on light's line but light electrons, at the published least count of 30 kinds, a ring's flux jitters by 2 to 5 square radians, four to ten times what a plain line bears at its edge; so the rule of thumb of section 9TD does not carry over to a line that is nothing but its loads"
- Q1345: "one over light's strength there, for a wave eight steps long, lies between 5 and 12"

The lane, solved exactly:

- Q1346: "on a closed ring of four voxels, with lanes that hold one line, none or one back at no price, and with 4 to 16 kinds of wave, what the slow noise takes from the ring's average falls by a factor between 1.7 and 2.3 from 8 kinds to 16; so a line with room for one line in a lane needs no store of its own, against what section 9TA said"

The loop:

- Q1347: "the main case: the least count for all 24 kinds is between 5 and 8 waves a side, by first order and by draws, and for the electron's two halves alone between 3 and 5; so it is a miss, by about a factor of two"
- Q1348: "the twisted sort with steps of one hop: between 14 and 24 by first order and by draws, so near the 17.3; but with steps of two hops it is under 17, where 1/137 asks for about 33, and with steps of half a hop no count does it"
- Q1349: "in the even sort the least count and the count from 1/137 meet at one strength of a step only, between 0.3 and 0.7 of a hop, and from three quarters of a hop on the least count is the smaller one by more than 15 per cent; with the wave's store that suits it best, steps of one hop close the loop from 3 to 6 waves a side on"
- Q1350: "the loop does not break down suddenly above its least count: a small extra jitter comes back with less than half of its size there and with less than 0.15 at 13.6 waves a side; light's own line goes only after all quarks have lost their light halves"
- Q1351: "at the least count of the main case one over light's strength at the voxel would be 40 to 70, against 113; so the loop gives a ceiling for the strength of light, some two times ours, and no value"

## 6. What I know before any is worked

- **From the stored figures of sections 9DO and 9DP, by head.** One wave of the main case adds 0.531 to one over a strength, and strength one shifts the balance by 6.32 hops on a line of loads. So a left quark's miss is $6.32\times\frac7{12}/(0.531N)=6.9/N$ hops. The row can take $0.9\,(1+e^{-12.74/N})$. They meet at $N=6.8$, and for the left electron at 3.3. For the twisted sort the miss is $8.6/N$ against $0.9\,(1-e^{-12.74/N})$, which gives 21, and with steps of two hops 13. With steps of half a hop the miss is always the larger. For the even sort with steps of half a hop it is about 10. **So Q1347 and Q1348 are half known.** What I do not know is what the draws say, where the first order has been wrong by factors before (section 9DO), what the loop's own feedback does, and whether the line is free there.
- **I expect a miss.** The twisted sort may well come out near 17, and rule 4 is there because of that.
- **For the usual net** (*by head*): on electron waves alone the net's stiffness for short waves is some 0.15 for each set of four kinds, so a ring jitters by some 27 square radians over the number of sets. At 7.5 sets that is 3.6.
- **The noise's bill does not hang on the count** (*arithmetic*, first order). More waves make the line stiffer in the same measure as there are more of them to be shaken. So the crossings lose the same number of hops at each contact whatever $N$ is, and only the share of a single wave falls as $1/N$. The $J$'s of all halves on the voxels' net add up to 12, one for each of the 8 + 3 + 1 parts of the forces' fields there, and on the gaps' net to 9, one for each of 8 + 1.
- **What would speak against the whole idea:** that the vacuum uses the least count. Nothing I know of says so. A vacuum with more waves lies lower, not higher.

**Energy.** By the rule that *Grant* agreed to at 17:23Z the result has to say what goes in, what is stored and what goes out, and what pays for any gap.
