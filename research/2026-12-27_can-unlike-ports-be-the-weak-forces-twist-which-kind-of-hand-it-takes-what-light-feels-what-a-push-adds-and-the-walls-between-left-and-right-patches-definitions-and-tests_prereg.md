# Can unlike ports be the weak force's twist? Which kind of hand it takes, what light feels, what a push adds, and the walls between left and right patches. Definitions and tests

**Date:** 2026-12-27, 04:35Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Twelve lines, Q2600 to Q2611. **No script of this step has run at this commit; section 6 says what I know by hand.** Paper only: levels of fixed nets, sums over them, small blocks worked in full, arithmetic. No engine, nothing followed in time, no file on `main` edited, no claim minted.

**Whose choice.** *Grant's.* Typed 2026-12-27, 03:55Z: "Is the twist in the bias of each voxel? As in the bias isn’t symmetric across ports within a voxel?" The project's coordinator offered to test it on paper: if a voxel's four ports all differ in how they pass the weak label, can that make only the right-handed twin heavy, keep the left half light, and leave light's polarization untwisted? *Grant,* 03:56Z: "Yes test it". The coordinator then offered a check: if voxels can be wound left or right, are the walls between patches too heavy to have survived, and what would make every voxel choose alike, new ones included? *Grant,* 04:00Z: "Sure add that check". This test only.

**Tags.** *Kind:* which likeness of the vacuum a pattern of ports breaks. *Where:* a port and its strength belong to one voxel; left and right waves, their count, and walls exist only in the bulk. *How fast:* at rest, and light slower than twice the electron's rest rate. *How strong:* small signal for the waves, large signal for the push. *Depends on our net:* the four-port net is worked, the cubic one beside it; Q2602 and Q2607 hold for any net of their kind.
**Inputs, named as *Grant's* ruling asks.** **Planck's constant.** Also: the weak label on the voxels; voxels $3.5\times10^{-29}$ m apart, so that one hop, $\hbar c/d$, is 904 J or $5.6\times10^{12}$ GeV; the electron's and light's top speed, alike; the bias of 174 GeV; the measured limits of section 7.
**Put in by hand:** every strength, screw and thread below, and that the vacuum's levels are filled to the half.
**Working assumption** (*Grant,* 2026-12-25): no voxel has a state of its own, only the whole vacuum has one. Needed here: a "voxel's hand" is a rule of that voxel, and a left or right wave belongs to the whole net.
**Labels.** *Grant*: *Grant's* own words. *Standard*: textbook. *Published*: in print, named at the end. *Mine*: un-audited. *By hand*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked

The weak force's W takes hold of a label that only the electron's left half carries. A net gives every labelled left wave a labelled right one, a **twin**, that nobody has seen (section 9HB, *standard*). Can four unlike ports get rid of it?

The coordinator gave three leads, from the head and to be checked. **(1)** Four different ports are enough to give a voxel a hand. **(2)** Light would not notice a difference in the weak label alone. **(3)** The twist can not be the 174 GeV bias itself. And one remark: as long as waves only hop and don't act on each other, lefts equal rights, so the case worth testing is the twist *together with waves that push on each other*.

*Looked for first:* an earlier test of four unlike ports. There is none on this branch. Close by are section 9HB (the W grips a label), 9HC and 9DQ (sealing or a node only moves the twin), 9CR (a hand that is the same for plus and minus is out by 39 powers of ten, one that is opposite for them leaves no offset), 9XB (*Grant's* voxels that are plus and minus in turn) and, of this night and read by nobody else yet, 9MB (a foam's corner winds itself up, left or right by lot, electrons and positrons alike, and unlike neighbors cost nothing).

## 2. Words

| word | here | in electronics |
|---|---|---|
| *hand* | a voxel or a net that can't be turned into its mirror image | a screw |
| *mirror* | the whole vacuum turned inside out about a point | the layout flipped |
| *swap* | plus and minus trade places, electrons for positrons | supply rails trade places |
| *screw kind* of hand | the mirror changes it, the swap doesn't | four unlike resistors: a resistor doesn't know plus from minus |
| *turnbuckle kind* | the mirror changes it, the swap changes it back, both together leave it as it is | NPN and PNP: trade the rails and you have to trade the type as well |
| *strength* | how strongly a port passes a wave | conductance |
| *screw* of a contact | how far a wave's spin is turned about the contact as it passes | a Faraday-like turn that doesn't care which way you go |
| *thread* | the same for a wave that passes *through* a voxel by a state inside it | |
| *freeze* | a push binds waves on a voxel so that none can come or go below some energy | a blockade |

## 3. The nets

**Four-port net,** two sorts of voxel A and B, contacts along $d_1$ to $d_4$. The plain step from A to B is $iu\,\sigma\cdot\hat d_j$, half a turn of the spin about the contact. It gives a left and a right wave at one level at long waves, speed $\frac43ud$. The mirror about a contact's middle and the swap are both exact.
- *Unlike strengths:* $u\to u_j$. *Contact screw* $\delta$: $iu\,\sigma\cdot\hat d_j\,e^{i\delta\sigma\cdot\hat d_j}$.
- *Thread:* an inner state on every voxel, at $+E_0$ on A and $-E_0$ on B (plus and minus in turn), tied to the wave on the neighbor at port $j$ by $g\,e^{i\chi\sigma\cdot o_j}$, $o_j$ pointing outward. *Opposite threads:* $\chi$ on A, $-\chi$ on B. *Alike:* $\chi$ on both.
- *Label-telling ports:* the step times $1+\varepsilon\,\tau\cdot n_j$, four arrows $n_j$ in the label's space, spread like the four contacts.

**Cubic net,** the textbook electron: $H=\tau_x\,\sigma\cdot\sin k+\tau_z(m+\sum(1-\cos k_i))$, with $b\,\tau_x$ (screw kind) or $w\,\sigma\cdot\sin k$ (turnbuckle kind) added.

## 4. The lines, fixed before anything is run

*Which decide:* **Q2602, Q2603, Q2604, Q2607, Q2609.** *Which can hardly fail:* Q2600, the first halves of Q2601 and Q2602, Q2607, Q2610 and Q2611.

**Lead 1, a hand from four ports**
- **Q2600:** "four strengths give one voxel a hand only if all four differ. The lowest number that every turn of the voxel leaves alone and a mirror reverses is of sixth order in them, there is one, and it is the product of the six differences"
- **Q2601:** "if like port meets like port and all voxels lie the same way, each neighbor is the voxel's mirror image, and for any four strengths the mirror about a contact's middle stays exact. Voxels of one hand throughout, like still meeting like, need at least four voxels in a cell. There the levels of the left and the right wave part at second order and not at sixth: for strengths $1+x$, $1-x$, $1+y$, $1-y$ by $4.62\,xy$ of a step, to 5 per cent at $x,y\le0.05$, and just as well at $x=y$, where no voxel has a hand"

**Which kind of hand**
- **Q2602, it decides:** "strengths, contact screws and every push that doesn't know plus from minus keep the swap exact on the four-port net. Then what it takes to add a wave of a given spin and what it takes to take one out are mirror images, to $10^{-10}$, in 40 random draws of ports and pushes up to 10 steps strong; so a labelled left wave always has its labelled twin at the same level with the same weight. A push that knows plus from minus but not left from right keeps the twin as well. Only one whose screw follows the sign of the charge parts them, by more than 0.01 at a strength of one step"
- **Q2603, it decides:** "opposite threads on plus and minus voxels are of the turnbuckle kind. Left and right wave stay at one level, to $10^{-12}$ of a step, and run at different speeds, alike in all directions; the slow one stops where $g^2\sin2\chi=E_0u/4$, to 1 part in 1,000. A contact screw alike everywhere is of the screw kind: levels apart by $8u\sin\delta$, speeds equal"

**What light and the electron feel**
- **Q2604, it decides:** "the turnbuckle kind does not turn light's plane at all, at any rate below the gap, to $10^{-10}$ of light's ordinary answer, on both nets. The screw kind does: for a field that hardly runs as $\frac{b}{2\pi^2}(\theta/\sin\theta-1)$, $\sin\frac\theta2=\omega/2m$, to 10 per cent, nought at rest; but light that runs at the electron's own top speed feels less than a tenth of that. So for either kind light's plane is a poor judge"
- **Q2605:** "the electron is the judge of the screw kind. Atoms allow an unevenness of $3\times10^{-14}$ at most on the pattern of Q2601, and a spinning pendulum $4\times10^{-21}$ if the vacuum has a state of rest"
- **Q2606:** "ports that tell a neutrino from an electron give the W its measured weight at an unevenness between $2\times10^{-11}$ and $2\times10^{-10}$. What hand is left at third order is under $10^{-28}$ of a hop"

**The hand together with a push**
- **Q2607, it decides:** "as long as each voxel answers for itself, that is, by the rate of a wave and not by where it runs, a push can only take whole inner states of a voxel out. What is left is a net again, with as many lefts as rights: no surplus on any of 20 random nets of any hand. If the twin's inner state is frozen on the cubic net, seven other light waves come up beside the left one, however slow the twin was made"

**What makes voxels choose alike, and the walls**
- **Q2608:** "the vacuum's filled levels do not hold voxels alike by themselves. On the four-port net they lie lowest with no contact screw at all, where there are no two halves, and the half turn is no valley. On the cubic net the half turn is the lowest, and a screw either way costs"
- **Q2609, it decides:** "with threads of 22.5 degrees a port, whichever order lies lower, a wall between its left-wound and its right-wound form costs more than 0.01 of a step for each contact cut, on both nets. The sky allows less than $10^{-46}$ of a hop. So such walls are too heavy by more than 43 powers of ten"
- **Q2610:** "if hands froze by themselves as the early vacuum cooled, patches that agree would today be under 100 km across, and there would be more than $10^{60}$ of them in sight. A lean of the voxel's build toward one hand of $10^{-16}$ to $10^{-11}$ of a hop would clear the walls away"
- **Q2611:** "if unlike neighbors cost nothing, as at the corners of section 9MB, there are no walls and no common hand either: over an electron's own size the mean is one part in $10^{24}$. For new voxels to copy their neighbors with less than one miss in $10^{28}$ a miss has to cost 15 meV at today's 2.7 K, or more"

## 5. How each is worked

- **Q2600:** invariants of the twelve turns and of the 24 with mirrors, counted order by order.
- **Q2601:** all ways to lay four strengths on cells of two and four voxels, by hand turned to script; levels at long waves on the four-voxel cell.
- **Q2602:** one cell closed on itself with a twist, two voxels, four contacts, two spins, two labels, 256 states, in full; and the one-hand cell of four voxels without a label, 256 states. Pushes: repulsion on a voxel and between two, spin and label exchange, products of any two contact steps, all with random strengths. Read off the answer to adding and taking out one wave of a given spin at beats $i\omega$ along the imaginary axis, 0.1 to 3 steps. Its real part, in units of one over a step, is nought if the two are mirror images; that is the number in the line.
- **Q2603:** eight levels at each wave number; slopes near long waves in 20 directions. A leftover difference between plus and minus voxels pairs the left wave with its own twin, label and all; it is trimmed to nought, and the trim is reported.
- **Q2604:** light's answer from all filled levels, its odd part; grids until three digits stand.
- **Q2605, Q2610, Q2611:** arithmetic with the limits of section 7.
- **Q2606:** the energy of the filled levels against an even W field, twice differentiated.
- **Q2607:** by hand; the script counts the hands of all light points on the nets that are left.
- **Q2608, Q2609:** filled levels, bulk and slabs with two walls.

## 6. Known by hand before this note was fixed

- **Q2600** (Guye, Crum Brown and Ruch had it for four unlike groups on a carbon atom).
- **Q2601:** second-order steps by way of the zone's edge give $\frac{4}{\sqrt3}xy$ up for one hand and as much down for the other. The mirror and the four-voxel cell I have by hand, too.
- **Q2602:** the swap $\psi_x\to\pm\sigma_y\tau_y\psi_x^\dagger$, with the sign by sort of voxel, leaves every step to a neighbor alone that is the same with time run backward. The mirror takes a labelled left wave to a labelled right one, and so does the swap, by way of its antiparticle. Only both together take it to itself. That is *standard* for the weak force. *Mine* is the use on ports.
- **Q2603:** the inner states add the same term $w\,\sigma\cdot k$ to both hands, $w=\frac{16}3\frac{g^2}{E_0}\sin2\chi\,d$.
- **Q2604:** first half by the rule of both together. The closed form is *published*; that it is nought at rest is put in there and comes by itself on a net.
- **Q2607:** a frozen inner state answers as $\Delta^2/\omega$. At low rates no wave can be on it, so the light waves are those of the steps among the states that are left, and for those the old theorem holds.
- **Lead 3 by hand:** the bias ties a labelled left wave to an unlabelled right one. It takes the one-sided label for granted and has no hand of its own. A pattern in a bias of 174 GeV can't lift a twin by more than about that.

**The risk lies in** the size of the coefficient in Q2601, the second half of Q2604 on a net, the numbers of Q2606, all of Q2608 and the size and sign in Q2609.

## 7. What counts as what

- **Four unlike ports by themselves are out** as what makes only the twin heavy, with or without a push, if the first half of Q2602 holds. A push that knows plus from minus could then still be joined to them; Q2605 says how much of the screw kind may be left.
- **The idea stays in with a change,** plus and minus voxels wound opposite ways, if Q2603 and the first half of Q2604 hold.
- **It hides the twin** only if something here lifts it. Nothing on this list can show that it does. If Q2607 holds, a push made voxel by voxel is out, and what is left is an answer that several voxels give together.
- **The walls are too heavy** if Q2609 holds; the coordinator's figure was from the head. Then one hand has to be built in, or chosen once and copied, or favored by a lean.

Limits used: the electron's two hands at rest, $|b_0|<7\times10^{-15}$ GeV (atoms) and $1.2\times10^{-19}$ eV (pendulum, for motion against the oldest light); walls, 0.93 MeV cubed (95 per cent); a right-handed W above 5 to 6.4 TeV; the turn of light's plane over the visible universe, $0.28\pm0.06$ degrees, its cause open.

## 8. Energy, to be stated with the result

What a voxel stores in unlike ports or threads, and who pays; what a wave takes in and gives back at them; what a wall costs, holds and gives off; what is left unpaid.

## 9. What it can not show

That voxels are there, or that their ports are unlike. That the turnbuckle kind with a push hides a twin: that is open in print, for any medium. What winds plus and minus voxels opposite ways. Anything about a foam without order beyond Q2607.

## Sources

- Lefts equal rights with a push, and when: M. Golterman, Y. Shamir, <https://arxiv.org/html/2505.20436v3> and <https://arxiv.org/html/2603.15985v1>. A way on paper that needs an answer over several voxels: R. Thorngren, J. Preskill, L. Fidkowski, <https://www.arxiv.org/abs/2601.04304>. On a line it works: M. Zeng and others, <https://www.arxiv.org/abs/2202.12355>.
- Light's odd answer: R. Jackiw, V. A. Kostelecký, <https://arxiv.org/pdf/hep-ph/9901358>. The turn over the sky: <https://arxiv.org/pdf/2608.06480>.
- The electron's two hands: B. M. Roberts and others, <https://arxiv.org/pdf/1409.2564>; B. R. Heckel and others, <https://www.arxiv.org/pdf/0808.2673>.
- Walls: A. Lazanu, C. J. A. P. Martins, E. P. S. Shellard, <https://arxiv.org/pdf/1505.03673>. I use its 0.93 MeV; the kilograms it prints beside that come out 10,000 times smaller by my conversion, which would only make the limit stricter.
- Right-handed W: ATLAS, <https://ar5iv.labs.arxiv.org/html/2304.09553>.
