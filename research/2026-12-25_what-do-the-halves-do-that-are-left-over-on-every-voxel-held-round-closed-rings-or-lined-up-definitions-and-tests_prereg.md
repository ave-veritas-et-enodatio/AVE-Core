# What do the halves do that are left over on every voxel? Held round closed rings, or lined up. Definitions and tests

**Date:** 2026-12-25, 15:53Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, Q488 to Q495. **None is worked for the endless vacuum at this commit; section 5 says what is known by hand, by a small script or by head.** Paper only: signs in whole numbers, and lowest levels. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* charges that hop from voxel to voxel, and a pointer on each voxel. *Where:* the rules are local, on a voxel and at a contact; what is asked for is a property of the bulk. *How fast:* at rest. *How strong:* small signal for the two rules that are added, large signal for the hops. *Depends on our net:* yes. It is made for four ports at fixed places, and the shortest closed ring of our net has six voxels.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes turning come in whole and half units, it lets a pointer be spread over several ports at once, and it turns strengths into rates.
**Put in by hand:** all that section 9CJ of the living document puts in (four alike ports; charges, and that no two share a place; two patterns; that two charges on one voxel count minus; the store at its balance of 4; the hop, and the swap of 1.5 hops; a pointer that clicks at each crossing). **New here:** a grip and a drift, section 3. Neither was in section 9CJ.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*, *by head*: worked without a script, on paper or roughly. Energies are counted in plain hops.

---

## 1. What was asked

The coordinator, another Claude, picked this step at 15:36Z on 2026-12-25. It was the option I had recommended: "Find what the left-over halves do". It is not *Grant's* choice, and *Grant* can redirect it.

In section 9CJ each voxel has a pointer that stands at one of its four ports. It clicks when a charge crosses, and that makes charges exclude each other. The four places of the pointer are two halves of a unit. A click turns one of them. **The other one is left over, on every voxel of the vacuum, and nothing said what it does.** It can bring the picture down. If all these halves line up, space has a direction. An electron would feel it in its spin, or in how fast it can run one way and the other. No such thing is seen, to some $10^{-22}$ eV for the spin and to some $10^{-21}$ of the speed (section 8).

It belongs to *Grant's* question of 01:48Z on 2026-12-25, "What does standard physics say that we aren’t looking at through a physical vacuum lens?" In section 9CJ an electron's half unit is one half of a whole thing, and the voxel keeps the other half. This step asks whether a vacuum full of such other halves can be quiet.

## 2. A sign that no crossing can change (*by hand*)

- **A sign on each voxel of a ring.** Take a closed ring of voxels. On each of its voxels the ring uses two of the four ports. From where the pointer stands, and from whether the voxel holds an even or an odd number of charges, one can read a plus or a minus by a fixed table. The table can be made so that a crossing by one of the ring's two ports turns this sign over, and a crossing by one of the two other ports does not.
- **The product round the ring stays.** A charge that crosses a contact of the ring touches two of its voxels, so two signs turn over. A charge that crosses any other contact turns none over. So every closed ring has a sign of its own for good. I call it the *ring's sign*.
- **That is all there is to a left-over half.** On its own it has three directions, as every half unit has. But each of them turns over the signs of some rings through its voxel. So as long as the ring's signs are sharp, it points nowhere.

## 3. Reading, moving, and the two rules that are added

- **Reading.** A rule *reads* a pointer if its energy depends on where the pointer stands, or on that and on where charges sit, and if it moves no pointer. A contact that feels whether a pointer stands at it reads it. The ring's signs are themselves something that is read, so no reading can change them.
- **Moving.** In section 9CJ a pointer moves at a crossing and at no other time. That is a latch: it stays where it is until a charge comes through. (Not the latch of section 9FF, which is the locked charge.)
- **The grip $g$,** a reading. Two pointers that stand at the same contact, one from each side, cost the energy $g$, or gain it if $g$ is negative. It is the plainest thing by which two contacts' pointers can feel each other.
- **The drift $h$,** a moving. A pointer also goes from any port to any other by itself, with the strength $h$. Then its *still* way, spread evenly over the ports, lies $4h$ below the three turning ways. In circuit words: the voxel's own wave has two resonances that are not at the same frequency. The latch leaks.
- **What they do by hand,** to lowest order. The grip alone can only act all the way round a closed ring, in three steps for a ring of six. It gives the ring's sign an energy. The grip once and the drift twice, once on each side, join the two left-over halves at a contact directly.

## 4. What is worked

- **Ring's signs** (Q488). By random play, in whole numbers, on a closed piece of our net with 128 voxels. And with whole matrices on the closed block of 4, with one place for a charge on each voxel.
- **The two strengths** (Q489, Q490), for the endless vacuum at the balance and a swap of 1.5: to third order in $g$ and $h$. Charges that exclude make plain determinants, so each step can be worked exactly on closed pieces of the net, of 54 and 128 voxels.
- **How a join is counted.** Two halves at a contact that both lie along it, the same way, have the energy $a g h^2$, and if they lie opposite, minus that. Across the contact the same with $b$.
- **What the joined halves settle into** (Q491, Q492). With the strengths of Q489 and Q490 the left-over halves of 16 voxels in a closed piece of the net are a problem of 65,536 states, which is worked exactly. *Order at a wave* is the mean square of the sum of all halves, each taken with the sign that the wave has at its place, for the best choice of an axis on each of the two kinds of voxel, divided by the square of the number of voxels.
- **A second way** (Q493): whole matrices for the voxel with four places.
- **What an electron feels** (Q494): the level of one charge more than the balance, to second order in the drift.

## 5. Known before this note was fixed

- **By hand and with small matrices:** the two halves in whole numbers. Where a pointer stands is always a product of both halves, in the same pairing. The drift pairs them another way. So the drift and a reading together can move the left-over half alone.
- **By a small script,** on the closed block of 4 with one place for a charge on each voxel: the formulas to third order, worked with determinants, agree with the whole matrix, to $10^{-10}$ hop for a grip alone and to $10^{-4}$ with a drift. In that block the shortest rings have two and four voxels, so it says nothing about how strong things are in our net.
- **By a small script, a first look at 4, 8 and 16 voxels** whose halves are joined only along the contacts and all equally: with one sign they come out alike and along one of the three axes, with the other one opposite on the two kinds of voxel. Published for halves joined equally in all directions on this same net: they line up below 0.44 or 0.53 of the strength of the join (section 8).
- **By a small script:** in the endless vacuum it costs 0.37 hop to turn over the sign of one contact, 0.51 for two contacts of one voxel, and 0.64 to 0.73 for two contacts on the two sides of a third one.
- **From these, by head:** $c$ of Q489 near $2\times10^{-4}$, $a$ and $b$ of Q490 near $-0.14$ and $+0.03$, and the drift of Q492 near 0.06 of the grip. The lines below leave room for what I may have missed.
- **Why there is little room between the two cases** (*published*, a conjecture that is proved in two dimensions for some cases, section 8): a vacuum with half a unit left at every such place cannot be plainly quiet. It has a direction, or it is restless, or its halves are tied over long ways, as the ring's signs tie them.

## 6. The lines, fixed before any is worked

- Q488: "reading does not move them: if a pointer moves only when a charge crosses, every closed ring of voxels keeps its sign for good; in 200,000 random crossings on a closed piece of our net with 128 voxels no ring of six ever changes; and on the closed block of 4 with one place for a charge on each voxel, with an energy drawn at random for every single way in which pointers and charges can stand, the signs of all rings go together with the whole matrix to 1e-12 hop, and in every state of sharp signs every left-over half has zero mean in all three directions, to 1e-9; with a drift of 0.1 hop the signs no longer go together with it"
- Q489: "a grip holds the rings: in the endless vacuum, to third order, a ring of six whose sign is the wrong one costs 2K, with K = c |g|^3 and c between 5e-5 and 2e-3"
- Q490: "a drift joins neighbors directly: with a grip g and a drift h the two left-over halves at a contact are joined with the strength a g h^2 along the contact and b g h^2 across it, a between -0.6 and -0.03 and b between 0.003 and 0.3 and smaller than a in size"
- Q491: "joined like that they line up, but not all one way: on 16 voxels with a and b of Q490 and no hold on the rings, for a grip of either sign, the strongest order of the lowest state is at one of the three waves X, which turn over from one layer of voxels to the next along one of the three axes, and it is at least twice the strongest order without such a wave"
- Q492: "the quiet state gives way at a small leak: on 16 voxels with both the hold and the join the mean sign of the rings of six falls through one half at a drift between 0.015 and 0.2 of the grip, for a grip of either sign"
- Q493: "the same by whole matrices: on the closed block of 4 with four places on each voxel and eight charges, a grip of 0.2 and a drift of 0.1 hop, the 16 levels of the left-over halves agree with the rule worked by determinants to a tenth of their spread"
- Q494: "an electron feels them: if all left-over halves pointed one way, an electron at rest with its spin that way and one with its spin the other way would differ by k h^2, k between 0.02 and 3 per hop"
- Q495: "heat asks for a grip: for the rings to have been at rest since the last time the universe had 6 MeV, at a contact length of 5e-28 m, the grip has to be at least between 4e-4 and 3e-3 of a hop"

**What each outcome would show.** Q488 holding: the left-over halves are harmless as long as the pointer is a latch, whatever reads it. Q489 and Q495: how strongly a contact has to feel its pointers if these halves are not to store heat. Q490 and Q491 holding: a pointer that leaks makes them line up, in a pattern without a net direction, so that an electron's spin at rest would not show it at once but its speed would (*by head*, to be worked out in the result). Q491 failing toward one common direction, together with Q494: the leak is ruled out by the spin of the electron itself, by some forty powers of ten. Q492: how good the latch has to be. If the number comes out far below its range, the picture needs a fine trim here.

**What it cannot show.** Why a voxel should have a pointer, and whether real contacts grip or leak. The two rules are the plainest ones I know, not all there are. A click that is not exact, or two pointers that turn each other as gears do, would move the left-over half as well (*by hand*, not worked). Everything is to lowest order in $g$ and $h$. Light's own field is not in it.

## 7. Two consequences to be said by head, whatever comes out

- **If the rings hold,** the smallest thing that can go wrong is a single contact whose sign is turned over. It touches six rings and costs $12K$. It cannot come or go alone, only in pairs. It has no charge.
- **If the halves line up in any pattern,** they carry slow waves. Slow waves hold much heat, so the sky and the first light nuclei speak against them as well.

## 8. Sources

From the branch:

- `research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`:143: "The half that is left over, because it can bring the picture down. How do the contacts join these halves, and what is their lowest state?"
- `research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`:21: "Four places to stand are two halves times two halves. The click turns one of the two halves and leaves the other alone."
- `research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`:135: "The exact click does not touch it, so nothing holds it, and every voxel could store heat in it."
- `research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`:116: "The electron takes one half of that along when it goes on, and the voxel keeps the other."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:5167: "leaves an idle half over as well, which nothing touches."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:37: "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"

*Looked up on 2026-12-25, as summarized to me and not read in full, unless quoted:*

- That no direction in space acts on an electron's spin, to $1.5 \times 10^{-22}$ eV across the Earth's axis and $4.4 \times 10^{-21}$ eV along it: Heckel and others, <https://arxiv.org/abs/0808.2673>.
- That an electron's speed is the same in all directions: Sanner and others, <https://arxiv.org/abs/1809.10742>, "limits on Lorentz symmetry violation parameters for electrons in the range of $10^{-21}$".
- That the universe once had at least 6 MeV: <https://arxiv.org/abs/2501.01369>, "we establish a lower bound on the reheating temperature of T_RH > 5.96 MeV", at 95 per cent.
- That magnets with half a unit left at every place of a net can have no quiet vacuum of the plain kind: Po, Watanabe, Jian and Zaletel, <https://arxiv.org/abs/1703.06882>.
- Halves joined equally in all directions on this net line up below 0.444 (alike) or 0.528 (opposite) of the strength of the join: <https://arxiv.org/abs/2410.13706>.
- A published relative on another net, where halves that were free line up as soon as a direct join is added: <https://arxiv.org/abs/2605.05196>, "each spin is free to point in any direction independently, yielding a 2^N-fold degenerate state".
- The same algebra on this net with one place on each voxel: Ryu, <https://arxiv.org/abs/0811.2036>.

*Standard, from memory:* half a unit has three directions of which only one can be sharp; that the third order of a small disturbance goes by chains of three steps; heat in slow waves.
