# Does it matter what two electrons do at one and the same corner? Definitions and tests

**Date:** 2026-12-26, 21:09Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, written before the runs named in section 6. Paper sums only. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* which of the things put in are needed. *Where:* the rule in question is local, one corner; that electrons keep apart is a matter of waves far wider than a corner. *How fast:* at rest. *How strong:* in full. *Depends on the net:* four seams at every corner for the click; the sums for two ends alone hold on any net.

## 1. What is asked

Sections 9CW and 9CX left two things put in for exclusion:

1. *something at each corner that counts:* in its shortest form half a unit of turning that sits there and that each passing end turns, always the same way round;
2. *a rule for one and the same corner:* never two alike there, and a minus for two that are unlike.

Because of the second the scorecard says "put in". **Is the second one needed at all?** This is question 157h, a step in question 154 (what in a voxel keeps two electrons from sharing a place?). *My own step, not Grant's pick and not the coordinator's.*

## 2. By hand, before the runs

**A trade never has to touch one corner twice.** Take two ends alike at corners 1 and 2, and a third neighbor 3 of the corner 0 between them, with nothing at 0 and 3. One goes from 1 by 0 to 3, the other from 2 by 0 to 1, the first on from 3 by 0 to 2. They have traded places. *At no moment were two at one corner.* Every seam was crossed forth and back, so no ring is closed and no footprint is left. The parts at 1, 2 and 3 come home. The half unit at corner 0 has been turned by $M=U_2^\dagger U_3U_1^\dagger U_2U_3^\dagger U_1$, with $U_k$ the turn by φ about seam $k$. That is Levin and Wen's test for what a particle is ([Levin and Wen 2003](https://arxiv.org/abs/cond-mat/0302460)). By hand its even part is

$$\tfrac12\mathrm{tr}\,M=1-2(1-g)^2(1+2g),\qquad g=\tfrac13(1+2\cos\varphi),$$

*whatever the state and whatever the rule for one corner.* At a third of a turn it is exactly **-1**, and nothing is left over in the part. At no turn it is 1. It passes through nought at $g=\frac12$, $\cos\varphi=\frac14$, **75.5 degrees**, and stays a minus from there to half a turn (-0.19). *(co_corner.py through.)*

**So with the exact click two ends that are not at one corner are fermions,** and the wave of two alike changes sign when they trade. What a corner does with two at once can only add a contact at zero distance.

**What two alike see of such a contact.** Let two of them be in the waves $\psi_1$ and $\psi_2$ of one end alone, with energies $E_1$ and $E_2$, on any net with any crossings and prices. Let both be allowed at one corner $a$, as two things that share, at a cost $U$ of their own. The amplitude with which they get there is

$$\sqrt2\,(E_2-E_1)\,\psi_1(a)\,\psi_2(a).$$

*(One line: the crossings into $a$ add up to the wave's own equation at $a$, and the two orders come with opposite signs. co_corner.py touch: the same to $10^{-14}$ on nets with crossings and prices drawn by lot.)* It is nought if the two have the same energy, and else small as their difference is small against a pair. For two electrons whose energies differ by 1 MeV that is $1.6\times10^{-13}$ J against some 1,800 J, one part in $10^{16}$.

**Two alike in one and the same wave** leave only the piece with both at one corner. That costs twice the price of a held end, some 8,000 to 15,000 J, and not twice an electron's weight. *So "never two in one state" holds for every wave wider than a corner without being said for a corner.*

**Two that are unlike** (one up and one down, an electron and its positron, two kinds) with a plus at one corner in place of a minus: a wave that is even can't come to that corner. That works as a hard core of about the size of a seam, $1.3\times10^{-29}$ m for the widest voxel. A level then moves by about (seam)/(size of the wave) of its own depth. For an electron and a positron bound to each other that is one part in $10^{19}$, some $3\times10^{-18}$ eV. *Nothing measured comes near that;* colliders look down to some $10^{-20}$ m, a thousand million seams.

**What is needed at one corner:** two alike there must not be free. All that ends can win from steps and pairs grows at the most in proportion to their number, so any cost that grows faster keeps corners from filling up without end. *Two like charges in one place have such a cost.* Over a tenth of a seam it is $\frac43\cdot\frac{10}{137}=0.1$ pairs, some 170 J.

*What this does not say.* If a vacuum is to **choose** the click by its energy, the minus at one corner is still needed (section 9CX, and Q1989, Q1990). It is not needed only if the click is given, that is if the half unit sits at the corner from the start. And with a click that is not exact I can't say by hand whether another rule for one corner tips the vacuum over. That is what the runs are for.

## 3. Rules for one corner that are tried

*minus:* the rule of section 9CX, never two alike, a minus for two unlike. *plus:* never two alike, a plus for two unlike. *room for one:* a corner takes one end only. Then no sign for one corner is put in at all.

## 4. What I had seen

- All of section 9CX and its notes, among them the vacuum's level over the angle with "plus" (lowest at no turn) and with "room for one" (nearly level).
- At 120 degrees, worked without parts, how many states lie alike on the smallest whole foam with room for one: vacuum and two more **one alone** each in the second and third class at prices 3 and 6; the next level 0.04 and 1.15 above at price 3 for the whole piece, 0.09 and 1.16 at price 6.
- *Checks at 120 degrees with the script:* four corners with seams of strengths drawn by lot, two more, and the smallest whole foam with room for one: one alone 1.00 and the trade -1.00 for all three rules.
- From the runs of question 157g so far (minus at one corner): four corners from 15 to 180 degrees, and the smallest whole foam at price 6 from 120 down to 90 degrees.
- The sums for two ends alone where the answer is known: ends that exclude, and a minus at one corner, both to $10^{-14}$.

*Not seen:* any trade or next level off 120 degrees with "plus" or "room for one"; any level of two ends alone with something else at one corner.

## 5. Words

*Exclusion's cost:* what two alike have to pay because they can't both be in the lowest wave, $E_2-E_1$. *Won back:* the part of it that they get back if both may stand at one corner. *Box:* cubes a side of a net closed on itself, eight corners a cube for the net of four ports, twelve for Kelvin's foam. *The lowest states, kept, the next level, a trade beside one alone:* as in the test note of question 157g, section 7. *Unit there:* a pair; step 0.75.

## 6. The lines, fixed before the run

*Which decide:* **Q2430 and Q2431.**

- **Q2428.** Two ends alike, nothing flickers, both at one corner allowed at no cost at all. Net of four ports, boxes of 2 to 5 cubes; Kelvin's foam, boxes of 1 to 4: what they win back is under a thousandth from 500 corners on, and falls from each net's last box but one to its last with a power of the box between 4 and 6. *(By hand 5.)*
- **Q2429.** Two unlike with a plus at one corner, net of four ports, boxes of 2 to 5: the lowest level moves by less than a fifth of the first step between waves at 4 cubes, and falls from 4 to 5 cubes with a power between 0.7 and 1.3. *(By hand 1.)*
- **Q2430, it decides.** Smallest whole foam, *room for one*, second and third class, prices 3 and 6, two electrons more, at 90, 105, 135 and 150 degrees: two that trade count a minus beside one alone for every wall and way round, at least 0.3 on the mean. And from 120 degrees in steps of 15 to 90 and to 150 the lowest state stays the same one, at least 0.7 of it kept, with the next level never nearer than 0.1.
- **Q2431, it decides.** The same with *plus* at one corner, price 6, in the class or classes in which its vacuum lies lowest at 120 degrees, for as many states as lie alike there.
- **Q2432.** The vacuum itself on the smallest whole foam with *room for one*, second and third class, prices 3 and 6: from 120 to 90 and to 150 its lowest state stays the same one, at least 0.7 kept at each step. *(No line for the next level, which is close at 120 already.)*

**What would change.** *If Q2430 and Q2431 hold:* of the two things put in for exclusion the second can go, as long as the first is given. What is left is one part: half a unit of turning at each corner, that every passing end turns the same way round, by roughly a third. The rule for one corner is then a matter of cost and not of exclusion. *If one misses:* the rule for one corner matters as soon as the click is not exact, and stays on the list. *Either way:* no part of a voxel is named that holds such a half unit; footprints along the seams stay put in; it is no support for voxels; a second reader goes over it.

*Energy.* Nothing is paid in or out: vacua and states at rest are compared. An electron that is held at one corner costs what it did. Two held at one and the same corner cost twice that and their push.

## 7. Added at 21:19Z, before the runs named here

*Seen meanwhile:* Q2428, Q2429, Q2430 and Q2432 have run. The first three hold. Q2432 misses at price 3, where the lowest state of the vacuum changes to another one between 105 and 90 and between 135 and 150 degrees, and holds at price 6. From question 157g the smallest whole foam at price 6 with two more is through.

**Crooked corners.** So far every click was off by the same angle at every corner. A part in a voxel would be off differently at each corner and each seam. So now each of the four clicks of each corner has an angle of its own, drawn evenly between 90 and 150 degrees, and an axis of its own, tilted by up to 25 degrees off its seam. *By hand* (test note of question 157g, section 2) four such acts are still no mixes of each other, so for very many kinds nothing changes. For one kind:

- **Q2433.** Smallest whole foam, room for one, second class, prices 3 and 6, two electrons more, 20 draws each: in at least 36 of the 40 two that trade count a minus beside one alone for every wall and way round, and in all 40 on the mean.
- **Q2434.** Four corners, the rule of section 9CX at one corner, first class, price 3, two electrons more, 20 draws: a minus on the mean in all 20.

## 8. Added at 21:27Z, before the runs named here

*Seen meanwhile:* Q2433 holds with 40 of 40 and Q2434 with 20 of 20. Q2431 holds in the second class at 90, 105, 135 and 150 degrees, the third class is still running.

**Hands by lot.** So far an end that comes in turns the half unit *the same way round at every corner.* That gives the whole vacuum a hand, and a vacuum with a hand turns light's direction of swing, which nobody sees (derivation 1 of this branch). Is one hand for all corners needed? *By hand, no:*

1. The trade through one corner (section 2) is even in φ. It is the same minus for either hand.
2. At exactly a third of a turn the four turns of a corner, each tied to whether the number of ends there is even or odd, are four things that change sign with each other and each undo themselves. All sets of four such things look alike but for one sign: the product of all four is the number of ends there, even or odd, times the corner's hand. So a corner of the other hand is the same corner with one sign changed, and that sign can be moved over to the seams. All that is left of the hands of a whole piece is their product, which goes into the product of all ring signs. *With footprints along the seams, which can take up any signs of seams, nothing is left at all.*

- **Q2435** *(hardly can fail).* Smallest whole foam, room for one, exactly a third of a turn, prices 3 and 6, each corner's hand one way or the other, all 16 patterns that are different (all flipped at once counts as the same): the vacuum and the state with two more lie where they lie with all hands alike, within 0.001 for one corner, if the class of ring signs is taken from the half that goes with the product of the hands.
- **Q2436.** The crooked corners of Q2433 once more, the same 40 draws, now with each corner's hand drawn by lot on top: in at least 36 of the 40 two that trade count a minus beside one alone for every wall and way round, and in all 40 on the mean.

*If they hold,* a corner has to turn always the same way round for its own passing ends, but no corner has to know which way round another one does it.

## 9. Added at 22:02Z, before the runs named here

*Seen meanwhile:* Q2435 holds, all 16 patterns give the same levels to four digits. Q2436 holds with 40 of 40. Q2431 holds in both classes.

**A larger whole foam.** All pieces with four seams at every corner so far have five corners. The next one that I can still count in full has eight: two tetrahedra, one over the other, on a closed space, 16 seams, eight walls of three corners and six of four, six voxels. If the two tetrahedra stand at the right height, every corner has its seams at exactly 109.47 degrees. The parts take up all patterns of ring signs with the same product of all 16, so there are two halves, told apart by that product. *Room for one end at a corner, price 6, step 0.75.*

*Seen of it, at exactly a third of a turn only, where the answer is known:* with two electrons more in the half with all seams alike one lowest state, 0.5137 pairs a corner, the next 0.52 pairs above it, one alone 1.00 and the trade -1.00 on all walls of three corners. The other half and the vacuum are running, at a third of a turn, too. *No other angle has been tried.*

- **Q2437.** In the half, or the halves, of ring signs in which the vacuum lies lowest at a third of a turn, two electrons more: at 90, 105, 135 and 150 degrees two that trade count a minus beside one alone for every wall of three corners and both ways round, at least 0.3 on the mean. And in steps of 15 from 120 to 90 and to 150 the lowest state stays the same one, at least 0.7 of it kept, with the next level never nearer than 0.1.

*If it misses,* the range of angles for the electron alone belongs to the smallest foam, and nothing can be said of larger ones.

## 10. Added at 22:32Z, before the small sum named here: section 2 was too wide

*Seen meanwhile:* Q2437 holds, at 150 degrees, too. All runs of sections 6 to 9 are through.

Going over my own weak places I found by hand, at 22:29Z, that section 2 says too much. **It holds for two ends alike. For two unlike ones it holds for a kind that flickers alone, and not once many kinds flicker at once.** The vacuum is taken to be full of some 24 kinds.

**Two unlike on two seams that meet.** Kind A makes a pair on one seam of a corner, kind B on another. The half unit at the corner makes the two orders differ by a minus, that is what section 2 rests on. If the corner does nothing else with two ends that are unlike (the *plus* of section 3), that minus stands there unpaid. Two flickers that overlap can be nested, A on, B on, B off, A off, or interlocked, A on, B on, A off, B off, and the interlocked ones now count the wrong way. In the fourth order of pairs over price each such couple costs $4\cdot4/(4x^3)$, since a kind makes four sorts of pair on a seam. Six couples of seams meet at a corner, and for each there are $N^2$ ways to put a kind on either seam, less those with two alike at the corner. Steps left out:

$$\text{lost: }\frac{24N^2-6N}{x^3}\text{ a corner, out of a win of }\frac{4N}{x}.$$

For one kind that is the $18/x^3$ of section 9CX. *It grows as the square of the number of kinds:* the part of the win that is lost is $6N/x^2$, at price 3 more than all of it from two kinds on. So this sum in powers breaks down, and the vacuum has to settle otherwise.

**Very many kinds.** Then so many pass each corner that one kind only sees the mean of what its half unit does. Four acts that change sign with each other: the squares of their means add up to one at the most. With four seams at a corner that is a mean of one half for each, and the flicker, which goes with the square, wins a quarter: $-N/x$ a corner in place of $-4N/x$. *Section 9CX has the mirror case in its table for very many kinds:* no turn at the corners and a minus for two unlike, -0.325 against -1.332 at price 3 on Kelvin's foam.

*And a mean knows no order.* If two electrons trade places at leisure while all others flicker, the corner has long forgotten who came first. What is left of the trade is a product of means, each seam crossed forth and back, and that is a plus. The minus has not gone, it sits in something without charge that can part from the electron (*by hand, no sum behind it, and I trust it less than the rest*).

**What follows.** With a minus for two unlike ends at one corner nobody gets in anybody's way and each kind wins all it can. *So that minus is needed as soon as many kinds flicker at once, and it is what costs the vacuum least,* as in section 9CX, only by much more. *For two alike* nothing changes: both orders lead to one and the same state and cancel, as for ends that exclude, so "never two alike at one corner" need not be put in.

**A small sum to check the hand.** The smallest whole foam, N kinds with N very large, price $x=\xi\sqrt N$, pairs only. Then all pairs of a seam together are one oscillator: $2\xi$ for each pair that is there, pulling with strength 2 on the seam's act, all in units of $\sqrt N$ pairs. The acts of two seams that meet change sign with each other, those of two that don't meet do not mind each other. *Win left:* the vacuum's level over $-4/\xi$ a corner, which is what it is with a minus for two unlike. By hand $1-6/\xi^2$ for large $\xi$, and 0.2 for small $\xi$ on this foam (five corners, an odd number, so one is left over; 0.25 on larger ones). *Not run yet, nothing seen but the table of section 9CX.*

- **Q2438.** At $\xi=16$ what is lost is $6/\xi^2$ of the win to within a tenth.
- **Q2439, it decides.** At $\xi=0.61$, that is 24 kinds at price 3, at most 0.35 of the win is left.

*If Q2439 misses,* 24 kinds are not yet many, and what they do is open. *Either way* the words "the second can go" of section 6 hold for two alike only.
