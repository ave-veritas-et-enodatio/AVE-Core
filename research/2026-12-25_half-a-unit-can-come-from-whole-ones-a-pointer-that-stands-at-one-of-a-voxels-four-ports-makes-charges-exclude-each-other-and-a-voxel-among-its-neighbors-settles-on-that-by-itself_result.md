# Half a unit can come from whole ones: a pointer that stands at one of a voxel's four ports makes charges exclude each other, and a voxel among its neighbors settles on that by itself. The electron's own half unit can come from the same pointer, at a price

> **Corrected on 2026-12-25, 20:15Z, after an independent check.** "Settles on that by itself", in the title, in "In short" and in sections 6 and 10, says too much. It holds only among moves that know the port and the number of charges on the voxel, and with the voxel's own rule for two charges put in. Let a move know as well how the charge lies on the voxel, and the same small piece finds something 0.015 to 0.06 hop lower (the check's numbers). The exact part stands: the click, the six crossings, the levels, the count of whole states. If all 64 states are whole, the pointer alone is a half at odd counts, so that count shows what is possible and is no source of the half. See section 9CJ of the living document.

**Date:** 2026-12-25, 15:35Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: exact levels of small groups of voxels, and tables of positions and signs. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-25_where-does-half-a-unit-come-from-a-pointer-on-each-voxel-that-stands-at-one-of-its-four-ports-and-has-whole-units-only-definitions-and-tests_prereg.md`
Prereg-commit: `c2f2102fc61826eb362fbf0d86700f648c4d9676`

**Tags.** *Kind:* charges that hop from voxel to voxel, and a pointer on each voxel. *Where:* the rules are local, on a voxel and at a contact. What is read off belongs to one voxel, to one voxel with its four neighbors, or to a closed block of four, as said each time. *How fast:* at rest. *How strong:* large signal. *Depends on our net:* yes. It uses that a voxel has four ports, at fixed places.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes turning come in whole and half units, it lets the pointer be spread over several ports at once, and it turns strengths into rates.
**Put in by hand:** four alike ports; charges, and that no two of them share a place; two patterns in which a charge can lie on a voxel; that two charges on one voxel count minus if they change places there (Q481 shows how to do without); how much the voxel's store holds; how strongly a charge hops and swaps; a pointer on each voxel, and that a crossing can move it without loss.
**No longer put in:** half a unit of turning on the voxel. *Added after:* the electron's own half unit need not be put in either, at the price of section 7.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*, *by head*: worked without a script, on paper or roughly. *Added after*: not among the fixed lines. Energies are counted in plain hops. The store is 4, which is the balance, and the swap is 1.5.

**Where this stands with Grant.** The coordinator, another Claude, picked this step at 08:38Z on 2026-12-25. It was the option I had recommended. It is not *Grant's* choice, and *Grant* can redirect it.

## 1. In short

- **Yes, for the voxel.** Half a unit of turning need not be put in. Give each voxel a pointer that stands at one of its four ports. If the voxel is turned once all the way round, the pointer is back as it was, so it has whole units only. Each time a charge crosses a port the pointer clicks. If it stands at that port it stays there and counts minus. If it stands at another one it goes on to the next. With this click charges have exactly the levels of charges that exclude each other.
- **What happens when two electrons change places.** By way of a voxel that takes six crossings, so its pointer clicks six times. After that it stands where it stood, and it counts minus. If one electron goes the same way round alone, the pointer comes back with a plus. That minus is exclusion. This is exact, for every choice of ports.
- **Where the half comes from.** Four places to stand are two halves times two halves. The click turns one of the two halves and leaves the other alone. So half a unit does the work, though the voxel has whole units only, and another half is left over. With three ports or six this split is not there.
- **The click need not be put in either, as far as I can search.** I took one voxel among its four neighbors with the ten charges that they hold at rest, let its pointer move in any loss-free way, and went downhill from random ways. All 24 starts ended at charges that exclude each other, and none lower. Without a pointer the level lies 0.754 hop higher, and with a sign or a phase in its place that goes by the number of charges still 0.306. If the pointer cannot stand still, but only turn, it stops 0.284 hop short.
- **The electron's own half unit can come from the same pointer, at a price** (*added after*). All 64 states of a voxel with its pointer and its charges can have whole units only. An electron then has half a unit because it has taken along one half of a whole thing, and the voxel keeps the other. For that the vacuum has to be alike if it is turned, seen in a mirror, or if a film of it is run backwards and electrons and positrons are exchanged at the same time. If it also has to be alike when the film is just run backwards, this voxel cannot do it. Nature itself is not alike in that way (*published*, section 12).
- **Seven of the nine lines hold and two fail in part.** On two voxels by themselves the pointer finds something lower than the click. And the medium can be turned in four ways, not in three.
- **What stands against it most.** That the click comes by itself rests on one voxel among its four neighbors, and it comes only if the charges fill their levels just up, as they do at the balance. With one charge fewer another way lies 0.068 hop lower (section 6; *by head* that plays no part for an electron spread as widely as ours). Larger closed nets that could tell are out of my reach here (section 4). Nothing says yet what becomes of the half that is left over on every voxel. And charges, that no two of them share a place, and the balance of the store are still put in.

## 2. The picture

![Top: seven moments in which two charges change places by way of a voxel, with its pointer coming back with a minus. Bottom left: random ways to move the pointer going downhill, all ending at charges that exclude each other. Bottom right: which states of a voxel with a pointer have whole units only](2026-12-23_spherical-voxel-working-scripts/halfunit/the_click.png)

*From the saved outputs. Top: worked in whole numbers from the table of section 5. Bottom left: one voxel with its four neighbors and ten charges, 24 random starts with four ways to stand and twelve with the three ways of one whole unit. Bottom right: section 7.*

- **To try by hand:** `the_click.html`, in the same folder as the picture. Open it in a browser, send two electrons through a voxel, and watch the pointer click and the minus come up when they have changed places. It plays the table of section 5.
- **The voxel is that of section 9CH** of the living document. It has four alike ports at fixed places, and a charge can lie on it in two patterns. With the two ways of the charge's own half unit this makes four places for charges. It holds two on the average.
- **The pointer** stands at one of the four ports. By quantum rules it can also be spread over them, with an amplitude at each. *Mine:* it can be read as the voxel's own wave on its four ports, with one quantum in it. The framework's own junction works on just these four amplitudes.
- **Still and turning.** Spread evenly over the four ports the pointer is still: turning the voxel changes nothing. The three other ways to spread it are one whole unit, about x, y or z.

## 3. The fixed lines and what became of them

- Frozen (Q479): "whole units do the job: with the pointer in place of the half unit, worked from tables of positions and signs alone, two voxels joined by all four ports have for 1 to 7 charges the levels of charges that exclude each other, over half of all patterns of half turns through the rings, each four times; the closed block of 4 has them for one charge, each 16 times, and the lowest of two and of three charges is the same; to 1e-8 hop" **Holds.** To $2\times10^{-13}$ hop. Section 4 says what the part on two voxels can show and what it can not.
- Frozen (Q480): "the two parts only work together: on one voxel with its four neighbors and ten charges the lowest level with the third of a turn alone, and with the minus alone, is that of a voxel with no pointer, and with both it is that of charges that exclude, 0.754 hop lower; to 1e-6 hop" **Holds.** The three levels without exclusion are −43.430244 hops, and with both parts it is −44.184169.
- Frozen (Q481): "one pointer is enough for both rules: if the place that a charge takes turns the other half in the same way, each of the four places standing for a port, the pointer still only goes from port to port with a sign, the voxel's own rule can be left out, and two voxels joined by all four ports have the same levels, each four times, to 1e-8 hop" **Holds.** To $1\times10^{-13}$ hop.
- Frozen (Q482): "by itself, with the ports alike: over all loss-free ways to move the pointer that treat the four ports alike the lowest level of one voxel with its neighbors is that of charges that exclude, to 1e-4 hop, and none of 12 random starts ends lower" **Holds.** All twelve random starts end within $2\times10^{-7}$ hop of it, and none lower.
- Frozen (Q483): "by itself, with the ports left free: out of 12 random starts with a way of its own for each port none ends more than 1e-4 hop below the level of charges that exclude, and at least 6 come within 0.01 hop of it" **Holds.** All twelve end within $4\times10^{-9}$ hop of it.
- Frozen (Q484): "still and turning are both needed: with the three ways of one whole unit and without the still one the best loss-free moves that treat the ports alike leave the level at least 0.1 hop above that of charges that exclude" **Holds.** All twelve random starts end 0.284 hop above.
- Frozen (Q485): "in closed nets too: on two voxels joined by all four ports, both with a pointer that moves in any loss-free way with the ports alike, the lowest level is that of charges that exclude with the best pattern of signs on the contacts, to 1e-4 hop; and on the closed block of 4 with eight charges, all voxels alike and the move run backwards when the count becomes even, no point of a map in steps of 60 degrees over all such moves lies lower than the click" **Fails in its first part.** On two voxels 22 of 24 random starts end lower, by up to 0.271 hop. On two voxels alone exclusion makes no difference, which I had not seen (section 4). The second part holds: the click lies lowest on the map, and the next kind of move 0.561 hop higher.
- Frozen (Q486): "the halves that are left over pair up if the two voxels are mirror images: with the other half turned along by 20 degrees the lowest level of the two voxels has them opposite, and lies 0.005 to 0.3 hop below the lowest one that has them alike; if both voxels turn the same way round they are more alike than opposite" **Holds.** Opposite, and 0.124 hop below the lowest one with the two alike. If both turn the same way round, the lowest level is more alike than opposite: +0.240, where alike is +0.25 and opposite −0.75.
- Frozen (Q487): "three ways and no fourth: the twelve turns can act on the medium of section 9CH in just three ways, up to signs that cancel at each contact; if a charge has half a unit of its own just one of them leaves all 32 states of the voxel whole, and if it has none, none does; and with a film run backwards twice counted as well, none does in either case" **Fails in its count.** There are four different ways and not three. The rest holds: just one leaves all 32 states whole if the charge has half a unit, none does if it has none, and none does if the film run backwards counts as well.

*Could have gone otherwise:* all nine. For Q480 I knew two of the levels from section 9CH, and Q487 I had worked by hand.

## 4. Where I was wrong

- **Two voxels alone cannot tell whether charges exclude each other.** I had chosen them for Q485, and the search goes 0.271 hop below the click there. Only then did I see that on two voxels alone charges that count plain have the very same levels as charges that exclude (*by hand*: a sign that depends on how many sit on the first voxel takes the one into the other; checked for 1 to 7 charges, to $4\times10^{-14}$ hop). So there is nothing for the click to gain, and a pointer that is free to move finds something else. For the same reason the part of Q479 on two voxels only shows that the pointer brings the right signs.
- **A closed block of four is a weaker test than I had thought** (*added after*). It does tell charges that exclude from charges that count plain: with 2, 3 and 8 charges the first lie lower by 1.72, 0.78 and 1.94 hops, both with the best signs on the contacts. But each of its voxels has only two different neighbors, so the four sit in a ring. There no pointer is needed. A sign that goes by the port and by the number of charges on the voxel does as well: all six random starts with nothing but such phases end at exclusion. So as long as each port may go its own way, the block can show that nothing lies lower than exclusion, and it did in all 22 starts, but not that it takes a pointer. One voxel among four different neighbors does show that (section 6). The same holds for what sections 9CH and 9CI read off the block of four.
- **There are four ways to turn the medium and not three.** I had sorted them by what the voxel's half unit is at even and at odd counts, and overlooked that one of the three sorts comes twice. The two differ in the axis about which the half unit is turned when the voxel makes half a turn. Nothing else in Q487 changes.
- **I had said that the electron's half unit does not come out of this.** That was too narrow. I had asked for the film run backwards alone, and nature does not ask for that (section 7).
- **The search is not quite the one I had fixed.** In each round I let the state settle for five steps and not to the end, and I push the moves on along their last change. It gets to the same places in a fraction of the time. The rule for stopping is the one of the test note.

## 5. The click and its two halves

- **The click,** for the port that is crossed and the port at which the pointer stands. When the voxel's count of charges becomes odd it goes as in the table. When it becomes even the same is run backwards.

| | stands at 1 | at 2 | at 3 | at 4 |
|---|---|---|---|---|
| crossing by port 1 | stays, with a minus | goes to 3 | goes to 4 | goes to 2 |
| crossing by port 2 | goes to 4 | stays, with a minus | goes to 1 | goes to 3 |
| crossing by port 3 | goes to 2 | goes to 4 | stays, with a minus | goes to 1 |
| crossing by port 4 | goes to 3 | goes to 1 | goes to 2 | stays, with a minus |

- **Two parts.** The pointer goes round by a third of a turn about the port that is crossed, and it counts minus if it stands there. The minus is what a voltage wave gets when it comes back from a shorted port. (The test note says a port that is shut. That was loose: a wave of pressure comes back from a shut end with a plus.)
- **Neither part does anything alone.** On one voxel with its four neighbors the level is −43.430 hops with no pointer, with only the third of a turn and with only the minus. With both it is −44.184, that of charges that exclude.
- **Nothing else would do.** If the pointer goes from port to port with signs, and all four ports are treated alike, there are six clicks, up to a common sign. Just two of them make two crossings by different ports count opposite in the two orders. They have a third of a turn, to the right or to the left, and a sign at the port crossed that is unlike the sign elsewhere.
- **The two halves** (*standard algebra; the reading is mine*). Four amplitudes that keep their sum of squares can be turned like a direction in four dimensions. Each such turn is made of two that know nothing of each other, and each of the two acts on half a unit. The click turns only one of them, by a third of a turn.
- **The framework's own junction fits in.** Its rule for four ports is half the sum of all four minus the own one (`src/ave/core/k4_tlm.py`:70). If the pointer's wave passes this junction between the turn and the minus, the click is a turn of one half and of nothing else, to $10^{-16}$. Without the junction it is the same but for names.
- **One pointer is enough for both rules of section 9CH** (Q481). The place that a charge takes can turn the other half in the same way. Then the voxel's own rule for two charges is not put in either, and both halves have work. Each level still comes twice for every voxel, so something is left over there too.

## 6. Does the vacuum pick the click by itself?

- **One voxel with its four neighbors and ten charges.** How far above charges that exclude the search ends, in hops:

| How the pointer may move | random starts | ends at |
|---|---|---|
| four ways to stand, the ports alike | 12 | 0, to $2\times10^{-7}$ |
| four ways, each port in its own way | 12 | 0, to $4\times10^{-9}$ |
| the three ways of one whole unit, without the still one, ports alike | 12 | 0.284 |
| two ways, which is half a unit, each port in its own way | 3 | 0, to $2\times10^{-10}$ |
| eight ways, each port in its own way | 2 | 0, to $2\times10^{-9}$ |
| no pointer, but a phase for each port and each number of charges | 3 | 0.306 |
| no pointer, and nothing in its place | none needed | 0.754 |

- **The ways it finds make exclusion.** I only asked for the lowest level. In all 24 ends two crossings by different ports count opposite, to $1\times10^{-3}$.
- **Four ways to stand are not the fewest that do it.** Two are enough, but two ways that treat the four ports alike are half a unit put in. With whole units only and the ports alike it takes the still way and the three turning ones together. More ways than four do not get lower.
- **The closed block of four voxels, eight charges.** Every voxel has moves of its own here. Two random starts with the pointer and twelve with half a unit on each voxel, each port in its own way, all end at charges that exclude, at −42.332021 hops, and none lower. The ways they end at need not be the click, because plain signs do as well on this block (section 4). If the ports of a voxel have to be alike, that way out is shut. Then two of two random starts end there too, and at the click: two crossings by different ports count opposite, to $1\times10^{-6}$. And on a coarse map of 20 kinds of moves with all voxels alike the click lies lowest, and the next one 0.561 hop higher.
- **At other strengths of the swap it is the same** (*added after*). One voxel with its four neighbors and ten charges, against charges that exclude, in hops. The pointer has four ways to stand and each port its own way, and the better of two starts is given:

| The swap, in plain hops | 0.5 | 1 | 1.5 | 2 | 3 |
|---|---|---|---|---|---|
| the pointer ends at | 0 | 0 | 0 | 0 | 0 |
| no pointer | +0.033 | +0.249 | +0.754 | +1.520 | +3.571 |

- **With other numbers of charges it need not be so** (*added after*). How far the best of two starts (of twelve for ten charges), with four ways and the ports left free, ends from charges that exclude:

| Charges on the five voxels | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| hops | 0 | −0.077 | −0.110 | −0.105 | 0 | −0.068 | 0 |

With 4, 8 and 10 charges, the numbers at which charges that exclude fill their levels just up, nothing was found that lies lower. With 5, 6, 7 and 9 a level of several alike states is filled only in part, and there the search goes lower, by up to 0.11 hop. *My reading:* the pointer gains there by leaving the click, which splits the states that were alike. These searches were cut off after 400 rounds, so the true gap may be somewhat larger. Above the balance it is the same the other way round: 15 charges give what 5 give. Against no pointer at all the click itself still gains 1.2 to 2.4 hops with 4 to 9 charges.

That nine charges are among them matters, because they are only one short of the balance. The endless vacuum sits at the balance, where no level is filled in part. But an electron is one charge too many, so it would pull the pointers near it a little off the click. *By head*, this falls with the number of voxels over which the electron is spread: it gains some two hops divided by that number. To squeeze the electron together costs more than that at every size, so it does not get stuck by it. And for an electron as wide as ours, more than $10^{44}$ voxels if a voxel is $5 \times 10^{-28}$ m wide, it is nothing.

## 7. The electron's own half unit (*added after*)

- **What is asked.** A charge here has half a unit of turning, and that was put in. Could the voxel, with its pointer and its charges, be a thing that has whole units only, so that the half shows up on the electron alone? If so, nothing with half a unit has to be put in anywhere.
- **For turns: yes.** The voxel has 64 states. When it is turned onto itself, a half turn about x and one about y must count the same in the two orders. That can be had for all states at once, with 0, 1, 2, 3 or 4 charges on it. It goes together with signs at the ports that cancel at every contact, so nobody notices them.
- **How one can see it** (*by hand*). With an even number of charges the pointer has its four ports to stand at. With one charge the electron's half and the half left over on the voxel make four again: it is as if the charge itself stood at one of the four ports. The electron takes one half of that along when it goes on, and the voxel keeps the other. On the voxel that it comes to, its half takes the place of the half that clicks.
- **In a mirror: yes.** The two kinds of voxel change places, and the rules are the same.
- **For a film run backwards: only if electrons and positrons are exchanged at the same time.** A thing with whole units is back as it was if its film is run backwards twice. With charges exchanged that can be had for all 64 states, together with the turns. Without, it always fails, for 1 and for 3 charges or else for 0, 2 and 4, whatever signs one puts at the ports.
- **The pointer is needed for that.** With only the bare half unit of section 9CG on the voxel, the film run backwards twice with charges exchanged gives minus in all 32 states, if it is to go together with the turns.
- **Is the price allowed?** In the books only all three together have to leave nature alike: mirror, exchange, and film run backwards (*standard*). The film run backwards alone does not. That was measured on B mesons (*published*, BABAR 2012). So a vacuum like this one is not forbidden. Nothing in the rules that I used runs differently backwards. The difference would sit in how a voxel is made, so I expect it to show in an electron only by way of the tiny ratio between the voxel's size and the electron's own length (*by head*). As long as the mirror holds, the first terms that run differently backwards come at a high order in that ratio (*published*, Engel, Frampton and Springer).
- **A richer voxel may do without the price** (*published*). There is an exact model in three dimensions, made of plain parts only, in which something comes up that excludes its like and that gives minus when its film is run backwards twice (Wen, section 12). It is not our voxel.
- **What this is and what it is not.** It is a count of what is possible, and it is exact for this voxel. It is not a mechanism: it does not say how a voxel is built.

## 8. What it says to Grant's ideas

- *Grant*, at 19:11Z on 2026-12-24: **"Is it the surface that has that, or is it a back reaction from the voxle itself, or some sort of back reaction from the bulk"**. In this picture all three have a part (*mine*). The pointer is a wave on the voxel's four ports, so it sits on the surface. The click is the voxel's back reaction to a crossing. And it is the vacuum around it that settles on just this click, because it then lies lowest.
- *Grant*, at 19:13Z on the same day: **"if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?"** How new voxels are arranged plays no part here. But permuting does: each click permutes the four places of a pointer, with a sign, and so the voxels keep count of who has passed whom. And a new voxel can now come in alone, with a pointer that is still. It has whole units only and brings no half with it. In section 9CH new voxels still had to come in pairs, unless they had two half units. The pointer is just these two in one.
- *Grant*, at 01:48Z on 2026-12-25: **"What does standard physics say that we aren’t looking at through a physical vacuum lens?"** That an electron is back as it was only after two whole turns, and that no two alike share a place. The books take both as given. Here both can come out of one thing that is whole, a pointer among four ports: one of its halves makes exclusion, and the other one makes up a whole together with the electron's half.

## 9. What counts against it

- **One small group carries it.** That the vacuum settles on the click rests on one voxel among four different neighbors. The closed block of four says the same only if the ports of a voxel are alike (section 4). A closed block of six, in which every voxel has three different neighbors, would need some ten thousand million states with pointers. With phases alone it has few enough, but that search was so slow that I stopped it after forty minutes, with nothing to show. For the endless vacuum the levels go over from section 9CH, but not that nothing lies lower.
- **Only where the levels are filled up.** With a level filled in part another way lies lower, by up to 0.11 hop (section 6). That it does not matter for a single electron in the endless vacuum is worked by head only.
- **On two voxels alone** a pointer finds something 0.271 hop below the click. I know why exclusion cannot help there, but not what it is that does. On the block of four it does not come back.
- **The half that is left over.** The exact click does not touch it, so nothing holds it, and every voxel could store heat in it. If the click misses and turns it along by 20 degrees, the two halves of two mirror-image voxels sit opposite and gain 0.124 hop over sitting alike (Q486). On the closed block of four the same miss costs 0.253 hop, so there the vacuum leaves that half alone. Section 7 gives it a use, and does not say what holds it.
- **Still put in:** charges, and that they come whole; that no two share a place; the two patterns; the hop and the swap; and the store, which must sit within about $10^{-18}$ hop of the balance to leave an electron as light as ours (section 9CH).
- **The algebra is known** (Levin and Wen; Ryu; Kitaev before them). Mine are the reading as a pointer among the ports, that a voxel among its neighbors settles on it by itself, and the count of section 7.

## 10. What is not shown

Why a voxel should have a pointer, and what in a port turns it. What becomes of the halves that are left over. Whether the endless vacuum settles on the click. Where the charge itself comes from. Light's own field is not in it. Nothing here was checked by anyone else.

**What could come next.** The half that is left over, because it can bring the picture down. How do the contacts join these halves, and what is their lowest state?

- *If they line up,* the vacuum has a direction, and an electron that takes such a half along would feel it in its spin. No such direction is seen, to some $10^{-22}$ eV (*published*, Heckel and others, section 12). That would end this picture.
- *If they pair up with a neighbor's and stay so,* one that is left alone would be a neutral thing with half a unit of turning, which is what a neutrino is.
- *If they pair up and keep changing partners,* such pairs can have a light of their own on this same net (*published*, Sikora and others, section 12). It would not grip a charge (*by head*), so it would be a second light, and a dark one.
- *By head*, none of the three happens as long as two pointers feel each other only weakly, only where they stand at the same contact, and a pointer moves only when a charge crosses. The half that clicks and the half that is left over are then always moved together, and always in the same pairing. The one that clicks changes the signs round the rings of the net, and only all the way round a closed ring of six voxels does it leave them as they were. So the halves that are left over would be tied to each other round such rings and in no other way. I would then expect no direction, no pairs and no second light, and they would be harmless.
- *There are two ways to lose that.* If a pointer can also go from port to port by itself, so that its still way and its turning ways have different rest energies, then this motion and the standing at a contact together move the left-over half without the one that clicks (checked with matrices, not worked further). And if two pointers grip each other's turning, as two gyros would, the left-over halves are gripped as well. In both cases neighbors are joined directly at each contact, and their halves can line up. This is small enough to be worked out and checked.

Or an independent check of these last steps, on which everything about exclusion rests.

## 11. Checks that could have failed

- **Worked a second time by another way.** The level routine of section 9CI, which was written for that step and cuts a group of voxels into two halves, gives the same levels for the ends of all searches, for all points of the map and for the known clicks: to $4\times10^{-7}$ hop in 164 cases.
- **Run twice.** 50 of the output files were there from an earlier pass, among them those of eight of the nine lines. A second pass gave their 479 numbers again, the same to the last digit. The table of whole states also came out the same twice. The rest ran once: the map, the closed block with the pointer or with phases, one voxel with half a unit, with eight ways or with phases, other numbers of charges, and other strengths of the swap. All levels among these are covered by the second working above.
- **Q487 a second time.** The ways to turn were found once by way of turns in four dimensions and once from the whole matrices on all states of a voxel. Both give 16, of which 4 are different.
- **The rules of two joined voxels** do not change, to $2\times10^{-13}$ hop, if both are turned, seen in a mirror, or if the film is run backwards with or without exchange.
- **The product of a state with the rules** was held against the whole matrix for random moves, on two voxels and on the block of four, to $10^{-13}$.
- **Any way round, not only the shortest** (*added after*). Two charges wandered at random through one voxel on 4,000 paths, by a script written anew from the words of the click. Whenever both were outside again, at the two ports where they had begun, the pointer was back as well: with a minus in all 8,532 cases in which they had changed places, and with a plus in all 12,712 in which they had not. With only one of the two parts of the click it was plus every time.
- **Signs in place of a pointer** (*added after*). I let plain phases have the same freedom as the pointer. That is how I found that the closed block cannot tell the two apart.
- **Slips of mine, all caught before the numbers above were taken.** A starting state of the wrong size gave −40.0 hops for a voxel without a pointer. And the first routine for the map was so slow that I stopped it and wrote a leaner one.

## 12. Sources

From the branch:

- `research/2026-12-25_where-does-half-a-unit-come-from-a-pointer-on-each-voxel-that-stands-at-one-of-its-four-ports-and-has-whole-units-only-definitions-and-tests_prereg.md`:44: "So I expect that the electron's half unit cannot be had for nothing here."
- `research/2026-12-25_where-does-half-a-unit-come-from-a-pointer-on-each-voxel-that-stands-at-one-of-its-four-ports-and-has-whole-units-only-definitions-and-tests_prereg.md`:39: "With 5 it found ways that lie 0.05 hop lower."
- `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`:20: "A voxel with half a unit counts one full turn as minus, and so the swap counts minus."
- `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`:26: "nothing says why a crossing should turn a voxel, or why a voxel has half a unit."
- `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`:47: "At 120 degrees a whole unit does no better than no turn at all."
- `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`:98: "The two half units together have one left that nothing takes hold of."
- `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`:104: "A voxel at rest has two charges with half a unit each and a seat with half a unit, three halves in all. Out of nothing that cannot come alone."
- `research/2026-12-25_on-this-voxel-exclusion-comes-by-itself-a-vacuum-whose-charges-exclude-each-other-lies-lower-than-one-whose-charges-count-plain-by-two-ways-of-weighing-but-that-no-two-share-a-place-is-put-in_result.md`:130: "Where half a unit of turning comes from, on the voxel or on the charge."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:37: "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?""
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3724: "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"

From the framework, on `main`:

- `src/ave/core/k4_tlm.py`:66: "Build the 4x4 unitary scattering matrix for a true K4/Diamond junction."
- `src/ave/core/k4_tlm.py`:70: "S_ij = 0.5 - delta_ij"

*Looked up on 2026-12-25, as summarized to me and not read in full:*

- That nature is not alike when the film is run backwards, seen directly on B mesons: the BABAR Collaboration, <https://arxiv.org/abs/1207.5832>.
- That terms which run differently backwards, but are alike in a mirror and leave each kind of particle as it is, start at dimension seven: Engel, Frampton and Springer, <https://arxiv.org/abs/nucl-th/9505026>.
- An exact model of plain parts in three dimensions with something that excludes its like and gives minus for a film run backwards twice: Wen, <https://arxiv.org/abs/1612.01418>.
- Vacua made of plain parts, in which things that exclude each other come up at the ends of strings: Levin and Wen, <https://arxiv.org/abs/cond-mat/0302460>. They tell exclusion from the way a thing hops, as is done here.
- The same algebra on this net with one place on each voxel: Ryu, <https://arxiv.org/abs/0811.2036>.
- Pairs that change partners on this net, with a light of their own and unpaired ones that move freely: Sikora, Pollmann, Shannon, Penc and Fulde, <https://arxiv.org/abs/0901.1057>.
- That no direction in space acts on an electron's spin, to $1.5 \times 10^{-22}$ eV across the Earth's axis and $4.4 \times 10^{-21}$ eV along it, with electrons in a magnet on a thread: Heckel and others, <https://arxiv.org/abs/0808.2673>.

*Standard, from memory:* that turns in four dimensions are pairs of turns in three; Hamilton's numbers with four parts; that a film run backwards twice gives minus for half a unit; that mirror, exchange and film run backwards together leave nature alike (the CPT theorem).
