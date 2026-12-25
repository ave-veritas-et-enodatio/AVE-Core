# Can half a unit of turning and exclusion come from two ends at once, in a foam? A line's end beside an end of its partner line, what fills the vacuum, a gyrator of one whole unit at each corner, and what an uneven foam does to it. Definitions and tests

**Date:** 2026-12-25, 21:14Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, Q1816 to Q1823. **None is worked by its script at this commit; section 6 says what is known by hand or by head.** Paper only: lowest levels of small fixed pieces, resting fields on fixed foams, signs in whole numbers, and numbers by hand. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* a line's end in a voxel, an end of its partner line at a corner, and the two together. *Where:* the pair sits on one corner and its four voxels. What fills the vacuum is a matter of the bulk. *How fast:* at rest, and slow against a voxel's beat. *How strong:* large signal at the corner, small signal for light. *Depends on our net:* the signs do not. The levels and the split do; they are for foams, where three voxels meet along a seam and four at a corner.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes both kinds of end come in whole units. In numbers for the lab also the speed of light, 1/137, and the strength of the strong push as in section 9CM.
**Working choices of *Grant* that it rests on, all of 2026-12-25:** an electron is the end of a field line (16:59Z); no voxel has a state of its own (15:55Z, a working assumption); foam (18:34Z, a lean and not a ruling); each voxel is one material at one potential (18:56Z).
**Put in by hand:** walls that store a line's energy, seams that carry a ring current, line ends that cross walls with a plain sign, and that a crossing is as strong as its wall is large (or all alike). *No minus is put in anywhere, no half unit, and no rule by which a crossing reads anything.* What fills the vacuum is put in where it is said.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*, *by head*: worked without a script, on paper or roughly. One hop is $\hbar c/2d$, with $d$ the mean distance of neighbors: $2.8\times10^{12}$ GeV at $d = 3.5\times10^{-29}$ m and $9.9\times10^{14}$ GeV at $10^{-31}$ m (question 211 asks for the finer one). A beat is $d/c$.

---

## 1. What was asked

The coordinator, another Claude, said at 18:53Z on 2026-12-25 that foam comes after the step of section 9CM. What to ask of a foam was left to me. It is not *Grant's* choice, and *Grant* can redirect it.

Up to section 9CM the minus between two electrons, and half a unit of turning, are put in by hand: that a crossing reads the lines, that two charges on one voxel count minus, that ring currents carry the same signs, and half a unit on each end. Section 9CM ends with a known way out. A thing that is an end of a line *and* of its partner line at once excludes its like in a medium without a single minus sign. **So: does that work in a foam, where the voxels are not alike? What does it need of the vacuum? What speaks against it? And do the rules that were put in come out of it?**

*Grant* wrote at 20:55Z of the motor view, in which an electron's two halves are a motor's forward and backward field and speed is an ideal transformer between them: "I like this framing a lot, feels more natural. Apply this to any existing contentions we have, and audit what the threads are working on." The coordinator asked me at 20:56Z whether the gyrator that I had found at a foam's corners could be the ideal motor's own, "that same element and not one part more", and whether the minus after a full turn is "only the half-angle sign that Park's turn already has or something it can't give, such as exclusion". Sections 3 and 4 answer both by hand. Q1816, Q1817 and Q1821 put the answers to a test.

## 2. Two kinds of line in a foam

| | a line | its partner line |
|---|---|---|
| runs | from voxel to voxel, through walls | from corner to corner, along seams |
| is held by | the wall's store (a capacitor) | the ring current of the three voxels round a seam (a coil) |
| ends | in a voxel | at a corner, where four voxels, six walls and four seams meet |
| one end means | one whole line comes out through the voxel's walls | one whole turn of phase comes out through the corner's four seams, a quarter each if they are alike |

- **A double end** is a line's end in one of the four voxels round a corner that holds a partner's end.
- **Which line is meant?** Not light's own, for the reason in section 8. It is the line of section 9CM, which every piece of matter ends and of which only odd or even is left.
- **Foams used:** Kelvin's, Weaire and Phelan's, and foams without order: points thrown at random and evened out by moving each point three times to the middle of its voxel. Walls are flat and lie half way between points.

## 3. What a double end does (*by hand*)

- **Four places.** The line's end can sit in any of the four voxels. With a quarter of a turn through each ring of three, its four levels are $\pm\lambda_1$ and $\pm\lambda_2$, with
$$\lambda_1^2+\lambda_2^2=\sum t^2,\qquad \lambda_1\lambda_2=t_{12}t_{34}+t_{13}t_{24}+t_{14}t_{23},\qquad (\lambda_1-\lambda_2)^2=(t_{12}-t_{34})^2+(t_{13}-t_{24})^2+(t_{14}-t_{23})^2,$$
where $t$ is the strength of a crossing. If opposite walls at the corner are alike, the lowest level is two alike, at $-\sqrt3\,t$ if all are. Half turns of the corner about two axes then count opposite in the two orders, and one full turn counts minus. *That is half a unit of turning.* Without the partner's end the lowest level is single, at $-3\,t$.
- **It is a one-pole motor.** A charge that goes round a partner's end is the oldest motor there is (*Faraday's*): one pole in the middle, no commutator. Its law is $V=k\times$ (turns per second), $k$ being the flux that comes out of the pole. Here that flux is one whole unit, $k=h/e$, or $4.14\times10^{-15}$ volts for each turn per second. A charge that goes past from one side to the other turns the pair by exactly $\hbar$, from plus one half to minus one half.
- **It excludes its like.** Let three double ends come to one corner from three directions, and let $\varphi_i$ be the angles of these directions round the short way from the partner's end to the line's end. Doing crossing 1 before crossing 2, or after it, differs by the phase $\varphi_2-\varphi_1+\pi$. For the three pairs together the angles cancel, and three half turns are left: minus. So a swap counts minus, from whatever directions they come, if they come from far away. With arms of a length $L$ the phase misses half a turn by some $2d/L$, one way or the other by the side on which the line's end sits, and that cancels in the mean over the four voxels. For a line's end alone, or a partner's end alone, nothing is left: plus. $N$ line ends with $M$ partner ends give $(-1)^{NM}$ (*standard:* Goldhaber, 1976).
- **What Park's turn has of this, and what it does not.** *Park's* turn by an angle can be written with half the angle, and then a full turn gives minus one. That is a sign of *one* thing turned once. Exclusion is a sign of *two* things that trade places. The one does not bring the other:

| what sits there | one full turn | a swap of two |
|---|---|---|
| a plain line's end | plus | plus |
| a plain line's end with half a unit of its own (sections 9CG to 9CI) | **minus** | plus |
| a double end | **minus** | **minus** |
| a double end with half a unit of its own | plus | **minus** |

- **So the half angle alone can't give exclusion.** A double end gives both, out of one count, $N$ times $M$.

## 4. What it needs of the vacuum (*by hand and by head*)

- **Three ways to be filled with pairs.** Let the vacuum take in and give out bundles of $2p$ line ends and $2q$ partner ends, $p$ and $q$ without a common factor. Loose is then only what does not wind up the filling: one, two or more of $(p,q)$. Two of them are swallowed, so only odd or even is left. *The loose end excludes its like if $p$ and $q$ are both odd, and else not.* Odd or even, there are three classes: $(1,0)$, $(0,1)$ and $(1,1)$. In one of the three the vacuum's loose end excludes. **So a minus need not be put in. It would be a matter of which pairs fill the vacuum.** *Standard,* in other words ('t Hooft's oblique confinement; Moy, Goldman, Sohal and Fradkin, 2022).
- **The filling hides the partner and ties the two ends.** In a vacuum of pairs of double ends the far field of both ends is screened, and a line's end without its partner hangs on two strings. So it is the filling that keeps the two together.
- **The rules that were put in should then come out** (Q1819): each crossing done twice leaves such a vacuum as it was, so any two crossings either do not notice each other or count minus with their order. Of three crossings at one voxel an odd number of pairs then count minus. Up to names there is one such rule: all pairs do. That is the rule for lines of section 9CL, and the voxel's own rule with it.
- **One part more, a gyrator at each corner.** It ties the voltage at a wall to the current round a seam at the same corner, $I=gV$, stores nothing and loses nothing. With one whole unit, $g=e^2/h=1/25{,}812.8$ ohm, every partner's end draws one line's end along (*standard:* Witten, 1979). It takes the class $(0,1)$ into $(1,1)$. Two units bring it back. So with plain parts it is an odd or an even number for the whole vacuum, no dial.
- **Is it the motor's own gyrator?** It is the same law with the same constant, $h/e$ for one turn and one charge for one turn. *For the minus nothing has to be added:* the double end is that motor. What the corner's gyrator adds is the tie, and it sits in the vacuum, whether an electron is there or not. The vacuum's own filled electrons do act as such a gyrator, and its dial is the angle of the motor's d-axis, the phase of the tie between the two halves: turned once round, the vacuum has gained one unit (*standard:* axion electrodynamics). But those are electrons that exclude already. As the source of the minus that would go in a circle.

## 5. What is worked

- **The corner** (Q1816). All corners of Kelvin's and of Weaire and Phelan's foam and of ten foams without order of 200 voxels. The whole turn is shared among the four seams as the resting field shares it, with each seam's coil by its length over the area of its ring. Crossings by wall area, and once more all alike. The mean crossing is one hop.
- **The swap** (Q1817). Fields at rest on foams that repeat, Kelvin's with 1,024 voxels and three without order with 1,000 or more. Three arms run along walls and seams to one corner. The phase between the two orders is added up from the lines on the walls and the shifts that the partner's ends leave there, and the mean is taken over the four voxels in which each line's end can sit.
- **The table of fillings** (Q1818), in whole numbers.
- **The rule** (Q1819). All tables of signs for 3 to 7 walls at a voxel. Then closed foams that change at random: a wall opens between two voxels, a wall shuts, a new voxel comes in at a corner, a voxel goes. In each change the ways to go on from the signs of the rings that stay are counted, exactly, over odd and even. On foams of up to eight voxels the levels of loose ends are compared with those of electrons.
- **The tie** (Q1820). One line's end on large pieces of foam with a partner's end in the middle and free outer rings. The lowest level, and the hold on the four voxels at which it first drops below that of the foam alone. The partner's end is priced with rings that hold as $K(1-\cos)$.
- **Light** (Q1821). The table that ties each wall's voltage to every other wall's phase, summed over all corners.
- **Hops of a double end** (Q1822). Kelvin's foam: the lowest pair of states at a corner, carried to the next corner while the line's end stays where it is, and round each kind of wall.
- **The uneven foam** (Q1823). At each corner the split and the way it points. How much of it is left over long distances, from waves on foams of 2,000 voxels and more. Then the time after which a spin has lost its way: $1/T=\langle F^2\rangle\,\tau/\hbar^2$, with $F$ the split averaged over the size $L$ of the thing and $\tau$ how long a pattern lasts, $L/v$ in a foam that stands still, $v=370$ km/s (we move at that pace against the sky).

## 6. Known before this note was fixed

- **By hand:** all of sections 3 and 4. So the first half of Q1816, all of Q1817 but how close a foam comes, Q1818, Q1819 (its second half by counting unknowns against corners for each of the four kinds of change), and the first half of Q1821. For these the scripts are checks of my hand work and no news.
- **By a theorem:** the first half of Q1820. Phases on crossings can only raise a lowest level, on any net (*standard,* the diamagnetic inequality).
- **By head:** near the middle of a seam in a foam with ideal angles the hop of Q1822 is $1/\sqrt2$ times one, with no turn. In Q1816 I expect a split of about one hop, since walls differ much in size. For Q1823, with a split of one hop that does not cancel over distance: in a foam that stands still a neutron's spin, on $10^{-15}$ m, would last some $10^{-12}$ s at $3.5\times10^{-29}$ m, and still less than a second at the Planck length. If the foam rearranges in some ten beats, hours at $3.5\times10^{-29}$ m or years at $10^{-31}$ m. So I expect the first half of Q1823 to hold, *and that is a blow to the picture.*
- **From this branch:** a charge near a pole has half a unit and does not bind by itself on the four-port net (2026-12-22). In a random foam all new walls open from nothing (section 9PA).
- **Not known:** the holds and prices of Q1820, Q1822 on Kelvin's real angles, how close the swap comes in a foam, the size of the split, and how far it cancels.

## 7. The lines, fixed before any is worked by its script

- Q1816: "half a unit at one corner: at every corner of Kelvin's foam the lowest level of a double end is two alike to 1e-10 hop, and half turns about two axes count opposite in the two orders; in Weaire and Phelan's foam that holds at 6 corners of 46; in ten foams without order it holds nowhere, and the middle split is 0.5 to 2 hops; but the motor's constant stays one whole unit at every corner of every foam"
- Q1817: "a swap counts minus: on Kelvin's foam and three without order the phase of a swap of double ends, in the mean over the four voxels in which each line's end can sit, is half a turn to 3 parts in 100 with arms of 4 mean distances or more; and 0 for line ends alone and for partner ends alone"
- Q1818: "one filling in three: among all bundles of 2p line ends and 2q partner ends with p and q up to 50, the loose end excludes its like in about a third (32 to 35 of 100), just where p and q are both odd; a whole unit of gyrator at each corner swaps the classes (0,1) and (1,1) and leaves (1,0), and two units bring each back"
- Q1819: "the rules come along: for 3 to 7 walls at a voxel the tables of signs in which every three crossings have an odd number of minus pairs are 2^(z-1) in number and all become 'every pair counts minus' by a change of names; and in each of 300 random changes of a closed foam (a wall opens or shuts, a voxel comes in or goes) the signs on the rings that stay fix those on the new rings, up to the names of the new crossings, so nothing has to be set on a new voxel or a new wall; loose ends then have the levels of electrons to 1e-9 hop on foams small enough to solve in full"
- Q1820: "what ties the two: in plain foam nothing does; without a hold no level lies below that of the foam alone, on Kelvin's foam and on three without order, and it takes a hold of 4 to 12 hops on each of the four voxels; a partner's end costs 5 to 8 times what holds a ring, over 20 hops with the strands' hold of section 9CM"
- Q1821: "light is blind to it: with gyrators of one and the same value at all corners, whole or not, nothing is left in light's equations, to 1e-10, on any foam; at a border where the value changes by one unit just e^2/h is left, whatever the border's shape, and light that crosses it is turned by 0.418 degrees"
- Q1822: "a double end keeps its spin: on Kelvin's foam a hop along a seam turns its half unit by less than 5 degrees, and a way once round a four-sided or a six-sided wall leaves plus; so it runs as a plain heavy thing with half a unit and brings no weightless halves"
- Q1823: "an uneven foam that stands still is out: at no distance of the voxels from the Planck length to 3.5e-29 m does the split of Q1816 leave a nuclear spin the 60 hours that are measured; if the foam rearranges within 10 beats it does, at 1e-31 m"

**What each outcome would show.** Q1816 failing in its first part, or Q1817: my algebra or the script is wrong. Q1816's middle split under 0.5: an uneven foam does less harm than I think. Q1819 failing: the rules of section 9CL do not follow, and are still put in. Q1820 failing toward a small hold: plain parts could tie the two by themselves. Q1821 failing: a gyrator at each corner would show in light, and is out. Q1822 failing: a double end has a hand, or meets weightless halves of its own, and that would bear on *Grant's* leading question why a line's end should have two halves. Q1823's first half failing: the split cancels, and uneven foam is no objection. Its second half failing: a double end whose half unit hangs on four voxels is out in any foam without order.

**What it cannot show.** Why the vacuum should be filled with pairs of double ends and not in one of the two other ways. That a light electron comes of it: a double end by itself is heavy. That voxels are real: the signs are known physics on any net.

## 8. To be said by head, whatever comes out

- **Energy in, stored and out.** All is at rest. Nothing flows in or out. Stored are the line's field in the walls and the partner's field in the rings. The turning sits where the two cross and costs nothing extra. A gyrator stores nothing: what goes in at the wall comes out at the ring. Who pays for the vacuum's pairs is open. They would have to gain by it, or they would not be there.
- **A correction to the last step.** The result note of section 9CM says that for light's own lines a double end is out "because an electron has no magnetic pole". *That reason is wrong.* If all things had the same ratio of pole to charge, the poles could be renamed away and nobody would notice (*standard,* in Jackson's textbook). It is out for the reason of section 9CL: a W ends one line of light and does not exclude, neutrons and neutrinos exclude and end none.
- **A hand.** The mirror, and a film run backwards, turn a pair of like sign into one of unlike sign. So a vacuum of one kind of pairs has a hand. If a vacuum treated both signs of the partner's end alike, a film run backwards could forbid the split of Q1816 (*standard:* Kramers). Whether plain parts in a foam can do that is open.
- **The electron's electric dipole.** In the mean the line's end lies 0.235 $d$ from the partner's end, along the spin. For light's own charge that is a dipole of $8\times10^{-28}$ e cm at $3.5\times10^{-29}$ m, where measurements leave less than $4.1\times10^{-30}$. For a light electron made of two halves this part can be taken out by a change of names, since both halves carry it alike (*by hand*). So I do not count it as a kill, nor as passed.
- **Light, if its own lines had such gyrators.** The oldest light in the sky seems turned by $0.277\pm0.057$ degrees, and those who measured it do not yet rule out faults of the instruments. One border would give 0.418, a patchwork of both kinds 0.209 on the average. That idea is published for other walls (Takahashi and Yin, 2020). *A lead, no support.*

## 9. Sources

From the branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4783: "So no saving of energy picks the minus or the half unit."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4785: "is why the strands' ring currents should carry the rule (question 144)."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4744: "The condition: two charges that change places on one and the same voxel have to count minus already."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:1234: "Coils, capacitors and gyrators alone, as what makes a charge whole | No. They pass any amount"
- `research/2026-12-25_the-line-that-neutrons-and-neutrinos-end-is-there-already-every-quark-electron-and-neutrino-is-one-loose-end-and-the-vacuum-may-let-go-of-lines-in-even-numbers-only_result.md`:159: "For light's own lines that is out, because an electron has no magnetic pole."

*Looked up on 2026-12-25, as summarized to me and not read in full, unless quoted:*

- A pair of a charge and a pole: Goldhaber, 1976, Physical Review Letters 36, 1122.
- In a medium of plain parts whose angle has gained a whole turn, a pole without charge excludes its like: Metlitski, Kane and Fisher, 2013, <https://arxiv.org/abs/1302.6535>. A medium of that kind with no sign in it anywhere: Geraedts and Motrunich, 2014, <https://arxiv.org/abs/1408.1096>.
- The same on a net in space and time: "a lattice counterpart of the Witten effect which endows the 't Hooft line with electric charge", 2025, <https://arxiv.org/abs/2505.05050>.
- Vacua filled with bundles of charges and poles, and when what is left over excludes: Moy, Goldman, Sohal and Fradkin, 2022, <https://arxiv.org/abs/2206.07725>.
- Charges that exclude, placed at the middle of tetrahedra, with a changed law of *Gauss*, on any net of tetrahedra: Chen and Kapustin, 2018, <https://arxiv.org/abs/1807.07081>.
- A gyrator from one filled level, coupled by capacitors: Viola and DiVincenzo, 2014, Physical Review X 4, 021019. Light turned in steps of 1/137, as measured: Wu and others, 2016, <https://arxiv.org/abs/1603.04317>.
- The oldest light's turn: <https://arxiv.org/abs/2608.06480>, "unknown systematics in neither Planck, nor ACT can yet be excluded". Walls that turn it by whole steps: Takahashi and Yin, 2020, <https://arxiv.org/abs/2012.11576>.
- Spins that keep their way: helium-3 "up to 60h", <https://arxiv.org/abs/0905.3677>; neutrons 1,550 s in a trap, <https://dspace.mit.edu/handle/1721.1/131025>; electrons in atoms "in excess of 60 seconds", <https://arxiv.org/abs/1005.1617>.
- Same ratio of pole to charge for all things: Jackson, as quoted in <https://arxiv.org/abs/2303.05624>.

*Standard, from memory:* *Faraday's* one-pole motor and *Park's* turn; Witten's effect of 1979; the electron's dipole limit of 2023; our pace of 370 km/s against the sky.
