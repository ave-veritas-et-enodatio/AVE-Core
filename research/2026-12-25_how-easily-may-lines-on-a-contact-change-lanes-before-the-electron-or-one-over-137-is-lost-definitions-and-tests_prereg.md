# How easily may lines on a contact change lanes before the electron or 1/137 is lost? Definitions and tests

**Date:** 2026-12-25, 01:47Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Five lines, Q272 to Q276. **None is worked by script at this commit;** section 6 says what is known or expected by head. Paper only: levels of fixed media and least values of fixed functions. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* several lines side by side on one contact. *Where:* a contact in the bulk of the grain. *How fast:* at rest, and slow against the grain. *How strong:* small signal. *Depends on our net:* worked for the cubic grain of section 9CD; the four-port and three-port nets by the same formula.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight, and the electron's top speed set equal to light's.
**Labels.** *Grant*: Grant's own words. *Mine*: un-audited. *By head*: worked without a script. *Standard*: textbook or published. *Bookkeeping*: could not have failed.

---

## 1. What is asked, and by whom

Section 9FD of the living document found that 1/137 asks for a contact with room for some 40 to 60 lines, and that one light electron stands beside them. It took for granted that every line stays in its lane. By head it named a hazard: if lines changed lanes freely, a second line could not go on beside a first. **How much changing of lanes can the medium bear?**

*Grant has not chosen this step.* It was offered on a card and is worked while Grant is away. *Whether lines change lanes at all is not known.* I put in a rate and ask how large it may be. That is a demand on the medium and no mechanism.

## 2. Words, defined

- **A contact with lanes** has $N$ places side by side between two grains. It has two **mouths,** one at each grain. A line goes in at a lane of the first mouth and comes out at a lane of the second.
- **A straight line** comes out at the lane it went in. Two lines cross if their order at one mouth is not their order at the other.
- **The rule of section 9CA:** each crossing counts minus. Crossed lines may be cut and rejoined on the spot. So a contact is told by which lanes are taken at each mouth, and by no more.
- **A further line** goes on as a straight one, in any lane alike, or comes off so.
- **The swap rate** $g$: a line moves one of its ends to a free lane next to it, with the energy $g$ for the move, at either mouth. Energies are in $v\hbar/a$.
- **A row** has its lanes side by side, two neighbors each. **A bundle** has them packed as a honeycomb's cells, six neighbors each, 37 lanes.
- **The strength of a contact,** $s$: how readily a further line goes on, over its value with no swaps at all.
- **The limit:** the largest $g$ at which the state of least energy still has $s\ge\frac12$.

## 3. What swapping does, by head

1. **Why the minus matters here.** Lines whose crossings count minus keep out of each other's way in lanes, as electrons do. If all lanes run into one, only one line fits. Without the minus lines would gladly share, and swapping would do no harm. So the rule that gives half spin and exclusion is the rule that asks for lanes.
2. **The charge stays whole and light stays light in kind.** Changing lanes never changes how many lines are on a contact. So it is not a new way to lose charge.
3. **A tug of war.** Light's stiffness wants all lanes in step, half in and half out: then a further line goes on as readily as can be. Swapping wants each end of a line spread over the lanes. The two ends of a line then wander apart and a further line no longer fits in. *In circuit words:* strands of a cable that are transposed at will by themselves at both plugs, each its own way, no longer make a connection.
4. **Each spread-out lane becomes a switch** with a bias: light pulls it with $h=\ell Js^{\ell-1}/S$, where $S=N/2$ and $\ell$ is the number of contacts round the smallest ring, and swapping biases it by twice its energy $\varepsilon$. *Standard:* it is the sum of a superconductor's theory, with the two ends of a line as the pair. The pull itself falls with $s$. So the contact does not fade; it gives way.
5. **A second case.** If a line may already cross over by $m$ lanes as it goes on, with the ease $r^m$, nothing is lost for $r<1$. *By head:* the contact is then the same as one with sorted lanes of unequal strength, $s_k$ between $(1-r)/(1+r)$ and $(1+r)/(1-r)$. Light's store for long waves becomes $U=4zJ/(\sum s_k\sum 1/s_k)$. That is smaller than for equal lanes, so 1/137 asks for fewer lanes and not for more. This takes the place of the formula of section 9FD, which was for lines that go on at one edge only. At $r=1$ both leave one line.
6. *By head:* a line that moves both its ends together to a free lane crosses nothing on balance. That helps to keep lanes in step. It is left out, so the limits below are on the harsh side.

## 4. What would count

- **For the medium:** a limit that is not far below the other moves of an end, which are 1 for sliding and stepping, 3 for the first strip and 6 for turning.
- **Against it:** a limit thousands of times below them. Then the lanes would be one more thing trimmed by hand.

## 5. What is worked

- **Q272.** One ring of four contacts with four lanes each, exactly, with all ways for the mouths to be taken. Light's ring move is $J$. The strength of the ring move is its mean over that at $g=0$. Beside it the sum of point 4 for the same ring.
- **Q273.** One contact of eight lanes in a row in which lines swap and nothing else happens: how strongly a further line goes on from the state of least energy with four lines to that with five. Crossings count minus, and then plus.
- **Q274.** The endless cubic medium at 1/137, 40 lanes in a row, and a bundle of 37: the least energy of a contact over all pulls, with light's own jitter taken off $J$. Then the same with the energy that the filled sea of all 24 ways to stand gains from its moves, for an end that costs $-\frac12$ and one that costs $+\frac12$.
- **Q275.** The same row at half its limit: the store that is left, the lanes 1/137 then asks for, and the room before a second electron wave from the table of section 9FD.
- **Q276.** One ring of four contacts with six lanes each and an ease $r=\frac12$, exactly: its static store against the formula of point 5.

## 6. Expected by head before this note was fixed

- **Q272.** All in step gives $-0.74J$, all spread $-17.9g$. They meet at $g=0.041J$. The state in step can bend a little, so a bit later: about 0.055.
- **Q273.** With minus exactly 1, *by the rule for one wave each: bookkeeping.* With plus about 3.7, where all lanes in step give 4.47.
- **Q274.** Light's energy per contact is 7.4. A row of 40 gains $50g$ by spreading, so they meet near 0.15, and near 0.19 with some bending. For the bundle I find much the same, 0.18, and trust it less. The sea adds about a tenth.
- **Q275.** Three or four per cent more lanes.
- **Q276.** *The formula could hardly fail for long waves;* the check on six lanes could.
- **For the other nets** the limit goes as $J/N$: about 0.07 and 0.02 $v\hbar/d$ on the four-port and the three-port net.

## 7. The lines, fixed before any is worked

- Q272: "one ring with four lanes to a contact, exactly: the strength of the ring move falls to one half of its value without swaps at a swap rate between 0.02 and 0.10 of light's stiffness, and the simple sum puts the contact's giving way within a factor of 1.6 of that"
- Q273: "one contact of eight lanes with free swaps: a further line goes on with strength 1.00 if crossings count minus, and with strength 3 or more if they count plus"
- Q274: "the endless medium at 1/137: the largest swap rate it bears is between 0.14 and 0.30 for a row of 40 lanes and between 0.10 and 0.30 for a bundle of 37, and the filled sea moves the first of these by less than a quarter"
- Q275: "at half that rate a contact keeps at least 0.9 of its strength, 1/137 asks for less than 15 per cent more lanes than without swaps, and the electron's room before a second wave stays above 3"
- Q276: "lines that cross over as they go on, with ease one half for each lane: the static store of a ring with six lanes to a contact is within 10 per cent of the formula, and below that of six equal lanes"

**What each outcome would show.** Q272 failing in its second half: the simple sum is no guide, and Q274 and Q275 say nothing. Q273 failing in its first half: I have the rule wrong. In its second half: the minus is not what makes swapping harmful. Q274 far below: the medium has one more trim. Q275 failing: the way up to the limit is itself no home for 1/137. Q276 failing: point 5 is wrong and the hazard of section 9FD is open again.

## 8. What it cannot show

What a lane is, and what would make lines change lanes. Whether strips side by side disturb each other's twist. Damage by swaps that run between contacts. The sum of point 4 leaves out how contacts jitter one by one; it is best for many lanes.

## 9. Sources

From the branch:

- `research/2026-12-25_several-lines-on-every-contact-leave-one-light-electron-one-over-137-asks-for-some-forty-to-sixty-lanes-and-with-only-two-a-second-electron-wave-comes-close_result.md`:23: "lines have to stay in their lanes. If they changed lanes freely, a second line could not go on beside a first."
- `research/2026-12-25_several-lines-on-every-contact-leave-one-light-electron-one-over-137-asks-for-some-forty-to-sixty-lanes-and-with-only-two-a-second-electron-wave-comes-close_result.md`:113: "What keeps lines in their lanes."
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:77: "The sign is settled at each crossing on the spot"
- `research/2026-12-25_an-end-that-reaches-into-voxel-and-gap-leaves-exactly-one-light-electron-if-what-runs-along-its-two-wires-is-the-same-for-electron-and-positron-as-power-is-and-none-with-an-electric-current_result.md`:83: "three more waves come only where an end costs −2.6."
