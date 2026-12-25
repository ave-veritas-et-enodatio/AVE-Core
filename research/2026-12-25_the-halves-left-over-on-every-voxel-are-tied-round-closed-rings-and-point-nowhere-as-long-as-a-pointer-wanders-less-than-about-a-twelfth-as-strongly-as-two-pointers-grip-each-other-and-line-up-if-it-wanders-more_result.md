# The halves that are left over do no harm if a voxel's pointer stays where it is between crossings: they are tied round closed rings and point nowhere. If it wanders by itself more than about a twelfth as strongly as two pointers grip each other, they line up, and space gets a direction

**Date:** 2026-12-25, 17:22Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: signs in whole numbers, and lowest levels. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-25_what-do-the-halves-do-that-are-left-over-on-every-voxel-held-round-closed-rings-or-lined-up-definitions-and-tests_prereg.md`
Prereg-commit: `395675176d792856c5e6b825c55801348fe928ca`

**Tags.** *Kind:* charges that hop from voxel to voxel, and a pointer on each voxel. *Where:* the rules are local, on a voxel and at a contact; what comes out is a property of the bulk. *How fast:* at rest. *How strong:* small signal for the two rules that are added, large signal for the hops. *Depends on our net:* yes. It is made for four ports at fixed places, and the shortest closed ring of our net has six voxels.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes turning come in whole and half units, it lets a pointer be spread over several ports at once, and it turns strengths into rates.
**Put in by hand:** all that section 9CJ of the living document puts in (four alike ports; charges, and that no two share a place; two patterns; that two charges on one voxel count minus; the store at its balance of 4; the hop, and the swap of 1.5 hops; a pointer that clicks at each crossing). **New here:** a grip and a drift. *Working assumption (Grant, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.* The quiet state below could not be without it (section 11).
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*, *by head*: worked without a script, on paper or roughly. *Added after*: not among the fixed lines. Energies are counted in plain hops.

**Where this stands with Grant.** The coordinator, another Claude, picked this step at 15:36Z on 2026-12-25. It was the option I had recommended. It is not *Grant's* choice, and *Grant* can redirect it.

## 1. In short

- **What was open.** In section 9CJ each voxel has a pointer that stands at one of its four ports, and it clicks when an electron crosses. That makes electrons exclude each other. The click uses one half of the pointer. The other half was left over, on every voxel of the vacuum. If all these halves line up, space has a direction, and nobody has ever seen one.
- **They do no harm if the pointer stays where it is between crossings.** Every closed ring of voxels then has a plus or a minus that no electron can change, wherever it goes. The left-over halves hold these signs, and that is all they hold. They point nowhere, and they have no waves. This is exact, and it stays so whatever else feels where the pointers stand.
- **What makes the signs all alike.** Let two pointers that stand at the same contact feel each other. I call that the *grip*. Then a ring with the wrong sign costs energy, and the vacuum has all its rings right.
- **How good the pointer's latch has to be.** If a pointer also wanders by itself, the halves of neighbors are joined directly, and that works against the rings. On 16 voxels the rings win as long as the wandering is weaker than 0.078 to 0.085 of the grip, about a twelfth. Above that the halves line up.
- **Why lined up is out** (*by head*). They line up in layers, and one axis of space becomes special. An electron would then run faster along one axis than along another, by some $2\times10^{-13}$ for voxels as far apart as four ports allow, and by some $2\times10^{-19}$ for the closest ones. Measured is less than some $10^{-21}$ (*published*, section 14).
- **What heat asks for.** If the signs can change at all, the grip has to be at least $4\times10^{-4}$ of a hop, for voxels as far apart as four ports allow. My figures hold up to some tenths of a hop. Between the two the grip may be anything, and the wandering anything below a twelfth of it. Neither is a fine trim.
- **Six of the eight lines hold.** Q491 fails for one sign of the grip, by a little. Q494 fails altogether: I had expected an electron at rest to feel lined-up halves at the lowest order, and a mirror forbids it.
- **What stands against it most.** It needs *Grant's* working assumption that no voxel has a state of its own. So that it comes out is no support for the medium. Why a voxel has a pointer, what holds it in place and what makes the grip are not known. The limit of a twelfth is read off 16 voxels. And a perfect latch would not be good either (*by head*): a new voxel would come in with half of its signs wrong, and nothing could mend them. So the latch has to slip a little.

## 2. The picture

![Left: a ring of six voxels before and after an electron crosses one of its contacts. Two signs have turned over, and all six multiplied give the same as before. Right: how surely a ring keeps its sign, against how strongly a pointer moves by itself. It drops from one to a small value at about a twelfth of the grip](2026-12-23_spherical-voxel-working-scripts/leftover/ring_or_lined_up.png)

*From the saved outputs. Left: worked in whole numbers. Right: 16 voxels in a closed piece of our net, with the strengths of section 6.*

- **The pointer** is a wave on the voxel's four ports with one quantum in it (*my reading*). It can stand at one port, or be spread over them. Four places are two halves times two halves. The click turns one of the two halves.
- **Reading and moving.** A rule *reads* a pointer if its energy depends on where the pointer stands, or on that and on where charges sit. It *moves* a pointer if it takes it from one port to another. In section 9CJ only a crossing moves it. That is a latch, like a switch with a click-stop. (Not the latch of section 9FF, which is the locked charge.)
- **The grip** $g$ is a reading: two pointers at the same contact, one from each side, cost the energy $g$, or gain it if $g$ is negative. **The drift** $h$ is a moving: a pointer goes from any port to any other by itself, with the strength $h$.

## 3. The fixed lines and what became of them

- Frozen (Q488): "reading does not move them: if a pointer moves only when a charge crosses, every closed ring of voxels keeps its sign for good; in 200,000 random crossings on a closed piece of our net with 128 voxels no ring of six ever changes; and on the closed block of 4 with one place for a charge on each voxel, with an energy drawn at random for every single way in which pointers and charges can stand, the signs of all rings go together with the whole matrix to 1e-12 hop, and in every state of sharp signs every left-over half has zero mean in all three directions, to 1e-9; with a drift of 0.1 hop the signs no longer go together with it" **Holds.** No ring changed. In the whole matrices all signs go together with the matrix, and a left-over half has no mean in any direction, to the last digit. With a drift the signs do change.
- Frozen (Q489): "a grip holds the rings: in the endless vacuum, to third order, a ring of six whose sign is the wrong one costs 2K, with K = c |g|^3 and c between 5e-5 and 2e-3" **Holds.** $c$ is 2.76 to 2.95 $\times10^{-4}$ on 54 to 250 voxels, and 2.9 carried over to the endless net.
- Frozen (Q490): "a drift joins neighbors directly: with a grip g and a drift h the two left-over halves at a contact are joined with the strength a g h^2 along the contact and b g h^2 across it, a between -0.6 and -0.03 and b between 0.003 and 0.3 and smaller than a in size" **Holds.** $a = -0.097$ and $b = +0.011$, carried over to the endless net.
- Frozen (Q491): "joined like that they line up, but not all one way: on 16 voxels with a and b of Q490 and no hold on the rings, for a grip of either sign, the strongest order of the lowest state is at one of the three waves X, which turn over from one layer of voxels to the next along one of the three axes, and it is at least twice the strongest order without such a wave" **Fails in part.** The strongest order is at the waves X for both signs, and for a grip below zero it is 4.6 times the order without a wave. For a grip above zero it is only 1.8 times (section 4).
- Frozen (Q492): "the quiet state gives way at a small leak: on 16 voxels with both the hold and the join the mean sign of the rings of six falls through one half at a drift between 0.015 and 0.2 of the grip, for a grip of either sign" **Holds.** At 0.085 of the grip if it is above zero, and at 0.078 if it is below.
- Frozen (Q493): "the same by whole matrices: on the closed block of 4 with four places on each voxel and eight charges, a grip of 0.2 and a drift of 0.1 hop, the 16 levels of the left-over halves agree with the rule worked by determinants to a tenth of their spread" **Holds.** To 2.7 per cent of their spread.
- Frozen (Q494): "an electron feels them: if all left-over halves pointed one way, an electron at rest with its spin that way and one with its spin the other way would differ by k h^2, k between 0.02 and 3 per hop" **Fails.** It is zero to this order, and I had overlooked why (section 4).
- Frozen (Q495): "heat asks for a grip: for the rings to have been at rest since the last time the universe had 6 MeV, at a contact length of 5e-28 m, the grip has to be at least between 4e-4 and 3e-3 of a hop" **Holds.** At least $9.7\times10^{-4}$ hop.

*Could have gone otherwise:* all but Q488, whose first half I had worked by hand.

## 4. Where I was wrong

- **An electron at rest does not feel the left-over halves at the lowest order** (Q494). I had expected an energy of 0.02 to 3 times $h^2$ between its two spins if all halves point one way. It is zero, to $10^{-12}$. The pointer is moved twice, both times about the same axis. A mirror that holds this axis leaves all of that as it is, but turns the electron's spin over. So the two spins must have the same energy. Whole matrices on two voxels say the same. In the next order something is left (section 8).
- **For a grip above zero the order in layers is not twice as strong as the order without** (Q491), but 1.8 times. A sixteenth of each figure is only every half with itself. I had not thought of that when I fixed the line. Without it the ratio is 3.0. Two states share the lowest level here. The figure is their mean, and no single one of them that I tried comes above 1.9. For a grip below zero it is 4.6, as fixed.
- **The spacing in Q495 is the older bound,** for three ports. Four ports allow $3.5\times10^{-29}$ m at the most (section 9Z of the living document), which I had overlooked. Section 9 gives both.
- **Slips, all caught before the numbers were taken.** On 54 voxels my first ring was a straight line of six voxels, which closes only because that piece is closed. On 16 voxels I first took 128 rings of six; only 32 of them close in the endless net. And I first filled in one of nine parts of the join by a mirror. That is not allowed, because the click has a hand; a check of the sum showed it.
- **A slip that the second run showed.** The search for the lowest level on 16 voxels had missed some of the states that share it. The figures for the order at the waves moved in the fourth digit, and near the limit in the second. I worked it again with a search that finds all of them. No verdict and no other figure in this note changed.

## 5. The sign of a ring

- **A sign on each voxel.** A ring uses two of the four ports of each of its voxels. The sign is read from where the pointer stands and from whether the voxel holds an even or an odd number of charges. For a ring that uses ports 1 and 2:

| the pointer stands at | port 1 | port 2 | port 3 | port 4 |
|---|---|---|---|---|
| even number of charges | plus | minus | plus | minus |
| odd number of charges | minus | plus | plus | minus |

- **What a crossing does to it.** With the click of section 9CJ a crossing by port 1 or 2 always turns this sign over, and a crossing by port 3 or 4 never does. There is such a table for any two ports, and for all four, where it is just even or odd. For one port or for three there is none. So a line of voxels that ends has no such sign. It takes a closed ring.
- **The product round the ring stays.** An electron that crosses a contact of the ring turns over two of its signs. One that crosses any other contact turns over none.
- **Tried** (Q488). 200,000 random crossings on 128 voxels, 256 rings of six: not one change. Then I let pointers move by themselves, as a cross-check. After ten such moves 58 rings had changed, after a hundred 118, about half, as with coins.
- **Whole matrices** on the closed block of 4 say it exactly. I gave every single way in which pointers and charges can stand an energy of its own, drawn at random. The signs of all rings stay sharp, and between states of the same signs a left-over half has no effect at all. It is the same if every single crossing also gets a strength of its own (*added after*).
- **What a left-over half can do.** In each of its three directions it turns over the signs of 8 of the 12 rings of six that pass through its voxel. As long as the signs are sharp it has no direction.

## 6. How strongly the rings are held and neighbors are joined

- **By hand:** the grip alone acts only all the way round a ring, in three steps for a ring of six. A ring with the wrong sign costs $2K$ with $K = c\,|g|^3$. The grip once and the drift once on each side join two neighbors: with $a\,g h^2$ along the contact and $b\,g h^2$ across it.
- **In the endless vacuum,** worked on closed pieces of our net. A charge that goes once round the piece can count plus or minus in each of three directions. I took two of these ways, and they come together as the piece grows:

| voxels | $a$, one way | other way | $b$, one way | other way | $c$, one way | other way |
|---|---|---|---|---|---|---|
| 54 | −0.0924 | −0.1209 | +0.0100 | +0.0170 | $2.76\times10^{-4}$ | $2.95\times10^{-4}$ |
| 128 | −0.0959 | −0.1048 | +0.0108 | +0.0129 | $2.87\times10^{-4}$ | $2.91\times10^{-4}$ |
| 250 | −0.0966 | −0.1001 | +0.0110 | +0.0119 | $2.89\times10^{-4}$ | $2.90\times10^{-4}$ |
| carried over to the endless net | −0.0968 | −0.0958 | +0.0112 | +0.0110 | $2.90\times10^{-4}$ | $2.90\times10^{-4}$ |

- **Used from here on:** $a = -0.0965$, $b = +0.0111$, $c = 2.9\times10^{-4}$. The minus of $a$ says: with a grip above zero two neighbors' halves would like to lie the same way along their contact, and slightly opposite across it. With a grip below zero it is the other way round.
- **Any other rule that only reads** gives the rings an energy in the same way. It cannot join neighbors.

## 7. What the joined halves settle into, and how good the latch has to be

- **The join alone** (Q491), on 16 voxels with all 65,536 states. The order at a wave is 1 if all halves follow it fully, and a sixteenth if they do not know of each other:

| | no wave | layers across x, y or z | the four waves along the corners |
|---|---|---|---|
| grip above zero | 0.101 | 0.178 | 0.069 |
| grip below zero | 0.044 | 0.202 | 0.083 |

- **The pattern:** all halves lie across one axis, say x, and they turn over from one layer of voxels to the next along x. On the two kinds of voxel they are mirror images of each other, with y and z exchanged. Which way they lie across x I cannot read off 16 voxels. There is no net direction, but one axis is special.
- **On the endless net** (*by a small script, with the halves as plain arrows, added after*): the layers lie 45 per cent lower than all halves alike. A slow twist on top of the layers may lie another 2 per cent lower. A closed piece of 16 voxels cannot show it. Plain arrows give each half a direction of its own, so this is an estimate that goes against the working assumption. The 16 voxels, worked exactly, settle into the same layers.
- **Hold and join together** (Q492). The mean sign of the rings falls through one half at a drift of 0.085 of a grip above zero, and at 0.078 of a grip below zero. By comparing the two energies alone I get 0.078 and 0.075. To this order it does not matter how strong the grip is.
- **In circuit words:** the wave on the voxel's four ports has one common mode and three that swing against each other. A drift of $h$ means that the common one lies $4h$ below the others. For the latch to hold, the four resonances have to agree within about a third of the grip.

## 8. What an electron would feel (*partly added after*)

- **At rest, to lowest order: nothing** (Q494, section 4).
- **In the next order,** if all halves pointed one way, its two spins would differ by 9 to 10 $h^3$ for the drift alone (54 voxels, electrons of 0.4 and 0.8 hop; on 128 voxels 8 for the heavier one). With one drift and two grips it is 0.15 to 0.22 $g^2h$. Even that would be some thirty powers of ten above what was measured, for any grip that heat allows. But the halves do not all point one way (section 7).
- **On the move** (*by head*). With layers across one axis, the strength with which a crossing electron swaps its pattern is changed along the two other axes, and not along this one. So its top speed depends on the direction, by about as much as the join is worth, counted in hops. If the join is worth less than some hundred times 6 MeV, the halves were shaken loose when the universe was that hot, and stored its heat (section 9). So it has to be worth half a GeV or more. That is $2\times10^{-13}$ hop for voxels $3.5\times10^{-29}$ m apart, the most that four ports allow, and $2\times10^{-19}$ hop if they are as close as the Planck length. Clocks with electrons moving in different directions leave room for some $10^{-21}$. So the lined-up state is out at any spacing.
- **In the quiet state** no direction is left, and the halves have nothing to give or take below the cost of a wrong sign.

## 9. What heat asks for, and the smallest thing that can go wrong

- **One contact whose sign is turned over** is the smallest thing (*by hand*). It makes six rings wrong and costs $12K$. It cannot come or go alone, only in pairs. It has no charge, and it excludes its like, by the same algebra as the click.
- **The universe once had 6 MeV or more** (*published*). If the signs can change at all, heat then made such things. For them to be no more than a hundredth of what light held, $K$ has to be some 50 MeV or more, so $12K$ more than half a GeV. At $5\times10^{-28}$ m, the spacing at which I had fixed the line, that asks for a grip of at least $9.7\times10^{-4}$ hop (Q495). At $3.5\times10^{-29}$ m, the most that four ports allow, it is 56 MeV, 0.7 GeV and $4\times10^{-4}$ hop. For closer voxels the grip may be weaker still.
- **With a perfect latch** heat cannot reach the signs at all. Then this limit falls away.
- **Not followed up:** a thing that is neutral, heavy, made only in pairs, and lasts, is what a dark kind of matter would have to be.

## 10. What it says to Grant's ideas

- *Grant*, at 19:13Z on 2026-12-24: **"if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?"** For exclusion I had to say in section 9CJ that how new voxels come in plays no part. For the left-over halves it does (*by head*). A new voxel whose pointer is still brings no sign with it: each ring through it is half right and half wrong. With a perfect latch that would stay so for good. And with a grip of a thousandth of a hop each wrong contact would weigh some 10 GeV. So either the latch slips a little, by less than a twelfth of the grip, and the new voxel finds its place among the others. Or it comes in with the right signs. So here the way new voxels arrive does decide something.
- *Grant*, at 01:48Z on 2026-12-25: **"What does standard physics say that we aren’t looking at through a physical vacuum lens?"** The books give the electron half a unit of turning and do not ask where the other half is. In this picture it is in the vacuum, one on every voxel, and it is silent. As long as the latch holds I know of no experiment that would show it (*by head*).

## 11. What counts against it

- **It is the working assumption that makes the quiet state pass.** A half unit that has a state of its own always points some way. So if each voxel had one, its left-over half would point somewhere, and it could not be tied round rings. The pass is then no support for the medium. It says what the medium has to be like. In section 9HH of the living document another thread came to the same for the signs that a passing electron leaves.
- **The latch, the grip and the pointer are put in.** That a contact feels both of its pointers is natural enough (*by head*): if a pointer means that a port is shorted, then a contact with both ends alike holds less of the books' zero-point energy than one with unlike ends. For a line as long as the contact that gives a grip of about −0.8 hop. It would then not have to be put in. At that strength the orders I leave out are no longer small (section 13).
- **How strong the grip may be** is not known. All the strengths here are for a weak one. The check of Q493 is at a fifth of a hop.
- **Sixteen voxels.** The limit of a twelfth comes from one small closed piece. A larger one is out of reach for exact work. The comparison of energies on the same piece says nearly the same, but it is not independent.
- **Other ways to move a left-over half** (*by hand*). A click that is not exact turns it along. Two pointers that turn each other, as gears do, grip it directly. Both have to be weak as well. I have not worked how weak.
- **The quiet state is a known kind,** and so is the way it ends: many published models on nets of this sort have signs round closed rings (section 14). *Mine* are the reading as a voxel's pointer with a latch, the strengths, and the limits.
- **All that stands against section 9CJ** stands against this too. That the vacuum settles on the click rests on one voxel with four neighbors.

## 12. What is not shown

What holds a pointer in place between crossings. Whether a new voxel finds the right signs, and how fast. What a strong grip does. Light's own field is not in it. Nothing here was checked by anyone else.

**What could come next.** *Ask what the pointer is.* *Grant* has since chosen an electron as the end of a field line. Then the field lines at a voxel's four ports may be all the pointer there is, and exclusion might come from how lines may end on a voxel, with no pointer put in. *Let new voxels in:* give a growing patch a latch that slips a little, and see whether the signs mend before the next voxel comes, and what that costs. It is the question with which *Grant* opened this thread. Or work the grip that the contact's own wave gives, at its natural strength. Or wait for the independent check of the step on the pointer, which another thread has begun.

## 13. Checks that could have failed

- **Whole matrices, the full voxel** (Q493). The closed block of 4 with four places on each voxel and eight charges has 3,294,720 states. With a grip of 0.2 and a drift of 0.1 hop its 16 lowest levels spread over 0.11 hop. The rule worked by determinants gives them to 2.7 per cent of that.
- **Whole matrices, the smallest voxel** (*added after*). With one place on each voxel it is 1.0 per cent. With both strengths cut to a quarter the largest miss falls by a factor of 295. Fourth order, which I leave out, would give 256.
- **At the strength that the contact's own wave would give** (*added after*; section 11): a grip of −0.8 and a drift of 0.06 hop, on the smallest voxel. The rule gives the levels to 1.7 per cent of their spread. Without the third order it is 4.0 per cent. So what I leave out is then nearly half as large as the third order itself.
- **Another way to work the strengths** (*added after*). On 16 voxels with one place each I wrote out all 12,870 states of the charges and solved the equations of third order, with no integral over time and no determinant. All 228 chains come out the same, to $10^{-9}$.
- **A contact at another port,** which looks quite different in the algebra, gives the same $a$ and $b$, to $10^{-11}$ (54 voxels, store 4.4).
- **The points in time.** Three, four, five or six in each stretch give the same to one part in ten thousand; the largest pieces were worked with two, which is right to a quarter of a per cent.
- **The 32 rings of 16 voxels** all get the same sign, their rules go together, and all can be right at once, for a grip of either sign.
- **Q494 by whole matrices** (*added after*): two voxels joined by four contacts, five charges. The join of the electron's spin to a left-over half is zero in second order and not in third.
- **Run twice.** I worked all but seven of the 98 output files a second time, from the folder on the branch. They gave the same numbers, to $2\times10^{-13}$, but for the part on 16 voxels. That part I worked once more, with the better search of section 4. Worked only once: the matrix with 3,294,720 states, the electron at rest on 16 and on 128 voxels, and three of the tests on the points in time.

## 14. Sources

From the branch:

- `research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`:21: "Four places to stand are two halves times two halves. The click turns one of the two halves and leaves the other alone."
- `research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`:135: "The exact click does not touch it, so nothing holds it, and every voxel could store heat in it."
- `research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`:148: "So the halves that are left over would be tied to each other round such rings and in no other way."
- `research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`:149: "If a pointer can also go from port to port by itself"
- `research/2026-12-25_what-do-the-halves-do-that-are-left-over-on-every-voxel-held-round-closed-rings-or-lined-up-definitions-and-tests_prereg.md`:25: "So as long as the ring's signs are sharp, it points nowhere."
- `research/2026-12-25_what-do-the-halves-do-that-are-left-over-on-every-voxel-held-round-closed-rings-or-lined-up-definitions-and-tests_prereg.md`:64: "If the number comes out far below its range, the picture needs a fine trim here."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:37: "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?""
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3923: "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:590: "No voxel has a state of its own. Only the whole vacuum has one."

*Looked up on 2026-12-25, as summarized to me and not read in full, unless quoted:*

- That no direction in space acts on an electron's spin, to $1.5 \times 10^{-22}$ eV across the Earth's axis: Heckel and others, <https://arxiv.org/abs/0808.2673>.
- That an electron's speed is the same in all directions: Sanner and others, <https://arxiv.org/abs/1809.10742>, "limits on Lorentz symmetry violation parameters for electrons in the range of $10^{-21}$".
- That the universe once had at least 6 MeV: <https://arxiv.org/abs/2501.01369>, "we establish a lower bound on the reheating temperature of T_RH > 5.96 MeV", at 95 per cent.
- That magnets with half a unit left at every place of a net can have no quiet vacuum of the plain kind, so that halves which stay quiet have to be tied over long ways: Po, Watanabe, Jian and Zaletel, <https://arxiv.org/abs/1703.06882>.
- Signs round closed rings that nothing can change, in magnets that are solved exactly: Ryu, <https://arxiv.org/abs/0811.2036>, on this net; and on another net with halves left over, <https://arxiv.org/abs/2605.05196>.

*Standard, from memory:* a half unit has three directions of which only one can be sharp; third order goes by chains of three steps; the zero-point energy of a line of length $L$ is $-\pi\hbar c/24L$ with both ends alike and $+\pi\hbar c/48L$ with one end shorted and one open; heat makes $e^{-E/T}$ of a thing that costs $E$.
