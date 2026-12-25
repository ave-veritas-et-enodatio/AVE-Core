# Why would one boundary have two slightly different sides? Its own weight a little off its middle, whether its thickness can hold the net, and what could put the weight on one side. Definitions and tests

**Date:** 2026-12-25, 02:41Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eight lines, Q550 to Q557 (this lane keeps the Q500s). **None is worked by script at this commit;** section 8 says what is known or expected by head, which is a good deal. Paper only: shapes of least energy, the rates of small ripples, sums of half quanta, arithmetic on published measurements. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the boundary between voxels and gaps, how it is made, and its shaking at rest. *Where:* local, ripples from next neighbors down to a fraction of a voxel; the net's long waves are waves of the bulk. *How fast:* the ripples' own rates; the bend asked about is steady. *How strong:* small signal, to first order in Planck's constant. *Depends on our net:* Q551 asks just that. The figures of Q552 and Q553 do.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which causes all the shaking.** Also light's speed, the electron's weight, and the electron's top speed set equal to light's.
**Put in by hand:** a boundary with a stiffness $\kappa$ and a mass $\sigma$ for each piece of surface, whose weight sits a little off its middle; the two-part wave with spin tied to motion, exclusion's sign, a half-full sea. "Voxel" and "gap" are the names of the boundary's two sides. **Sections 2 to 4 claim nothing about what is on either side. Section 5 does, and is marked.**
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, typed in the project chat on 2026-12-25 at 02:15Z, about my last result: "Well, what is a gap". The answer given there: a gap is the other side of the boundary. Then "voxels are heavier" says only that one side carries more inertia than the other, and the question becomes:

**Why would one boundary have two slightly different sides, alike at rest and unlike in motion?**

*Grant has not chosen this step.* It was the option I recommended on a card. The project's coordinator picked it, on paper only, and asked for this wording after Grant's question. Grant can redirect it.

**Why it matters for what an electron is.** *Standard:* an electron is two weightless halves, one of each hand, and its weight says how often one turns into the other. In this lane a small steady bend of the boundary does the turning. The last step (section 9DF of the living document) found that such a bend is left over by the boundary's own trembling, if both sides have the same springs and one side is heavier. But it had to put in two things: links from voxel to voxel, and a lump of mass on every voxel. Here I ask whether the boundary alone will do.

## 2. One length

- **At rest** the boundary has one property, its stiffness. Its energy is $\frac12\kappa M^2$ for each piece of surface, with $M$ twice the bend, positive where voxels bulge out. Swapping the sides turns $M$ into $-M$ and changes nothing.
- **In motion** it has its mass. The simplest thing that can tell the sides apart in motion, and not at rest, is one length $\lambda$ (*mine*):

$$\text{mass for each piece of surface}=\sigma\,(1+\lambda M).$$

- **What it does** (*by head*). On the level boundary $M$ is nought, so no ripple changes its rate. But if the boundary bends a little toward the side with more inertia, every ripple slows down and the half quanta get smaller. So the trembling pushes that way, all the time. The steady bend that is left is

$$H(x)=\frac{\hbar\lambda}{8\kappa}\sum_j\omega_j\,|\varphi_j(x)|^2,\qquad \text{on average}\quad \frac{C}{RS},\quad C\approx\frac{\pi n^2}{4\,(7.683)^2}\,\frac{\lambda}{R},$$

with $n$ ripples a voxel, their rates $\omega_j$ and shapes $\varphi_j$, and the stillness $S=\sqrt{\kappa\sigma}R^2/\hbar$ as before. The electron's weight is $C\,\hbar v/(RS)$.

- **What $\lambda$ is in a real wall** (*by head*). If the wall's weight sits a distance $z$ off its middle, $\lambda$ is about $z$ if each face keeps its own density, and about $-2z$ if the wall as a whole does and flows sideways to keep it. The sign does not matter: it says which side swells.
- **No loss for the electron's own level.** In the last step the electron's level lay below the average bend, because the ripples themselves were unlike on the two sides. Here they are alike to first order in $\lambda$, so level and average bend are the same.

*In circuit words:* one coil whose tap sits a little off its middle. At DC the tap does nothing. At AC the two halves are unequal, and a stage that works push against pull is left with a small DC offset.

## 3. What else the boundary has to do

- **Hold the net.** A boundary with stiffness alone gives way to every small slow strain, and the last step needed links for that. Section 9EF found that the next order of stiffness holds the net too: $\frac12k_2K^2$ with $K$ the product of the two bends. **A wall with two faces has it by itself** (*by head*): if the stiffness sits half and half in two faces a distance $\delta$ either side of the middle, $k_2=4\kappa\delta^2$, alike from both sides.
- **How thick** (*by head*). For the slowest long wave of the net to run as fast as $X$, the speed of a ripple with a wave number of $1/R$, it needs $k_2\approx0.10\,\kappa R^2$, so $\delta\approx0.16R$. *Published:* the walls of fat in water that do build the four-port net are 0.75 $R$ thick, which is $0.37R$ either side.
- **Let nothing run slower than light.** That goes for waves in the wall's own plane as well. If a wall is stiff in its own plane, just enough for that, it resists the bend too, and *by head* four tenths of the bend are lost.
- **Not slow the electron too much.** Neither side is held now, so there are more slow ripples.

## 4. What could put the weight on one side?

- **A rule** (*by head*). The boundary must be alike at rest *by its make*, or it needs a trim to parts in $10^{16}$. It is, if the forces can tell like from unlike but not heavy from light. Take a wall of pieces that stand side by side, each with two ends, A and B. Let every force stay as it is when A and B are swapped everywhere, and let A be heavier. Then no energy at rest can be odd in the bend. Yet like can keep to like, so that all A ends lie on one side.
- **Nature has such pairs** (*published*). The two charges in a hydrogen atom are equal and opposite to a part in $10^{21}$, and their weights differ 1,836-fold.
- **Without such a force the ends lie at random,** as the molecules of frozen carbon monoxide do, whose two ends are nearly alike (*published*). Then the wall's weight is in its middle, on average, and nothing is left.
- **Could the trembling itself sort them?** Shaking at rest can pick one order out of many that cost the same (*published*, "order by disorder"). Then nothing would have to be put in but the weights. Q556 asks. *By head* the answer is no.
- **Or it is history:** the boundary was made from one side, and its pieces cannot turn over.

## 5. Grant's cavitation as one candidate reason (*this section assumes something about the two sides*)

*Grant*, typed on 2026-12-24: "Feels like this should map pretty cleanly to cavitation. What do you think? A consistent cavitation rate?" and, on a pressure of a new voxel starting to form, "could always be there".

- **One side full of something that flows, the other empty.** The full side has to move along with the boundary, and the empty one has nothing to move. *Standard:* a drop and a bubble with the same skin ring at different notes, 8 against 12 for the square of the lowest. *By head* a ripple of wave number $q$ then has $\lambda=1/(4q)$, and the full side swells.
- **What it needs.** The two states must be in balance at rest and mirror each other in all forces, as in the textbook's model of boiling. That is the rule of section 4 with "full" and "empty" for A and B: full keeps to full.
- **Its weak spot is the amount.** If the amount of stuff is fixed, it sets the share of the full side, and that share has to be a half to $3\times10^{-16}$. So the medium needs a store from which it can take or leave some, as a mixture of oil and water that stands between spare oil and spare water does (*published*).
- **My lead in question 86 fails as worded** (*by head*). On a grid that keeps still, with pieces that hop from full to empty places, full and empty mirror each other in motion too: a full place hopping one way is an empty one hopping the other. However heavy a piece is, nothing is left. It needs a grid that trembles, with the full places heavier, or stuff that flows.

## 6. When it stands and when it drops out

The boundary alone **takes the place of links and lump** if all three hold: the faces that hold the net sit no further than $0.375R$ from its middle; the weight need sit no further off than those faces to leave a tenth of the bend that voxels held fast leave, which is $C=0.0175$ at 20 ripples a voxel; and the electron is slowed at most twice as much as with voxels held fast. It **drops out** if one of the three fails. A reason for the weight on one side counts as **a make** only if an explicit wall built that way (Q555) is alike at rest and shows the bend. Standing means that the medium gives the weight its form. The value stays calibrated.

## 7. How it is calculated

- **The bend, two ways:** from the rates and shapes on the level film, by the formula above; and from the rates on films bent a little either way, with the mass $\sigma(1+\lambda M)$ in place. All phases, with the count without an edge of the earlier steps, on three coverings.
- **The nets** with four, six and three ports from section 9EF, and the four-port net stretched by 2 per cent along a cube's edge.
- **The hold:** how the sum of $K^2$ over a voxel's boundary changes with a strain at the same volume, from the exact films; then to the next order in $k_2$, with the film free to give way.
- **The lag** as in the last step, ripples alike in every repeat, with their own rates and the half-full sea.
- **The explicit wall:** a closed ring of $N$ pieces, seen in a plane. Every piece has two points, A and B, a spring between them, springs to the like points of its neighbors, and crossed springs. The springs are the same for A and B. All moves are counted.
- **The sorting:** a flat wall of 16 by 16 places with waves in its own plane, the heavy ends all on one side, by turns, in stripes or at random.
- **The share held:** the bend that is left if the voxels' share of space may not change.

## 8. Known or expected by head before this note was fixed

- **Q550** could hardly fail: the formula gives 5.3 at 20 ripples. What it checks is the two ways against each other.
- **Q551.** On a smooth surface the sum over fast ripples does not know the surface's shape, up to terms of order $1/(qR)^4$. I expect one or two per cent.
- **Q552.** The first part follows from section 9EF's figures, unless the film gives way a lot. How much it does I do not know. *This is the line that decides.*
- **Q553.** With ripples that stand still it was 0.95 times (my own earlier runs). With their own rates I expect about the same.
- **Q554** is *arithmetic* once Q552 and Q553 are in.
- **Q555.** Alike at rest is by the make. The bend's size I cannot say: slow ripples and waves in the wall's own plane pull opposite ways.
- **Q556.** To second order in the distance of the weight from the middle, all heavy ends on one side couple ripples to the stiffest waves in the plane, and that raises the half quanta. So I expect no.
- **Q557.** Some tenth: with the share held the boundary can still bend one way here and the other way there, and those do not quite cancel.

**So the risk lies in Q552, Q553, Q555 and Q557.**

## 9. The lines, fixed before any is worked by script

- Q550: "one length and nothing else: with a mass of sigma (1 + lambda M) for each piece of surface, neither side held, no links and no lumps, the average bend left over is C/(R S) with C between 4.5 and 6 times lambda/R at 20 ripples a voxel, C grows as the square of the number of ripples to within 10 per cent between 10 and 40, and two ways of working it agree to 5 per cent"
- Q551: "the bend is the same everywhere: at 20 ripples a voxel it differs from place to place by less than 5 per cent of its average, root mean square; and at the same number of ripples for each piece of surface its average is the same to 3 per cent on the nets with four, six and three ports, and to 1 per cent on the four-port net stretched by 2 per cent along a cube edge"
- Q552: "the thickness holds the net: with the stiffness shared by two faces a distance delta either side of the middle, and no links, the slowest long wave of the net runs as fast as X for a delta between 0.13 and 0.22 R, and that the film gives way takes less than half off the hold at that delta"
- Q553: "the lag: with neither side held and ripples as fast as light the electron falls behind by 0.8 to 1.3 times as far as with voxels held fast, at 20 ripples a voxel"
- Q554: "what measurement asks: with all of the boundary's weight on one face, lambda once or twice delta, and a spacing of 5e-28 m, the electron's weight takes a stillness between 3e14 and 2e16 and between 3 and 200 kg of boundary a voxel, for 10 to 40 ripples; and the electron falls behind light by 1,300 to 13,000 times what light of 3.7 PeV allows, unless the two top speeds are set equal with the shaking included"
- Q555: "an explicit wall: a closed ring of 40 to 160 two-ended pieces, points and springs only, the same springs for both kinds of end, has the same shape and energy at rest with the heavy ends outside or inside; its half quanta differ, in proportion to the ring's bend to within 5 per cent, and by 0.3 to 3 times what ripples alone would give with lambda equal to the distance of the weight from the middle"
- Q556: "the trembling does not sort the ends: on a flat wall of 16 by 16 places, with waves in its plane whose squeezing speed is 0.5, 1, 2 and 4 times X and whose shearing speed is 0, 0.5 or 0.7 of that, the half quanta are larger with all heavy ends on one side than with them by turns, in stripes or at random, in every case"
- Q557: "the share held: if something keeps the voxels' share of space at a half, 3 to 30 per cent of the average bend of Q550 is left at 20 ripples a voxel"

**What each outcome would show.** Q550 failing: a slip of mine. Q551 failing: the electron's weight would feel the shape of the net, and so would differ from place to place in a net under strain. Q552 failing: the links stay, or the wall would have to be too thick. Q553 failing high: to hold one side is better after all. Q555 failing in its first part: my rule of section 4 is wrong; in its last: the waves in the wall's plane undo what the ripples do. Q556 failing: the trembling makes the two sides unlike all by itself, which would be the best outcome, with Planck's constant as the only cause. Q557 failing low: nothing on either side may resist; failing high: it does not matter.

**To be reported and not tested:** how much of the bend a wall loses that is stiff in its own plane; the same formula for light's own half quanta, if light rides a little to one side; the offset for one side full of something that flows, by the local formula; what the thickness takes off the bend.

## 10. What it cannot show

What the two ends of a piece are, or why one is heavier. How many ripples a voxel's boundary has, or what makes it so hard to shake. Who the electron's partner is (section 9DD), which this step leaves as it was. What makes the two top speeds equal.

## 11. Sources

From the branch:

- `research/2026-12-25_the-hard-to-shake-boundary-stands-on-paper-if-voxels-and-gaps-are-tied-alike-and-voxels-are-heavier-alike-at-rest-by-their-make-but-why-a-voxel-is-heavier-is-not-known-and-the-two-top-speeds-are-still-set-equal-by-hand_result.md`:23: "Links and lump are put in, and nothing here says why a voxel should be heavier than a gap."
- `research/2026-12-25_the-hard-to-shake-boundary-stands-on-paper-if-voxels-and-gaps-are-tied-alike-and-voxels-are-heavier-alike-at-rest-by-their-make-but-why-a-voxel-is-heavier-is-not-known-and-the-two-top-speeds-are-still-set-equal-by-hand_result.md`:72: "The electron's level is not just the average bend."
- `research/2026-12-25_the-hard-to-shake-boundary-stands-on-paper-if-voxels-and-gaps-are-tied-alike-and-voxels-are-heavier-alike-at-rest-by-their-make-but-why-a-voxel-is-heavier-is-not-known-and-the-two-top-speeds-are-still-set-equal-by-hand_result.md`:131: "Swap full and empty, and the energy is the same. Yet the full side is heavier."
- `research/2026-12-25_the-hard-to-shake-boundary-stands-on-paper-if-voxels-and-gaps-are-tied-alike-and-voxels-are-heavier-alike-at-rest-by-their-make-but-why-a-voxel-is-heavier-is-not-known-and-the-two-top-speeds-are-still-set-equal-by-hand_result.md`:128: "A consistent cavitation rate?"
- `research/2026-12-25_the-hard-to-shake-boundary-stands-on-paper-if-voxels-and-gaps-are-tied-alike-and-voxels-are-heavier-alike-at-rest-by-their-make-but-why-a-voxel-is-heavier-is-not-known-and-the-two-top-speeds-are-still-set-equal-by-hand_result.md`:116: "that pressure of another one starting to form could always be there."
- `research/2026-12-25_light-does-not-survive-on-a-voxel-surface-with-no-pattern-though-the-one-light-electron-does-so-the-vacuum-keeps-a-pattern-and-a-hard-one-since-an-electric-field-pulls-on-the-surface-that-carries-it_result.md`:159: "The next order of the resistance to bending holds all three."
- `research/2026-12-25_the-boundarys-own-shaking-loosens-the-hold-on-voxel-and-gap-but-if-the-net-holds-only-the-voxels-it-leaves-a-small-steady-offset-which-is-the-electrons-weight-if-the-boundary-is-very-hard-to-shake_result.md`:22: "Between sides that are alike in every respect the shaking leaves no offset."
- `research/2026-12-24_a-pot-at-the-boil-holds-the-push-but-not-the-electrons-weight-which-is-the-amount-of-steam-and-for-one-electron-voxel-and-gap-can-be-held-or-be-exactly-alike-but-not-both_result.md`:18: "Boiling holds the push, not the weight."

Published, looked up before this note was fixed, through a page reader that works from stored copies:

- Walls of fat in water that build the four-port net, 35 per cent water, a repeat of 96.7 Å and a half wall of 17 to 19 Å: <https://pubs.rsc.org/en/content/articlehtml/2015/sm/c5sm00311c>
- The energy of a double layer as "an infinite series in powers of Gaussian curvature": Schwarz and Gompper, <https://ar5iv.labs.arxiv.org/html/cond-mat/0009025>
- Drops and bubbles, after Lamb: <https://dept.aem.umn.edu/people/faculty/joseph/archive/docs/946-sphere-short.pdf>
- Diamond's gap for electrons changes with the weight of its atoms alone, by 14 meV for each unit of atomic weight: Cardona, <https://arxiv.org/pdf/cond-mat/0410194>. The small steady dipole of hydrogen with one heavy nucleus: <https://arxiv.org/abs/0809.3736>
- The charges of proton and electron are opposite and equal to $10^{-21}$: <https://arxiv.org/pdf/1102.2766>
- Carbon monoxide "has a very small dipole moment", and its molecules do not line up on freezing: <https://en.wikipedia.org/wiki/Residual_entropy>
- An order "stabilized by zero-point quantum fluctuations" among many that cost the same: Champion and others, <https://ar5iv.arxiv.org/html/cond-mat/0112007>
- Mixtures "which coexist with both oil and water": Andelman and others, 1988, <https://www.tau.ac.il/~andelman/reprints/026_JdePhys_1988_49_1065.pdf>

*Standard, from memory:* half a quantum for each wave at rest; how the sum over fast waves on a surface goes; that a medium's state of rest does not depend on its masses; the bend and surface of parallel faces; hopping of full and empty places.
