# What is the vacuum filled with? The filling as the ground of a three-phase line, what an electron's charge is measured from, and whether the medium's own ends could make such a ground. Definitions and tests

**Date:** 2026-12-25, 03:29Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eight lines, Q737 to Q744. **None is worked by script at this commit. Six of them I have by head, and section 7 says which; the risk lies in Q743 and Q744.** Paper only: a small circuit, counts, arithmetic on measured values, the answer of two fixed media to a steady push, the lowest state of a mean field. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the ends of lines and what fills the vacuum. *Where:* bulk, the same at every voxel. *How fast:* at rest. *How strong:* the ends are large signal; the voltages of section 2 are small signal. *Depends on our net:* Q742 is for the cubic grain of section 9CE, Q743 and Q744 are for a cubic net. None is for the four-port net.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the unit of charge, the measured strengths of light, the weak push and the strong push, and the measured weights of W and Z.
**Put in by hand:** four strands, two labels to each end, and the filling itself. This step asks what the filling could be made of.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly fail.

---

## 1. Why this step, and by whose choice

*I picked it. Neither Grant nor the coordinator has chosen it,* and Grant can redirect it. In section 9GD of the living document an electron and a quark are the same thing, the loose end of one line, on different strands. What makes the electron's strand the odd one is what fills the vacuum, and that was put in. So what an electron is hangs on the filling.

Two things of *Grant's* meet here. On 2026-12-24 at 04:49Z Grant spoke of a superconducting coat over every voxel and port, and said that for a soliton to form "it would have to be a discontinuity in that". Section 9X found that such a coat, in step across the ports, would stop light. And on 2026-12-25 at 01:55Z Grant asked of the electron: "Can you do circuit analysis on this?"

## 2. The circuit, by head

A line's end is a **terminal**. There are sixteen: four strands, label up or down, left hand or right hand. At rest a terminal's voltage is that of its strand and half that of its label:

$$U = V_s \pm \tfrac12 V_{hand},\qquad V_1+V_2+V_3+V_4=0 .$$

That makes five free voltages, $V_L$ and $V_R$ among them. Now two bonds:

- **Ground.** The filling is in step everywhere, as a superconductor is, so the terminal it sits on can have no voltage. It sits on the neutral, right hand, label up: $V_4+\frac12V_R=0$.
- **The tie.** The second supply (in the standard theory the Higgs field) joins the left and the right terminal of a strand: $V_L=V_R$.

Three voltages are left. Two are differences between the phases, and they belong to the strong push. The third is common to all: $V_L=V_R=v$, so $V_4=-\frac v2$ and each phase stands at $+\frac v6$. Then

| terminal | voltage |
|---|---|
| up quark | $\frac v6+\frac v2=\frac23v$ |
| down quark | $\frac v6-\frac v2=-\frac13v$ |
| neutrino | $-\frac v2+\frac v2=0$, **ground** |
| **electron** | $-\frac v2-\frac v2=-v$ |

**So charge is read against the vacuum's own ground.** The neutrino is the grounded terminal, and that is why it has no charge. The electron sits on the same wire one step of the label away. Light is the one voltage the ground leaves free. That is how a coat can be in step everywhere and let light by: light puts no voltage on the terminal it touches.

## 3. Words, defined

- **Ground** is a bond that holds one terminal at no voltage, as earth does in a power line. It is not the "ground state".
- **Own pushes.** What the strands' and the labels' charges do to each other: the strong push, the weak push and light in one.
- **A blind pull** is alike for any two ends on one grain, whatever their strand, label or sign.
- **Like pairs:** two ends on one strand with one label, spins opposed. In general, all pairs that the turns of strands and labels make out of these.
- **An order comes first** if it is the first to set in when all forces are turned up together from nought.
- **An odd strand:** three strands stay alike, so that they keep all eight strong carriers, and the fourth does not go with them.

## 4. How each is worked

- **Q737, Q738.** Linear algebra with five voltages. *All circuits* are one ground at one of 16 terminals and one tie between two of them, 16 times 120.
- **Q739.** The standard formula for the W's weight beside the Z's when what fills the vacuum carries a left label of size $T$. A tie has $T=\frac12$, a like pair of left ends has $T=1$.
- **Q740.** The push's growth with distance, to second order (*standard*), for four alike strands with three families and nothing in the vacuum. It *takes hold* where its strength reaches 1. Start: 1/38.6 at $3.9\times10^{-30}$ m, saved in the last step.
- **Q741.** Two charges on one grain of a cubic grid, $g^2\,0.2527/a$ times the product of their charges, with the strengths where they meet.
- **Q742.** The medium of section 9CE with the minus, eight kinds of ends side by side. A pull $V$ between any two ends on a grain, minus or plus. How the number of ends answers to a cost that is even, or that changes from grain to grain; the ends pile up where $8V$ times that answer reaches 1. An end's pull on itself is counted in, which moves the figure by an eighth at most.
- **Q743.** A cubic net on which waves of two parts keep their hand, $H=\sin k\cdot\sigma$, half full, with sixteen states a grain: four strands, two labels, two spins. Two ends can share a grain in four ways: like strands and labels, unlike strands and labels, and the two mixed ways, which carry a whole unit of spin. I draw one force for each way from one bell curve, for a million media, and see which order comes first. Pairs and loads that take turns from grain to grain are both let in.
- **Q744.** On the same net the mean field with all orders that have no direction in space, from many starts, for 400 media. *Three alike and one odd* is read off from the turns of strands that leave the lowest state as it is.

## 5. The lines, fixed before any is worked

- Q737: "the circuit: five free voltages, those of four strands that add to nought and one for the label of each hand; a ground at the neutral's right-hand up terminal and a tie between the left and right terminals of any one strand leave three free, two between the phases and one common to all; in the common one the sixteen terminals stand at 2/3, -1/3, 0 and -1 of it, the neutrino at ground and the electron one whole step below; no strength enters; and any further ground but one at the neutral's left-hand up terminal takes light away or leaves no three phases alike"
- Q738: "which circuits: of the 1,920 with one ground and one tie just 256 leave two voltages between three alike strands and one common voltage with the measured charges, and in each of them the tie joins the left and the right hand on one strand"
- Q739: "the pairs sit on the right hand only: if like pairs of left ends were the tie, the W would weigh 0.71 of what it does beside the Z; what is measured leaves such pairs less than a thousandth part of the W's weight squared"
- Q740: "an electron is free because its wire is grounded: with nothing that fills the vacuum the push between four alike strands takes hold at 10^-21 to 10^-19 m, and no single end goes free, an electron no more than a quark; with the ground the push between the three phases takes hold at 2 x 10^-16 to 2 x 10^-15 m, and an end on the neutral feels none of it"
- Q741: "the medium's own pushes do not make the ground: on one grain, where the strengths meet, two like ends on the neutral are pushed apart by 0.04 to 0.06 hbar c/a; what is pulled together is unlike ends, by 0.08 to 0.13, and an end with a mirrored end of the other hand, by 0.12 to 0.19; section 9CE asks for 7.3 and 9.7, so all of them are at least 35 times too weak"
- Q742: "a blind pull does not make it either: with eight kinds of ends in the medium of section 9CE the ends pile up on single grains or everywhere at a pull of 0.4 to 2 hbar v/a, on both sides of the surface, where pairs would take 7.3 and 9.7"
- Q743: "how special a medium has to be: with four forces drawn by chance, one for each way in which two ends can share a grain, like pairs come first in 1 to 12 of 100 media"
- Q744: "what the ends gather into by themselves: in 400 random media in which an order without a direction in space comes first, the lowest state at 1.5 and at 3 times the least strength leaves three strands alike and one odd in at most 5 of 100; and where like pairs come first, they spread over all four strands"

## 6. What would count

- **The vacuum's ground is not made of the medium's own ends** by any pull that acts on one grain, if Q741, Q742 and Q744 hold. Then it is a further part, and what an electron's charge is hangs on that part.
- *Q744 failing* would be the better news: a medium can then make one strand odd by itself, and it should be looked at which ones do.
- *Q743 failing high:* pairs of like ends are nearly given. *Failing low:* they ask for a special medium.
- *Q742 failing:* the voxel's give, which is blind, could gather pairs.
- *Q738 failing:* there is another circuit with the measured charges, and it should be followed.

**To be reported and not tested.** What a break in such a coat would be, since Grant's soliton is one. What else the ground could be. What published work found when it filled the vacuum with pairs of ends.

## 7. Known or expected by head before this note was fixed

*Q737, Q738:* worked by head above; 256 is 16 grounds times 16 ties. *Q739:* the formula is published; I have looked up the limits. *Q740:* the first order gives $1.7\times10^{-20}$ m. *Q741:* $+0.05$, $-0.11$ and $-0.15$. *Q742:* about 1.2, from the number of ends saved in section 9CE at two costs. *Published, for ends of $N$ kinds that pull each other blindly on a half-full net:* lumps win over pairs in all cases but $N=2$. **Open:** *Q743,* where I guess 4, and *Q744.* There I expect none: a sea gains most when every one of its waves is held, so it should use all four strands, or two against two. No script has been run.

**What it cannot show.** Pulls that reach from grain to grain. Media whose ends are not half full. Why there are strands and labels. Why only the left hand's label is felt: here both hands share a strand and a label, and the other lane of tonight works on that (Q816 to Q824).

## 8. Sources

From the branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2562: "continuous. And for a soliton to form, it would have to be a discontinuity in that. Something has"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2567: "that light stays free. In step across the ports everywhere it would be one superconductor and"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4307: "Can you do circuit analysis on this?"
- `research/2026-12-25_where-lines-break-by-themselves-free-light-needs-the-rule-that-a-full-twist-counts-minus-without-it-their-ends-run-in-step-as-in-a-superconductor-and-light-stops_result.md`:21: "With the minus, light would stop only if two like ends on one grain pulled together with a strength of 7.3 and 9.7."
- `research/2026-12-25_an-electron-and-a-quark-can-be-the-same-thing-the-loose-end-of-one-line-on-four-strands-and-the-odd-strand-is-the-one-the-vacuums-own-filling-sits-on-but-the-filling-is-put-in_result.md`:36: "$+0.375$ on one strand, $-0.625$ on different strands in the odd combination."

Published, looked up for this note:

- The W's weight beside the Z's with a triplet in the vacuum, $\rho=(v_d^2+2v_t^2)/(v_d^2+4v_t^2)$, and limits on $v_t$ of 2.5 to 4.6 GeV: <https://arxiv.org/abs/1105.1925>
- Akhmedov, Lindner, Schnapka and Valle, 1995, who fill the vacuum with pairs of ends and no other field: with triplets (like pairs) the two hands stay alike, with doublets one hand is chosen by itself: <https://arxiv.org/abs/hep-ph/9507275>
- Antusch, Kersten, Lindner and Ratz, 2002, a filling of neutrinos made by new forces among them: <https://arxiv.org/abs/hep-ph/0211385>
- Ends of $N$ kinds with a blind pull, half full: "the DW state is more stable than the SF state, except for the N=2 case" (DW: lumps that take turns, SF: pairs in step): <https://arxiv.org/abs/1612.06384>
