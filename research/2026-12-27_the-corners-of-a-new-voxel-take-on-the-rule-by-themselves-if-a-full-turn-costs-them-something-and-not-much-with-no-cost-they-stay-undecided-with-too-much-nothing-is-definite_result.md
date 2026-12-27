# The corners of a new voxel take on the rule by themselves, if a full turn costs them something and not much. With no cost a new corner stays undecided for good, with too much nothing is definite any more

**Date:** 2026-12-27, 01:17Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine*. *Read blind by another Claude on 27 December, 07:24Z (15 points, N1 to N15, all taken over, section 12): the main result stands, some numbers don't. No person has checked it.* Paper only: work by hand and the lowest states of small closed pieces, all their states taken along. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Test note:** `research/2026-12-27_do-the-corners-of-a-new-voxel-take-on-the-rule-by-themselves-…_prereg.md`, lines Q2440 to Q2446, fixed in commit `4db582f3`, 00:18Z, before any run with a cost.

**Tags.** *Kind:* how a corner of a foam gets its sort. *Where:* the cost is local, one corner; which sort wins is a matter of the flicker all around. *How fast:* at rest; how long a corner takes only by hand (section 6). *How strong:* in full for one kind of particle on small pieces, two kinds on one wall, and a strict limit for any number of kinds. *Depends on the net:* seams that meet at 109.47 degrees, as in any foam at rest.
**Inputs, named as Grant's ruling asks.** Planck's constant; light's speed; for joules a voxel distance of $3.5\times10^{-29}$ m, the widest that the measurements leave. All else that is put in stands in section 8.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*: worked on paper. *Added after*: not among the fixed lines.
**Unit.** One *pair*, the strength with which a seam makes an electron and a positron at its two ends: $\frac34\hbar c$ over a seam, 1,769 J at the widest voxel. Step 0.75 of a pair, price of an end 3.

**Where this stands with Grant.** *Grant*, 24 December, 19:13Z: "if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?" And 25 December, 18:39Z: "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?" This is question 157i, first part, a step in question 154: what in a voxel keeps two electrons from sharing a place? *The step is my own, not Grant's pick and not the coordinator's.*

## 1. In short

- **A corner that hangs on its four seams is of one of two sorts:** home after one full turn, then electrons share, or home only after two, then they keep apart (section 9CX). A new corner comes in at rest and is an even mix of both. *If being wound up by a full turn costs nothing, it stays that way for good.*
- **If it costs a little, the vacuum's own flicker pushes every corner to the second sort,** the one that comes home only after two full turns. That is *Grant's* "converge with 2 full rotations", and the flip rule comes with it. Nobody has to build the sort in. *Corrected after the check (N7, N8):* each corner turns right by itself, whatever its neighbors are. The hump that I had found for a vacuum all of the wrong sort comes from two seams between the same two corners, which my net of four ports has and no foam does. *And what the flicker copies is the minus that two unlike ends at one corner count, which is put in.* With a plus there the first sort would win. It has to hold between ends of different kinds of particle, too.
- **It must not cost much** (*corrected after the check, N3 to N6*). On the small net of four ports, with one kind of particle, 99 corners in 100 keep the rule at half a pair for a full turn, 885 J at the widest voxel, 86 to 97 at a whole pair, 52 to 55 at four. Its doubled seams help: a corner with four different neighbors and no rings keeps 85 to 86 in 100 at half a pair. *In a wide foam the rings of footprints give way before the corners do, and all at once:* by hand at some 0.35 of a pair on the net of four ports, 620 J, and at half a pair in Kelvin's foam, 940 J; for an electron that is twice as dear to make at 50 and 120 J. **Beyond that an electron alone hangs on a string of lit seams, some 80 J for each corner it passes, and can't get away from its positron.** Electrons run free, so that is the limit. More kinds bear more. For 24 kinds my strict limit, 21,200 J, is good on the small net only. In a wide foam it looks safe for a light electron and not for a dear one (*a rough sum of the check*).
- **It may cost very little.** By a rough sum by hand anything above an electron volt or so is enough for a corner to settle within the age of the universe. *Added after the check (N9):* a new corner also closes a new ring, whose sign comes in as undecided, and that asks for more, some $10^{-10}$ J with the law cos and $10^{-23}$ J with the law square. *Between too little and too much lie some 13 powers of ten at the least* (I had written more than twenty).
- **Two electrons that trade places count a minus all the while.** With the cost the minus does not turn weaker by itself. It fades only together with everything else, when even one electron alone no longer comes back with a definite sign.
- **My bets were too bold.** 3 of 7 lines miss, both that decide among them. I had asked for nine corners in ten at half a pair, on a piece with three seams at each corner: there it is 75 in 100 with one of the two laws. And I had asked for a minus at every cost up to 8 pairs, where one electron alone is definite to 4 parts in 1,000 only and the count is noise.
- **What stays put in:** that a crossing clicks a corner on by a third of a turn. No part of a voxel is named that does it. *It is no support for voxels.*

## 2. What a wound-up corner costs, by hand: four equal ties

*Which seams are lit fixes how a corner sits,* up to one full turn more or less (test note, section 2). What is left open is one bit, call it $x=\pm1$. Two laws for the cost were fixed before the runs, T for one full turn: *cos,* $T(1-\cos\frac\theta2)/2$, and *square,* $T(\theta/360^\circ)^2$, a plain torsion spring.

**The law cos is simpler than it looks** (*added after, by hand; tried for every pattern of lit seams on four nets, off by at most $3\times10^{-16}$*). Count a dark seam as $s=+1$ and a lit one as $-1$. Then
$$\cos\tfrac\theta2=x\,\frac{s_1+s_2+s_3+s_4}{4},\qquad\text{cost}=\frac T8\sum_{e=1}^{4}(1-x\,s_e).$$
*The corner's memory of a full turn is tied to each of its four seams alike, and every seam that disagrees with it costs a quarter of T.* With 0, 1, 2, 3, 4 seams lit the corner is wound up by 0, 120, 180, 240, 360 degrees, or by a full turn less that.

*For an electrical engineer:* one bit of memory at each node, with four equal weak ties to the four wires that meet there.

**What a tie does.** A corner's sort says what a full turn counts: +1 in the first sort, -1 in the second. A tie tells $x=+1$ from $x=-1$, and so it does two things at once: it turns the one sort into the other, and it changes the sign with which one seam counts, and with it every ring that runs through that seam. *With no tie a corner keeps its sort for life; with any tie it does not.*

**A trail of footprints costs nothing to first order.** A corner of one definite sort is as much $x=+1$ as $x=-1$, and so it costs $T/2$ on the mean whatever is lit. With the law square a corner with lit seams is cheaper than one with none, by about a quarter of T.

**Does a new corner copy its neighbors?** It takes on their sort if that is the second one, on every piece tried. What a corner of the first sort costs, with no cost for a full turn (*added after for the net of four ports; the other two from section 9CX*), in pairs for the piece:

| corners of the first sort | four corners, three seams each | smallest whole foam, five corners | net of four ports, all rings even |
|---|---|---|---|
| none | -4.107 | -6.704 | -6.288 |
| one | -3.692 | -6.124 | -5.174 |
| two | -3.464 | -5.750 | -5.059 if a seam joins them, -4.421 if not |
| three | -3.257 | -5.346 | -4.665 |
| four | -3.076 | -5.038 | **-5.209** |
| five | | -4.776 | |

*Corrected after the check (N7): the hump of the last column comes from that net's doubled seams, two between the same two corners. A pair made over one of them can be unmade over its twin, and that is lost if just one of the two corners is wrong. On every net without them that the check tried, with my signs, it goes downhill at every step, eight corners with even rings among them. By hand each corner then gains $(18+4t^2)/x^3$ for itself.* On the two pieces with walls of three corners it goes downhill all the way: each corner that turns right lowers the level, whatever the others are. *On the net of four ports corners like to be alike.* If all are of the first sort, the first one to turn right costs 0.54 pairs. A vacuum all of the wrong sort would sit behind that hump and get over it by patches, as cold water freezes. *I had first written "downhill all the way" for every net and saw this only when I ran it.* ~~An ordinary foam has even walls and odd ones; what it does is not worked.~~ **For a new corner in a vacuum that has the rule all this makes no difference:** there the wrong sort lies 0.42 to 1.11 pairs higher.

## 3. The runs

One kind of particle and its opposite, two spins, step 0.75, price 3. The lowest state of the whole piece, all states taken along, for one cost of a full turn after the other. First number: the share of every corner that is home only after two full turns; $\frac12$ is as good as undecided. Second number: how much a ring still has one value; 1 at no cost.

| a full turn costs | four corners, cos | square | net of four ports, cos | square |
|---|---|---|---|---|
| nothing | 1, 1 | 1, 1 | 1, 1 | 1, 1 |
| 0.25 pairs, 442 J | 0.965, 0.867 | 0.990, 0.961 | 0.997, 0.989 | 0.998, 0.986 |
| 0.5, 885 J | **0.748**, 0.195 | 0.944, 0.853 | 0.986, 0.935 | 0.994, 0.961 |
| 1, 1,770 J | **0.605**, 0.035 | **0.645**, 0.123 | 0.864, 0.468 | 0.973, 0.899 |
| 2, 3,540 J | 0.545, 0.009 | 0.561, 0.024 | 0.576, 0.019 | 0.741, 0.297 |
| 4, 7,080 J | 0.518, 0.002 | 0.528, 0.007 | 0.524, 0.003 | 0.546, 0.015 |
| 8, 14,200 J | 0.506, 0.000 | 0.512, 0.002 | | |

*Four corners* have three seams each, and each wall three corners. *The net of four ports* has four seams at each of its four corners, as a foam has, and only even rings; the ring given is the one of four corners, the shorter ones hold better. **So on this net a full turn may cost about half a pair, 885 J, and 99 corners in 100 keep the rule; at a pair 86 or 97 do.** *Corrected after the check (N3):* I had written "where four seams meet", as if it held for any foam. It leans on the doubled seams, which make a wrong corner cost 1.11 pairs. One corner with four different neighbors and no rings: a wrong one costs 0.415, and 85 (cos) or 86 (square) in 100 are right at half a pair (*tried again by me*). Five corners with four seams each, by the check, at most eight ends at a time: 88 and rising with the law cos, some 98 with the law square. *In all runs a positron steps with the electron's own sign, as the flip rule's vacuum wants it (N15).*

**Two electrons more.** Four corners, two electrons up beside the vacuum's flicker. Two that trade places by way of three crossings round a wall, beside one alone that goes round it, for all four walls and all ways round, 24 in all:

| a full turn costs | law | home after two turns | ring | one alone, definite | two that trade, mean | from, to |
|---|---|---|---|---|---|---|
| 0.25 | cos | 0.997 | 0.991 | 0.990 | **-0.989** | -0.990, -0.989 |
| 0.5 | cos | 0.987 | 0.959 | 0.956 | **-0.952** | -0.954, -0.948 |
| 1 | cos | 0.917 | 0.743 | 0.733 | **-0.721** | -0.732, -0.700 |
| 2 | cos | 0.672 | 0.160 | 0.157 | **-0.158** | -0.177, -0.129 |
| 4 | cos | 0.554 | 0.024 | 0.026 | **-0.029** | -0.043, -0.010 |
| 8 | cos | 0.514 | 0.003 | 0.004 | -0.007 | -0.017, **+0.006** |
| 0.25 | square | 0.998 | 0.993 | 0.993 | **-0.992** | -0.992, -0.991 |
| 0.5 | square | 0.993 | 0.977 | 0.975 | **-0.973** | -0.974, -0.971 |
| 1 | square | 0.972 | 0.921 | 0.915 | **-0.910** | -0.913, -0.904 |
| 2 | square | 0.853 | 0.619 | 0.616 | **-0.603** | -0.615, -0.582 |
| 4 | square | 0.620 | 0.117 | 0.124 | **-0.120** | -0.136, -0.097 |
| 8 | square | 0.541 | 0.021 | 0.024 | **-0.026** | -0.038, -0.009 |

*Two that trade count as much of a minus as one alone is definite at all,* to within 3 parts in 100 up to four pairs with the law square and up to two with the law cos. With two electrons in it all the time the piece also keeps the rule longer than an empty one does.

## 4. Why my bets were too bold

I had reckoned with wrong corners only. *The rings of footprints give way with them, and on four corners they lie nearer.* All sums of this section are *added after.*

- **What a wrong ring costs.** Four corners, no cost for a full turn, every corner of the second sort. Turn the sign of one seam, and with it the two rings that share it: the vacuum loses 0.249 pairs. One corner of the first sort takes 0.415. *So the cheapest fault is a ring, not a corner.*
- **How a tie gets there.** Two ties at one corner, one after the other, leave the corner right but turn the sign of two seams (with three seams at a corner, also of a single one). By hand each pair of rings on four corners is reached in four such ways, and they add up: $T^2/(8\cdot0.415)$ pairs, 0.075 at half a pair, against the 0.249 that the ring costs, for six pairs of rings at once. *That is no small push any more,* and my second formula, which held for small T only, fell short: it gave at most 0.09 of the wrong sort at half a pair, the runs give 0.25.
- **Why the net of four ports does better.** There the first wrong corner takes 1.113 pairs and not 0.415, and the cheapest wrong ring 0.549 and not 0.249. Up to half a pair the second formula does well there: 0.0032 of the first sort at a quarter of a pair and 0.0126 at half, against 0.0027 and 0.0137 by the runs with the law cos.
- **At a quarter of a pair** the second formula is off by half already, 0.023 against 0.035, on four corners with the law cos.

## 5. Many kinds at once

*Twenty-four kinds of particle flicker on the same seams and corners* (the known kinds that count here, section 9CX). They all pull a corner to the same sort. So a full turn may cost more. How much more?

**Two kinds, one wall, by the runs.** A full turn that costs two kinds together twice as much as one kind alone:

| cost of a full turn for each kind, pairs | law | of the first sort, one kind | two kinds |
|---|---|---|---|
| 0.25 | cos | 0.241 | **0.120** |
| 0.25 | square | 0.120 | **0.049** |
| 0.5 | cos | 0.401 | **0.330** |
| 0.5 | square | 0.352 | **0.235** |

*So two kinds bear more than twice what one bears.* By hand that is no surprise: when a corner changes over, the flicker of all kinds has to rearrange with it, and that makes a change over rarer.

**Any number of kinds, a strict limit** (*by hand, with sums for one kind; added after*). Let N kinds flicker and let a full turn cost $NT'$. The whole is then a sum of N parts, each with the flicker of one kind and a cost $T'$. In each part the ends of the other kinds stand still, and all they do is to change at some corners whether the number of lit seams is odd or even. *The whole can't lie below N times the lowest level of one part* (*standard,* the way of [Anderson 1951](https://portal.mardi4nfdi.de/wiki/Item:Q5806755) for magnets). And it can't lie above the vacuum whose corners are all right, which is $N(E_0+rT')$, with $r$ what those corners are wound up by. Now favor every corner of the first sort by $\lambda$. If one part's lowest level is then $E(T',\lambda)$, wherever the other ends stand, the share of the first sort is at most
$$\frac{E_0+rT'-E(T',\lambda)}{n\lambda}$$
for every $\lambda$, with $n$ corners. The same goes for the rings, if a ring that has lost its value is favored. *Tried where the whole can be worked out,* one wall, two kinds, half a pair for a full turn, law cos: the level is -3.536 pairs, between the lower limit -3.633 and the upper one -3.383.

| piece | cost for each kind, pairs | law | corners of the second sort, at least | mean ring, at least |
|---|---|---|---|---|
| four corners | 0.25 | cos | 0.842 | 0.41 |
| four corners | 0.25 | square | 0.939 | 0.79 |
| net of four ports | 0.5 | cos | **0.917** | 0.45 |
| net of four ports | 0.5 | square | **0.928** | 0.46 |

*With 24 kinds half a pair for each is 12 pairs, 21,200 J at the widest voxel.* The runs' one kind does much better than the limit, 0.986 and 0.994 on the net of four ports (section 3), and two kinds, by the table above, better still. *So I read 21,200 J as a cost that corners with four seams bear, and not as the most that they do.* (*After the check, N6:* on this small net. In a wide foam it looks safe at price 3, since the flicker of 24 kinds is left alike to two parts in 100,000 only when two seams change their sign, and that makes the change rare. At price 6 it is left alike to 7 parts in 100, and the rings let go near 0.3 pairs a kind, some 13,000 J, good to a factor of two.) The limit for the rings is weaker: at least 45 in 100 of their value is left there, where one kind alone keeps 94 to 96.

## 6. How little will do, and how long it takes, by hand

*Added after, a rough sum, no run.* A corner of the first sort in a settled vacuum lies higher by 0.415 pairs for each kind that flickers, 734 J for one and some 17,600 J for 24. A tie lets it change over, and the flicker's own loose ends and light can take the energy. Fermi's golden rule (*standard*) then gives a rate of
$$\frac{2\pi}{\hbar}\,\frac{T^2}{16}\,\frac{w}{N\Delta},$$
where $T^2/16$ is the four ties together and $w\le1$ the part of the changed vacuum that fits. For a corner to change over once within the age of the universe, $4.35\times10^{17}$ s, a full turn has to cost at least $7\times10^{-25}$ J with one kind and $w=1$, and $3\times10^{-21}$ J with 24 kinds, if $w$ is as small as one part in a million (*a guess: 24 kinds have to rearrange at once*). *So an electron volt, $1.6\times10^{-19}$ J, is plenty.* From there to the 21,200 J of section 5 it is 23 powers of ten.

*Added after the check (N9).* A new corner also closes a new ring. Its sign comes in as undecided as the corner's sort, and an electron that goes round it alone has no definite sign until it settles. With the law cos a ring is turned only by two ties one after the other, $T^2/32D$ with $D=0.415$ pairs, and the same rule then asks for some $10^{-10}$ J, a few hundred million electron volts; with the law square one is enough, some $10^{-23}$ J. *What it does to the claims above:* sort and exclusion settle whatever that sign is. *Who takes the energy:* loose ends at price 3, only light at price 6.

**Where that does not help.** In a foam whose voxels swap every few beats a corner lasts some $10^{-37}$ s. To settle in that time a full turn would have to cost as much as the flicker itself wins, and that it must not. *So the rule spreads by itself only among corners that last much longer than a beat.* (*The check, N10, has numbers:* with one kind some 3 to 20 beats at price 3 and 20 to 400 at price 6, rough; many kinds are faster.)

## 7. The lines

| line | asked | found | |
|---|---|---|---|
| **Q2440,** decides | four corners, a quarter and half a pair, both laws: at least 0.90 of every corner of the second sort | 0.965 and 0.990 at a quarter; **0.748** and 0.944 at half | **misses** (cos, half a pair) |
| **Q2441** | the same at one pair: at least 0.75; at eight: less than 0.75 | **0.605 and 0.645** at one; 0.506 and 0.512 at eight | **misses** in its first half |
| **Q2442,** decides | two that trade count a minus on every wall, both ways round, at 0.25 to 8 pairs | a minus in all 24 ways at every cost up to 4 with the law cos and up to 8 with the law square; **at 8 with the law cos plus in 4 of 24 ways,** at most +0.006, where one alone is definite to 0.004 | **misses** at the top |
| **Q2443** | at 0.25: at least 0.9 in size, ring definite to 0.85; at 0.5: 0.8 and 0.6 | 0.989 and 0.992, rings 0.991 and 0.993; 0.952 and 0.973, rings 0.959 and 0.977 | holds |
| **Q2444** | net of four ports: falls with the cost, at least 0.9 at 0.25, above one half | 0.997, 0.864, 0.524 with the law cos; 0.998, 0.973, 0.546 with the law square | holds |
| **Q2445,** can hardly fail | never more of the first sort than $T/2N\delta$ | four corners: 0.035 of 0.48, 0.252 of 0.97; 0.010 of 0.48, 0.056 of 0.97; above that the limit is over 1 | holds |
| **Q2446** | one wall: two kinds at one pair no more of the first sort than one kind at half a pair | 0.330 against 0.401; 0.235 against 0.352 | holds |

*4 hold, 3 miss, and both that decide are among the misses.* **What the test note said would follow:** "If Q2440 misses: the cost has to be much smaller than the flicker, and that becomes a demand on the hardware." *It does:* see section 5 for how much smaller. "If Q2442 misses: above some cost electrons share." *They don't:* above some cost nothing is definite any more, for one electron or for two.

## 8. What is put in, before and now

| | sections 9CX and 9CY | now |
|---|---|---|
| a corner comes home only after two full turns | the vacuum's choice, *if* both sorts can be had; a corner keeps its sort for life | **comes out at every corner by itself,** new ones too |
| what a full turn costs a corner | nothing | **put in,** anywhere between about an electron volt and some 20,000 J at the widest voxel, if all 24 kinds flicker |
| a crossing clicks a corner on by a third of a turn, always the same way round | put in (9CX: of all angles the one that costs least) | **put in** |
| something at each corner that remembers a full turn | put in; any body that hangs on strings does (*standard,* Dirac's belt) | **put in** |
| a minus for two different ends at one corner, of one kind or of two | the vacuum's choice by energy, if it may choose | **put in** here, *and it is what the vacuum copies when it picks the sort* (N8) |
| never two alike at one corner | put in (*the "unless a half unit sits at each corner" that stood here fell with the check of section 9CY; N14*) | **put in** |
| half units with footprints along the seams, the same from a step and from a pair, and with them a quarter of a cycle a crossing | put in | **put in** |

*What is won:* a voxel need not be built with the right sort of corner. It is enough that its corners are a little springy. *After the check:* that is something else to put in than a half unit at each corner, and not less. Out goes the half unit as a thing. In come a body that remembers a full turn, a cost, something fixed to be wound up against, and time to settle.

## 9. Energy

*Two vacua at rest are compared; nobody pays.*

- **In:** nothing.
- **Stored:** a settled corner is wound up about half the time. On the net of four ports, one kind, a full turn at 885 J: 391 J sit in each corner with the law cos and 235 J with the law square, and the flicker wins 29 or 15 J less than it would at no cost. With 24 kinds, and a full turn at 21,200 J, up to 10,600 J sit in each corner.
- **Out:** a new corner that comes in undecided gives off half of what a wrong corner costs as it settles, 370 J (four corners) to 980 J (net of four ports) with one kind, and up to 24 times that with 24, 8,800 to 23,600 J. A voxel in a foam brings six corners. *Where that goes is not asked here.* If voxels are being made all the time, it has to be used up in making them, down to a last digit far behind the point: the same gap as a new voxel's share of light's noise (section 9WC, 10,700 J against a pull that pays $2\times10^{-99}$ of it). **Not paid by anything found.**
- *Only the settling is counted here.* That a new corner has a flicker at all lowers the energy by another 1.0 to 1.6 pairs for each kind of particle, 1,800 to 2,800 J. What a new voxel costs or gives off altogether, with its walls and light's noise, is not known.

## 10. What it does not show

- **What clicks.** No wall, seam or corner of a foam is named that turns by a third as an end goes by. That is the next thing to look for.
- **How a big foam behaves** (*by hand since, N5, section 12*). The pieces have three or four corners. On such small ones nothing can change at a stroke. In a big foam the rings should hold up to some cost and then let go all at once, as in the usual lattice models (*from memory, not worked here*). Where that happens is not known, only that a quarter of a pair for each kind lies on the good side on both pieces of four corners. On one wall by itself it does not, there a corner has two seams only.
- **The trade where four seams meet.** The two that trade were followed on four corners with three seams each. The smallest foam with four seams at each corner and walls of three has some 12 million states times 32 sorts, too many here.
- **What a corner hangs on.** Here a wound-up corner pays for its angle against the net around it, and so each corner can change its sort by itself. *If its strings run on to the bodies at the next corners instead, that is not so* (*by hand, seen only while writing this*): then two neighbors change over together or not at all, and the number of corners of the second sort stays even or odd for good. One wrong corner can only wander until it meets another. *A new voxel that opens at a corner makes four corners out of one, and a swap of neighbors three out of two,* so one wrong corner would be left over each time. Which of the two a foam would do is not known, and the second is not worked.
- **Whether it goes with a half unit at each corner** (section 9CY). If one sits there from the start, a corner is of the second sort for good, and none of this is needed.
- **Anything about voxels.** It says what a corner would have to be like. *It is no support for voxels.*

## 11. Where it could be wrong, and where things are

- **Weak places, in the order I would try them:** (1) the strict limit of section 5: may the other kinds' ends really be taken as standing still in each part, and does the level of the all-right vacuum add up over the kinds? (2) the click itself: `Body` in the script, which crossing brings a full turn and which does not; (3) that a corner "comes in at rest and is an even mix": a new corner that is made out of others in a swap may take a sort along, which nobody has worked (*the check, N13: if two of its seams are lit, plus and minus half a turn cost the same, "at rest" picks no state, and the corner may well come in with a sort of its own*); (4) the hump on the net of four ports: the piece has two seams between the same two corners, which no foam has (*and that is where it came from, N7*); (5) the golden rule of section 6, and the guess in it; (6) the cost as a function of the angle alone.
- **Checks the script passed.** At no cost, four corners and two electrons more give the levels of ends that exclude, -4.107173 and -1.346242, to eight digits. One electron alone then comes back with 1.0 and two that trade with -1.0. With others standing at two or four corners the levels at no cost are the same, as they have to be. The numbers with corners of the first sort are those of section 9CX. *The strict limit stands on the lowest level of each part, and a search that starts from the all-right vacuum could miss a lower one.* So it was searched again from noise alone (the word blind in the script): On four corners all main runs, at every cost and with both laws, come out the same, and so do all limits. *One level came out lower:* law cos, corners of the first sort favored by 0.3, ends of other kinds at all four corners, -3.8582 and not -3.8517. It is not the lowest of its set, so no limit hangs on it. On the net of four ports all four limits, and the main runs at one, two and four pairs with both laws, come out the same, too (01:36Z).
- **Changed on the way.** The first runs on the net of four ports did not read its rings, so I ran them again with a script that does; the shares agree to all four digits printed.
- **Scripts and outputs:** `research/2026-12-23_spherical-voxel-working-scripts/corners/`: co_twist.py, co_twist_picture.py, co_twist.sh (runs it all, some three quarters of an hour), co_table.py with the word twist; outputs in `out/twist_*.json` and `out/table_twist.txt`. Picture: a_new_corner_falls_into_the_rule_by_itself.png.
- **Next, my own suggestion:** what clicks. Of all that is still put in, that is the one thing that asks for a part. *A first place to look, by hand, not worked and no line fixed:* *Grant* asked on 25 December, 18:59Z, whether a voxel "can only be opposite of it's neighbors". Round a corner four voxels can't all be opposite to each other. If each has a direction, the best they can do is to point apart like the four corners of a tetrahedron. Then the three round any seam stand a third of a turn apart, the four together have a hand, and what follows them once round a seam picks up a quarter of a cycle. So the third of a turn, the hand and *Grant's* 90 degrees would come from one wish, "be opposite to your neighbors". What an electron that passes does to such a corner is open, and it bends the working assumption that no voxel has a state of its own.

## 12. What the check found, and what became of it

Thread "Audit branch results independently", 27 December 2026, 07:24Z, blind from a question sheet: its own answer first, three blind readers, one who tried to refute them, two who tried to refute the list. *Not checked by a person.* Report: `/mnt/project-files/independent-audit/new-corners-2026-12-27/CHECK.md`. **The main result stands,** and with other programs the numbers for one kind (0.986 and 0.864) and the strict limit come out the same.

| | weight | the point | what I did |
|---|---|---|---|
| N1 | agrees, more | four equal ties; besides, all seams of a closed foam flipped at once cost nothing, and how a body sits against its seams, up to a full turn, is kept | taken over, here |
| N2 | agrees | one kind on the net of four ports, the limit and its conditions | taken over; the conditions: a minus between unlike ends of different kinds too, the same ring signs for all |
| **N3** | medium | "99 in 100, as in a foam" leans on the doubled seams and on the law | corrected, sections 1 and 3; *one corner with four neighbors tried again:* 0.415 pairs, 0.849 and 0.864 |
| N4 | low | all ring signs together are worth little in a wide net | taken over; *tried again:* 0.036 of a pair a corner on the net of four ports, 0.080 on Kelvin's (96 corners), 0.0016 and 0.0104 at price 6 |
| **N5** | **high** | in a wide foam the rings let go all at once, and by hand one can say where | corrected, section 1; *worked again, below* |
| N6 | medium | 24 kinds: safe at price 3, not at price 6 | corrected, sections 1 and 5 |
| **N7** | medium | the hump comes from the doubled seams | corrected, sections 1 and 2 |
| **N8** | medium | the winner copies the minus for unlike ends, between kinds too | corrected, sections 1 and 8 |
| N9 | low, more | a new corner's ring comes in undecided as well | taken over, sections 1 and 6 |
| N10 | low, more | how many beats a corner has to last | taken over, section 6 |
| N11, N12 | agree | the count of a trade; strings from body to body | nothing to change |
| N13 | low | "at rest" picks no state where two seams are lit | taken over, section 11 |
| N14 | low | an old line in the table of section 8 | mended |
| N15 | low | the sign of a positron's step is not named | named, section 3: the electron's own |

**Where the rings let go, by hand** (*N5, worked again*). Two ties at one corner, one after the other, leave its sort alone and turn the signs of two of its seams. That wins $2(T/8)^2/D$ for each of the six pairs of seams, with $D$ what a wrong corner costs, if all seams are lit or dark for good, but it needs rings that have no value. The rings win $K$ a corner if they have one. So they let go where $\frac{3}{16}T^2/D=K$, at $T=2.3\sqrt{KD}$, and somewhat later, since the two flickers are alike only to $g=0.64$ at price 3 and 0.90 at price 6: $T=2.3\sqrt{KD/g}$.

| net, one kind | K | D | the rings let go at a full turn's cost of | |
|---|---|---|---|---|
| net of four ports, 216 corners, price 3 | 0.036 | 0.415 | 0.35 pairs | 620 J |
| Kelvin's foam, 96 corners, price 3 | 0.080 | 0.415 | 0.53 | 940 J |
| net of four ports, price 6 | 0.0016 | 0.078 | 0.03 | 50 J |
| Kelvin's foam, price 6 | 0.0104 | 0.078 | 0.07 | 120 J |

*Good to some 1.0 to 1.7 times, mostly on the high side,* by what runs on closed pieces say (the check). *What it means:* below, an electron runs free and two that trade count a minus. Above, a lit seam costs, and an electron alone is tied to a partner. So how stiff a corner may be is a hard demand on a voxel, and it comes from electrons that run free, not from exclusion.

Script and output: `co_twist_check.py`, `out/table_twist_check.txt`.
