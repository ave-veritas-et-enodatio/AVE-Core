# S1: sections-momentum-note.md, blocks A to D and G
Programs here: net.py, misc.py, small.py (with .out). Papers read through a summarizer.

**Falls**
1. **A1, "That's shown ... for free waves".** Free waves lose nothing, their sine count is kept at every part. What's shown is that no local amount shifts things by one part. That isn't the same as losing momentum in meetings: finite spin chains (XXZ, XYZ) have a kept local amount. Block B keeps the two meanings apart, A1 mixes them.
2. **A1, "none of them carries light and matter as we know them".** The fifth way is smooth space with names, which does.
3. **D, "nothing one does in the middle changes [charge], except making pairs".** A pair doesn't change it either. And the reason is wrong: charges with free states of their own could be made singly. The tie to the lines forbids it, not "charge shifts nothing". (That second fact only says the tie does no harm.)
4. **G, last point.** "In print they agree" and 1811.07786 stand in neither note. I found the paper only in mh/result.md, the sentence nowhere.

**Holds with a change**
5. **A3 against D.** A3: "wrong by twice". D: "by the whole momentum in one of the two cases". The two misses add up to at least 2p, so one is at least p. It's 2p only if the wall was right before. "Only if breaking costs energy" drops the exact tie, which is gravity's own way.
6. **A5, "nought only if".** Block F has a mix for every hole that gives nought. Say "by itself".
7. **B, free waves.** Needs "made of squares of swings". A free row of swinging parts is the very case where bullet 3 lets other shifters in. And it's the pieces of the momentum that must fade, not the links.
8. **B, finite states: "impossible".** The paper (sec. 1.2) has its own counterexample: ties fading as 1/r carry a chain of qubits over into the shift, and there the count "does indeed collapse". Mine: movers that keep apart, sawtooth count, exact shift after one unit. Half way through, what runs ahead from half a row doesn't fade with distance as the row grows. So the extra condition does the work and belongs in the bold words. Rolling up a grid holds, for pieces that fade fast.
9. **B, swinging parts.** Calling the general statement wrong is fair. But G1's example is a *gas of particles*, and there the states split box by box exactly, each box like one oscillator. "Smooth space with its waves" doesn't split: the tie between two halves of a row grows by 0.11 for each halving of the step, without end. The pieces reach into the next boxes. Boxes hold their places only as names. "None whose pieces are bounded" needs "the same recipe throughout": G1's binary digits shift with bounded pieces that change.
10. **B, second meaning.** The beat has two of the three conditions itself (turn alone, one sort). So it doesn't show that all are needed. It shows the first is never met on rows that keep energy, so Proof 2 decides nothing there.
11. **Row 1.** Right: total kept (1e-14 against 1e3), flow found, its far part falls 1e-1, 3e-4, 1e-7 at 10, 40, 120 parts. So it's near-local with tails, not "that part and a few near it". Four parts is for meetings of four waves.
12. **Row 2.** Toda holds, total and flow (4e-13 beyond three parts). "Nobody has it" should be "we know of none".
13. **Row 4.** Holds in my own build: 200 random states, any region, energy and momentum exact to 1e-16. Three beats sqrt(sum sin^2) each way, no fading. 1,500 even states, fields up to 10 and more: no growth (2e-8 is rounding). A third kept sum stops a runaway (finite grid). But it's Born and Infeld's light, whose waves meet, not ours, and the light's own momentum follows the stored one only nearly. As an example for "parts hold their places" it's fair. So is any net of masses and springs, in the same sense.
14. **C, weight.** Formula right. "Inertia drops out" hides that the solid's weight bends space: with shear waves no faster than light it weighs at least stiffness/c^2 (22 GPa: 2.4e-7 kg/m^3), which something has to cancel. "Melted": holds.

**D's three steps** hold if every state of the middle parts is allowed. The turn is a fixed push, a legal move: 141 of 300 parts touched, momentum +1.407 to -1.407, energy the same. If the wall reading is defined on allowed states only, the turned state isn't one and the argument stops. Then the readings in the middle aren't free, which is the exact tie.

**Holds:** lattice gas (2 to 14 km, for light of 20 MeV), powers of M6, 1.33 (4.7 parts, two equal waves along a row), 1.5e-4, 1.8e8 and 3.7e9 Pa s.

**Missed**
- One line: for spin-1/2 chains with mirror-even neighbor ties, all but the known solvable ones are proved to have no kept local amount beyond the trivial (2411.02162). The second meaning isn't as open as B sounds.
- "Five answers" (M2) and "five ways" (M1) are different lists.
- Left standing, against B: heading of M1, map points 1 and 2, row E1.
- M6's column "Links reach": in meet.py the amount reaches further, the beat stays nearest-neighbor.
