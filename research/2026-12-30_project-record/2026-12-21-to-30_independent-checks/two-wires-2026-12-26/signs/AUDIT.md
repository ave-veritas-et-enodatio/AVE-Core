# Audit "signs": can a net whose steps trade the two wires leave exactly one light electron?

Order kept: definitions and pg.md -> own code (own.py, t1..t18) -> own_verdict.md -> saved scripts/outputs -> second table with the notes' cut rule in own code (own2.py, u1..u11) -> pi.md -> ph.md 11 -> living 9PI.
Nothing outside this folder was written. No saved script was run; own code only. Prices and levels in steps (1 step taken as 452 J), wave numbers in 2 pi / cube edge.

## 1. Correction to my own first verdict
own_verdict.md item 4 says "only walls swap, line first, extra minus: one light electron at rest, also on foam without order (4.94 steps)". That is WITHDRAWN. I had let the pair step go
round the plus end's voxel only; such a rule treats plus and minus ends differently (the exchange of plus and minus was broken in my table: levels not symmetric about nought).
With a cut whose phase comes from all four ends (their two_ways; I re-coded it, own2.py) the exchange holds, the two ways are identical for walls only (|half sum| = 1 to 1e-15), so no weight can
bring the slope back. "All steps swap" in my first table used the ordinary cut, i.e. the same shortcut as their first look; its 1.36/1.32 steps are void for a swap net for the same reason.
What stands from the first verdict: plain swap, theorem on signs and mirror, zero LINES for like signs, equal weights give nought, crowd of levels without order.

## 2. What I found (own code, notes' definitions)
a) Walking 4.562, turned trade 3.392, cut without a turn 2.81 (partner first 0.745, line first 4.878, halves added): pg.md's numbers reproduced.
b) Plain swap: whirl kept, table = one-wire table with step sign +1 or -1. Rest: 0.335 (odd, price 3.54), 0.653 (even, price 0.52). WHOLE zone and all prices: 0.017 (odd, price 0.05) and 0.035 (even, price 0),
   never nought. A film run backwards maps one whirl to the other, winding of each Hermitian block is nought: whatever gets light comes twice. Theorem.
c) Whirl turned, table of symmetries (own search over signs): film twice = -1 in all; plus/minus exchange twice = +1 (like, all nets), -1 (extra minus, walls or seams), +1 (extra minus, every step). Same as signs.json.
   Parity of the two inner doublets at rest: like: the same (pair even). Extra minus: opposite (pair odd). Reason: the exchange commutes / anticommutes with the mirror.
d) Every step swaps: the two ways to make a pair cancel exactly (1e-13 on Kelvin, 2e-12 on 16-voxel foams). Reason by hand: corner equally far from both voxels -> the four pointers form a loop that
   halves the sphere -> half of 2 pi -> minus. Fails if corners are not equally far (power diagram with unequal weights).
e) Extra minus, every step, one way only: I reproduce their balances to the 4th digit and their "lightest at any other wave" (0.0626, 0.0613, 0.0842, 0.284, 0.0683 ...). At those prices there IS exactly one
   four-level straight light electron at rest and nothing else at nought: YES it exists on Kelvin. Speeds 0.618, 1.492, 0.303 reproduced.
   BUT it is never the first thing to get light as the price falls. Of 25 choices 22 have a higher price at which something lies at nought at rest/H/P/N (mostly eight levels). Of the 3 others: seams 1 pair 0.3:
   exact nought (1e-11) at wave (0.66,0.16,0.16), price 3.403 > 3.042; seams 5 pair 0.6: at 7.892 and 7.272 > 6.665; seams 5 pair 0.3: exact nought (1e-11) at 7.720, 8.057, 8.221 > 7.237. So in none of the 25.
f) Like signs: never light at rest, H, P, N. But the whole zone does have levels at nought, on closed LINES of waves, in windows of price: walls 1.85; seams 1.05, 2.25, 3.45; every step (seams 3, pair 0.6) 2.0, 3.5, 4.25.
   Four levels there. No single light electron, but "nothing light" is false as soon as "at rest" is dropped.
g) Extra minus, walls only or seams only: levels at nought at EVERY price tried from 0.25 to 3.45, on SURFACES of waves (2 of 8 and 1 of 8 random straight lines hit nought to 1e-6). No gap at all there.
h) Weights: line first / partner line first. In lowest order the weight is one over the cost of the half-made pair: line ends a, partner ends 1/(4a): 1/(4a^2) = 4,695 at a = 1/137. So a vacuum with 1/137 is on the
   "one way only" side by thousands to one. Equal weights belong to a = 1/2. (Estimate: unscreened field energies, same spacing, same strengths.)
i) Without order, 16 voxels, 2 seeds, every step swaps, one way, extra minus, seams 3-8, pair 0.6-2.5: no gap at any price between 0.5 and 7 (first three four-level groups typically 0.01/0.05/0.1). Same with like signs. So no single
   light electron can be picked out; nothing reopens. 32 voxels, 1 seed, seams 3, pair 0.6 and 2.5: the same (0.005/0.03/0.04 at every price 1 to 6). Contrast: 9PG's mix (walk AND trade, extra minus) keeps one: 0.024 against 0.373 at price 6.0 (16 voxels, seed 1; seeds 2 to 4 alike), 0.029 against 0.226 (32 voxels), 0.021 against 0.184 (48 voxels); gap reopens; on Kelvin it is the first thing to get light and sits at rest.
j) Filled sea, extra minus less like signs: +6.8/+2.2/+0.41/+0.056 hops a voxel at prices 2/5/10/20 (every step, seams 1 pair 1), positive in all nets at prices 5, 10, 20. So the vacuum's energy prefers LIKE signs; the extra minus does not come by itself.
k) Film twice = minus: with phases of half the solid angle and a trade alike in all directions, three swaps round a seam taken in the two senses cancel to 2e-16 of 1. So in the table this sign follows from the phase rule (pg.md says so too: "need not be put in");
   it is an extra input only if the trade is given another dynamics (lines and gyrators counted whole).

## 3. Reading of the scripts
- sw_slip, sw_twos, sw_alone, sw_signs, sw_onewhirl compute what they say. sw_twos looks only at rest, H, N, P. sw_alone looks at all waves (600 random, five descents), but only AT the price of a balance at rest.
- sw_onewhirl computes the whole zone and saves 0.0348 (price 0), 0.149 (price 3), 0.190 against 0.336 (price 3.5); the note gives only "at rest".
- sw_alone saves 19 of 25 choices with a four-level straight balance. "17" is what one gets with a cut-off "next level > 0.05 step" (12 at 0.1, 7 at 0.2). The cut-off is in neither script nor note.
- two_ways' docstring names the ways in the opposite order to jo_common.cuts. Harmless: for every-step nets the two are equal and opposite.

## 4. Faults
F1 medium. pi.md 1, 2, 7 and living 9PI: "Done right it is gone", table row "as a swap asks: none". True only if the two ways weigh alike, which the same note's section 5 says needs line and partner line equally stiff (a = 1/2). For unlike weights
   (1/137: about 4,700 to 1) the same net has a four-level straight electron at rest (seams 1 pair 1: price 1.355, speed 0.30). The 1.91-step number is void; the existence is not. Condition unstated in section 1, 2 and 7.
F2 medium. "One light electron alone at rest in 17 of 25": the cut-off (0.05 step = 23 J) is not stated; 19 have the balance, 7 have clear 0.2 step.
F3 medium. Not said that in none of the choices tested is this electron the first light thing as the price comes down. At the ledger's own choice (seams 3, pair 0.6) 1.32 steps is the LAST of four such balances (4.36, 4.06, 2.86, 1.32) and eight levels at rest pass nought already at 5.20.
F4 medium. Whole-zone behaviour of the part nets and of like signs is left out: surfaces/lines of zero levels. "all 189 light ones ... two electrons at once" counts one wave; N has 6 copies in the zone, P 2: twelve or four at once.
F5 medium. Ledger "770 J with steps strong enough for light's speed": the factor 5.1 = 2/0.39, 0.39 being the speed of the electron the note takes back. At that price the level at rest FALLS with the wave number (E^2-E0^2 = -0.014 k^2): it has no speed. No script gives it.
F6 low. "Nothing is light at rest ... 0.33": the lightest is elsewhere (0.19 at the same price, 0.035 and 0.017 at price near nought) and was in the saved file.
F7 low. "What a swapped net has instead is two kinds of electron": the same note finds none light on Kelvin. Two kinds of ends, both heavy.
F8 medium. "Two signs have to be put in by hand": the film's minus follows from the half-solid-angle rule of the notes' own table (k above). By hand only for a trade that does not have that phase.
F9 low. "Open without order": my 16-voxel boxes show no gap at any price with either sign, so no single electron can be told apart. "Open" is kind.

## 5. What the no-go does not cover
1. Walls that pass a line partly straight and partly traded-and-turned (9PG's mix) with the extra minus: one light electron, first to come down, at rest, alone, and it stays without order in boxes of 16, 32 and 48 voxels. Not a "swap at every step", but still hardware. Same two inputs, one of them (extra minus) by hand.
2. A wall that is a mirror (space turned over on passing: q kept, m turned, wires swapped). It is not lossless in the note's step 2 sense (it turns the sign of q m'-q'm) but the handedness turns with it. No gyrator. The turned trade's phase is exactly that of a mirror acting on a half unit. For a particle
   whose pair is odd, a mirror gives plus and minus opposite signs, so the extra minus would be natural there - but the odd pair is then assumed, not explained.
3. Nets with a hand (srs, gyroid-like, single random samples): the argument "like signs give no winding" needs a net without a hand. Not worked by anyone.
4. Foams whose corners are not equally far from their voxels: the exact cancelling at equal weights goes.

## 6. Verified directly / inferred / not checked
Directly (own code): 2a-2g, 2i-2k and the saved numbers named there. Inferred: 2h (field-energy estimate), surfaces from few test lines, mirror reading.
Not checked: sw_corner (up and down part), sw_maps, the 744 maps, helium sentence, winding numbers in the one-way every-step net (my sums did not settle: 1.6/2.1 at 1.5 steps), 48-60 voxels for the every-step net, the 90 and 815 counts (read from the saved files, N multiplicity by hand).
