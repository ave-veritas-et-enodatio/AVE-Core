# A voxel with four fixed ports and half a unit of turning that turns a third of a turn each time a charge crosses makes charges exclude each other, with no rule about order put in: it hands its own minus on to them

**Date:** 2026-12-25, 04:24Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: turns multiplied out, exact levels of small fixed blocks, sums over the levels of fixed nets, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Corrected on 2026-12-25 after an independent check:** `research/2026-12-25_what-an-independent-check-corrects-in-the-three-steps-on-exclusion_note.md`. Every number comes back, and the verdicts stand. Three sentences do not: that the medium keeps its kind as it grows (only if new voxels come one at a time), that the limit of one charge to a voxel does not do the work (it is needed, and put in), and that any turn from 85 to 165 degrees will do (90 to 150). For two charges with half a unit each on one voxel the script puts in a minus that this note does not name. The text below is left as it was. The picture is corrected.

Prereg-file: `research/2026-12-25_can-a-voxel-with-four-fixed-ports-that-turns-one-notch-each-time-a-charge-crosses-a-contact-make-charges-exclude-each-other-with-no-rule-about-order-or-twist-put-in-definitions-and-tests_prereg.md`
Prereg-commit: `8dab22ed83dc94122aa6f82d725d4b2fba2a8c92`

**Tags.** *Kind:* charges that hop from voxel to voxel, and the way each voxel sits. *Where:* the rule is local, at each contact; what is read off belongs to one voxel, to closed blocks of 4 to 8, or to the endless net, as said each time. *How fast:* at rest. *How strong:* large signal: whole charges and whole notches. *Depends on our net:* yes. It is made for four ports at fixed places, and turning alone cannot serve more than four.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes turning come in whole and half units, and it turns strengths into rates. Light's speed, Newton's constant and a spacing of $5\times10^{-28}$ m, for the mark in the sky only.
**Put in by hand:** the notch; half a unit of turning on each voxel; how strongly a charge hops; at most one charge on a voxel unless said otherwise; the charge's own half unit where it has one.
**Not put in:** any rule about order, swaps, exclusion or twist.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Added after*: not among the fixed lines. $t$ is the strength of a hop. *Plain*: the same medium without the notch.

**Where this stands with Grant.** *Grant* has not chosen this step. I told Grant that it comes next, and Grant can redirect it. Nothing below is a ruling.

## 1. In short

- **Yes, on paper, if each voxel has half a unit of turning.** Give a voxel four ports at fixed places. Let it turn one notch, a third of a turn about the contact, each time a charge crosses there: to the right when its count of charges becomes odd, to the left when it becomes even. Charges on such voxels then have the levels of charges that exclude each other: all of them, to 13 figures, on closed blocks of four and six. No rule about order, swaps or twists is put in.
- **Why.** A charge that goes in by one port and out by another turns the voxel by half a turn. Two charges that trade places by way of a voxel do this three times, about three axes at right angles. Together that is one full turn. A voxel with half a unit counts one full turn as minus, and so the swap counts minus.
- **The minus is handed on, and not made from nothing.** It is the voxel's own. Exclusion is no longer put in by hand. In its place stand two plainer things: a voxel has half a unit of turning, and a crossing turns it.
- **Four ports are the most that turning can serve.** Right and left notches do equally well, and voxels of both hands may be mixed (*added after*).
- **The notch needs no trimming.** On the block of eight voxels more than half of the lowest state is still the excluding one for any turn from about 85 to 165 degrees, in place of 120.
- **Voxels have to sit loosely.** Where neighbors hold each other's seats, the rule fades. One of the two lines that fail is this one: held opposite, a seat may be held less firmly than I had said.
- **The medium keeps its kind as it grows.** Among such voxels a new one that does not turn costs 0.53 $t$ more than one that does.
- **What stands against it most:** nothing says why a crossing should turn a voxel, or why a voxel has half a unit. And charges would gain by hopping through voxels that do not turn.
- **It gives exclusion only.** The electron's own half unit is a second thing to put in, unless new voxels come one at a time and out of nothing (section 6, *by head*).
- **What is known and what is mine.** That plain parts on this net can have the levels of charges that exclude was published by Ryu in 2008. *Mine* is the reading as a voxel that turns a notch, and what is asked of it: how exact, how loose, what a stranger costs, and what it would leave in the sky.

## 2. The swap, step by step

![How a voxel sits while two charges trade places by way of it, the lowest levels of up to four charges, and how exact the notch has to be](2026-12-23_spherical-voxel-working-scripts/notch/one_swap_one_turn.png)

*From the saved outputs. Left: a voxel seen along an axis on which its four ports stand in a square. Middle: a closed block of eight voxels on which any number of charges may share a voxel; one charge has the level of the block with at most one. Right: four charges on the same block, at most one to a voxel. Drawn anew on 2026-12-25; gray: three other closed blocks of eight.*

- **In and out.** A third of a turn to the right about one port and a third to the left about another come to half a turn about a third direction. For the four ports of a voxel these directions are only three, and they stand at right angles.
- **There and back.** A charge that comes back out by the port it went in leaves the voxel as it was. The neighbors, too, are as before after a swap. Only the voxel in the middle has gone round once.
- **Turning once is not nothing.** The ports are all back in their places after one full turn, so they cannot tell. Section 9HA of the living document says the same of ports that are swapped in pairs. Half a unit of turning can tell: it comes back with the opposite sign (*standard*, and measured with neutrons in 1975).
- **Why no more than four ports.** The turns that belong to any two ports have to stand at right angles in the space of all turns. That space has four directions, so there is room for four (*standard*: quaternions).

## 3. The fixed lines and what became of them

- Frozen (Q453): "one swap, one full turn: with notches of a third of a turn, each of the 24 ways to swap two charges by way of a voxel and three of its four neighbors leaves that voxel turned once all the way round and the neighbors not at all, whichever hand the notch has and whether the voxel starts shut or open; so a swap counts minus if the seat has 1/2, 3/2 or 5/2 units of turning and plus if it has 0, 1 or 2; with a turn of 60, 90 or 180 degrees in place of 120 a swap with half a unit gives neither plus nor minus" **Holds.** With 120 degrees all 96 cases (24 ways, either hand, shut or open at the start) agree to 14 figures.
- Frozen (Q454): "only four: of the regular voxels with 3 ports in a plane and with 4, 6, 8 and 12 ports, with every way of giving each port one of the turns about its contact that put ports back on places of ports, only the one with four ports has a choice for which every swap is exactly one full turn, and it has just two: a third to the right at every port, or a third to the left at every port" **Holds.** Of the 81 ways to give four ports their turns two will do. None of the others does: 8 ways with three ports, 4,096 with six, 6,561 with eight, and with twelve 244 million (as in an icosahedron) and 4,096 (as in close packing).
- Frozen (Q455): "the same levels: on closed blocks of 4 and of 6 turnstiles, for every number of charges, the levels are those of charges that exclude each other, gathered over half of all patterns of half turns through the rings, each level as often, to 1e-9 t; so too on the block of 4 if each charge has half a unit of its own that is turned at each hop, and on a ring of 4 voxels with a branch if light's whole lines run on the contacts" **Holds.** The largest difference of any level is $4\times10^{-14}$ $t$. The half of the patterns that counts is the one whose signs multiply to plus if the number of charges and half the number of voxels are both odd or both even, and to minus otherwise. With light's lines there are one to four charges; none and five leave no way to stand with one line to a contact.
- Frozen (Q456): "filling up: on the closed block of 8 voxels the lowest level of one, two and four charges is -3.65, -5.66 and -8 t with the notch and -4, -6.93 and -9.38 t without it, all to 0.01 t; and with a whole unit in place of the half the notch changes none of the lowest levels of the plain medium" **Holds.** It is -3.646, -5.657 and -8.000 $t$ with the notch, and -4.000, -6.928 and -9.381 $t$ without. A whole unit gives the plain levels for every number of charges, to 12 figures.
- Frozen (Q457): "at rest by themselves: on the four-port net with half of all levels filled the smallest odd-even string costs 0.2 to 0.5 t, a long straight one 0.02 to 0.2 t for each contact length, and 100 random patterns of signs on 1024 voxels, as well as half a turn through every six-ring, all lie higher than the rings at rest; in the medium of section 9CD, at costs half a unit above and half a unit below just nothing, each of the seven ways to put half a turn through all squares that face one, two or three directions lies higher than rest, and the smallest string costs at least 0.05 hbar v/a" **Fails, in its first figure only.** The smallest string costs 0.197 $t$. A long straight one costs 0.065 $t$ for each contact length when its partner is far away (0.054 to 0.058 on nets of 16 to 28 cells). The lowest of the 100 random patterns lies 0.023 $t$ a voxel above rest, and half a turn through every six-ring 0.051. In the medium of section 9CD the seven ways lie 0.03 to 0.14 $\hbar v/a$ a grain above rest, and the smallest string costs 0.12 above and 0.30 below.
- Frozen (Q458): "not a trim: if each crossing turns the voxels by another angle than 120 degrees, more than half of the lowest state of the block of 8 with four charges still lies in the lowest states of the exact notch for every angle from 90 to 150 degrees, and less than half at 60 degrees and below" **Holds.** The share is 0.26 at 60 degrees, 0.61 at 90, 0.99 at 110, 0.99 at 130 and 0.74 at 150. It passes one half at 85 and at 165 degrees.
- Frozen (Q459): "free in their seats: if touching voxels hold each other's seats with an energy of -J times the product of their two spins, counted in halves, that share stays above one half for J between -0.1 t and 0.1 t, and is below a tenth at J = 0.4 t and at J = -0.4 t" **Fails.** The share is 0.70 at $J=0.1\,t$ but 0.42 at $-0.1\,t$, and 0.46 and 0.23 at 0.4 and $-0.4\,t$. See section 4.
- Frozen (Q460): "a stranger costs: in the block of 8 with four charges one voxel that does not turn, among seven turnstiles, raises the lowest level by at least 0.5 t, and so does one with a whole unit in place of the half; one turnstile among seven voxels that do not turn raises it by at least 0.3 t" **Holds.** Either stranger costs 0.53 $t$. One turnstile among voxels that do not turn costs 0.92 $t$.
- Frozen (Q461): "a mark in the sky: with contacts 5e-28 m long and charges whose top speed is light's, a long string weighs between 1e-17 and 1e-15 in units of c^2/G; the published limit of 1e-10 for strings left over from a hot beginning is met at 1e-30 m and above and broken at 1e-31 m and below" **Holds.** It is $5.9\times10^{-17}$ at $5\times10^{-28}$ m. The limit is met down to $3.8\times10^{-31}$ m.

*Hardly able to fail:* Q453, Q454, Q461 and most of Q455 and Q456; the algebra of a medium with these levels was published by Ryu in 2008. *Could have gone otherwise:* Q457, Q458, Q459 and Q460. Two of these four did.

## 4. The two lines that fail

- **The smallest string costs 0.197 $t$, and I had said 0.2 at the least.** Nothing hangs on the difference. The rings still come to rest by themselves.
- **How loosely a voxel has to sit.** I had compared two extremes only, all seats free and all seats held, and asked where their levels cross. In truth the one goes over into the other by degrees. The share of the excluding state falls to one half at $J=-0.07\,t$ if neighbors hold each other opposite, and at 0.33 $t$ if they hold each other alike. At 0.4 $t$ it is still 0.46 and 0.23, where I had said less than a tenth. So opposite holding is worse than I thought, holding alike is better, and neither has a sharp edge on so small a block.
- **One thing that I had said by head is wrong as well.** A voxel that does not turn is not almost like a hole. It costs 0.53 $t$, and a hole costs $2t$.

## 5. What the notch is, in hardware

- **As a mechanism it is a screw thread in each port,** as long as at most one charge stands on a voxel (*by head*). What goes in turns the voxel to the right, and what comes out turns it back to the left. The thread is as steep as one crossing to a third of a turn.
- **As a circuit it is a phase shifter in each port that works one way** (*by head*). A hop in through a port is shifted by 60 degrees one way if the voxel's half unit points out through that port, and by 60 degrees the other way if it points in. For a hop out it is the reverse. Ferrite phase shifters do this, and a magnet sets their sense. Here the voxel's own half unit does. The window of the picture is 42 to 83 degrees.
- **If two charges with opposite half units may share a voxel, a thread is not enough.** The second one has to turn the voxel back, as the rule of odd and even says. *Added after:* with a plain thread some levels of two such charges on the block of four are off by more than $t$.
- **Each voxel needs a hand, the medium does not.** A voxel that is its own mirror image would turn right as readily as left, and the two together act as no turn at all (*by head*). But it does not matter which hand a voxel has. *Added after:* with one or two of four voxels turning the other way, the levels are again exactly those of charges that exclude.
- **How often it may miss.** Fixed ports allow three steps: none, right and left. If a crossing does all three, with strengths $n$, $r$ and $l$, that acts as one turn by an angle $\varphi$ with $\tan(\varphi/2)=\sqrt3\,(r-l)/(2n+r+l)$ (*by head*). By the window on the block of eight, not turning may be up to 0.45 times as strong as turning right, or turning left up to 0.31 times.
- **It is not the limit of one charge to a voxel that does the work.** *Added after:* let any number share a voxel at no cost. Two charges then still have the lowest level of two that exclude, $-5.66$ $t$, where plain ones have $-8t$. Four have $-8.53$ $t$, near the $-8t$ of four that exclude and far from the $-16t$ of plain ones. *By head:* two charges that come into one voxel by two ports, in the one order and in the other, cancel.
- **Any thing that counts a full turn as minus will do.** *Added after:* seats with 3/2 units give the same levels. So does a voxel that is nothing but a thing that sits in one of its twelve ways, if a full turn counts minus. If it counts plus, the plain levels come out.

## 6. What it says to Grant's ideas

- *Grant*, at 01:48Z on 2026-12-25: **"What does standard physics say that we aren’t looking at through a physical vacuum lens?"** Here is one such thing. Standard physics says that swapping two electrons counts the same as turning one of them once all the way round (the tie of spin and exclusion, a theorem since 1940). In this picture something in the vacuum really does go once round when two electrons swap by way of a voxel: that voxel.
- *Grant*, at 19:13Z on 2026-12-24: **"if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?"** Not by how they are arranged. But the rule passes to every new voxel, and there is now a price on breaking it: 0.53 $t$ for a voxel that does not turn or that has a whole unit. Among plain voxels it is the turnstile that costs more, by 0.92 $t$. So either medium goes on growing as it began.
- **That new voxels come one at a time may tie half spin to exclusion** (*by head*). A new voxel that comes alone, neutral and out of nothing has a whole number of units in all, or none. If it holds one charge with half a unit, its seat has to have half a unit too, and then the notch makes the charges exclude. If the charge had a whole unit, the seat would have whole units as well, and nothing would exclude. This is an argument and not a test.
- *Grant*, at 04:03Z on 2026-12-24, on whether ports are fixed places: **"Fixed makes sense."** Fixed ports are what makes the step a third of a turn, and thirds are what brings the half turns out exactly at right angles. Four open ports, the working assumption, is also the most that can be served.

## 7. The chain, and what is put in

New voxels push in the gaps, and lines break in the voxels (section 9CF). One light electron is left at the surface (9CD). Light can run there only if a full twist counts minus (9CE), the rule that also gives half spin and exclusion (9CA). This note puts plainer parts under the exclusion half of that rule.

| Before | Now |
|---|---|
| One full twist in a line counts minus | A voxel turned once all the way round counts minus: it has half a unit |
| | A crossing turns a voxel by about a third of a turn, one way in and the other way out |
| | Voxels are nearly free to turn |
| The electron's half unit came with the same rule | It is put in for itself, unless voxels come one at a time (section 6) |

## 8. What counts against it

- **The notch is put in, and the medium would rather do without.** At the same strength of hop four charges on the block of eight have $-9.38\,t$ without it and $-8\,t$ with it. If the turn could adjust itself, it would run down to none, over a hump of only 0.06 $t$ on this block. So the voxel's build has to make it turn.
- **Voxels that lock in step cannot do it.** Sections 9P and 9T have voxels of the four-port net locked to each other, with a third of a turn at every contact. Seats held like that do not turn when a charge crosses. The background of section 9P and the minus of this note cannot come from the same seats (*by head*).
- **It is not yet one medium.** The one light electron of section 9CD stands on grains with six neighbors, and turning serves four at most. Whether one light electron is left on a four-port net of such voxels is not worked.
- **The rings do not rest at every filling.** *Added after:* with two or three in ten of all levels filled, half a turn through every six-ring lies lower than rest, by 0.02 and 0.03 $t$ a voxel. At half filling and at few charges rest is best. The charges exclude either way.
- **This job uses up a voxel's half unit.** *By head, from the counts in Q455:* on a block of $n$ voxels the seats can stand in $2^n$ ways, just as many as there are patterns of half turns that count, and each pattern occurs once. So the seats have nothing left over for another job. The neutral partner on every voxel that section 9GE of the living document has as a lead (question 115 there) would have to be a second half unit.
- **Whatever excludes has to turn voxels.** That includes the neutrino and the neutron, which have no charge (*by head*; Wen has said so for media of this kind).
- **It leaves a mark in the sky.** A line along which rings have half a turn is a thin string with a weight of its own. If the beginning was hot enough, some would be left. At $5\times10^{-28}$ m they weigh $5.9\times10^{-17}$ in units of $c^2/G$: far below today's limit of $10^{-10}$, and some six times above what the space antenna LISA should reach. None has been seen.
- **Small blocks.** Q458, Q459 and Q460 rest on eight voxels, where six lowest states lie level. The endless net may have other limits.

## 9. What is not shown

Why a crossing turns a voxel. Why a voxel has half a unit; section 9CB has one way to half a unit out of whole ones, at the end of a row of touching voxels, but not for every voxel of a net. The electron's own half unit. What ties spin to motion. Light's own field, except on a small ring. Nothing was followed in time, and nothing here was checked by anyone else.

**What could come next.** Put the chain on one medium: does a four-port net of voxels that turn like this still leave one light electron, and only one? That would be the first test that could break the chain as a whole.

## 10. Checks that could have failed

- **Run twice.** All 61 outputs were worked a second time with the script as it stands here, and came out the same to the last digit. That guards against slips in running it, not against a mistake in the script.
- **Worked apart.** The levels of charges that exclude come from the levels of one charge on the same contacts, with no voxel that turns anywhere in them.
- **The comparison can see a small miss.** *Added after:* with 110 degrees in place of 120 the levels on the block of four are off by 0.37 $t$.
- **Two ways to one number.** The cost of one contact with the wrong sign comes from a sum over the endless net's waves, and from all levels of a closed block with the same waves. They agree to $10^{-9}$ on the four-port net and in the medium of section 9CD.
- **Three slips of mine in the script** came to light through such checks before the fixed lines were judged: one contact was taken as the mean of four on a coarse grid; a table of steps was turned inside out in the top speed, which now is 2.308 $t\,d/\hbar$ against $4/\sqrt3=2.309$ by hand; and the search for a lowest level could stall where very many states share it. The lines were not touched.

## 11. Sources

From the branch:

- `research/2026-12-25_can-a-voxel-with-four-fixed-ports-that-turns-one-notch-each-time-a-charge-crosses-a-contact-make-charges-exclude-each-other-with-no-rule-about-order-or-twist-put-in-definitions-and-tests_prereg.md`:116: "What excludes comes in pairs, at the ends of strings, from plain parts"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3025: "Two hops through two of its ports, made in one order and then in the other,"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2486: "Fixed ports are the working model from here."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:36: "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:705: "The ports end up in the same places with the minus and without it. How the voxel was turned decides, order included"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3464: "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"
- `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`:70: "Two hops through different ports of one voxel count opposite by their order."
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:22: "New voxels hand the rule on and do not make it."
- `research/2026-12-24_with-four-fixed-ports-the-voxels-lock-in-step-and-a-two-and-a-three-come-out-of-the-steps-but-no-finite-pattern-of-seats-is-held_result.md`:22: "All voxels lock in step."
- `research/2026-12-24_a-twist-at-every-contact-makes-the-background-on-diamond-and-the-closing-of-the-rings-holds-it-with-no-feed-a-one-way-turning-cannot-be-paid-for-by-the-expansion-not-on-our-net_result.md`:31: "fit together round every ring only at one angle: 120 degrees on diamond"
- `research/2026-12-24_a-row-of-touching-voxels-that-turn-in-whole-units-has-half-a-unit-at-its-end-because-each-shares-its-unit-with-two-neighbors-and-voxels-that-roll-tie-it-to-motion-but-exclusion-does-not-come-with-it_result.md`:1: "exclusion does not come with it"
- `research/2026-12-25_new-voxels-that-keep-starting-in-the-gaps-pull-every-voxel-alike-so-lines-break-in-the-voxels-only-and-one-light-electron-is-left-if-the-stuff-resists-changes-of-shape-for-good_result.md`:122: "Of the chain in section 6 one link has no maker yet"

*Looked up on 2026-12-25, as summarized to me and not read in full, unless quoted:*

- The same algebra on the same net: Ryu, <https://arxiv.org/abs/0811.2036>: "An interacting bosonic model of Kitaev type is proposed on the three-dimensional diamond lattice."
- What excludes comes in pairs, at the ends of strings, from plain parts: Levin and Wen, <https://arxiv.org/abs/cond-mat/0302460>: "fermions always come in pairs".
- Half-odd units give what excludes and whole ones do not: Baskaran, Sen and Shankar, <https://arxiv.org/abs/0806.1588>; Ma, <https://arxiv.org/abs/2212.00053>.
- Neutral things that exclude, and new strings in the sky: Wen, <https://arxiv.org/abs/hep-th/0302201>: "all fermions must carry certain gauge charges"; <https://arxiv.org/abs/1709.03824>.
- Limits on strings: Kume and Hindmarsh, <https://arxiv.org/abs/2404.02705>; what LISA should reach: Auclair and others, <https://arxiv.org/abs/1909.00819>.

*Standard, from memory:* quaternions and turns; the sign of a neutron turned once round (1975); Pauli's theorem on spin and exclusion (1940); Lieb's theorem on the best flux (1994); Kitaev 2006; ferrite phase shifters.

Scripts and outputs: `research/2026-12-23_spherical-voxel-working-scripts/notch/`.
