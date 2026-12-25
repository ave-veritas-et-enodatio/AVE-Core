# Can a strong node on every voxel hold the electron's two unseen partner waves up while neighboring nodes stay out of step, and would it end the proton? Definitions and tests

**Date:** 2026-12-25, 20:00Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Seven lines, Q943 to Q949. **None is worked by script at this commit; section 7 says what I know by head.** Paper only: levels of fixed nets and sums over them, exact small blocks, whole-number counts, chance draws of small matrices. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* what gives a wave weight that no measured force may give it. *Where:* a node is one voxel's rule. Whether nodes point the same way, and whether a twin is heavy, exists only in the bulk. *How fast:* at rest, and the node's own turning. *How strong:* large signal, at the voxel. *Depends on our net:* two nets are worked, cubic and four-port, and one bound that holds for any net.
**Inputs, named as Grant's ruling asks.** **Planck's constant.** Also: the strengths of the known forces at the voxel; the nine weights, there; the measured lives of the proton; three families; voxels $3.5\times10^{-29}$ m apart, the most that four open ports allow; equal top speeds of electron and light.
**Working assumption** (*Grant*): no voxel has a state of its own, only the whole vacuum has one. Needed here. A node "on a voxel" is a rule of that voxel, and its lowest state is a state of the whole net.
**Put in by hand:** the row of waves of section 9DP; the node itself; that its pointer has ten numbers.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook. *Published*: in print, named at the end. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

The barrier of section 9DP keeps the electron's two halves apart by a row of waves on each side of a port. The two rows meet at their inner ends. The row on the voxel's side carries the weak label, the row on the gap's side does not, so each ends there in a wave that nobody has seen: a right-handed one with the label and a left-handed one without. I call them the **twins**. The vacuum's coat, which gives the electron its weight at the same place, gives them 360 GeV at most, and about 1,000 are needed (sections 9HC, 9DP). **If nothing else holds them up, the barrier is dead.** The project's coordinator picked this question, not Grant.

Section 9HC left three ways. This note takes the first, a **node** on every voxel that ties four waves at a time, because it is the only one that can be put to numbers with what the branch has. It is the way that 9HC charged with ending protons.

## 2. Words

| in electronics | here |
|---|---|
| a small superconducting grain | the node of one voxel: it ties waves in pairs |
| the phase of its pairs | the node's **pointer**: which of ten pairings it uses. Four of the ten numbers carry the weak label, like the coat; six join two strands, and carry color and light's charge |
| the grain's charging energy | what it costs to turn the pointer at a definite rate. A node that ties four waves at once brings one of its own |
| Josephson coupling from grain to grain | the pull of the twins' own filled levels, which lie lower if neighbors point alike |
| an array out of step: an insulator, with a gap for single electrons | what is wanted: twins heavy, and light, color and the weak force untouched |
| an array in step: a superconductor | light and color shorted out. They would weigh about as much as the twins do |

*Grant's* word for falling in step is self-synchronization (18:47Z).

*Strength $V$* of a node: $H=-\tfrac V2\sum_{a=1}^{n}Q_a^2+\tfrac W2 C$, with $n$ numbers in the pointer, $Q_a$ the pairing in direction $a$, at most $k$ in size, where $2k$ is the number of two-part waves that one node holds (one family: 16 waves, $k=8$), and $W$ a charging energy on all charges that turn the pointer. *Hop:* the step of a wave from voxel to voxel, 5.6e12 GeV at $3.5\times10^{-29}$ m.

## 3. The recipe, fixed here

Two ends of the stretch of strengths in which neighbors fall in step, each from its own side:

- **Where it starts,** coming from weak nodes: the filled levels gain more by pointing alike than it costs, $U A=2$, with $U=(k+\tfrac{n-2}4)V+\tfrac{(n-1)(n-4)}8W$ and $A=-e''(0)$, where $e(\Delta)$ is the energy of the filled levels for one two-part wave with a uniform pairing $\Delta$ on the waves that the node holds.
- **Where it ends,** coming from strong nodes: the pointer's first turn costs $E_1=\tfrac{n-1}2(V+W)$, and the pull lowers it by $g\,J$. Here $J=4k\,[e_{\rm any}(\Delta)-e(\Delta)]$ at $\Delta=U/2$, with $e_{\rm any}$ the same energy when each voxel's pointer has any direction, its surroundings taken in the mean (the coherent-potential rule). And $g=3f+U\left[\tfrac{1-f}{2\Delta_1+(V+W)/2}-\tfrac1{2\Delta_1}\right]$, $f=\tfrac{k+n-1}{nk}$, $\Delta_1=\tfrac V2(k+\tfrac{3n-4}4)+\tfrac W2\tfrac{n(n-1)}8$. It ends where $E_1=gJ$.
- For strong nodes $J$ tends to $k\,m/\Delta$, with $m$ the mean square of the levels. **Short form** of the recipe: that value throughout. Both are given for every case.
- **Nominal stretch** $w$: end over start, in $V$. The recipe neglects how neighbors jitter together, so it makes the stretch too wide. How much too wide is read off published runs and not guessed:

| published run | waves on a node | found |
|---|---|---|
| three directions in all, lattice in time too, four strands on a site | $k=\tfrac12$, $n=6$ | no stretch, one passage at 0.943 |
| four directions, the same | same | a narrow stretch, 1.60 to 1.81 |
| honeycomb, four kinds, both signs of a four-wave joint | $k=1$, $n=6$ | none, one passage at 2.00 hops |
| honeycomb, two layers, spins tied across | $k=1$, $n=4$ | none, one passage at 2.597 |
| the same with charges tied as well | $k=1$, $n=2$ | a stretch, 2.45 to 3.49 |

**The mark:** the widest nominal stretch among the runs that found none. All of these are in two directions of space. In three, neighbors jitter together less and fall in step more easily, so a nominal stretch wider than the mark counts as a real one.

## 4. The lines, fixed before they are worked

- Q943: "for the twins of one family in the smallest whole fluxoid that all known labels allow, eight one-way channels are left, four each way. Exactly four independent joints keep color, weak label and light's charge; all take four waves; together they stop all eight with nothing left over; at least one turns three quarks into a lepton. The waves with the weak label alone have one joint for two pairs of channels, so the node has to reach across the place where the rows meet"
- Q944: "the recipe with nothing adjusted starts within 15 per cent of the published passage in all five runs, ends too late in every one, and gives the run that found a wide stretch the widest nominal one"
- Q945: "a node that holds a whole family with a ten-number pointer has a nominal stretch above the mark in all four arrangements: a cubic net alone, a four-port net alone, the middle of the row, and the inner end of the row, there with a node on the twins' own part and with one on the whole last depth. Three families on one node have a stretch at least 1.7 times as wide as one"
- Q946: "no mixture of node strength and charging energies, for the color side and the weak side separately, brings a whole family below the mark in the short form on the net that is kindest to it; and the charging energy that the known forces bring by themselves, one part in 40 at the voxel, moves the nominal stretch by less than 10 per cent"
- Q947: "past the stretch the twins are light again. With the node on the whole last depth they sit on the depth before it with at least 80 per cent, and at less than a millionth of a hop at rest; with the node on two or three depths they sit behind those; with the node on the twins' own part alone, light waves come up at the edge of the wave numbers, seven kinds, four of one hand and three of the other. In step, on one depth, the twins weigh one hop at most"
- Q948: "few waves on a node do better: with $k=1$ the nominal stretch lies below the mark on both nets, with $k=4$ above it"
- Q949: "the barrier shields the proton from the node: at $3.5\times10^{-29}$ m a node that ties the light halves' tails as strongly as the twins leaves the proton a life at least 1,000 times longer than each measured limit in 95 of 100 draws, with families mixing in all five sorts of half and with the pattern Q, U, E"

**How.** Q943: whole-number vectors, all of them up to six waves. Q945, inner end: rows of eight waves with the even steps of section 9DP, 0.9 of a hop and 1.8 times less; the four-port net's wave numbers on a grid of 12 a side and more until two digits stand. Q946: strengths of the four parts on a grid. Q947: the node past its stretch answers a single wave with one level at $\Delta_1$ on each side, which is exact on one voxel (*by head*), so it acts on the net as a second, idle set of waves tied on by $\Delta_1$. Q949: tails, weights and draws of section 9DP's script; the node's joint among tails is drawn by chance at strength one over $(\hbar c/d)^2$; published hadron numbers; a factor of 3 for the way down from the voxel.

## 5. What would count as what

- **A node that holds a whole family on one voxel is out as what holds the twins up,** if Q945 and Q947 hold. Where it holds them, it shorts out light and color.
- **It stays in, but only a run could show it,** if at the inner end the stretch lies below the mark.
- **Only nodes with few waves are left,** if Q948 holds as well. One family has 16 two-part waves with all their labels on one voxel. A node with two of them can only be had if spin, hand and weak label are patterns over several voxels. That is 9HC's third way.
- **The proton is no argument against a node,** if Q949 holds.

## 6. Energy, to be stated with the result

What goes in and out at rest; what a node stores, per voxel, and what falling in step gives off; what it costs to make a twin; who pays for the filled levels.

## 7. Known by head before this note was fixed

- **The node on one voxel is solved.** The $n$ pairings and the $n(n-1)/2$ turns between them are the turns of a space of $n+1$ directions, so all levels follow from two sums of squares. For one family: the pointer's first turn costs $4.5\,V$, one wave added or taken away $7.25\,V$. Script checks on small nodes will follow. So a four-wave node brings its own turning, and it is the fastest a pointer can have for its grip.
- **Short form.** One family on a cubic net: about 0.22 to 0.50 of a hop, $w=2.26$. On any net $w$ is at least 2.05, for three families 4.4. With $k=1$, $n=6$ on a cubic net 1.11. Pure charging energy brings one family to about 1.8. The five runs: 1.52, 1.24, 1.74, 1.74 and 2.37, with starts at 0.989, 1.614, 2.23, 2.97 and 2.23. So Q944 is known in the short form but for its last digit, and so are the two nets alone in Q945.
- **Q943** I have worked by head, and section 9HC's own count of the strands points the same way.
- **Q947:** section 9HC has both kinds of return for a uniform grip.
- **Q949:** the product of the four tails follows from the weights of up, down and electron, about $10^{-11}$. New are strange and muon, which leak more, and the pattern Q, U, E.

**The risk lies in** the full recipe everywhere, the middle and the inner end of the row in Q945, all of Q946, the seven kinds of Q947 on this net, and the kaon channels of Q949.

## 8. Not asked here

Whether three directions of space allow a hidden twin at all with a cleverer joint; that is open in print, with papers on both sides. The other two ways of section 9HC, and an extra line that locks, which hides one family exactly in a theory with spinless partners (*published* in 2020). They will be held against the same data sheet in the result note, by reading.

## Sources

- The runs: V. Ayyar, S. Chandrasekharan, <https://arxiv.org/abs/1511.09071> and <https://arxiv.org/abs/1606.06312>; Y.-Y. He and others, <https://arxiv.org/abs/1603.08376>; C.-H. He, Y.-Z. You, X. Y. Xu, <https://arxiv.org/abs/2603.18278>.
- A pointer of ten numbers out of step on one wall: X.-G. Wen, <https://arxiv.org/abs/1305.1045>; Y. Kikukawa, <https://arxiv.org/abs/1710.11618>. Against it: M. Golterman, Y. Shamir, <https://arxiv.org/abs/2603.15985>. An overview: J. Wang, Y.-Z. You, <https://arxiv.org/abs/2204.14271>.
- The extra line: S. S. Razamat, D. Tong, <https://arxiv.org/abs/2009.05037>.
- The proton's limits: Super-Kamiokande, as listed at <https://indico.cern.ch/event/1493037/contributions/6610481/attachments/3124915/5542186/LeptonPhoton_2025.pdf>. Hadron numbers: J.-S. Yoo and others, <https://arxiv.org/abs/2111.01608>.
