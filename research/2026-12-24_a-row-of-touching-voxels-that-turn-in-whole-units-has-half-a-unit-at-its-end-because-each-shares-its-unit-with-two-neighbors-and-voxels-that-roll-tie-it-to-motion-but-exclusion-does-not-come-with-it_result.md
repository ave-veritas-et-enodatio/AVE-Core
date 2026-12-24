# A row of touching voxels that each turn in whole units has half a unit at its end by itself, because every voxel shares its unit evenly between its two neighbors; a contact on which voxels can roll ties that half unit to the end's motion; exclusion does not come with it

**Date:** 2026-12-24, 22:05Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: exact levels of short rows, lowest states of endless rows, counting. No engine, nothing followed in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_does-a-row-of-touching-voxels-each-turning-in-whole-units-have-half-a-unit-at-its-end-and-does-the-contact-tie-it-to-the-ends-motion-definitions-and-tests_prereg.md`
Prereg-commit: `d8141381c3c31c4a2e831e181eb07288f6b456cd`

**Tags.** *Kind:* the turning of whole voxels, and the state of a whole row of them. *Where:* the coupling is local, at a contact; the half unit belongs to the end of a row and fades over some six voxels. *How fast:* at rest, except the long waves of section 5. *How strong:* whole units, one to a voxel; contacts from weak to a hundred times the voxel. *Depends on our net:* the half unit does not; how uneven a contact may be depends on the row's shape; the waves of section 5 do.
**Inputs, named as Grant's ruling asks.** Planck's constant: it is what makes turning come in whole units. Light's measured strength, in one remark of section 8.
**Put in by hand:** that a line of flow is a row of voxels that carry one whole unit of turning each, while all others carry none; that contacts resist slipping and twisting, let the voxels roll on each other, and feel only how the surfaces move; that a contact can hand a unit on; exclusion.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Added after*: not among the fixed lines.

**Where this stands with Grant.** It is the step recommended on the card of 20:51Z. I worked it while the card was open. *Grant* chose it by a tap at 22:03Z ("Look for it in plain parts"), when the calculations were done and before this note was. A choice of what to work on, not a ruling.

## 1. In short

- **Yes, a half unit comes by itself.** Take a line of touching voxels, each with one whole unit of turning. It has half a unit at each end, and nobody put a half in.
- **The reason is plain.** Every voxel hands half of its unit to each neighbor, because that costs less than pairing off. At the end of the line one half has no taker.
- **Bends do not matter, if the contact is nearly even.** It has to resist twisting about as strongly as slipping. Then every shape of row that the four-port net allows, as far as tried, has the half unit. A contact that resists only slipping is not enough for most shapes.
- **The contact may be as strong as it likes.** I had expected a very strong one to lock the voxels in pairs. It does not. That is the one fixed line that failed, and it failed on the good side.
- **The contact can tie spin to motion.** If voxels roll on each other and the contact hands their turning on, the end's half unit is rolled over by half a turn each time the end moves on by a voxel. The long waves of such an end have their spin along the motion or against it. That is the form of the electron's wave.
- **It need not.** If the voxels are grown together, so that rolling is harder than slipping, the half unit is still there, but it is handed on without a turn and the tie is gone. So one yes or no is left, and it is about hardware: *can two voxels roll on each other at a contact?*
- **What it does not give:** exclusion. That still takes the rule of section 9CA of the living document. The two can stand together on the four-port net if half a fluxoid rests in every neck of the voxels.
- **Two more marks against.** Nothing here says why a voxel on a line should carry a unit when at rest it carries none. And an end that hops only to the next voxel has many light waves, not one light electron.

## 2. Why half a unit is left over

![A row shares its units](2026-12-23_spherical-voxel-working-scripts/rows/half_left_over.png)

*Drawn from formulas. Left: a zigzag row and its two halves with no taker. Middle: the two ways to share. Right: what the contact does to the half unit as the end moves on.*

Every contact has to pass on some turning from one side of the row to the other. Passing on S units costs S times (S + 1), in units of $\hbar^2/2\mu$, with μ the inertia of the contact.

| | What the contacts pass on | What that costs | On average |
|---|---|---|---|
| Every voxel hands half to each side | ½, ½, ½, ½ | ¾, ¾, ¾, ¾ | **¾** |
| Neighbors pair off | 1, 0, 1, 0 | 2, 0, 2, 0 | **1** |

- **It is the same as with a current.** Two equal wires that carry half each lose half of what one wire loses that carries it all.
- **The table is exact for a very strong even contact** (*by head*: there the amount passed at each contact is a definite number). For weaker ones the sharing is less neat, but the half unit at the end stays whole. No small push can take it away unless it tells forward in time from backward (*standard*).
- **This state is known.** Affleck, Kennedy, Lieb and Tasaki described it in 1987, for crystals. What is added here is the voxel's contact in place of a crystal's coupling, rows that bend, contacts of any strength, and what the contact does to the half unit when the end moves.

| Strength of the contact, its inertia over the voxel's | Cost per voxel, found | If locked in pairs |
|---|---|---|
| 1 | 0.49 | 0.55 |
| 4 | 0.63 | 0.76 |
| 30 | 0.71 | 0.91 |
| 100 | 0.73 | 0.95 |

## 3. The fixed lines and what became of them

- Frozen (Q414): "the contact: for two voxels with one unit each and a contact with a spring against slipping and a spring against twisting, worked in full with the springs' own swing, when both springs swing at 5 or more times the voxel's own rate (Planck's constant over two pi, over the voxel's inertia) and their stiffnesses are up to 4 to 1 apart either way, the nine lowest levels come as one, three and five with the two steps between them as 1 to 2 within 10 per cent, and in the lowest the mean of the first unit times the half-turned second is below -1, where -2 is the most it can be" **Holds** for six pairs of springs, the softest at 5. The second step is 2.01 to 2.06 times the first. In the lowest level the mean is -1.70 to -1.88. Within a group the levels spread by at most 8 per cent of the first step. Keeping more swings in the springs moves nothing by more than $10^{-9}$.
- Frozen (Q415): "any bend: with a weak even contact the levels of a row do not depend on its bends, to 1e-9 couplings for 20 random rows of 8 voxels; its four lowest levels draw together by at least a quarter for every two voxels added from 8 to 12; and the fifth stays at least 0.41 couplings above the lowest" **Holds.** Over the 20 rows no level moves by more than $3\times10^{-13}$ couplings; that part is bookkeeping. The four lowest draw together by 31 per cent from 8 to 10 voxels and by 30 per cent from 10 to 12. The fifth lies 0.79 to 1.35 above.
- Frozen (Q416): "which contacts: with a weak contact in an endless row, running time backward twice counts minus at an end for straight rows at evenness 0.5 and 1.05 and not at 0.3 and 1.2, for zigzag rows at 0.9 and 2 and not at 0.6, and for screw rows at 0 and 1.2 and not at 1.5" **Holds in all ten places.** Eight are read off the endless rows. For the straight row at 0.3 and 0.5 I go by a second way, closed rings of 6, 8, 10 and 12 voxels, since the endless rows did not settle there (section 11). The rings put the change at 0.430, 0.424, 0.421 and 0.420.
- Frozen (Q417): "any shape: at evenness 0.9 and 1.1 it counts minus for each of ten random endless rows with a repeat of eight contacts" **Holds** for all 20. A mark made on such a row fades over 5.1 to 6.5 voxels, or a little more (section 11).
- Frozen (Q418): "not too strong: with an even contact a row keeps the minus when the contact's inertia equals the voxel's, and has lost it, with the voxels locked in pairs, when it is thirty times the voxel's" **Fails in its second half.** At strength 1 the minus is kept, as said. At 30 it is kept too, and no pairs form: a unit times its half-turned neighbor has the same mean at every contact, -1.35. *Added after:* the same at 4 and at 100. What I had left out: on a long row the voxels near an end take up what the half unit there brings with it, and then sharing is cheaper (section 2). Short open rows do go to pairs. With 6 to 10 voxels at strength 30 they cost 0.95 to 0.97 a voxel, near the pairs' cost and far from the shared one.
- Frozen (Q419): "handed on: when a row of eight voxels grows by one through a contact with axis n, the half unit at its end is given half a turn about n: exactly, to 1e-8, at evenness 1, and with a share of at least 0.98 at evenness 0.9 and 1.1, for each of 100 random rows" **Holds.** At evenness 1 the share is 1 to $10^{-13}$ on all 100 rows. At 0.9 the least share is 0.99998 and at 1.1 it is 0.99998. The two states of the half unit lie at one level to $10^{-9}$ couplings or better, and the next level is at least 0.60 higher. This is for the way of handing on that the test note fixed; section 5 has others.
- Frozen (Q420): "tied: an end that hops so on the four-port net has long-wave levels of plus and minus four thirds of hop times wavenumber times contact length, to 1 per cent in 100 random directions, each made of states with spin along and spin against the motion, while without the half turn the level is a parabola" **Holds for waves long enough.** The worst direction is off by 0.3 per cent at a wavenumber of 0.01 over the contact's length, by 0.9 at 0.03 and by 1.5 at 0.05. The line should have said how long the waves must be, and did not. Each level has one state along the motion and one against. Without the half turn the level is a parabola.
- Frozen (Q421): "both rules at once: half a fluxoid can rest in every neck at once on closed blocks of the four-port net but not of the three-port net, and where it rests the rule of section 9CA makes a swap of two ends count minus and a full turn count plus" **Holds, and is bookkeeping.** Round one voxel the loops of all its necks cancel. So half a fluxoid in each neck asks for an even number of ports: four will do and three will not. On closed blocks of 8, 64 and 216 voxels every flat cut is crossed by an even number of contacts as well. The swap and the full turn are those of Q407 in the last step.

Seven hold. One fails in its second half. *Hardly able to fail:* the first part of Q415, Q420 and Q421. *Could have gone otherwise:* Q414, Q416, Q417 and Q419.

## 4. What it asks of the contact

**Evenness** is how strongly the contact resists twisting, over how strongly it resists slipping.

| Shape of the row | Half unit at evenness | None, or not settled, at | Range I gave by head |
|---|---|---|---|
| Straight (not on our net) | 0.5, 1, 1.05 | 0.3, 1.1, 1.15, 1.2 | 0.40 to 1.11 |
| Zigzag, two ports by turns | 0.85, 0.9, 1.1, 2 | 0.6, 0.75, 0.8 | 0.79 to about 4 |
| Screw, the four ports by turns | 0, 0.9, 1.1, 1.2, 1.25 | 1.3, 1.35, 1.5 | below 0 to 1.29 |
| Ten random shapes | 0.9 and 1.1: all ten | 0.5: 7 of 10 have it; 0.25: 1; 0: 0 | not made |

*The places outside the fixed lines are added after.*

- **Where it is lost,** the units freeze in place, up and down by turns, and no half unit is left.
- **Rolling** (*added after*). The fixed lines are about voxels that roll on each other freely. Voxels that are grown together at a neck do not. Random rows once more, with a contact that resists rolling too:

| Evenness | Resists rolling, over slipping | Endless rows with a half unit | Share of the half turn at a step | Share handed on with no turn |
|---|---|---|---|---|
| 1 | 0.5 | 5 of 5 | at least 0.999 | at most 0.0001 |
| 0.76 | 0.53 | 5 of 5 | at least 0.995 | at most 0.0002 |
| 1.33 | 1.71 | 5 of 5 | at most 0.0005 | at least 0.991 |
| 2 | 3 | 5 of 5 | at most 0.0006 | at least 0.977 |

- **The half unit does not care whether voxels roll.** All 20 of these rows have it.
- **The tie does care,** so it says something about the hardware. The change lies where rolling and slipping are resisted alike: there the part of the coupling across the contact goes through nought and changes sign (*by head*). Below it the end's spin is tied to its motion, above it not.
- **What that means for a neck** (*by head, rough formulas of standard elasticity*). On the smooth surface of section 9AP the neck's radius is 0.81 of half a contact length. A short solid neck of that width has the numbers of the second line of the table, a thin-walled one those of the third. So it depends on what the neck is made of. Two balls that touch at a small spot roll freely, but they have an evenness near nought, and that would not do for most shapes.
- **Length** (*by head*). A row has to be long enough for its two ends to stand clear of each other. For a weak contact that is some six voxels. For a strong one it grows as the square root of the strength, to about 35 voxels at strength 30. Rows with a strong contact that are shorter lock in pairs, as I had expected of all of them.
- **Springs.** The rows were worked with contacts that store energy as a coil does. With springs two voxels show the same preference (Q414), and so do three (*added after*). But it gets weaker the stiffer the springs are: 0.059, 0.036 and 0.021 $\hbar^2/I$ for springs that swing 5, 10 and 20 times as fast as a voxel turns. Long rows with springs are not worked.

## 5. The tie between spin and motion

- **What happens at a step.** The contact gives the next voxel a unit. The half unit at the end passes on to it, turned by half a turn about the contact's axis: $i\,\sigma\cdot n$. It is as if the last voxel had rolled over the next.
- **It is not fragile.** At evenness 1 it is exact. At 0.9 and 1.1 the share of the half turn is at least 0.9999. At one half it is still at least 0.94 on 25 rows (*added after*).
- **What the long waves look like.** Four levels meet at the middle. Away from it they go as $\pm\tfrac43\,t\,d\,k$, with t the hop, d the contact's length and k the wavenumber, and each has spin along or against the motion. This is the wave of a light electron before it has any weight.

**When the tie is there and when it is not** (*added after*). I had fixed one way in which a contact hands a unit on. I then tried four, on rows of voxels that roll and on rows of voxels grown together:

| | The new unit follows the last voxel's turning, turned by the contact or not | The contact gives a unit by itself, or one square to the last voxel's turning |
|---|---|---|
| Voxels that roll on each other | **half a turn** | no turn |
| Voxels grown together | no turn | **half a turn** |

- In all 60 cases the one or the other has a share of at least 0.95.
- **Nothing in between** (*by head*). A contact with no left or right hand can only do the one or the other. A mix would be a screw.
- **So the tie is a yes or no again,** as section 9CA said it would be. But now it is one about hardware that one can picture: whether voxels roll on each other, and whether the contact hands on the turning itself. The first column is the plain case, since what is handed on is a unit of turning.
- **Where the tie is there, two inputs of the branch fall away:** the half unit at a contact (question 48), and the charge being turned with its voxel as it hops (question 40). Both come from the contact.
- **g = 2 and the weight from the bend** rest on this form (*standard*, and section 9AQ). They were not worked again here.

## 6. New voxels

*Grant*, at 19:13Z: "if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?" In this picture there is something to it (*by head*):

- **A voxel that joins a line in the middle** brings one unit and hands half to each side. The ends keep their halves.
- **A voxel that joins at the end** takes the half unit over. If it rolls on the last one, the half unit is turned by half a turn on the way, and that is the tie to motion.
- **But it is the sharing that does it, not the arriving.** An old voxel that is drawn into a line does the same. And the minus that gives exclusion is still not made by any arrival (section 9CA).

## 7. What this gives the electron

| What an electron needs | From the row? |
|---|---|
| Half a unit of turning | **Yes**, with no half put in |
| Running time backward twice counts minus | **Yes.** That is the test that was used |
| Spin tied to motion | **Yes, if** voxels roll on each other and the contact hands on their turning. **No** if they are grown together (section 5) |
| Exclusion | **No.** It still takes "one full twist in a line counts minus" (section 9CA, question 70) |
| Both on one line | Possible on the four-port net, if half a fluxoid rests in every neck of the voxels (Q421). Not on the three-port net |
| One light electron and nothing else light | **No**, not with a hop to the next voxel only (section 8) |
| Charge, Coulomb's field, light left free | As before, from whole lines. All rings of the net stay alike, so light keeps its form (*by head*) |
| The same top speed as light | No. Set equal by hand, at Grant's word (section 9AV) |
| Half spin for the neutron and the neutrinos | No. An odd number of lines ends in a half unit and an even number does not, so it goes by the charge here too (*by head*) |

## 8. What counts against it

- **Why should a voxel on a line carry a unit?** At rest a voxel carries none, and a row with units costs energy all along. This is put in, and it now bears the whole weight.
- **Too many light waves** (*added after*). With a hop to the next voxel only, the end's levels come down to nought along whole lines of waves, and not only for long waves. One light point would leave eight times fewer levels each time the height is halved. Counted: 3.5, 3.5 and 4.0 times fewer. A minus round every ring of six does not cure it (3.2, 3.0 and 2.6 times). The wave on the smooth surface of section 9AP has just one light electron, so the hop will have to be more like that wave. Section 9DB says what such a wave asks for: a wall between two unlike states.
- **The two spin directions differ in speed,** in proportion to the wavenumber. It is the fault of the four-port net that section 9Z found, with the same number, and it needs the same cure.
- **It sits badly with fixed ports.** The working picture has a voxel's ports as fixed places on it (question 43; *Grant*: "Fixed makes sense."). That leaves a voxel twelve ways to sit (section 9T). A ball that turns in whole units has no set direction, and it would carry its ports off the contacts. Then either the ports belong to the contact and not to the ball, or what turns is not the ball but something that moves on it.
- **A turning ball has a second label** (*standard*). Seen from the ball itself, a whole unit of turning points in one of three ways as well. A contact that feels only how the surfaces move does not see that, so every voxel on a line would carry three states along, unused. A voxel with one marked axis, like a compass needle, would not.
- **The vacuum is full of lines.** At light's measured strength closing a ring is 59 times as strong as the store of a contact (*by head*, from the formulas of section 9CA). So a contact carries more than one line at a time, coming and going. I worked one line alone. Published work describes a state with such chains in all arrangements at once on this net, joining second neighbors. Its ends carry half a unit and do not exclude.
- **The contact has to meet three conditions:** twisting resisted about as strongly as slipping, rolling resisted less than slipping, and the turning itself handed on. Nothing here supplies them.

## 9. Two leads

*By head. Neither is worked.*

**A line as a go-and-return pair.** There may be a way to the tie that needs no turning voxels and leaves the ports fixed.

- Take a line of flow as a strip with a current that runs out along one edge and back along the other, as in a two-wire line.
- Running time backward swaps the two edges. That is the strip turned over, half a twist. Twice is one full twist, and that counts minus by the rule of section 9CA. So that one rule would give half spin, exclusion and the tie.
- At the end the current turns round. That is a small magnet, as an electron is.
- *What could sink it:* a strip that lies flat on the surface cannot turn over without leaving it. Then the sign may be a separate yes or no after all. It can be settled on one voxel.

**Half a fluxoid may come by itself.** The strip and the row on one line ask for half a fluxoid in the necks of the voxels (Q421).

- Carry the row's half unit once round a ring of six contacts, with half a turn at each. What comes out has a part that does not turn, and that part is $-\tfrac5{27}$. It is a minus.
- If the ends' own hops close the rings, as in section 9CA, that minus is a push toward half a fluxoid through the middle of every ring. Those middles are the necks of the *gaps*. What would push in the necks of the voxels I do not know.
- The sign that goes with exclusion may turn the push round again.
- *Published:* nothing forbids having both. A list of all media of whole-unit parts with a free light has seven families, and in one of them the charges exclude and running time backward twice counts minus for them.

## 10. What is not shown

Why a voxel on a line carries a unit. What happens where many lines cross. Exclusion, the half-full sea, the bend. Long rows with spring contacts. Whether voxels turn at all. Nothing was followed in time.

**What could come next.** First, the go-and-return pair of section 9, since it rests on the one rule that is there already and asks nothing of the voxels. Or put the strip and the row on one line and see whether they hold together. Or ask why a voxel on a line carries a unit (question 74). Or take up the particles without charge (question 72). Whether voxels roll on each other is a question to Grant (question 73).

## 11. Checks that could have failed

- **Against published numbers.** The straight even row, endless: energy −1.40148404 couplings a voxel with 80 states kept at each cut, published −1.40148404. A mark fades over 5.1 voxels with 40 states kept and over 5.5 with 80, published 6.03. Such lengths come out short when few states are kept.
- **A second way for the straight row.** Closed rings of 6, 8, 10 and 12 voxels with one contact reversed (Kitazawa's method) put the change at 0.430, 0.424, 0.421 and 0.420.
- **More states kept.** Two random rows and the screw at evenness nought were worked again with more states at each cut. The verdicts are the same.
- **No half was slipped in.** Every endless row starts from random complex numbers.
- **Run twice.** The 300 growing rows were worked twice and agree to twelve digits. Twenty of the other calculations were worked twice as well. That showed that the search for a row's levels could skip one of several equal ones. It is mended, and no verdict changed.
- **Corrected on the way.** At evenness nought the test first read plus for one random row. The row was of two minds between two standing patterns, and there the sign means nothing. I added a measure of how far a mark is remembered. Every yes in this note passes it.
- **Not settled by the endless rows:** the straight row at 0.3 and 0.5. With up to 60 states kept, the units still line up partly across the row, which a straight row cannot do for good (*standard*). There I go by the rings.

## 12. Sources

From the branch:

- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:111: "There is a known case in which plain parts make such a minus by themselves."
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:69: "It is a second yes or no: whether running time backward twice counts minus for an end."
- `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`:69: "A contact passes a wave with half a unit of turning about its own axis, either way round."
- `research/2026-12-24_round-voxels-joined-by-smooth-necks-give-no-light-electron-and-a-surface-on-which-voxels-and-gaps-are-alike-gives-exactly-one_result.md`:20: "There is exactly one light electron there,"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:782: "Is a charge turned with the voxel it sits on as it hops?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:818: "May the half unit of turning at a contact be named as an input, as Planck's constant is?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:867: "What ties an electron's spin to its motion?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2309: "The four-port net has a debt."

*Published, looked up on 2026-12-24, as summarized to me and not read in full:*

- The even straight row and its ends: Affleck, Kennedy, Lieb and Tasaki, [Physical Review Letters 59, 799 (1987)](https://doi.org/10.1103/PhysRevLett.59.799). Its numbers: White and Huse, [Physical Review B 48, 3844 (1993)](https://doi.org/10.1103/PhysRevB.48.3844).
- What protects the half unit, "any one of the following three global symmetries", running time backward among them: Pollmann, Berg, Turner and Oshikawa, [arXiv 0909.4059](https://arxiv.org/abs/0909.4059).
- The map of straight rows from which I read my ranges: Chen, Hida and Sanctuary, [cond-mat/0209403](https://arxiv.org/abs/cond-mat/0209403). The rings with one contact reversed: Kitazawa, [cond-mat/9607161](https://arxiv.org/abs/cond-mat/9607161).
- Meshed gears in the quantum range: MacKinnon, [cond-mat/0205647](https://arxiv.org/abs/cond-mat/0205647).
- Rows of whole-spin parts in all arrangements at once on the four-port net: Wang, Nahum and Senthil, [arXiv 1501.01047](https://arxiv.org/abs/1501.01047).
- The seven families, for media in which time can run both ways: Wang and Senthil, [arXiv 1505.03520](https://arxiv.org/abs/1505.03520).

*Standard, from memory:* that any body which is the same after one full turn has whole units; how a round contact resists slipping, twisting and rolling (Mindlin; Reissner and Sagoci; Borowicka); that a straight row cannot line up across itself for good.

Scripts and outputs: `research/2026-12-23_spherical-voxel-working-scripts/rows/`.
