# One kind of voxel, with four fixed ports, that turns when a charge crosses: does a vacuum of them keep its pattern, hold one light electron, let light run, and gain by turning? Definitions and tests

**Date:** 2026-12-25, 04:51Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Nine lines, Q462 to Q470. **None is worked by script at this commit; section 5 says what is known or expected by head.** Paper only: exact levels of small fixed blocks, sums over the levels of fixed nets, best product states, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* charges that hop from voxel to voxel, and the way each voxel sits. *Where:* the rules are local, on a voxel and at a contact. What is read off belongs to one voxel with its four neighbors (Q463 to Q465), to a closed block of four (Q462, Q463) or to the endless net (Q466 to Q470). *How fast:* at rest. *How strong:* large signal for the voxels' turning, small signal for light. *Depends on our net:* yes. It is made for four ports at fixed places.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes turning come in whole and half units, and it turns strengths into rates. In Q470 also the fine-structure constant and light's speed.
**Put in by hand:** how much the voxel's store holds; how strongly a charge hops and swaps; that a crossing turns the voxel; half a unit of turning on the voxel and on the charge; the voxel's own rule for two charges on it (section 2).
**Not put in:** any rule about order, swaps or twists between different voxels.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, by a tap at 04:32Z on 2026-12-25: "Put it all on one kind of voxel". The card said: "I test whether a vacuum of such turning voxels still leaves just one light electron and lets light run. It could break the whole chain." A choice of work on paper, not a ruling.

So far each part was shown on a medium of its own. A voxel with four ports that turns a third of a turn each time a charge crosses makes charges exclude each other (section 9CG of the living document). It held at most one charge, and that medium has no light electron. Four alike ports balanced against the voxel's own store leave just one light electron, alike in every direction (section 9AG). There exclusion was put in by hand. The one light electron at the voxels' surface (section 9CD) stands on grains with six neighbors, which turning cannot serve.

**So the question is whether one kind of voxel can do both, and what goes wrong when the two are put together.**

## 2. The voxel, part by part

| Part | What it is | From |
|---|---|---|
| Four ports | alike, at fixed places, toward the corners of a tetrahedron | *Grant:* "Fixed makes sense." |
| Two patterns | how a charge can lie on the voxel. The *plain* pattern is the same at all four ports. In the *turned* one the charge's half unit follows the way each port points. Nothing is said about the inside | sections 9AG and 9AI |
| A store | the plain pattern costs $M$ and the turned one gives $M$ back, counted in hops | section 9AG |
| A seat | the way the voxel sits. It has half a unit of turning | section 9CG |
| The notch | when a charge crosses a contact, both voxels at it turn a third of a turn about it: to the right if the voxel's count of charges becomes odd, to the left if it becomes even | section 9CG |
| The voxel's own rule | two patterns times two half units make four places for a charge. Two charges on one voxel are never in the same place, and count minus if they change places there, as electrons in one atom do. So a voxel with 0 to 4 charges has 1, 4, 6, 4 and 1 ways to hold them | **new here** |
| A contact | a charge hops through it and keeps its pattern (strength 1, the measure for everything), or swaps its pattern, steered by its half unit (strength $s$). Light's lines run on it | section 9AG |

At rest every voxel holds two charges. **The balance** is $M=4$: the four ports together bring in just what the store holds. The electron's weight is what is left over. Below it *the ports win*, above it *the store wins*. A voxel with one charge more or less than two is an electron or a positron on it, and sits a third of a turn out of place.

**Between different voxels everything is plain:** something done at one voxel and something done at another give the same result in either order. In signs, with $a_A$ taking a charge off voxel $A$, $\hat c$ the way out of $A$ through the port, $\vec\sigma$ the charge's half unit, $\tau$ the two patterns and $N(c)=\tfrac12(1-i\sqrt3\,\hat c\cdot\vec S)$ the notch on the seat, whose half unit is $\vec S$:

$$H=\sum_A M\,a_A^\dagger\tau_z a_A+\sum_{c=(A,B)}\Big(a_A^\dagger\,T_c\,a_B\;N_A(c)^{\pm1}N_B(c)^{\pm1}+\text{the same backward}\Big),\qquad T_c=-\tau_z+i\,s\,\tau_x\,\hat c\cdot\vec\sigma .$$

## 3. More words

- **The excluding medium** is the same net with charges that exclude each other everywhere, as electrons do, and a sign plus or minus on each contact that stays as it is. A ring with an odd number of minus signs has *half a turn* through it, one with an even number is *at rest*. The edge of a sheet of minus signs is a *string*.
- **The star** is one voxel with its four neighbors, two charges for each, and no ring at all.
- **In step:** the charges share one wave, as in a superconductor. Then light has a rest rate and does not run (section 9CE).
- **A product state** gives every voxel a state of its own. The best one is the usual first estimate for charges that do not exclude each other. It is an estimate and not a proof.
- **The eight even patterns.** The shortest rings have six contacts and come in four kinds, by the port they do not use. The four rings of a cage belong together, so half a turn can go through none, two or all four kinds. That makes eight patterns that are alike at every voxel.

## 4. What would count

- **For the one voxel:** its levels are those of the excluding medium (Q462), its rings come to rest by themselves (Q466), and then there is one light electron and light runs (Q469).
- **Against it, and it would break the chain:** rings that would rather have half a turn through them near the balance. Then the count of light electrons is another one.
- **The question left over from section 9CG** was why a voxel should turn at all. There the medium lay lower without the notch. Q463 to Q465 ask it again for voxels that hold more than one charge.

## 5. Known or expected by head before this note was fixed

- **With the rings at rest this is the medium of section 9AG,** so one light electron, its weight tied to its inertia, and $g=2$ carry over. The first part of Q469 is bookkeeping.
- **The levels.** By the voxel's own rule two hops through two of its ports count opposite by their order. The notch does the same once more. The two minus signs together make plus, and that is just how hops of electrons go: their order does not matter. So Q462 can hardly fail.
- **Why turning should gain.** If the voxel does not turn, only one of the two minus signs is there. Two charges that come to a voxel by two ports, in the one order and in the other, then cancel. That costs the hops their gain. With the simplest sum of this kind, four hops at two ports of one voxel, not turning costs about 1.4 hops a voxel at the balance with a swap of 1.5. On a voxel with one place only, as in section 9CG, two charges never meet, and this gain is missing.
- **Why a third of a turn.** For a turn by $\varphi$ the same sum gains in proportion to $1-2q^2$, with $q=(1+2\cos\varphi)/3$. That is most at $q=0$, which is 120 degrees, right or left alike. Near no turn at all it falls off on both sides, so a voxel free to turn would begin to by itself, one way or the other.
- **A whole unit in place of the half** can gain a third as much at best, by the same sum, near 56 degrees. So it should lie about half a hop higher.
- **What it does not cure.** Charges without the voxel's own rule, free to pile up, lie far lower: at $-16$ hops a voxel or below, where the excluding medium has some $-10$. So that rule is really put in.
- **The rings.** I have added up by hand all walks of six steps round a six-ring. Rest lies lower for swaps up to about 2.8. Beyond that half a turn does. The sum leaves out longer rings, so Q466 and Q467 can fail.
- **A string as a wire** (*standard*). Half a fluxoid through a medium whose ports win carries waves without rest energy along it, one each way. Where the store wins it does not. This is published for solids. So Q468 should hold if my reading of the two sides is right.
- **Light without the notch.** I have worked this by hand, so the script is only a check. A voxel gains from its neighbors by the size of its share in the common wave alone, because of its own rule. So the best product state can be found outright. The charges stand still if the store $M$ is larger than the strongest wave the ports can carry, $M_c(s)$. Below it they run in step, and that gains $(M_c-M)^2/4M_c$ a voxel. $M_c$ is the largest value of $\sum_c|u^\dagger(1+s\,\hat c\cdot\vec\sigma)v|$ over two half units $u$ and $v$. By hand that is the largest of $4$, $2(1+s)$ and $4s\sqrt{2/3}$. With a swap above 1 the balance therefore lies inside the range where light stops. With a swap of 1 or less it lies just at the edge. There, on the side where the store wins, light could run past plain charges too, and those would weigh little. So light asks for the turning only if the swap is stronger than the hop. All this is for lines without a label. With a label one light can stay free even if the ends run in step (section 9GF).
- **New voxels in pairs.** *By head, not a line.* A voxel at rest holds two charges and its seat, three half units in all. A single new voxel out of nothing cannot bring an odd number of them. Two can, and the net has two kinds of voxel places anyway, so a new cell brings one of each.
- **Not cured here:** the electron's weight stays a trim against the balance, its top speed is set equal to light's by hand, and along the cube axes it would outrun light a little (section 9AG).

## 6. The lines, fixed before any is worked by script

- Q462: "the same levels: on the closed block of 4 such voxels at M = 4 and a swap of 1.5 all levels of one and of two charges, and the lowest level of eight, are those of the excluding medium, with each pattern of half turns that counts occurring once, to 1e-8 hop"
- Q463: "turning gains: at M = 4 and a swap of 1.5 the lowest level of the star lies 0.5 to 3 hops higher if its middle voxel does not turn, and that of the closed block of 4 with eight charges at least 0.3 hop a voxel higher if none of them turns"
- Q464: "a third by itself: on the star the lowest level falls all the way from no turn to a turn of 120 degrees and rises again from there to 180, with its lowest point within 5 degrees of 120"
- Q465: "half and not whole: with a whole unit on the seat of the star's middle voxel in place of the half, the lowest level lies at least 0.2 hop above the best one of the half unit at every angle from 0 to 180 degrees"
- Q466: "at rest by themselves: of the eight even patterns of half turns rest is the lowest at M = 3.5, 4 and 4.5 for swaps of 0.5, 1, 1.5 and 2, the nearest one 0.005 to 0.1 hop a voxel above it at the balance with a swap of 1.5; there 100 random patterns on 432 voxels all lie higher, and flipping one contact of the endless net costs 0.05 to 0.3 hop"
- Q467: "a ceiling for the swap: at the balance the rings stop coming to rest at some swap between 2.3 and 3.5, and at a swap of 4 half a turn through every six-ring lies lower than rest"
- Q468: "a string is a wire on one side only: with a swap of 1.5 a long straight string at M = 3 carries exactly one wave each way with no rest energy, at the electron's own top speed to 5 per cent; at M = 5 it carries none, and nothing along it lies nearer than half the bulk's rest energy"
- Q469: "one electron and light: with the rings at rest, at the balance and swaps of 0.5, 1, 1.5 and 2, filled and empty levels meet at exactly one place in the whole repeat, with four levels there; and the stiffness of the charges' phase, read from half a turn across a closed block, falls at least a hundredfold from 6 to 24 cells a side at M = 3.5 and at M = 4.5 with a swap of 1.5"
- Q470: "light needs the turning if the swap is stronger than the hop: for voxels that keep their own rule but do not turn, the best product state is in step wherever M is below the largest of 4, 2(1 + s) and 4 s sqrt(2/3), to 1 per cent for swaps of 0.5, 1, 1.5, 2 and 3, and nowhere above; so at the balance with swaps of 1.25, 1.5 and 2 light has a rest rate, as the mean over all directions, of 0.01 to 0.2 c/d, with the electron's top speed set equal to light's"

**What each outcome would show.** Q462 failing: my algebra or the script is wrong. Q463 or Q464 failing: the notch stays a thing that is put in against the medium's own gain, as in section 9CG. Both holding: a voxel with its own rule for two charges would turn by itself, and exclusion spreads from one voxel to the whole vacuum. Q465 holding: the medium has a use for the half unit. Q466 failing near the balance: the chain breaks on this voxel. Q467: how strong the steered swap may be. Q468: what a string left over from the beginning would do. Q470 holding: the reason of section 9CE, that light asks for the minus, is found again on this voxel, but only for swaps stronger than the hop.

**What it cannot show.** Why two charges on one voxel keep out of each other's place. Why there are two patterns, and why the store sits at the balance. The charge's own half unit. What the star and the block of four say is not proved for the endless net. Light's own field is not in it, only how the charges answer it.

## 7. Sources

From the branch:

- `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`:104: "Put the chain on one medium: does a four-port net of voxels that turn like this still leave one light electron, and only one?"
- `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`:91: "The notch is put in, and the medium would rather do without."
- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:17: "One electron, and no special direction."
- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:19: "What is put in is a voxel with two inside states of opposite kind"
- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:20: "Nothing holds the balance."
- `research/2026-12-24_the-voxel-as-a-black-box-open-to-one-mode-and-shorted-to-another-at-one-frequency-gives-exactly-one-electron-whatever-is-inside-and-nothing-at-small-signal-holds-the-balance_result.md`:19: "Then there is exactly one electron, alike in every direction, whatever is inside."
- `research/2026-12-25_where-lines-break-by-themselves-free-light-needs-the-rule-that-a-full-twist-counts-minus-without-it-their-ends-run-in-step-as-in-a-superconductor-and-light-stops_result.md`:19: "Without the minus light stops."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2518: "Fixed ports are the working model from here."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4497: "holds for lines without a label only (question 120)."

*Looked up on 2026-12-25, as summarized to me and not read in full, unless quoted:*

- Vacua made of plain parts whose charges exclude and hold light electrons on their surface, solved exactly: Levin, Burnell, Koch-Janusz and Stern, <https://arxiv.org/abs/1108.4954>: "exactly equivalent to a non-interacting topological insulator built out of fractionally charged fermionic quasiparticles."
- Half a fluxoid as a wire through such a solid: Rosenberg, Guo and Franz, <https://arxiv.org/abs/1002.3155>.
- Charges that exclude can lie lower than plain ones if the hops frustrate each other: Nie, Katsura and Oshikawa, <https://arxiv.org/abs/1401.2090>.
- The same algebra on this net, with one place on each voxel: Ryu, <https://arxiv.org/abs/0811.2036>.

*Standard, from memory:* Wilson's way of putting one electron on a net; Lieb's theorem of 1994 on the best flux; quaternions and turns.
