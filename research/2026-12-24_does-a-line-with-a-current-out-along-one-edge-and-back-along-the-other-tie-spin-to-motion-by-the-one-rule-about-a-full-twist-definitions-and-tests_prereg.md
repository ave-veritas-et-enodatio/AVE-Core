# Does a line with a current out along one edge and back along the other tie an electron's spin to its motion, by the one rule that a full twist counts minus? Definitions and tests

**Date:** 2026-12-24, 22:35Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Seven lines, Q422 to Q428 (the Q300s, Q500s and Q600s are kept for steps that run beside this one). **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: links counted on a calculated surface, lowest states and levels of fixed lines, levels of one end on a flat patch. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the two currents that run along a line of flow, and the state of a whole line of them. *Where:* turning over, crossing and cutting are local, at one piece of a line; the half unit belongs to the end of a line. *How fast:* at rest, except the long waves of Q426 and Q427. *How strong:* whole steps, turned over or not. *Depends on our net:* no. Only Q422 uses a calculated surface.
**Inputs, named as Grant's ruling asks.** Planck's constant: it is what lets a strip that lies flat turn over with nothing pushing it, and it is the measure for how limp a strip is (Q425).
**Put in by hand:** the one rule of section 9CA; that a line of flow is a pair of wires, with a current out along one edge and back along the other; that one wire can pass over the other, so that the surface has some thickness; four strengths.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

Section 9CA of the living document found one rule, "one full twist in a line counts minus", that gives an electron half spin and exclusion together. It does not tie the spin to the motion. That took a second yes or no: whether running time backward twice counts minus for the end of a line. Section 9CB found the tie in rows of turning voxels. But exclusion did not come with it, and balls that turn do not fit fixed ports. It named a lead: take a line as a strip with a current out along one edge and back along the other. Running time backward turns that strip over. Twice is a full twist, and that counts minus by the rule that is there already. In words that Grant used on 23 December in another place, "common mode vs differential mode", such a pair of currents is a differential mode.

At 22:06Z Grant was shown a card with this lead as the recommended next step. **Grant has not chosen yet.** I start because the work is on paper and can be dropped.

## 2. Words, defined

- **A line** is a line of flow that rides on the voxels' surface, as in section 9CA. An electron is where one ends. The line has a direction, that of a charge's field. Thickened within the surface it is a strip with two edges.
- **A two-wire line** has a current along one edge in the line's direction, the *go wire*, and an equal one back along the other edge, the *return wire*. Where the line ends the current turns round.
- **Running time backward** reverses both currents. It moves nothing, and the line keeps its direction, since a charge stays what it is. So the go wire and the return wire change places. *No half unit is hidden in the parts:* run backward twice, every piece is as it was.
- **The sense** $s_j=\pm1$ of piece $j$ of a line that lies flat: which way its current runs round, as seen from the gaps. Running time backward reverses every sense.
- **Where the sense changes** from one piece to the next, there are two ways. *A crossing:* the two wires change sides, one passing over the other. That is half a twist, by the right hand or by the left. *A cut:* no wire passes over the other. The currents turn round on both sides of the place, and the line falls into two loops there.
- **Turning over:** a piece turns half way round about the line, by the right hand or by the left, with its wires whole. It takes half a twist from one side of the piece to the other.
- **Reversing in place:** the currents of a piece die and come back the other way round. The strip has not moved. This makes, moves or ends cuts.
- **The rule, for two wires:** one more link between the go wire and the return wire counts minus. So a crossing by the right hand and one by the left at the same place are one state with opposite signs. The links of a line that has an end are counted after closing it by one and the same way back.
- **The strengths.** $G$: turning over, both hands together. $2J$: what a crossing costs. $h$: reversing in place. $2K$: what a cut costs. With $j+\frac12$ for the joint between two pieces,
$$H=-G\sum_j S_j\,Y_{j-\frac12}Y_{j+\frac12}-h\sum_j S_j-J\sum_j Z_{j+\frac12}-K\sum_j s_js_{j+1}Z_{j+\frac12}.$$
 $S_j$ reverses the sense of piece $j$. $Z$ is $+1$ at a joint without a crossing and $-1$ at one with. $Y$ puts a crossing in or takes it out, with the sign that the rule gives. Without the rule, $Y$ is replaced by $X$, which does the same with no signs. Running time backward is $S$ on every piece together with complex conjugation.
- **Counts minus at an end** is one yes or no, as in section 9CB: does running time backward twice count minus for the end of a long line? If so, the end has two states of one energy, and no small change that reads the same when time runs backward can part them.
- **A charge instead of a current:** the same strip, but its edges are told apart by something that does not reverse with time, say a plus charge along one and a minus along the other. All else is the same.
- **An addition** (Q424) is any term that acts on two neighboring pieces and the joints that follow them. It is drawn at random, made to read the same when time runs backward, and scaled by its largest level. On an endless line it is the same at every place, on an open line it is drawn anew at every place.
- **An end on a flat patch** (Q426, Q427) has a direction in which its line leaves, one of twelve, and a sense. One full turn of that direction counts minus, as in section 9CA. *Joined* means a link above a thousandth of the hops' own size, *not joined* one below 1e-10 of it.

## 3. What would count

The tie from the rule that is there already, over a range of strengths and not at a point, and untouched by anything small. If it needs a strength set to a per cent, or a strip that no hardware could have, the lead is weak. If the current makes no difference against a charge, my reading is wrong.

## 4. What is known already

*Standard:* a chain with a term like the first one above has a pair of states at each end that running time backward protects (Verresen and others). Lines of flux that carry such a chain end in such pairs (Ben-Zion, Das and McGreevy). Among media made of whole-unit parts, with free light and with time running either way, there is a family whose charges exclude and count minus under time backward twice (Wang and Senthil). A row of parts that turn freely stops doing so at a known strength of coupling (Danshita and Polkovnikov).

*On this branch:* the rule and its reading off the calculated surface (section 9CA); half a unit at the end of a row of turning voxels (section 9CB); that a spin tied to the motion makes the electron's wave on the matched surface, put in there by hand (section 9AQ).

*Not found by me:* that a go-and-return pair under the twist rule is such a chain, and what in the pair's hardware decides it.

## 5. Expected by head before this note was fixed

- **Two hands: they add inside a line and cancel at its end.** A piece inside can turn over by the right hand or by the left. The two outcomes differ by one full twist on each side of the piece, two in all, so they count alike and add. The last piece has only one side. There the two outcomes differ by one full twist, and they cancel. So nothing can reverse the current that turns round at the very end. It runs one way or the other: two states, which running time backward exchanges. That would be spin up and spin down.
- **Two conditions, and they do not mix (Q423).** The four terms fall into two pairs that do not see each other: the first with the third, the second with the fourth. Each pair is the textbook chain that changes its state where the two strengths are equal. So the minus should be there wherever turning over is stronger than the crossing's cost, $G>J$, and a cut costs more than reversing in place gains, $K>h$. In hardware words: *the strip has to be limp, and its two wires have to be whole.* In the two mixed corners something freezes along the whole line, to $(1-0.81)^{1/8}\,(1-1/1.21)^{1/8}=0.65$ of its full size.
- **A charge does not do it (Q424).** Then running time backward leaves the strip as it is, and twice counts plus.
- **How limp (Q425).** Let a piece take any angle φ about the line, with inertia $I$, a joint that costs $J\,(1-\cos\Delta\varphi)$ and a preference $\frac12D\,(1-\cos2\varphi)$ for lying flat. Its turning unit is $U=\hbar^2/I$. Inner pieces turn in whole units; by the rule an end piece turns in odd halves. With no preference this is the known row, which stops settling into one free state at $J=0.926\,U$ by the published figure. That is where the root of stiffness times inertia is $0.96\,\hbar$. Beyond it twist waves run along the whole line, or its side freezes, and the minus is lost with it. With a preference of one turning unit I can only guess, near $0.5\,\hbar$.
- **Four states, then two.** An end turns about the surface's normal by half a unit either way, and it has two senses. That makes four states. A current that runs round carries turning of its own, so one way of turning goes with one sense, and two states are left at the bottom.
- **Tied (Q426).** When the end hops, turning over by the right hand need not be as strong as by the left. By time backward the difference is opposite for a hop and for the hop back. That is a term of first order in the wavenumber which exchanges the two states: the tie.
- **Walking (Q427).** Let one wire stay put while the other steps over it. That moves the end sideways by the strip's width and turns the strip over. If the stepping wire passes on the gap side, a step to the right turns it by the right hand and a step to the left by the left hand. If it passes on the voxel side it is the other way about. So the two sides work against each other, and *if they are alike there is no tie on a flat patch*. If they count opposite, they add. On the matched surface trading voxels for gaps turns every level into its opposite, which is the second case.
- **Light (Q428).** A turn of the letters $X$ and $Y$ into each other takes one rule into the other wherever a line has no end. So closed lines cannot tell. Where a line ends the plain rule gains, because there the two hands add as well.
- **Which could hardly fail:** Q422, Q423, Q426 and Q428 follow from the reasoning above; they test whether it is sound. Q424 and Q425 could go either way in their numbers. Q427 tests a factor that I worked out once.
- **Not tested here:** exclusion and the full turn. By head they are untouched, since the currents only give the strip's edges names, and the rule is the same.

## 6. The lines, fixed before any is worked by script

- Q422: "two wires, one count: for each of 100 closed lines drawn at random on the calculated four-port surface, the go wire and the return wire of the strip lying flat are linked exactly as often as the strip has full twists by the count of section 9CA; and with the line cut into eight pieces, a sense drawn at random for each and a crossing wherever it changes, turning over any inner piece by the right hand or by the left leaves the links as they were, while turning over the last piece before an end by the right hand and by the left gives strips whose links differ by one"
- Q423: "four corners: with the same four strengths all along an endless line, running time backward twice counts minus at an end at J = 0.9 G and h = 0.9 K; at J = 1.1 G and h = 0.9 K the sense is frozen along the whole line, and at J = 0.9 G and h = 1.1 K the hand of its crossings, each at 0.65 of its full size to within 0.05; and at J = 1.1 G and h = 1.1 K it counts plus"
- Q424: "nothing small: at J = h = 0 and G = K, an addition between neighboring pieces that is drawn at random, reads the same when time runs backward and is a quarter as large as G leaves the minus in place in 20 draws of 20, and leaves an open line of eight pieces with four lowest levels, two for each end, within a hundredth of the gap above them; if a charge and not a current tells the edges apart, such additions leave a plus in 20 draws of 20, and in at least 18 of them the four levels are further apart than that"
- Q425: "how limp: a strip that can take any angle about its line and has no preferred side keeps the minus where the root of a joint's stiffness times a piece's inertia is 0.8 of Planck's constant over two pi and has lost it at 1.1; if standing on edge costs one turning unit of a piece more than lying flat, it keeps the minus at 0.4 and has lost it at 0.7"
- Q426: "tied or not: on a flat patch, with hops and inner terms drawn at random, alike in six directions and reading the same when time runs backward, an end's two lowest states are joined by a hop of first order in the wavenumber in each of 200 draws if currents tell the edges apart and the strip can turn over, and in none if it cannot turn over or if charges tell the edges apart; and when the likeness of the six directions is spoiled the two lowest levels stay equal to 1e-9 in each of 200 draws if currents tell the edges apart, and in none if charges do"
- Q427: "walking: if an end moves sideways by one wire stepping over the other, with strength a when it passes on the gap side and b when it passes on the voxel side, its long waves have levels of plus and minus a - b times the strip's width times the wavenumber, to 1 per cent in 100 random directions on a flat patch and for 20 random pairs of a and b, with a state that turns once round as the direction of motion does; and at a = b no such term"
- Q428: "light does not notice: closed two-wire lines of 3, 4 and 5 pieces, with all four strengths drawn at random at every place, have the same levels under the rule and without it, to 1e-9 in 20 draws of each length, while open lines of the same lengths have a lower lowest level without it in every draw"

**What each outcome would show.** Q422 failing: I misread the rule for two wires. Q423 failing: the two conditions of section 5 are not the right ones. Q424 failing in its first half: ordinary unevenness would part the two states, and they could not be an electron's spin. Failing in its second half: a current would be no better than a charge. Q425 failing tells how limp the strip really has to be. Q426 or Q427 failing: the minus alone does not bring the tie. Q428 failing: light would notice, and the rule would have a price.

**What it cannot show.** Why a line should carry currents at all, and how large they are. Why a full twist counts minus. Whether the surface lets one wire pass over the other, and what keeps the wires whole. The electron's weight, one light electron, the half-full sea. Particles without charge.

## 7. Sources

From the branch:

- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:35: "Thicken a line within the surface and it is a ribbon."
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:69: "It is a second yes or no: whether running time backward twice counts minus for an end."
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:104: "One sign serves for both only if a line is nothing but a strip"
- `research/2026-12-24_a-row-of-touching-voxels-that-turn-in-whole-units-has-half-a-unit-at-its-end-because-each-shares-its-unit-with-two-neighbors-and-voxels-that-roll-tie-it-to-motion-but-exclusion-does-not-come-with-it_result.md`:151: "Running time backward swaps the two edges. That is the strip turned over, half a twist."
- `research/2026-12-24_a-row-of-touching-voxels-that-turn-in-whole-units-has-half-a-unit-at-its-end-because-each-shares-its-unit-with-two-neighbors-and-voxels-that-roll-tie-it-to-motion-but-exclusion-does-not-come-with-it_result.md`:153: "a strip that lies flat on the surface cannot turn over without leaving it."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:888: "What ties an electron's spin to its motion?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:1461: "Anything common mode vs differential mode we could apply here?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2811: "Trading voxels for gaps turns every level into its opposite"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:842: "May a voxel's surface have a thickness, so that a wave can sit at a depth in it?"

Looked up on 2026-12-24 (as summarized to me, not the full papers):

- The cluster chain has a pair of states at its end protected by time running backward: Verresen, Moessner and Pollmann, <https://arxiv.org/abs/1707.05787>
- Lines of flux that carry such a chain, "the string endpoints are Kramers' doublets": Ben-Zion, Das and McGreevy, <https://arxiv.org/abs/1511.01539>
- Media with free light and time running either way: Wang and Senthil, <https://arxiv.org/abs/1505.03520>
- The row of rotors: the ratio 2.16 of on-site cost to filling times hop, at which the free state ends, taken here to $J=2U/2.16$: Danshita and Polkovnikov, <https://arxiv.org/abs/1110.4308>

*Standard, from memory:* the chain of two-state parts with a coupling and a cross-field, which changes its state where the two are equal, and the size $(1-r^2)^{1/8}$ of what freezes.
