# S1. The rule (R1 to R5) and the tricks (T1 to T8)

From my own matrices (r1.py, r2.py, t.py): R1 is half wrong, R2 has a wrong number, T5 misreads one.

## Change these

**R1. HOLDS for two waves, FALLS for "alike in every direction".**
- *Too hard.* The rule sets values by shape. A grid with random spacings, valued by shape, gave me pace 1 in five directions, to about 1 part in 100,000. So it does come out of the rule. The draft's 7 % belongs to foams with parts off by some 50 %. Off by 10 %, mine strayed 0.7 %.
- *Is the curl put in?* Yes, by the words "a coil round each seam": such a coil feels the volts round its seam, Faraday's law. The windings only draw it. "Borrowed" already admits Maxwell, so this is one slip.
- *Can two-ended parts do it?* Not in three dimensions. Two-ended coils store nothing when each coil net sits at one voltage. That leaves one plain number per coil net, with no sideways. In 160 random nets, N coil nets gave N waves, or N minus 1 without a store to ground. Three interlaced nets even give two equal waves, but not sideways ones. Simulated metal networks show such waves (physics/0703053). Kron's abstract asks for ideal transformers in three dimensions.

Page: "A coil round a seam feels the volts round it: that is Faraday's law, and we put it in. From the wiring alone long light then has exactly two sideways waves and no push-pull wave. With values by shape, long waves also run alike in every direction."

*Missing from the draft:* the page never says its main nets need windings. Add: "An ideal one-to-one winding ties each coil to every wall round its seam: 12 a cube, 36 in one of our voxels."

**R2. HOLDS, but its number is wrong.** With 10 % to the four nearest coils alone (own henries reset so long light keeps its pace), the delay along a row falls to 0.061 %. The draft's 0.002 % also needs 1 % to the next four. Flat rings side by side couple with the opposite sign (3 to 10 %), and then 10 % raises the delay to 1.21 %.

Page: "We assume that neighboring coils do not feel each other. If they did by 10 %, the delay along a row would lie between 0.06 and 1.2 %, and corner to corner light could even run early."

**T5. HOLDS IF reworded.** 1.333 is a third swing, but it rings at one beat and does not travel, unlike the beads' wave. 0.482 is light's second swing, which gets through on a slant. The third there is 1.595.

Page, resonant: "light has a weight, and with it a third swing, push and pull, that stays in place". Hyperbolic: "along the row one swing passes and the other comes back whole; on a slant both can pass, and there is a third wave".

## Keep these

**T3. HOLDS**, but "ferrite" is loose, not false: gyrators are built from it.
Page: "One clock reads both ends here. A lean that is the same everywhere and for everything is only a choice of clocks."

**R3. HOLDS.** Page: "3.7 million J in one of our voxels: 0.80 million in light's two levels, 2.93 million in four fast levels that long light never touches."

**R4. HOLDS for four ports only.**
Page: "The four-port net is an exception: 12 small walls are left out, and the four big ones get 2.00 of a cube's farads where shape gives 1.50."

**T2. HOLDS, slightly too hard:** an equal turn at every beat is what the 0.277 degrees would be.
Page: "one ideal turn of the axes after every ten voxels, the same at every beat; sugar water turns light by the square of the beat."
A real hand can be built: tie each coil by 5 % to the eight seams crossing at right angles before and behind it, signed by hand. That gave two waves and no third, without a supply.

**T7. HOLDS IF softened.** Only the growth is typed in. The 0.909 follows from it.
Page: "light pays. On this sheet whoever turns the parts gets it. For real space known physics names nobody."

**T6. HOLDS, first half.** Page: "any net without loss that lets this wave run".

**T1. HOLDS IF.** "Only if in step" is too strict. Growth came only near light's pace: 1.8 to 3.7 bursts at 0.8 to 1.1 of it, about 1.0 at half, double or backward.
Page: "no wave grows, unless the pump runs along with light at nearly its pace."

**T4. HOLDS for noise.** Page: "the supply pays 0.40 of a burst and the resistors burn it. No sheet carries noise."

**R5. HOLDS.** Page: "nets whose walls stand square to the links".

## Petty, drop

R4's wiring half (the table lists it), T6's 0.05 %, T4's joules of a 1 V burst (the sheet is linear), and T8, unless as "for waves over 4 voxels".

**Not checked:** LTspice, Kron's full paper.
