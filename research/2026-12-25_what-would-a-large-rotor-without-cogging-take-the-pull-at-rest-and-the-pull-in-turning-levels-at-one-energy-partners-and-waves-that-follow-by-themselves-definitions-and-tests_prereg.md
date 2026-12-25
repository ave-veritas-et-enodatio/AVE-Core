# What would a large rotor without cogging take? The pull at rest and the pull in turning, levels at one energy, partners, and waves that follow by themselves. Definitions and tests

**Date:** 2026-12-25, 23:20Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eight lines, Q962 to Q969. **None is worked by script at this commit.** What I expect is worked by head, and section 5 says from what. Paper only: levels of fixed nets and fixed patterns, sums over them, chance draws. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* what keeps large rotors from locking, so that the electron's two leftover halves are heavy and every force stays free. *Where:* a rotor looks after a patch; whether rotors lock, and whether a leftover is heavy, exists only in the bulk. *How fast:* at rest, and a slow turning. *How strong:* large signal at the voxel. *Depends on our net:* a box with momenta as in empty space, a cubic net, and the inner end of the row on the four-port net are worked.
**Inputs, named as Grant's ruling asks.** **Planck's constant.** Also: equal top speeds of electron and light; voxels $3.5\times10^{-29}$ m apart, which is open (question 211).
**Working assumption** (*Grant*): no voxel has a state of its own, only the whole vacuum has one. Needed here, since locking is a state of the whole, and since "the rotor points every way at once" is one too.
**Put in by hand:** the row of waves of section 9DP, a trial on which *Grant* has not ruled (question 49); the grip; a rotor of ten numbers, one for a patch, with a grip that stays even where two patches meet.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook. *Published*: in print, named at the end. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant* made the table of known physics the scorecard and agreed to start with the weak force ("yes I agree", 21:34Z). Section 9DR found that nothing known hides the electron's two leftover halves for free, and that the nearest thing is a large rotor that turns freely. The vacuum's own filled levels lock such rotors some 150 times too hard. A motor builder calls that cogging. I told *Grant* that I would next check a paper that claims a rotor without it. That choice is mine.

**The paper** (N. Craig, arXiv 2612.33953, 21 December 2026, 11 pages and 213 of supplement, not reviewed; it says that its results were obtained "with the extensive assistance" of an AI model). I could read the main text and part of the supplement, not all of it. As I read it, it writes a net on which leftovers of three families are heavy with SU(5) unbroken, and it **puts two rules in by hand:**

1. **Levels at one energy.** In the part that the rotor touches, all filled levels are moved to one energy and all empty ones to its opposite. Then the filled levels lie equally low however the rotors point. The price is steps that reach far, with tails.
2. **Waves that are carried along.** Whenever a rotor turns, the waves round it are turned with it, by the same operation.

Its proof is for forces weaker than nature's by hundreds of powers of ten, and it says so. Its practical version leans on estimates.

**The question here is not whether the proof is right.** It is which of the two rules a vacuum would really need, how far a wave would have to reach for the first, and whether waves follow a slow rotor by themselves, so that the second comes free.

## 2. Two pulls

| in a motor | here |
|---|---|
| cogging at rest: the iron teeth hold the magnets in place with no current | **the pull at rest:** the leftovers' filled levels lie lower where neighboring rotors point alike. Worked in section 9DR |
| drag along: a rotor in water has to move the water with it, and the water makes it heavier | **the waves' own inertia:** a rotor that turns takes its waves along |
| that the water has to flow anew costs something as well, and it depends on what stands next to the rotor | **the pull in turning:** the filled levels have to be formed anew for each direction, and how much hangs on where the neighbors point. **Not worked so far** |

**In symbols.** A rotor with inertia $I$ has the turning energy $L^2/2I$, its first turn costs $9/2I$. If it is slow, the waves stay in their filled state $\Omega(X)$ for the momentary arrangement $X$ of all rotors, and the rotors then feel (*standard*)
$$\frac{1}{2I}\Big[\sum_j L_j^2+\sum_j g_j(X)\Big]+E(X),\qquad g_j=\sum_a\big|\partial_a\Omega\big|^2_{\perp},$$
$E$ the energy of the filled levels, the pull at rest, and $g_j$ how fast the filled state changes when rotor $j$ turns, summed over its nine directions. If $g_j$ is smaller where neighbors point alike, that is a pull too. **Both the rotor's freedom and this pull go as $1/I$. So their ratio is a pure number, however slow the rotor is.** That is what makes it different from the pull at rest, which wins over every slow rotor.

## 3. Words

**Half, leftovers, grip, rotor, lock, hop, full weight, patch, own length:** as in section 9DR. The rotor is the "pointer" of the older notes. **Smooth patch:** the direction goes over from one patch to the next along the whole way, weights $e^{-2|r-R|^2/s^2}$, $s$ the distance of nearest patches. **Thin walls:** the same with $e^{-8|r-R|^2/s^2}$, so that a patch is a grain of one direction. **Lock's edge:** the pull at which rotors of ten numbers lock, in the average (spherical) rule of section 9DR.

## 4. The lines, fixed before they are worked

**The pull at rest**

- Q962: "with all filled levels at one energy nobody is pulled, whatever the arrangement. Partners of the textbook kind, spinless waves whose spring is the grip squared, take nothing away from the pull, since they feel how strong the grip is and not where it points. Partners whose spring is the full square of the leftovers' own steps take all of it away, to 1 part in $10^6$ for ten draws on a cubic net with steps to nearest neighbors only"
- Q963: "levels at one energy ask for far steps. With the rotors nearly in step, at the weight and the speed of the row's inner end, the pull at rest falls under 1 part in 150 of what it was only if steps out to between 6 and 15 port lengths are kept. That is 500 to 9,000 voxels that each voxel has to reach directly"

**The turning**

- Q964: "a rotor that takes its waves along can not be quick. For patches that leave the leftovers half their full weight its first turn costs at most 0.1 to 0.5 of the full weight, even if the rotor has no inertia of its own. So the last two rows of section 9DR's table of strips, one and two full weights, are out of reach"
- Q965: "for smooth patches and one family the pull in turning, over the lock's edge, is under 0.4 at a size of 1.6 lengths, 0.6 to 2.6 at 3.2, 2 to 9 at 4.8 and 5 to 20 at 6.3, in the box. At the row's inner end the same sizes give no more than 2.5 times as much and no less than 0.4 times"
- Q966: "with thin walls it is 0.1 to 0.9 at 3.2 lengths and 0.3 to 2.5 at 4.8. So grains of 3.2 lengths stay free by themselves"
- Q967: "at the size where the pull in turning reaches the lock's edge the leftovers still weigh at least 0.15 of their full weight, with smooth patches and with thin walls"
- Q968: "that weight is not made by the box. At 3.2 lengths and smooth patches the lowest level changes by less than a quarter from a box of 16 hops to 24 and 32"
- Q969: "a rotor that jumps leaves its waves behind. One smooth patch of 4.8 lengths, turned at once by 90 degrees among like ones: the chance to find the waves already in their new state is under $e^{-30}$. So a rotor that only knows jumps needs the paper's second rule, and one that turns slowly may not"

## 5. How each is worked, and what I expect, by head

- **Q962.** Exact levels of $h=v\sum_i\sigma_i\sin p_i\,\Gamma_5+D\,X\!\cdot\!\Gamma$ on small cubic nets, four numbers to a rotor, one rotor a place. Fermions give $-\tfrac12\sum|\epsilon|$. Textbook partners have the spring $v^2\sin^2p+D^2X^2$ and $X^2=1$. The full square also has $D\{v\sigma\!\cdot\!\sin p\,\Gamma_5,X\!\cdot\!\Gamma\}$, which is not nought where $X$ changes. An identity.
- **Q963.** The sign of $h$ for a slow spiral, as steps in space, cut off sharply at a radius $R$; then the energy of its filled levels against no spiral, and the same for $h$ itself. *By head:* what is left goes as $0.6\,(\xi/R)\,e^{-2R/\xi}$ with $\xi$ the own length, 4.2 ports. That is 1 in 150 at about $2\xi$.
- **Q964.** The inertia of a slow turn at the row's inner end, $\sum|\partial h|^2/(\Delta\epsilon)^3$ over the levels of the row, times the room of a patch. *By head:* with the leftovers alone, waves up to 1.3 per port, 33 per hop, which makes the first turn 0.34 of the full weight. The row's short waves add to it.
- **Q965, Q966.** The box of section 9DR, 64 parts a place, grip $D=v$ per hop. $g=\tfrac1{16}\mathrm{Tr}(\partial S)^2$ with $S$ the sign of $h$, by a rational form and chance vectors, summed over all rotors. Drawn with the rotors partly alike, $M$ the share: $g(M)=g_0-\tfrac12\hat G M^2$, and the lock's edge lies near $\hat G=62$. *By head, smooth:* short waves rule. A place gives $4D^2\langle1/E^2\rangle=0.5$, and since $X$ is brought to length one, it turns more easily between unlike neighbors: $\hat G\approx2.5$ a place, so 0.16, 1.3, 4.4 and 10 over the edge. *Thin walls:* then a rotor turns each place by the same amount whatever the neighbors do, the short waves drop out, and only waves of the own length near a wall are left: 0.3 and 0.8.
- **The row's inner end:** the same sum over the row's levels for a uniform turn, against the box's.
- **Q967.** From Q965, Q966 and the lowest levels of section 9DR, which are known: smooth 0.07, 0.31, 0.49, 0.57, 0.66 at 1.6, 3.2, 4.8, 6.3, 9.5; thin walls 0.16, 0.27, 0.36, 0.41 from 3.2 on. *By head* the edge lies at 2.8 and at 5 lengths, with 0.24 and 0.28.
- **Q968.** The lowest level as in section 9DR, four draws a box.
- **Q969.** The chance is $\prod\cos^2$ of the angles between the two filled states, and at most $e^{-\|S_1-S_2\|^2/16}$. *By head* 0.5 a place, 108 places, twice, a share of 0.7: $e^{-75}$.

*Could go otherwise:* Q963 to Q967 and Q969. Q962 is an identity.

## 6. What would count as what

- **"Waves follow a slow rotor by themselves, so the paper's second rule comes free,"** if Q966 and Q967 hold.
- **"Both rules are needed,"** if the pull in turning is over the edge at 3.2 lengths with both kinds of patch.
- **"Levels at one energy are not for voxels that only touch their neighbors,"** if the lower number of Q963 holds.
- **"Partners with the opposite noise are no way out in their textbook form,"** if the second clause of Q962 holds.
- **Section 9DR is corrected** where Q964 to Q966 say so: its table of speeds, and its patch of 5,000 voxels, which left the pull in turning out.
- **Not shown by any of these:** that a medium has such a rotor; that the average rule is right about the lock; that the paper's proof is right.

## 7. Energy, to be stated with the result

What goes in and out at rest and in turning; where it is stored; what pays for any gap.

## Sources

- N. Craig, *Hamiltonian Formulation of Chiral Lattice Gauge Theories,* <https://arxiv.org/abs/2612.33953>, main text and part of the supplement at <https://arxiv.org/html/2612.33953v1>.
- *From memory:* slow and quick parts of one system, and the potential that the slow part's own motion makes (Born and Huang; Berry).
- On the branch: sections 9DP, 9DQ, 9DR, 9UC; question 49; Q950 to Q961.
