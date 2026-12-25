# One kind of voxel can do it all on paper: its charges exclude each other, just one light electron is left, light runs, and the vacuum gains when its voxels turn. What sits on the voxel, and the balance of its store and its ports, are put in

**Date:** 2026-12-25, 06:21Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: exact levels of small fixed blocks, sums over the levels of fixed nets, a weak swap to second order, best product states, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Corrected on 2026-12-25 after an independent check:** `research/2026-12-25_what-an-independent-check-corrects-in-the-three-steps-on-exclusion_note.md`. Every number comes back, and the main results stand. What does not: that light asks for the turning where the swap is strong (it gives no reason at any swap, as far as tiles of four voxels can tell), the size of what a closed block of four gains (1.04, 1.37 and 1.92 hops come mostly from short ways round that block), and "the rule spreads by itself" (two vacuums are compared; that a voxel's turn can grow is assumed). "Published since 2011" should be 2003. The text below is left as it was.

Prereg-file: `research/2026-12-25_can-one-kind-of-voxel-with-four-fixed-ports-that-turns-when-a-charge-crosses-exclude-hold-one-light-electron-let-light-run-and-gain-by-turning-definitions-and-tests_prereg.md`
Prereg-commit: `0c3e34900d603e8e1b953d5679b237456fe03fba`

**Tags.** *Kind:* charges that hop from voxel to voxel, and the way each voxel sits. *Where:* the rules are local, on a voxel and at a contact; what is read off belongs to one voxel with its four neighbors, to a closed block of four, or to the endless net, as said each time. *How fast:* at rest. *How strong:* large signal for the voxels' turning, small signal for light. *Depends on our net:* yes. It is made for four ports at fixed places.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes turning come in whole and half units, and it turns strengths into rates. The fine-structure constant and light's speed, for light's rest rate. The electron's weight and Newton's constant, for the size of the trim and for the mark in the sky.
**Put in by hand:** four alike ports; two patterns in which a charge can lie on a voxel; how much the voxel's store holds; how strongly a charge hops and swaps; that a crossing turns the voxel; half a unit of turning on the voxel and on the charge; the voxel's own rule for two charges on it.
**Not put in:** any rule about order, swaps or twists between different voxels.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Added after*: not among the fixed lines. Energies are counted in plain hops. Where nothing is said the store is 4, which is the balance, and the swap is 1.5.

**Where this stands with Grant.** *Grant* chose this step by a tap at 04:32Z on 2026-12-25: "Put it all on one kind of voxel". That is a choice of work on paper. Nothing below is a ruling.

## 1. In short

- **Yes, on paper. The chain does not break.** So far each part stood on a medium of its own. Now one kind of voxel does all three at once: charges on it exclude each other through the whole vacuum, exactly one light electron is left, and light runs. No rule about order or twist between voxels is put in.
- **What an electron is in this picture: a misfit without a partner.** The vacuum is never still. At any moment about a third of its voxels hold one or three charges in place of two, and sit a third of a turn out of place (*added after*). These misfits come in pairs, one too many here and one too few there. An electron is one too many that has no partner, and it runs from voxel to voxel as a wave. A positron is one too few. A voxel that a charge has passed through is left half a turn round.
- **The vacuum gains when its voxels turn.** On the last voxel (section 9CG of the living document) it lost by it, and that was one of the worst marks against it. That voxel had room for one charge. With room for two or more, and a rule for two charges on one voxel as in an atom, it is the other way round. One voxel among its four neighbors gains 0.75 hop, most at a third of a turn, and it gets there downhill from no turn at all. The endless vacuum lies at least 0.14 hop a voxel lower than any vacuum of such voxels that do not turn (*added after*).
- **So the rule spreads by itself.** On a block of four, the first voxel that turns among voxels that do not gains 1.04 hops. One that does not turn among those that do costs 1.92 hops.
- **Where the swap is weak, even charges that count plain in every way gain by it** (*added after, by hand and checked by script*). There the endless vacuum lies lower if its voxels turn, by 0.157 times the swap squared at the balance, whether or not they have a rule of their own. So a vacuum of plain charges would there take up exclusion between voxels by itself, if its voxels can turn. At a swap of 1.5 this is open.
- **It takes half a unit of turning, and not a whole one.** With a whole unit the best turn is some 56 degrees, and that still lies 0.29 hop higher.
- **Light does not need it at every strength.** If voxels did not turn, light would stop at the balance only where the steered swap is stronger than the plain hop. So on this voxel what the vacuum gains is the better reason for turning, and light the weaker one.
- **Three of the nine lines miss in one figure or one part.** Disturbing the rings costs more than I had said. The ceiling that I had set for the swap is not there. And waves run slower along a string.
- **What stands against it most:** a lot sits on this voxel, and all of it is put in. The rule for two charges on one voxel is part of that, and at a swap of 1.5 a single voxel would rather not turn without it. And the voxel's store has to match its ports to some $8\times10^{-19}$ of a hop to leave an electron as light as the real one.
- **One of these things can be had from another** (*added after*). The voxel's own rule for two charges comes out of the same notch once more, if the voxel has a second half unit that turns by the place a charge takes.
- **What is known and what is mine.** That a vacuum of plain parts can have light electrons that exclude has been published since 2011, and the same algebra with one place on a voxel since 2008. *Mine* are this voxel, that it gains by turning and from how many places on, what it says about light, and the limits.

## 2. The voxel, and the picture

![What one voxel gains by turning, for each angle; from how many places on a voxel turning pays; and the levels of the endless net, with one place where filled and empty ones meet](2026-12-23_spherical-voxel-working-scripts/onekind/one_kind_of_voxel.png)

*From the saved outputs. Left: one voxel with its four neighbors and ten charges, by the turn that the middle voxel makes at each crossing. Middle: the same five voxels with plain hops and no store, half full. Right: the levels of the endless net at the balance along three straight cuts. The dot is the only place in the whole repeat where filled and empty levels meet.*

- **The parts.** Four alike ports at fixed places. Two patterns in which a charge can lie on the voxel: a *plain* one, the same at all four ports, and a *turned* one, in which the charge's half unit follows the way each port points. The two can be read as the voltage and the current of one wave at a port (section 9AI), so nothing is said about the inside of a voxel. A store that costs $M$ for the plain pattern and gives $M$ back for the turned one. A seat, the way the voxel sits, with half a unit of turning. And the notch: when a charge crosses a contact, both voxels turn a third of a turn about it, to the right if their count of charges becomes odd, to the left if it becomes even.
- **The voxel's own rule.** Two patterns times two half units make four places for a charge. Two charges on one voxel are never in the same place, and count minus if they change places there, as electrons in one atom do. On the average every voxel holds two.
- **As a circuit** (*by head*). Each voxel is a pair of resonators at $+M$ and $-M$. Its four ports, working in step, bring in four hops. If they bring in just what the store holds, the two cancel, and what is left over is the electron's rest rate. The notch is a phase shifter in each port that works one way, as ferrite ones do, with its sense set by the voxel's own half unit (section 9CG).
- **Below the balance** *the ports win*, above it *the store wins*. The real electron would sit next to the balance, on one side or the other.

## 3. The fixed lines and what became of them

- Frozen (Q462): "the same levels: on the closed block of 4 such voxels at M = 4 and a swap of 1.5 all levels of one and of two charges, and the lowest level of eight, are those of the excluding medium, with each pattern of half turns that counts occurring once, to 1e-8 hop" **Holds.** The largest difference of any level is $2\times10^{-13}$ hop. With eight charges, which have 205,920 ways to stand, both lowest levels are -42.33202098. The half of the patterns that counts is the one whose signs multiply to minus for one charge, and to plus for two and for eight.
- Frozen (Q463): "turning gains: at M = 4 and a swap of 1.5 the lowest level of the star lies 0.5 to 3 hops higher if its middle voxel does not turn, and that of the closed block of 4 with eight charges at least 0.3 hop a voxel higher if none of them turns" **Holds.** It is 0.75 hop on the star, and 1.37 hop a voxel on the closed block, where I had about 1.4 by head.
- Frozen (Q464): "a third by itself: on the star the lowest level falls all the way from no turn to a turn of 120 degrees and rises again from there to 180, with its lowest point within 5 degrees of 120" **Holds.** Above the best level lie 0.754, 0.629, 0.345, 0.091, 0.010, 0.008, 0.057 and 0.111 hop at 0, 30, 60, 90, 110, 130, 150 and 180 degrees.
- Frozen (Q465): "half and not whole: with a whole unit on the seat of the star's middle voxel in place of the half, the lowest level lies at least 0.2 hop above the best one of the half unit at every angle from 0 to 180 degrees" **Holds.** The best turn for a whole unit is near 56 degrees, as I had by head, and there it lies 0.29 hop above. At 120 degrees a whole unit does no better than no turn at all.
- Frozen (Q466): "at rest by themselves: of the eight even patterns of half turns rest is the lowest at M = 3.5, 4 and 4.5 for swaps of 0.5, 1, 1.5 and 2, the nearest one 0.005 to 0.1 hop a voxel above it at the balance with a swap of 1.5; there 100 random patterns on 432 voxels all lie higher, and flipping one contact of the endless net costs 0.05 to 0.3 hop" **Fails, in its last figure only.** Flipping one contact costs 0.37 hop. The rest holds: rest is the lowest in all twelve cases. At the balance with a swap of 1.5 half a turn through two of the four kinds of ring costs 0.055 hop a voxel, and through all four 0.080. The 100 random patterns lie 0.048 to 0.054 above rest.
- Frozen (Q467): "a ceiling for the swap: at the balance the rings stop coming to rest at some swap between 2.3 and 3.5, and at a swap of 4 half a turn through every six-ring lies lower than rest" **Fails, and in favor of the chain: there is no ceiling.** At a swap of 4 half a turn through every six-ring lies 0.074 hop a voxel above rest. See section 4.
- Frozen (Q468): "a string is a wire on one side only: with a swap of 1.5 a long straight string at M = 3 carries exactly one wave each way with no rest energy, at the electron's own top speed to 5 per cent; at M = 5 it carries none, and nothing along it lies nearer than half the bulk's rest energy" **Fails, in the speed only.** At $M=3$ there is one wave each way on each string. At rest its level is $3\times10^{-5}$ and $9\times10^{-7}$ hop on nets of 12 and 16 cells, so it goes to nought. Its speed is 0.84 of the electron's top speed. At $M=5$ there is none: the lowest levels lie at 1.05 and 1.03, where the bulk begins at 1.
- Frozen (Q469): "one electron and light: with the rings at rest, at the balance and swaps of 0.5, 1, 1.5 and 2, filled and empty levels meet at exactly one place in the whole repeat, with four levels there; and the stiffness of the charges' phase, read from half a turn across a closed block, falls at least a hundredfold from 6 to 24 cells a side at M = 3.5 and at M = 4.5 with a swap of 1.5" **Holds.** The stiffness for each voxel falls from $4.2\times10^{-3}$ to $3.7\times10^{-7}$ at $M=3.5$, some 11,000-fold, and from $6.3\times10^{-3}$ to $1.8\times10^{-6}$ at $M=4.5$, some 3,600-fold.
- Frozen (Q470): "light needs the turning if the swap is stronger than the hop: for voxels that keep their own rule but do not turn, the best product state is in step wherever M is below the largest of 4, 2(1 + s) and 4 s sqrt(2/3), to 1 per cent for swaps of 0.5, 1, 1.5, 2 and 3, and nowhere above; so at the balance with swaps of 1.25, 1.5 and 2 light has a rest rate, as the mean over all directions, of 0.01 to 0.2 c/d, with the electron's top speed set equal to light's" **Holds.** The strongest wave is 4, 4, 4.5, 5, 6.532 and 9.798 at swaps of 0.5, 1, 1.25, 1.5, 2 and 3, as by hand, and so is what running in step gains. Light's rest rate at the balance is 0.030, 0.027 and 0.056 $c/d$ at swaps of 1.25, 1.5 and 2. At exactly 1.5 it is an odd case: along two of three axes there is no hold on light at all. At swaps of 1 or less the balance lies just at the edge.

*Hardly able to fail:* Q462, the first part of Q469, and Q470, which I had by hand. *Could have gone otherwise:* Q463 to Q468. Three of these six did, in one figure or one part.

## 4. Where I was wrong

- **How much it costs to disturb the rings.** Flipping one contact costs 0.37 hop, and I had said 0.3 at the most. The rings lie more firmly at rest than I thought.
- **There is no ceiling for the swap.** By hand I had added up all walks of six steps round a ring, and beyond a swap of about 2.8 that sum turns round. The whole sum does not. At the balance rest is the lowest of the eight even patterns at every swap from 0.25 to 40. Half a turn through every ring comes closest at a swap of 8, 0.034 hop a voxel above rest. *Added after:* rest does stop being the lowest if the store falls far below the ports, under 1.2, 1.5, 1.6 and 1.8 at swaps of 1, 1.5, 2 and 3. The balance is at 4.
- **How fast a string's wave runs.** At a store of 3 it runs at 0.84 of the electron's top speed, where I had said within 5 in a hundred of it. Nearer the balance it comes closer: 0.93 and 0.99 at stores of 3.5 and 3.8.
- **And one thing of section 9CG.** I had said there that the medium would rather do without the notch. That holds for voxels with one place. With room for two or more, and with the voxel's own rule, it is the other way round.

## 5. Why turning pays, and from when on

*All of this was added after the lines were fixed.*

- **In words.** Two charges come to a voxel by two ports, first the one and then the other, or the other way round. By the voxel's own rule the two orders count opposite, so the two ways cancel, and the hops lose their gain. Turning brings a second minus, and the two ways add up again. On a voxel with room for one charge the two never meet there. Then there is nothing to win back, and the turning only gets in the way.
- **Two places are enough.** Plain hops only, half full, what turning gains, in hops:

| Places for charges on a voxel | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| one voxel with its four neighbors | −0.45 | +0.54 | +1.53 | +2.52 |
| a closed block of four, all together | 0.00 | +1.52 | +3.11 | +4.74 |
| a closed block of eight, all together | −1.38 | +2.44 | | |

- **The first row in one formula** (*by head, first seen in the figures and then derived*). With $n$ places the lowest level is $-2n$ if the middle voxel turns and $-\sqrt{(n+1)(n+2)}$ if it does not. So turning loses at $n=1$ and gains from $n=2$ on. With three ports in place of four it is $-\sqrt3\,n$ against $-(n+1)$, and two places are enough there too. So this does not hang on our having four ports.
- **For the endless vacuum there is a strict floor.** No vacuum of such voxels that do not turn, in whatever state, can lie lower than a certain energy, and the one whose voxels turn lies lower still. At the balance the gap is at least 0.04, 0.14 and 0.34 hop a voxel at swaps of 1.25, 1.5 and 2. With a swap of 1.5 it is at least 0.25 and 0.07 at stores of 3.5 and 4.5. At a swap of 1 the floor falls short by 0.03 hop, so there it is not shown.
- **Where the swap is weak there is a full answer for the endless vacuum** (*by hand, then checked by script*). Take the store at the balance or above it. With no swap every voxel holds two charges in the turned pattern, and nothing moves. A weak swap lifts a charge into the plain pattern next door and leaves an empty place behind, and both run on by plain hops. If voxels turn, the swap makes the cheapest charge and the cheapest empty place together. If they do not turn, it hardly does, because the empty place then runs in opposite step on the two kinds of voxel. So the vacuum whose voxels turn lies lower, by 0.157 times the swap squared at the balance, and by 0.078 and 0.049 times at stores of 4.5 and 5, in hops a voxel.
- **There the voxel's own rule plays no part.** The four ports stand evenly, so to this order a charge and the empty place it left are never found on one voxel. Turning gains the same with the voxel's own rule and without it. So charges that count plain in every way would there take up exclusion between voxels by themselves, if their voxels can turn.
- **At other strengths.** One voxel with its four neighbors gained at every store from 1 to 6 and every swap from 0.5 to 2 that I tried, from 0.01 hop to 5.1.
- **All together the same.** If all voxels of the block of four turn by the same angle, a third is again the best, and it is downhill all the way from no turn. The gain is 1.37 hop a voxel.
- **At a swap of 1.5 each rule alone costs, and only the two together gain.** How far each case lies above the best, in hops. Without its own rule a voxel only keeps two charges out of one place. What one place is then depends on the direction along which a charge's half unit is read as up or down. I tried two directions and give the smaller figure:

| | turning, own rule | turning alone | own rule alone | neither |
|---|---|---|---|---|
| one voxel with its four neighbors | 0 | 0.67 | 0.75 | 0.03 |
| the closed block of four | 0 | 2.09 | 5.49 | 4.76 |

- **Open: would a vacuum of plain charges take up both rules at stronger swaps?** Charges with neither rule lie above those with both at every swap from 0.5 to 3 that I tried, by 0.001 to 0.16 hop on one voxel with its four neighbors, and by 0.6 to 13 on the block of four. At a swap of 1.5 it is 0.03 and 4.8. For the endless net at that strength the strict floor does not settle it. It falls short by 0.75 hop a voxel. And the voxel's own rule is open at a weak swap too: one voxel with its neighbors would then rather turn without it, the block of four with it.

## 6. The voxel's own rule, by the same notch once more

*Added after the lines were fixed.*

- **It works.** Take the voxel's own rule away. Charges then count plain everywhere, and only keep out of each other's place. Give the voxel a second half unit. It turns by a third about one of four directions, one for each place that a charge can take, right or left by the same rule of odd and even. All levels of two such voxels joined by all four ports, for one to seven charges, are those of the voxel with its own rule, to $1\times10^{-13}$ hop. So is the lowest level of two charges on the block of four.
- **So one thing does both jobs.** The notch at a port makes charges on different voxels exclude each other. The notch at a place does it for charges on one voxel.
- **Four places are the most that this can serve,** for the reason that four ports are (*by head*): the turns of any two have to stand at right angles, and the space of all turns has four directions.
- **What it leaves over** (*by head*). Each level now comes twice for every voxel. The two half units together have one left that nothing takes hold of. Something would have to hold it, or it would store heat in every voxel.
- **Nothing is said about where the second half unit sits.** *Grant*, on two states inside a voxel: "where did that creep in from? Because we don't know what's inside of the voxel." The rule only says how the voxel answers.

## 7. What it says to Grant's ideas

- *Grant*, at 19:13Z on 2026-12-24: **"if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?"** Not by how they are arranged. But a new voxel now takes the rule over from its neighbors, because it gains by it. And a vacuum of such voxels that had none of it would come to it from the first one that could turn. The voxel of section 9CG gave the first of these and not the second.
- **New voxels would come in pairs** (*by head*). A voxel at rest has two charges with half a unit each and a seat with half a unit, three halves in all. Out of nothing that cannot come alone. The net has two kinds of voxel places anyway, one of each to a cell. With the second half unit of section 6 it can come alone. *This takes back a point of section 9CG:* the argument there, that voxels which come one at a time tie half spin to exclusion, needs an odd number of charges on a voxel at rest. Here it is even.
- *Grant*, at 01:48Z on 2026-12-25: **"What does standard physics say that we aren’t looking at through a physical vacuum lens?"** That electrons exclude is put in as a law there, or follows from the theorem on spin. In this picture it is also something that the vacuum gains by. With room for two charges on a voxel, a vacuum whose charges exclude each other everywhere lies lower than one whose charges do so only on the same voxel. Where the swap is weak it lies lower than one whose charges do not do so at all.
- *Grant*, at 04:03Z on 2026-12-24, on ports at fixed places: **"Fixed makes sense."** All of this rests on it.

## 8. The chain, link by link

| Link | On this voxel |
|---|---|
| New voxels push in the gaps, so lines break on one side (section 9CF) | **not joined yet.** Store and ports are set by hand here |
| One light electron | **yes,** at the balance. It runs through the whole net here, where section 9CD had it on the voxels' surface |
| Light runs | **yes,** on both sides of the balance |
| Charges exclude each other | **yes,** by the notch, and the vacuum gains by it |
| Half a unit of spin on the electron | put in for itself |

## 9. What counts against it

- **There is a lot on this voxel.** Four alike ports, two patterns, a store, two strengths, two half units, a notch and a rule of its own. Each was put in to get one thing. The more a voxel is given, the less it explains.
- **The store has to sit at the balance.** On this net voxels can be at most $1.5\times10^{-31}$ m apart, or a fast electron would outrun light (section 9AG). There the electron's weight is $8\times10^{-19}$ of a hop. The charge's own steady field alone moves the balance by about a hundredth of a hop. Nothing here holds it.
- **The electron's top speed is set equal to light's by hand,** as on every medium of this branch.
- **Small blocks.** That a third of a turn is the best, and how the rule spreads, comes from one voxel with four neighbors and from a block of four. For the endless net only the floor is strict.
- **That the rings come to rest is tried and not proved:** the lowest of eight even patterns and of 100 random ones.
- **At a swap of 1.5 one voxel needs its own rule to gain by turning.** Without that rule one voxel among its neighbors would rather not turn, by 0.6 hop. The block of four would, by 2.5 to 2.9. For the endless net at that strength it is open (section 5).
- **That no two charges share a place is really put in.** Charges that could pile up would lie far lower, at $-16$ hops a voxel or below (*by head*), where this vacuum has $-10.09$.
- **Voxels have to sit loosely.** Section 9CG has how loosely, for one place on a voxel. It is not worked again here.
- **Strings.** A line along which rings have half a turn weighs something. At the widest spacing that this net allows it comes to $5.9\times10^{-8}$, $1.2\times10^{-8}$, $5.0\times10^{-10}$, $1.1\times10^{-10}$ and $1.7\times10^{-11}$ in units of $c^2/G$ at swaps of 0.5, 1, 1.5, 2 and 3 (*added after*). Strings left over from a hot beginning may weigh $10^{-10}$ at the most. So up to a swap of about 2 none can be left: this vacuum must never have been hot enough to make them. Where the ports win, a string would also be a wire that carries current without loss (*standard* for such strings).
- **On light without the turning:** the best product state is an estimate, and all of it holds for lines without a label only (section 9GF).
- **It was built to do this.** It shows that a vacuum of voxels *can* carry the list, and not that it has to.

## 10. What is not shown

Why a charge would have two patterns on a voxel. Why the store would sit at the balance. Where half a unit comes from, on the voxel or on the charge. Light's own field: only how the charges answer it. Nothing was followed in time, and nothing here was checked by anyone else.

**What could come next.** The rest of one question. Where the swap is weak a vacuum of plain charges takes up the turning by itself. Does it do so at the strengths used here as well, and does it take up the voxel's own rule? If it does both, exclusion needs no law, only voxels that can turn. If it does not, something else has to bring it. Or the half unit: can voxels that have whole units only leave half a unit on a voxel and on a charge? Half spin and exclusion both rest on it here. Or the push of new voxels: whether it can set store against ports, one way in the voxels and the other way in the gaps, so that the first link joins the others.

## 11. Checks that could have failed

- **Run twice.** All 132 outputs were worked a second time with the scripts as they stand here, and came out the same to the last digit. That guards against slips in running them, not against a mistake in a script.
- **Worked apart.** The levels of charges that exclude come from the levels of one charge on the same contacts, with no voxel that turns anywhere in them.
- **States as well as levels.** On the block of four a voxel holds 0, 1, 2, 3 or 4 charges just as often by the voxels that turn as by charges that exclude, to $10^{-12}$.
- **Two ways to one number.** The cost of one flipped contact from a sum over the endless net's waves and from all levels of a closed block with the same waves: they agree to $10^{-10}$. The best product states with every voxel of a block of 16 left free, from twelve random starts, never beat the one found by hand.
- **The balanced ports themselves** give the levels of the script of section 9AG to $10^{-12}$.
- **Formula against script.** The formulas of section 5 meet the script's levels to $10^{-12}$, for one to four places, three ports or four, turning or not.
- **A weak swap, three ways.** By hand as a sum over the endless net's waves; from one charge lifted out on closed nets of up to 12 cells a side, which comes within $8\times10^{-4}$ of that; and from exact levels at a swap of 0.1 on one voxel with its neighbors and on the block of four, which meet it to 0.4 per cent for all four cases of rules.
- **Slips of mine.** A factor in the condition for charges to run in step was wrong in my first draft of the test note, and I found it before the note was put on the branch. My sum over six-rings by hand misled me twice (section 4). The fixed lines were not touched.

## 12. Sources

From the branch:

- `research/2026-12-25_can-one-kind-of-voxel-with-four-fixed-ports-that-turns-when-a-charge-crosses-exclude-hold-one-light-electron-let-light-run-and-gain-by-turning-definitions-and-tests_prereg.md`:16: "Put it all on one kind of voxel"
- `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`:91: "The notch is put in, and the medium would rather do without."
- `research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`:75: "That new voxels come one at a time may tie half spin to exclusion"
- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:17: "One electron, and no special direction."
- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:20: "Nothing holds the balance."
- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:21: "A fast electron outruns light along the cube axes."
- `research/2026-12-25_where-lines-break-by-themselves-free-light-needs-the-rule-that-a-full-twist-counts-minus-without-it-their-ends-run-in-step-as-in-a-superconductor-and-light-stops_result.md`:19: "Without the minus light stops."
- `research/2026-12-25_new-voxels-that-keep-starting-in-the-gaps-pull-every-voxel-alike-so-lines-break-in-the-voxels-only-and-one-light-electron-is-left-if-the-stuff-resists-changes-of-shape-for-good_result.md`:122: "Of the chain in section 6 one link has no maker yet"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:1054: "where did that creep in from? Because we don't know what's"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:1056: "be read as the voltage and the current of one wave at a port."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2581: "Fixed ports are the working model from here."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:36: "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3559: "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4633: "holds for lines without a label only (question 120)."

*Looked up on 2026-12-25, as summarized to me and not read in full, unless quoted:*

- Vacua made of plain parts whose charges exclude and hold light electrons on their surface, solved exactly: Levin, Burnell, Koch-Janusz and Stern, <https://arxiv.org/abs/1108.4954>: "exactly equivalent to a non-interacting topological insulator built out of fractionally charged fermionic quasiparticles."
- Half a fluxoid as a wire through such a solid: Rosenberg, Guo and Franz, <https://arxiv.org/abs/1002.3155>.
- Charges that exclude can lie lower than plain ones if the hops frustrate each other: Nie, Katsura and Oshikawa, <https://arxiv.org/abs/1401.2090>.
- The same algebra on this net, with one place on each voxel: Ryu, <https://arxiv.org/abs/0811.2036>.
- The limit on strings, as in section 9CG: Kume and Hindmarsh, <https://arxiv.org/abs/2404.02705>.

*Standard, from memory:* Wilson's way of putting one electron on a net; Lieb's theorem of 1994 on the best flux; quaternions and turns; strings that carry current without loss (Witten, 1985); charges that exclude in one place and count plain between places add up to what is called a para-Fermi field (Green, 1953), which is where the formula of section 5 comes from.

Scripts and outputs: `research/2026-12-23_spherical-voxel-working-scripts/onekind/`.
