# Where does half a unit come from? A pointer on each voxel that stands at one of its four ports and has whole units only. Definitions and tests

**Date:** 2026-12-25, 09:36Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Nine lines, Q479 to Q487. **None is worked by script at this commit; section 4 says what is known by hand, by a small script or by head.** Paper only: exact levels of small groups of voxels. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* charges that hop from voxel to voxel, and a pointer on each voxel. *Where:* the rules are local, on a voxel and at a contact. *How fast:* at rest. *How strong:* large signal. *Depends on our net:* yes. It is made for four ports at fixed places, and it uses that there are four.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes turning come in whole and half units, it lets the pointer be spread over several ports at once, and it turns strengths into rates.
**Put in by hand:** four alike ports; two patterns in which a charge can lie on a voxel; how much the voxel's store holds; how strongly a charge hops and swaps; the pointer; that no two charges share a place; the charge's own half unit. Two charges on one voxel count minus if they change places there, unless said otherwise.
**No longer put in:** half a unit of turning on the voxel.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed. Energies are counted in plain hops.

---

## 1. What was asked

The coordinator, another Claude, picked this step at 08:38Z on 2026-12-25. It was the option I had recommended: "I test whether voxels that only turn in whole units can leave half a unit over, for the voxel and for the electron's spin." It is not *Grant's* choice, and *Grant* can redirect it.

It serves *Grant's* question of 01:48Z on 2026-12-25: "What does standard physics say that we aren’t looking at through a physical vacuum lens?" An electron turned once all the way round is not back where it was, and electrons exclude each other. The books tie the two together and take both from the half unit. Sections 9CG to 9CI of the living document get exclusion, one light electron and free light from voxels that have half a unit of turning. That half was put in. This step asks for it.

## 2. The pointer

- **What it is.** Each voxel has a pointer that stands at one of its four ports. By quantum rules it can also be spread over them, with an amplitude at each. One can read it as the voxel's own wave on its four ports, with one quantum in it. The framework's own junction works on just these four amplitudes (section 7).
- **It has whole units only.** Spread evenly over the four ports it is *still*: turning the voxel changes nothing. The three other ways of spreading it are one whole unit, about x, y or z. Turned once all the way round it is back as it was.
- **The click.** When a charge crosses port $a$, the pointer goes round with the voxel by a third of a turn about that port. If it stands at port $a$ it stays there, and it counts minus. That is how a wave comes back from a port that is shut. So the click has two parts, *the third of a turn* and *the minus at the port that is crossed*. It goes this way when the voxel's count of charges becomes odd, and the same is run backwards when it becomes even.
- **Two halves in one** (*standard algebra*). Four amplitudes that keep their sum of squares can be turned like a direction in four dimensions. Every such turn is made of two turns that know nothing of each other, and each of them acts on half a unit. A thing in three positions has no such split. It is special to four.
- **What a click does to the two halves.** It turns one of them by a third of a turn, as section 9CG asks of the voxel's half unit. The other one it leaves alone. (That is so once the still way is counted with the other sign at even counts, which is only a change of names.) So the job of the half unit is done by a thing that has whole units, and half a unit is left over on each voxel.

## 3. What is worked

- **Levels** (Q479 to Q481) of closed nets: two voxels joined by all four ports, and the closed block of 4 of section 9CH. They are worked from tables of positions and signs, and compared with those of charges that exclude, which are worked without any voxel, pointer or turn. Store $M=4$, the balance, and swap $s=1.5$.
- **Does the vacuum pick this click by itself?** (Q482 to Q485.) On one voxel with its four neighbors and ten charges the pointer of the middle voxel may move in any loss-free way at a crossing. *Ports alike* means that what it does at one port is what it does at any other after a turn of the voxel. *Left free* means that each port has its own way. In both cases there is a separate way for each number of charges on the voxel. I start from random ways and go downhill until the level settles, and do this many times. A neighbor has one contact only, so its pointer plays no part.
- **What is left over** (Q486). On the two voxels joined by all four ports I let the click miss, so that it turns the other half along by a small angle, and look how the two halves that are left over sit to each other.
- **Which of the voxel's states are whole** (Q487). I go through all ways in which the twelve turns that bring a four-port voxel back onto itself can act on this medium.

## 4. Known before this note was fixed

- **By a small script, for the definitions:** that a click made of the framework's junction, a minus at the port and a third of a turn turns one half only; that the junction is not needed; and that of the twelve ways to click with signs that treat the four ports alike just four make crossings by two different ports count minus against each other. Those are the ones with a third of a turn, to the right or to the left, and a sign at the port crossed that is unlike the sign elsewhere.
- **Known from section 9CH, by script.** On one voxel with its four neighbors the lowest level is $-44.1842$ hops for charges that exclude and $-43.4302$ if the voxel does not turn. Turning by a third makes the difference.
- **A trial of the search,** with 4 and 5 charges in place of ten. With 4 it came down to the level of charges that exclude and no lower. **With 5 it found ways that lie 0.05 hop lower.** So exclusion is not always the best way, and Q482, Q483 and Q485 can fail. With ten charges I have not tried.
- **Why ten should be a better case** (*by head*). Two charges can come to a voxel by two ports, in the one order and in the other. With the voxel's own rule the two ways add up in full only if the two crossings count opposite. At the balance the vacuum lives on such pairs.
- **Each part alone does nothing** (*by head*). A pointer that is still does not notice that it is turned. A pointer that stands at a port and never moves only puts a fixed sign on one contact.
- **As many ports as positions** (*standard*, Hurwitz and Radon). If all moves are real and a crossing back is the crossing run backwards, a pointer with $n$ positions can serve $n$ ports only for $n$ = 1, 2, 4 and 8. With three positions it can serve one port.
- **What is left over** (*by head*). On two voxels that are mirror images of each other, both left-over halves are turned the same way at each crossing. If they sit opposite they do not notice it, so that should lie lower. If both voxels turn the same way round, each seen along its own port, it should be the other way about.
- **The electron's own half unit** (*by hand*). The twelve turns can act on this medium in three ways. In one of them the voxel's half unit is a half at every count, in the two others at odd or at even counts only. If a charge has half a unit of its own, there is one way in which every state of the voxel of section 9CH is whole. If it has none, there is no such way. But a thing with whole units is back as it was if its film is run backwards twice, and that fails in all three ways. So I expect that the electron's half unit cannot be had for nothing here.

## 5. The lines, fixed before any is worked by script

- Q479: "whole units do the job: with the pointer in place of the half unit, worked from tables of positions and signs alone, two voxels joined by all four ports have for 1 to 7 charges the levels of charges that exclude each other, over half of all patterns of half turns through the rings, each four times; the closed block of 4 has them for one charge, each 16 times, and the lowest of two and of three charges is the same; to 1e-8 hop"
- Q480: "the two parts only work together: on one voxel with its four neighbors and ten charges the lowest level with the third of a turn alone, and with the minus alone, is that of a voxel with no pointer, and with both it is that of charges that exclude, 0.754 hop lower; to 1e-6 hop"
- Q481: "one pointer is enough for both rules: if the place that a charge takes turns the other half in the same way, each of the four places standing for a port, the pointer still only goes from port to port with a sign, the voxel's own rule can be left out, and two voxels joined by all four ports have the same levels, each four times, to 1e-8 hop"
- Q482: "by itself, with the ports alike: over all loss-free ways to move the pointer that treat the four ports alike the lowest level of one voxel with its neighbors is that of charges that exclude, to 1e-4 hop, and none of 12 random starts ends lower"
- Q483: "by itself, with the ports left free: out of 12 random starts with a way of its own for each port none ends more than 1e-4 hop below the level of charges that exclude, and at least 6 come within 0.01 hop of it"
- Q484: "still and turning are both needed: with the three ways of one whole unit and without the still one the best loss-free moves that treat the ports alike leave the level at least 0.1 hop above that of charges that exclude"
- Q485: "in closed nets too: on two voxels joined by all four ports, both with a pointer that moves in any loss-free way with the ports alike, the lowest level is that of charges that exclude with the best pattern of signs on the contacts, to 1e-4 hop; and on the closed block of 4 with eight charges, all voxels alike and the move run backwards when the count becomes even, no point of a map in steps of 60 degrees over all such moves lies lower than the click"
- Q486: "the halves that are left over pair up if the two voxels are mirror images: with the other half turned along by 20 degrees the lowest level of the two voxels has them opposite, and lies 0.005 to 0.3 hop below the lowest one that has them alike; if both voxels turn the same way round they are more alike than opposite"
- Q487: "three ways and no fourth: the twelve turns can act on the medium of section 9CH in just three ways, up to signs that cancel at each contact; if a charge has half a unit of its own just one of them leaves all 32 states of the voxel whole, and if it has none, none does; and with a film run backwards twice counted as well, none does in either case"

**What each outcome would show.** Q479 and Q480 holding: half a unit on the voxel need not be put in. A pointer with whole units and a click of two plain parts take its place, and all that sections 9CG to 9CI say about exclusion, the one light electron and free light goes over, since it rests on the same levels. Q482 and Q483 holding: the click need not be put in either, near the balance. The vacuum would settle on it. Q482 holding and Q483 failing: it settles on it only if something keeps the four ports alike. Q484 holding: it takes four positions, as many as there are ports. Q485: whether that goes beyond a single voxel with its neighbors. Q486: what would become of the half unit that is left over. Q487 holding: the electron's own half unit does not come out of this.

**What it cannot show.** Nothing here is worked for the endless net, except what goes over from section 9CH because the levels are the same. Why a voxel should have a pointer. How the vacuum would get to the click. What holds the half unit that is left over: if nothing does, every voxel could store heat in it. Light's own field is not in it.

## 6. How the search goes downhill

For a given way of moving the lowest state is worked exactly. In it the level is a plain sum over the moves, one term for each port and each number of charges. So for each of them the best loss-free move can be written down at once (*standard*, a polar decomposition). Then the lowest state is worked again. The level can only fall in each round. The search ends when it falls by less than $10^{-7}$ hop over four rounds. It can end in a place that is only the best nearby, so I start it from many random places.

## 7. Sources

From the branch:

- `research/2026-12-25_on-this-voxel-exclusion-comes-by-itself-a-vacuum-whose-charges-exclude-each-other-lies-lower-than-one-whose-charges-count-plain-by-two-ways-of-weighing-but-that-no-two-share-a-place-is-put-in_result.md`:130: "Where half a unit of turning comes from, on the voxel or on the charge."
- `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`:26: "nothing says why a crossing should turn a voxel, or why a voxel has half a unit."
- `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`:20: "A charge that goes in by one port and out by another turns the voxel by half a turn."
- `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`:47: "At 120 degrees a whole unit does no better than no turn at all."
- `research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`:98: "The two half units together have one left that nothing takes hold of. Something would have to hold it, or it would store heat in every voxel."
- `research/2026-12-24_a-row-of-touching-voxels-that-turn-in-whole-units-has-half-a-unit-at-its-end-because-each-shares-its-unit-with-two-neighbors-and-voxels-that-roll-tie-it-to-motion-but-exclusion-does-not-come-with-it_result.md`:18: "Take a line of touching voxels, each with one whole unit of turning. It has half a unit at each end, and nobody put a half in."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:37: "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"

From the framework, on `main`:

- `src/ave/core/k4_tlm.py`:66: "Build the 4x4 unitary scattering matrix for a true K4/Diamond junction."
- `src/ave/core/k4_tlm.py`:70: "S_ij = 0.5 - delta_ij"

*Looked up on 2026-12-25, as summarized to me and not read in full, unless quoted:*

- Vacua made of plain parts, in which things that exclude each other come up at the ends of strings, solved exactly in two and three dimensions: Levin and Wen, <https://arxiv.org/abs/cond-mat/0302460>. They tell exclusion from the way a thing hops, as is done here.
- The same algebra on this net with one place on each voxel: Ryu, <https://arxiv.org/abs/0811.2036>. Its four states on a voxel can be read as two halves.
- That magnets with half a unit left at every place of a net can have no quiet vacuum of the plain kind: Po, Watanabe, Jian and Zaletel, <https://arxiv.org/abs/1703.06882>. It is a conjecture there, proved in two dimensions for some cases.
- As many ports as positions: Hurwitz's theorem of 1898, by way of matrices that count minus against each other, in Conrad's notes, <https://kconrad.math.uconn.edu/blurbs/linmultialg/hurwitzrepnthy.pdf>: "n = 1, 2, 4 or 8."

*Standard, from memory:* that turns in four dimensions are pairs of turns in three; Hamilton's numbers with four parts; that a film run backwards twice gives minus for half a unit.
