# Can a vacuum whose voxels are free to change neighbors still carry light and gravity's waves, and would its sky be clear? Definitions and tests

**Date:** 2026-12-24, 23:07Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Twelve lines, Q644 to Q655. **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: rest states and wave rates of small nets, by linear algebra, and closed formulas. No engine, no medium stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* small waves, and slow changes of shape, on a net of voxels. *Where:* the bulk, away from particles; a box of a few thousand voxels stands for it. *How fast:* waves far longer than a voxel, so at rates far below the voxel's own; flows slower still. *How strong:* small signal. Only the swaps of neighbors are large. *Depends on our net:* it is meant not to. Most lines are for nets with no order at all; the voxel has four ports, the working assumption.
**Inputs, named as Grant's ruling asks.** Light's speed, the strength of gravity, and measured energies and distances of light. Planck's constant enters Q651, and the whole numbers of Q645.
**Put in by hand:** the two rules of section 2; that gravity's waves run at light's speed; what a contact and a ring can store.
**Labels.** *Grant*: Grant's own words or card taps. *Standard*: textbook or published. *The books*: the volumes and the knowledge base on `main` @ `f16a83e`. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. Why this step

Section 9ED of the living document found how running in can be paid for: the medium drains into black holes only and stands still round every star. The price is that near a hole it has to change its shape at next to no load. A solid does not do that. A liquid does, but section 9EC says that a melt at rest is a mirror, because light and gravity's waves push sideways and a liquid cannot. So question 94: can one stuff be soft to every slow change of shape and still carry light and gravity's waves? If not, the drain is out.

*Grant has not chosen this step.* It is the one recommended on the card of 22:50Z, and is worked while the card waits.

It also touches question 1, the first on the list: a net with the same neighbors everywhere gives only half of what gravity does to light.

**A conflict to keep in sight.** The books' vacuum is a crystal, and their word list retired the reading as a superfluid on 2026-06-18 for that reason. This step looks at nets with no order all the same, since the drain asks for a stuff that flows. If it passes, that is for Grant to weigh. It is not a ruling.

## 2. Words

- **Voxel, contact, ring, corner.** A voxel is a block with four faces, its four ports. Two voxels that share a face are in contact. The voxels that share an edge form a ring. Corners are where edges meet.
- **A net with no order.** Corners are thrown at random into a box, no two nearer than 0.8 of their mean spacing, and the space between them is cut into voxels with four faces in the usual way (Delaunay). About six and a half voxels to a corner.
- **A swap.** Voxels let go of some neighbors and take others. On a net of blocks two voxels in contact become three round a new edge, or three become two. On the ordered four-port net (diamond) two contacts are let go and two are made, and each of the four voxels keeps four contacts.
- **Light on a net.** One number on each contact, the count of its lines, and with it an angle; a ring stores the sum of the angles round it. *The first rule:* at a voxel with no charge the four counts add to nought. So a line never ends in empty space.
- **Like contacts:** every contact has the same store and every ring the same store, as with identical hard parts. **Contacts true to their place:** a contact's store goes as its area over the length across it, and a ring's as length over area, as in an even stuff that has been cut up.
- **Missing angle.** The voxels of a ring fill a whole turn if space is flat. What they fall short is the ring's missing angle, $\delta$.
- **A net that pays for missing angle only.** Its energy is $-\frac{c^4}{8\pi G}\sum\ell\,\delta$ over all edges, $\ell$ the edge's length. This is the standard theory of gravity written for blocks (Regge 1961). It has one number, gravity's strength.
- **The second rule.** At a corner with no mass the products $\ell\,\delta$ of the edges that end there add to nought; with a mass $m$ they add to $16\pi Gm/c^2$. That is 22 centimeters for the Earth. The push that holds the rule is read as the slowing of clocks at the corner, as voltage is the push that holds the first rule.
- **Flow.** Corners move, voxels change shape and swap, and space stays flat.
- **Cloudiness.** Light of wave number $k$ is scattered out of its way in a length $\ell_s$ with $1/\ell_s=k^4vg/(6\pi)$, $v$ the space of one voxel; $g$ is the net's cloudiness.
- **The twelve.** In a box the longest waves of a stuff with two sideways waves and no rest rate come twelve at one rate, then twenty-four at $\sqrt2$ times that rate.

## 3. How each is worked

- **Q644.** With an angle $a_c$ on each contact, $\tfrac12\sum_cC_c\dot a_c^2-\tfrac12\sum_r\Phi_r^2/L_r$, $\Phi_r$ the sum round ring $r$. The lowest rates are found by linear algebra on nets of 512 and 1,000 corners, and the waves of no rate counted on small ones.
- **Q645.** Every place on a net where a swap can be made is tried with whole numbers that keep the first rule.
- **Q646.** Closed formula: dropped lines are a leak.
- **Q647, Q648.** The spread of the twelve on many nets of several sizes. If each differs from the mean by a share $x$ in rate squared, first-order theory gives $g=\tfrac14N\langle x^2\rangle$, $N$ the number of voxels. The sky: light of 3.32 PeV from 8.0 kpc, the measured values less one error, as in section 9Z. A steady field is put on each net as a second way.
- **Q649.** The same on the ordered four-port net after a few swaps. Rings are the shortest ones through each pair of ports of each voxel.
- **Q650.** Random swaps on the ordered four-port net of 4,096 voxels, with nothing that minds them, and a count of voxels within six steps.
- **Q651.** Closed formulas. A stuff whose stretch light feels one to one, set trembling by Planck's rule, scatters light at $\hbar k^5/(9\pi\rho c_s)$ for a solid of inertia $\rho$ with slow waves of speed $c_s$, and at $\hbar tk^6/(3\pi\rho)$ after a time $t$ if it has no stiffness at all.
- **Q652, Q653, Q654.** The second derivative of the energy by every edge length, on nets with no order. Inertia: every voxel resists any change of its shape alike, $\frac{c^2}{64\pi G}\,\dot h_{ij}\dot h_{ij}$ for each unit of volume, $h$ its stretch. The second rule is put on as a condition.
- **Q655.** The same matrix, asked for rest states with mass at the corners.

## 4. What would count

There is such a stuff if on one net with no order light has its two waves and gravity its two, flows cost nothing, and the sky can be clear for some size of voxel that is not already ruled out. It fails if a rest rate or a third wave comes in that no rule takes away, or if light is scattered away at every size.

## 5. Expected by head before this note was fixed

- **Light needs lines that never end, and not a stiff net.** The first rule takes one of three directions away and leaves two waves, on any net. So 9EC's "a melt is a mirror" would be true only of a melt that lets go of its lines, or of a medium in which light is the sideways motion of voxels.
- **Like contacts will make fog.** Section 9Z has it that contacts uneven by one per cent have to be near the Planck length. A net with no order is uneven by far more. The figure $g$ I do not know to better than a factor of ten either way.
- **Contacts true to their place will not,** for a steady field: cells drawn in clear water do not make it cloudy. How much is left for a field that changes from place to place I do not know. The power in Q648 is a guess from counting.
- **Soft to every flow is no handicap for gravity.** If moving the corners about costs nothing, the energy can only depend on what such moves cannot undo, and that is the missing angle. To lowest order there is then one energy to write down, with one number in front, and it is the standard one. It stiffens gravity's waves, because no flow can undo those.
- **But it has a third change of shape that lowers the energy,** an even swelling from place to place. With ordinary inertia it runs away. The second rule removes it. Counting: light $3-1=2$; gravity $6-3-1=2$.
- **Swaps that nothing minds will undo space itself.** Each swap ties voxels that were a step further apart. After many, a net of four-port voxels is a random graph and has no three dimensions.

Q645, Q652, the first half of Q648 and the first half of Q655 are theorems, or nearly. Q646 and Q651 are arithmetic.

## 6. The lines, fixed before any is worked by script

- Q644: "on nets of four-port voxels with no order at all light has two sideways waves with no rest rate: for like contacts and for contacts true to their place the lowest waves come as twelve and then twenty-four, clear of each other, with rates in the ratio root 2 to 5 per cent, and the waves of no rate are as many as the voxels plus two and no more"
- Q645: "a swap can always hand its lines on: at every place on such a net where two voxels can become three or three become two, whole numbers for the new contacts exist that leave every voxel in balance, and for two into three one whole number is left free"
- Q646: "a swap that drops the lines of the contact it lets go is a leak: light that has come for 13.8 billion years allows less than one such swap for each contact in that time"
- Q647: "like contacts on a net with no order make fog: the spread of the twelve falls as the box's side to the power -1.5, give or take 0.3, and the cloudiness g is between 0.01 and 3, so light of 3.3 PeV from 8 kpc asks for a voxel smaller than a cube of 5e-36 m, a third of the Planck length; the ordered four-port net after one swap for each voxel gives the same g to a factor of ten"
- Q648: "contacts true to their place make none for a steady field, on any net and to rounding; what is left comes from fields that change from place to place: the spread of the twelve falls as the box's side to the power -2.5, give or take 0.4, and the voxel may be as large as 2e-31 to 2e-30 m"
- Q649: "in an ordered four-port net with like contacts each swap scatters as 0.01 to 3 voxels' worth of g, so fewer than one voxel in 1e25 may be out of place at 8.6e-28 m, one in 5e20 at 3.5e-29 m and one in 60 at the Planck length"
- Q650: "swaps at random that nothing minds take a net out of three dimensions: after ten for each voxel at least three times as many voxels lie within six steps as on the ordered net, where it is 239"
- Q651: "neither a soft solid nor an everyday liquid will do: a solid that gives at under 9e6 Pa and whose stretch light feels would need more than 1e180 kg of inertia in each cubic meter for light of 3.3 PeV to cross 8 kpc, and a liquid with inertia and no stiffness, 13.8 billion years old, more than 1e136"
- Q652: "on nets with no order that pay for missing angle only, every flow is free: N corners have exactly 3N+3 changes of shape that cost nothing, which are the moves of the corners and the even stretches of the box"
- Q653: "the same nets have exactly N-1 changes of shape that lower the energy; with ordinary inertia they grow, the longest of them at 0.9 to 1.1 times the rate of light of that length"
- Q654: "with the second rule held at every corner nothing grows, and the lowest waves come as twelve and then twenty-four, with rates in the ratio root 2 to 10 per cent and at the speed that stiffness and inertia give to 5 per cent: gravity's two waves and no third"
- Q655: "with mass at the corners the stretch of space equals the slowing of clocks at every corner of any net, exactly, so light bends twice as much as the clocks alone would bend it; and the slowing follows Newton's law with 4 pi G to 5 per cent for the longest waves on a net with no order"

**What each outcome would show.** Q644 or Q654 *failing:* no such stuff in this family, and the drain of section 9ED is closed. Q647 *holding:* a vacuum that flows cannot be made of hard, identical voxels unless they are smaller than the Planck length. Q648 *failing:* not of any others either, down to the size it then gives. Q650 *failing:* free swaps do no harm, and the second rule has one job less. Q655 *failing:* the second half of what gravity does to light is still missing. Eight lines can fail, in whole or in part: Q644, Q647, Q648, Q649, Q650, Q653, Q654 and Q655.

**To be reported and not tested.** What gives a net the second rule. What keeps its three dimensions. Whether the electron can live on a net with no order. What has to be corrected in section 9EC. What Grant would have to rule on.

**What it cannot show.** That the vacuum is such a stuff. Written for blocks, the second rule is the standard theory's own condition, put in and not found. Nothing here is quantum but the trembling of Q651 and the whole numbers of Q645. Large changes of shape, spin and particles are left out.

## 7. Sources

The books, on `main` @ `f16a83e`:

- `manuscript/ave-kb/common/vocabulary-register.md`:100: "contradicts Axiom 1 **chiral Laves K4 Cosserat crystal** + **LC network**"
- `manuscript/vol_1_foundations/chapters/03_quantum_and_signal_dynamics.tex`:84: "the substrate is an ordered chiral K4 crystal, and geometric-disorder wording is a leak"
- `manuscript/vol_3_macroscopic/chapters/01_gravity_and_yield.tex`:33: "the physical mechanism enabling this state is provided by the amorphous, over-braced nature of the substrate graph"

Published, read on 2026-12-24, some in part or in summary only:

- Costless moves and energy-lowering ones on any net of blocks inside a convex body: Izmestiev and Schlenker, theorem 1.16, <https://arxiv.org/pdf/0711.1981>: with $m$ inner corners the matrix has a kernel of dimension $3m$ and exactly $m$ negative values.
- Waves on a regular net of blocks, with the free moves and the wrong-signed swelling: Hamber's review, section 10, <https://arxiv.org/pdf/0901.0964>.
- A quantum model on a fixed net whose only long waves are gravity's two, by two rules like these; that its waves run at one speed is argued and not shown: Gu and Wen, <https://arxiv.org/pdf/0907.1203>.
- Light as a wave in a pattern of lines: Levin and Wen, <https://arxiv.org/abs/cond-mat/0407140>. A net whose links switch on and off and that is said to carry such light: Konopka, Markopoulou and Severini, <https://ar5iv.labs.arxiv.org/html/0801.0861>.
- A crystal melted by free slips that keeps its directions, as a model of gravity: Kleinert and Zaanen, <https://arxiv.org/pdf/gr-qc/0307033>. The same melting followed in real time leaves sideways waves with a rest rate: Beekman and others, <https://arxiv.org/abs/1703.03157v1>.
- Static foams of one size and light: Bernadotte and Klinkhamer, <https://arxiv.org/pdf/hep-ph/0610216>.
- Nothing may be slower than what moves through it: Landau's rule for flow without friction, equation 2.3 of <https://arxiv.org/pdf/1404.1284>; gravity's waves and fast cosmic rays, Moore and Nelson, <https://arxiv.org/abs/hep-ph/0106220>.
- Gravity's waves keep step with light to $-3$ to $+0.7$ parts in $10^{15}$: <https://arxiv.org/abs/1710.05834v2>. Light's bending against clocks: $\gamma=1+(2.1\pm2.3)\times10^{-5}$, <https://ui.adsabs.harvard.edu/abs/2003Natur.425..374B/abstract>.
- Light of $3.735\pm0.411$ PeV from $8.95\pm0.96$ kpc: <https://arxiv.org/abs/2512.16638>, as used in section 9Z.

*From memory:* gravity for blocks (Regge 1961); random nets for light with contacts true to their place (Christ, Friedberg and Lee 1982); scattering by small unevenness (Rayleigh; Landau and Lifshitz).
