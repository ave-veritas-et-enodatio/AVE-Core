# The flip rule is a rule in print: Levin and Wen's for line ends that exclude. Inside a corner it is also the braid rule of three strands, which is the trefoil's rule: two halves of a turn are three thirds. A (2,3) in phase space is drawn there if an electron passes in one go, and not if it stops at the corner

**Date:** 2026-12-27, 05:44Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** comparison with what is in print, hypothesis level. *Read by nobody else yet.* By hand, each statement checked by a small script; no levels, no engine, nothing followed in time, no file on `main` edited, no claim minted. *No lines were fixed beforehand:* nothing here could have come out against a bet, except that the rules might not have matched.

**Tags.** *Kind:* which sign or turn is counted when lines and their ends pass each other. *Where:* two electrons on the net; and, apart from that, one corner of the foam. *How fast:* no time in it, only orders. *How strong:* exact rules. *Depends on the net:* four even seams at a corner.
**Inputs, named as Grant's ruling asks.** None in numbers. What is put in stands in section 8.
**Labels.** *Grant*: Grant's own words. *Standard*, *in print*: published. *Mine*: un-audited. *By hand*: worked on paper, and here always checked by `co_braid.py`.

**Where this stands with Grant.** Question 157n, a step in question 154: what in a voxel keeps two electrons from sharing a place? *The coordinator asked whether the flip rule matches a known braid rule, or a known rule for string nets, and Grant said, 27 December, 04:18Z:* "Yes line it up, but if a photon catches its tail, wouldn't that make the Möbius strip the knot itself?" (the second half is answered in the project chat). *Then, 04:22Z:* "Yes, maybe a single voxels acting as the center of the field lines crossing locks up", "For a 2,3 spin, you have a torroid", *and 04:36Z:* "And phase space for trefoil is all I'm saying,".

![One electron passes one corner: two dials, and the trefoil they draw](2026-12-23_spherical-voxel-working-scripts/corners/a_trefoil_in_a_corners_phase_space.png)

*Picture:* left, an electron goes in by one port of a corner and out by another, in one go. Middle, the two click-proof dials of the half unit of turning that sits there (section 4). Right, one dial against the other.

## 1. In short

- **Yes, it is a known rule.** Between two electrons *Grant's* "if it flips one they all flip" is the rule that Levin and Wen gave in 2003 for ends of lines that exclude: three hops that meet at one corner, taken in the opposite order, count a minus. On the published list of such media it is the simplest one with a fermion in three dimensions.
- **Inside a corner it is a second known rule, a braid rule.** Through port A, then B, then A turns the corner's half unit just as B, A, B does. For ports at 109.47 degrees only a third of a turn does that. *So the foam's own angle and the third of a turn belong together.*
- **That braid rule is the trefoil's rule.** Both say: *two halves of a turn are the same as three thirds.* A half is in by one port and out by another, a third is one port crossed.
- **The two dials of *Grant's* (2,3) have names.** Both are driven by one shaft, the half unit's own phase. One reads it against the four seams, the other halfway between *Grant's* three axes at 90 degrees. *If an electron passes in one go,* the first goes round twice and the second three times, and drawn against each other they make a trefoil on a torus, in phase space. *If it stops at the corner on the way, both go round twice,* and there is no trefoil. In our net, as it stands, electrons do sit at corners. So the 2 and the 3 are sure as two halves and three thirds, and as a trefoil only for a passage without a stop.
- **What it does not do.** It is not a new lock, and it sits in the corner and not in the electron. *Between two electrons only the minus is left of it:* there, over and under count the same, so a knotted line counts the same as a plain ring.
- **A crossing locks if the number of lines is odd.** Two or four lit seams at a corner come loose by themselves. One or three can't, and that is an electron or a positron.
- **What is missing beside the published nets:** in theirs one set of lines carries both the charge and the minus. In ours there are two sets, tied together by hand. *That is a lead* (section 7).

## 2. Two electrons: Levin and Wen's rule

*In print* (Levin and Wen 2003, their equation 4): let three neighbors of one place hold ends, and take three hops there, one end in, on to the next neighbor, the other end in. Taken the other way round, the same three hops lead to the same places with the two traded. If one order is minus the other, the ends exclude. In their net in three dimensions it is so because hops that share a place change sign when their order is changed.

*Ours,* with the switches as they are, at a corner with two electrons, both spins free: the one order over the other is a minus times trading the two spins (eigenvalues -1, -1, -1, +1). With the next best way to count (+ - +) it is trading and no minus. **So the flip rule is their rule in other words: flip one, and all others change sign.**

*On the list:* in three dimensions the pointlike things of such a medium can only be bosons or fermions. The simplest medium with a fermion is what Lan and Wen call "a 3+1D Z2 gauge theory, but with a fermionic Z2 charge". *In our words:* seams lit or dark, never a loose end without a price, and an end that counts a minus. Its other excitation, a closed line of flux that turns an electron's sign, is what section 9CZ calls wrong rings.

*With half units on the lines* (footprints, a tied pair on each lit seam) the rule for two lines that cross is Penrose's: a crossing is minus the two side by side, minus the two bent back, and a closed ring counts -2. In Kauffman's rule for knots that is the setting A = -1. *There* over and under are the same, a curl costs nothing, and a trefoil counts -2 like a plain ring, two linked rings 4 like two loose ones. **So no knot and no link in space leaves a mark on electrons that count this way.** My note of 24 December had the same for a (2,3) line on the surface: six full twists, and it counts plus.

## 3. One corner: the braid rule of three strands

*Let a and b be the clicks through two ports,* each a third of a turn of the corner's half unit about its own seam. Then, exactly:

- **a b a = b a b,** for all twelve pairs of ports. That is Artin's braid rule for three strands.
- *a a a = -1:* three clicks through one port are a full turn. In by i, out by j, in by k is minus the same the other way round, for all 24 orders. *That is the flip rule, seen from the corner.*
- *Port b, seen past port a, is a third port again.* All clicks together make 24 turns, a full turn counted as one of them. *In print:* three strands with crossings of the third order make just this group, the tetrahedron's (Coxeter).

*Only this click fits this angle.* Two clicks by an angle $\theta$ about axes an angle $\omega$ apart obey the rule if

$$\cos\omega=\tfrac12\left(\cot^2\tfrac{\theta}{2}-1\right).$$

| axes apart | click | *in print* it belongs to | what a loop is worth there |
|---|---|---|---|
| 90° | 90° | Ising's anyons | $\sqrt2$ = 1.414 |
| 103.65° | 108° | Fibonacci's, *the golden ratio* | 1.618 |
| **109.47°, a foam's corner** | **120°** | SU(2) at level 4 | $\sqrt3$ = 1.732 |
| 120°, three ports in a plane | 180° | half units of turning, plain | 2 |

*So a corner of four even ports has a place on the known list, and it is not the golden ratio's.* The vacuum's energy picks the same angle by itself (9CX, 9MB).

**Two rules on two levels.** Particles that braid like the first three rows live in flat sheets only, where one can't go round another over the top. In a foam an electron can. So two electrons never feel the third of a turn. They feel what is left of it when it is done in and out again, the minus of section 2. *Mixing the two up would promise things that a foam can't do.*

## 4. The trefoil, and the two dials

*In print:* the group of the trefoil, how strings can run round it, is the braid group of three strands, and it can be written with one rule, $x^2=y^3$, "in which the pair of numbers, (2,3), is apparent" (nLab). **At our corner** $x$ is any half turn, in by one port and out by another: twice is a full turn, a minus. And $y$ is any click, one port crossed: three times is a full turn, a minus. So $x^2=y^3=-1$. *Two halves are three thirds.* (In the braid's own terms $x=aba$ and $y=ab$, and $ab$ is a click through a third port, taken back.)

*Now the phase space.* The states of the half unit at a corner, with their phase, make a closed space of three dimensions. States that differ only by clicks are alike for the net. What is left of a state then can be read off three numbers that no click changes (*in print,* Klein; $u$ and $v$ are its up and down along one of *Grant's* axes):

| number | nought if the half unit points | so it reads the state against |
|---|---|---|
| $t=uv(u^4-v^4)$ | along one of the three axes at 90 degrees, to or fro: 6 ways | *Grant's* three axes |
| $W=u^8+14u^4v^4+v^8$ | along a seam, to or fro: 8 ways | the four seams |
| $\chi=u^{12}-33u^8v^4-33u^4v^8+v^{12}$ | halfway between two of the axes: 12 ways | the ways between the axes |

They are tied by $\chi^2=W^3-108\,t^4$. An electron that goes in by one port and out by another turns the half unit by half a turn about one of the three axes. If it points along that axis, $t$ is nought and stays so, and all that happens is that the half unit's own phase runs on by a quarter of a cycle. Then the phase of $W$ goes round $8\times\frac14=2$ times and that of $\chi$ $12\times\frac14=3$ times, and $\chi^2=W^3$ all the way. *That curve is the trefoil on its torus;* by numbers, too (Alexander's number is 3, for a plain ring it is 1).

**Only in one go** (*found while this note was checked*). The net knows what is there before and after, and not what is in between. The curve above is a passage in one go: the half unit keeps pointing along its axis, and only its phase runs on, the short way round (the long way would be three quarters of a cycle back, 6 and 9 rounds). It goes like that if an electron only passes through a corner and can't stay there. *Click by click it is another curve.* After the first third of a turn the half unit points along another one of the three axes, and for the net that is the same state as before. So each click is a closed run of its own, one round on both dials, a plain ring. In and out make 2 and 2, and no trefoil. *Where the third round gets lost:* between the two ways lies a place halfway between two axes, and there the second dial has no reading.
**In our net electrons sit at corners, so click by click is the nearer reading.** A trefoil in phase space asks for a corner that lets an electron straight through. *That is close to what Grant said of the port at 04:36Z:* "And of course it's just a port condition that has to be able to losslessly propagate". Whether a foam's corner does that, nobody has worked.

**So the two phases of the (2,3) are:**
1. *the half unit's phase read against the four seams,* the phase of $W$, twice round, with a stop or without;
2. *the same phase read halfway between the three axes,* the phase of $\chi$, three times round in one go, twice with a stop.

*One shaft, two dials.* They are two readings of one thing and not two things. That is why they keep step, and nobody has to gear them. *Can they slip?* In one go the half unit may point up to 45 degrees off the axis, and the rounds stay 2 and 3 exactly. Farther off they are other whole numbers, as they are with a stop. *Is it a coincidence?* No: 8 and 12 are how many ways a corner with four even ports has along its seams and between its axes.

*The coordinator had put it this way to Grant:* the 2 could be the turning that comes home only after two full turns, the 3 the third of a turn at each crossing. The 3 is right. The 2 is not the two full turns, it is the two *halves,* in and out, that make one.

**What it does not say.** It is the corner that runs through the trefoil, once for each electron that passes in one go, and not the electron that is one. A corner's half unit at rest runs through nothing. Nothing is held by the 2 and the 3 that isn't held by the clicks already. And it is the tetrahedron's group with half units that brings it, known mathematics; it is no evidence for a (2,3) in an electron.

## 5. *Grant's* single voxel where the field lines cross

*Lines cross at a corner,* where four voxels meet, and not inside a voxel. With all four seams lit, two lines pass each other there. Which goes with which has no answer: the crossing and the two ways of touching are the same state, and it comes loose by itself. *That does not lock.*

**What locks is an odd number.** If one or three of a corner's four seams are lit, no change in the net round about can make it none. It can only be handed on to the next corner, or meet its opposite. That is an electron or a positron. So a place where *three* lines meet is locked, just as one where one line ends. *That fits Grant's words of 04:35Z, "Yes absolutely, the voxel is just the lock":* the lock is a count, odd or even, it holds next to no energy, and it can't come undone, only move on.

## 6. What the match is good for

- *The rule is not a home-made one.* It has been worked on for twenty years, with exact nets that have it.
- *It says what can't be had:* no knot in space as an electron, no third between two electrons, no anyons.
- *It ties three things of a foam's corner into one:* the angle of 109.47 degrees, the third of a turn, and the minus.
- *What is ours besides,* as far as I know, is that the vacuum's energy picks the rule (9CX, 9MB). In the published nets it is put in with the net. *That energy can pick a statistics* is known (Kivelson 1989, 9CX, section 15).

## 7. What is missing beside the published nets

The nearest published relative with light and electrons in it is Levin and Wen's "Quantum ether" of 2005, a cubic lattice of rotors.

| | theirs | ours |
|---|---|---|
| lines that carry light and charge | whole numbers on the links | whole numbers through the walls |
| the minus | the *same* lines: a ring move counts a minus by whether the numbers beside it are odd or even | *a second set:* seams, lit or dark |
| charge and minus in one electron | come together, one line's end | **tied together by hand** (9CW, C5) |
| who puts the minus in | the lattice, by its ring moves | the vacuum's energy, if a corner has its half unit |
| half a unit of turning | none; four kinds with four parts each | put in, with footprints |
| electron's top speed the same as light's | *set by hand* | *set by hand* |
| the weak force's grip on one half only | *not to be had,* they say | *not had* |

**A lead** (*by hand, not worked*): let the whole-number lines run along the seams, too. Then *lit* is simply *odd,* one line's end has the charge and the minus, and one thing fewer is put in by hand. Light would then have its electric side along the seams and its magnetic side through the walls, the other way round than now. *What that does to walls as capacitors, 377 ohms and an electron spread over four voxels has to be asked first.*

*The two gaps we share with them,* top speed and the weak grip, are not a fault of the flip rule.

## 8. Energy, and what is put in

**Energy in, stored and out.** A sign or a turn of a sign costs nothing: in 0, stored 0, out 0. What the rule is worth to the vacuum is 9CX's and 9MC's number, some 285 to 375 J a corner and kind at the widest voxel. *The two dials take no power,* they run only while an electron passes and stop where they began.
**Put in, as before:** half a unit of turning at each corner, footprints with their quarter of a cycle, four even seams at a corner.

## 9. What a second reader should look at

- Section 4: whether "click-proof numbers" are the right phase space, or whether something at the corner tells states apart that differ by clicks. In our nets nothing does, the clicks are the net's own moves. *And whether one go or click by click is the right way to fill in what the net doesn't say.* The 3 hangs on it.
- Section 2: the script tries one corner with three seams and empty neighbors. That it holds for any net is 9CW's proof (C1), not this.
- Section 7: whether the lead has been worked before on this branch under another name.

## 10. What is in print

- *Levin and Wen*, "Fermions, strings, and gauge fields in lattice spin models", [cond-mat/0302460](https://arxiv.org/abs/cond-mat/0302460): the rule for hops, equation 4, and section VI. "String-net condensation", [cond-mat/0404617](https://ar5iv.labs.arxiv.org/html/cond-mat/0404617): in three dimensions, bosonic or fermionic charges by a sign for two odd lines. "Quantum ether", [hep-th/0507118](https://www.arxiv.org/pdf/hep-th/0507118): light and electrons in one net of rotors, and what is missing.
- *Lan and Wen*, ["A classification of 3+1D bosonic topological orders (II)"](https://ar5iv.arxiv.org/html/1801.08530): the list, with the fermionic Z2 charge as its simplest entry.
- *Wilczek*, "New Kinds of Quantum Statistics", [arXiv:0812.5097](https://ar5iv.labs.arxiv.org/html/0812.5097): why three dimensions leave no room for braids and two do.
- *Kauffman*, ["Spin networks"](https://homepages.math.uic.edu/~kauffman/spinnet.pdf): Penrose's rule as the bracket at A = -1.
- The trefoil's group: [nLab](https://ncatlab.org/nlab/show/trefoil), [Groupprops](https://groupprops.subwiki.org/wiki/Braid_group:B3). Three strands with crossings of order 3, 4 or 5, by Coxeter, as told by *Faye Jackson*, [arXiv:2608.19138](https://arxiv.org/pdf/2608.19138).
- Klein's three forms and their tie: [arXiv:2603.03413](https://arxiv.org/pdf/2603.03413), propositions 4.7 and 4.8. The space of a half unit's states without the tetrahedron's turns is the fourfold cover of a sphere branched along a trefoil: *Milnor*, [here](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnbries.pdf), and *Lozano-Rojo and Vigara*, [arXiv:1707.02823](https://arxiv.org/pdf/1707.02823).
- Level 4, the square root of three and finite groups of braids: *Hastings, Nayak and Wang*, [arXiv:1303.1202](https://ar5iv.arxiv.org/html/1303.1202).

## 11. Files

`corners/co_braid.py` (all checks, two seconds; its output is `out/table_braid.txt` and `out/braid.json`), `co_braid_picture.py`.
