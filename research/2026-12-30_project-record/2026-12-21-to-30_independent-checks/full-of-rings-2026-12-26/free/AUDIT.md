# Independent check of section 9PL ("a vacuum full of rings lets the electron run free, and the rings pay for its row")

Order kept: QUESTION.md, own work, own_verdict.md (09:28), then test note, scripts and outputs, then the result note. One slip in the order: the result note was
opened in the same step as the later scripts and outputs, not strictly after them. The own verdict was on file by then and was not changed.

## What I ran (own/, all from scratch)
| file | what |
|---|---|
| nets.py | Kelvin's foam from the body-centered points; three foams of 16 without order through te_common |
| qmc.cpp | sampling at rest (continuous imaginary time) of e(lit) - K(ring move); costs and holds wall by wall, seam by seam; ends by a held row |
| check_ed.py | the sampler against the full table of one corner (4 voxels): agrees within its error, two settings |
| rings.py, quick33.py, loops.cpp | rings of 3 to 7 units with the foam's own twists, long row, contact J(x+g x^2) |
| patterns.py | full tables of pieces with 4 lit walls at a voxel (octahedron round a square wall) |
| dense.cpp, dense2/3 | whole foam of 128 voxels, any even pattern of lit walls, one arrow of one unit a voxel (a product state: certain upper bound) |
| storing.py, storing2.py | contacts that only store (price for relative turning speed) |
| endspair3.py, fock.py | the ends' own pairs, and all fillings of one wall and of a ring of three in full |
| fill.py | how a wrong ring spreads if the pairs on the fourth strand are weak (classical field at its least, 128 voxels) |

Own mistakes: (1) a sparse-table bug gave rings below the floor -2/3 at g=1/3. Found by the floor, fixed. (2) In own_verdict.md the ends' own hold is 1.5 J: third order at the bare price, too
crude at the price where the electron is light. The full sum gives 5 to 7.6 J. (3) At first the sampler at beta=16 gave the liquid too high: it lets closed surfaces fail at small cost. Liquid runs were
redone at beta 40 to 48, and on the dark side the missing closed-corner term -4K^4/e^3 a voxel was added by hand (it moves the change from 0.251 to 0.254).

## (a) The change: holds
- e=1 on all walls: branches cross at K = 0.254 +- 0.002; the note's two sums give 0.2558. Fourth order from both sides (own: dark -6.444K^4, liquid -4.77e-4/K^3): 0.2556.
- It is a jump: lit share 0.043 to 0.265. Each side lives on beyond the change (dark to about 0.30, liquid down to about 0.245). The note does not say that it is a jump.
- Two held ends, 0 to 4 steps apart, 128 voxels: 0.91 e a step at K=0.15, 0.74 at 0.24, and 0.00 +- 0.06 at 0.26, 0.27, 0.30. The leash goes at once.
- With the note's own costs and holds the sampled change lies at 17.1 (note 17.7) and 13.1 (note 13.7) times. Could have failed: squares cost twice as much as six-sided walls, there the sums are weaker.

## (b) Strength: arithmetic holds, a condition is missing
- Own derivation: K = 3.5 (s/T)/g^2 = 18.3 hops, line (g^2/2)(15/8)(h/A) = 1.63 and 4.90 hops. Same as the note.
- The margin goes as (1/strong push)^2. Changes of label, halves, mean wall, foam without order (the change then comes at 0.75 of the common factor against 1.06 on Kelvin, bare lines) leave it between about 13 and 40.
- **The filling is not in the note.** Lines of four strands come in many kinds. That only odd or even counts comes from pairs of ends in step on the fourth strand (9CM). The table with two states a wall and a hold
  sitting on one seam needs those pairs to hold each wall's phase about as firmly as the ring current itself. Own field sum: a wrong ring that costs 36.5 hops if pairs hold with 100 hops a wall costs, per ring of the start,
  25.7 at 10 hops, 11.6 at 3, 4.8 at 1 and 0.27 at 0.05 hop. (Box of 4 cubes, two strings 2 cubes apart, so at weak pairs the two spread into each other. The trend is safe, the last digits are not.
  "Hops a wall" is the strength with which pairs lock the phase across one wall. 9CM's pair strength is a voxel's. The two are not the same number.)
- 9CM itself allows pairs only at a twentieth of a hop at 1e-31 m, unless the vacuum was never hot. The upper end of "14 to 23 times" is taken at 1e-31 m, without a word on this.
- The electron would still have no leash with weak pairs (inferred, not sampled): at this weak push whole-number lines of one strand are in the state with a long-range 1/r^2 push and no leash; pairs only cut its reach.
  Lines of all four strands without any pairs do get a leash, at a length of the order 1e-20 m (one-loop estimate).

## (c) Who pays
Kelvin's foam, 3.5e-29 m, note's own sums, a voxel:
| counted from | dark vacuum | liquid |
|---|---|---|
| dark vacuum = 0 (the note) | 0 | -91,800 J (-83,200) |
| ring field energy K(1 - ring move), never below nought | +98,800 J | +7,060 J (+8,600) |
| a vacuum without such lines | not the same hardware | +7,060 J (+8,600) |
| bare lines, same rings | | 2,300 J lower than with halves |
- Physical: differences between states of one hardware: liquid against dark, row against no row (nought), halves against no halves (2,300 J, and only if the hardware can do both).
- Not physical by itself: "out 92,000 to 99,000 J". A coil's field energy is never negative; the ring current hands out nothing, it stores less than in a state in which no such vacuum could rest (at 14 to 18 times over the
  change the dark state is not even a resting point).
- In 9PJ the open bill, 903 J a voxel, was counted from a vacuum with nothing in it. From that zero every voxel of the liquid is 7,000 to 8,600 J up, electron or not. The note changes the zero between the two bills. It does say
  "counted from a dark vacuum" in section 8 and has the second reader's "only against a dark vacuum" in section 9; the title, "In short" and "No gap" do not.
- What is right: the row's length costs the electron nothing. That needs no payer.

## (d) Contacts alone
- Rows that do not cross, one unit a voxel: row -1.4038 (known -1.4015), triangle -1.4574, square ring -1.5000, 5: -1.4192, 6: -1.4362. Leash 0.0657 U = 59 J at J=2U/3. Same as the note.
- Hidden condition 1, *one unit a voxel*. A voxel has levels L(L+1). A square ring with two units a voxel pays from 0.600 U, with three from 0.571 U, so at J=2U/3 one unit is not the lowest state (two units: -0.33 U a voxel). Beyond
  J=U/2 a row has no floor at all. The least leash with this freedom is 0.30 U = 270 J (at J=U/2). 9PJ had found already that a crossing takes two units from 0.44 U on.
- Hidden condition 2, *rows do not cross*. If they may: 12 of 14 lit walls at each voxel give -4.667 J, not all 14 (-3.667). Pays from 0.214 U. Leash there 0.51 to 0.59 J a step, some 100 J at the least. So "no" stands, "31 to 59 J" does not.
- g=1/3: rings and rows alike, exact, only there (gap 0.0096 J at 0.30, 0.0016 J at 0.35). **But only where rows do not cross.** The note says that crossing rows "pay for it": it compared small pieces with 2/3 J *for each lit wall*.
  A unit's price is paid *for each voxel*. Octahedron, 4 lit walls a voxel, full table: -0.843 J a voxel. Six square walls lit: -1.0 J by hand (each wall -1/3, a product state). Best found -1.30 J. All below the row's -0.667.
  So long before J=1.5U, where a row pays, the vacuum is full of crossings. Whether a leash is left in that vacuum I could not decide (the search does not settle to better than 1 J). "No leash is left" is not shown.
- Contacts that store: energy 1/2 L M^-1 L > 0 always, so never free, by proof. But the row gets cheap: 903 J falls to 69 J at 5 times and 27 J at 15 times a voxel's own inertia. 9PJ's ledger line "won back: nothing, by contacts that store" is
  wrong for that contact.
- Plain contact, two runaway points: rows U/2 = 451 J, whole foam U/9.33 = 97 J. Above these, units grow without end if a voxel may take them.

## (e) The ends' own pairs: a factor of two
- rg_ends.py doubles what re_rule.Ends.exclusion returns, "an electron and a positron count twice". That function already returns both. Shown in full tables (fock.py): one wall, price 3: one kind of end -0.324555, electron and positron -0.649111,
  exclusion() -0.649111. Ring of three: -1.081841, -2.163682, -2.163682; same with a wrong sign.
- Own sum for electron and positron on Kelvin's foam at price 14: 5.98 J (six-sided) and 7.27 J (square), exactly half of the note's 11.96 and 14.54. By area half of 15.2 is 7.6.
- So the fixed line Q2118 ("under 8 J") holds, and the note's "Fails" is an error. The hold is a third to a half of what a leash of 59 J asks for, so "might just about free a row by themselves" goes.

## Directly verified / inferred / not checked
- Directly: (a), rings and rows, octahedron, factor of two, tipping numbers, the ledger's sums.
- Inferred: no leash with weak pairs; the SU(4) length; "no floor" (from a product state of large units, by hand); fill.py is classical.
- Not checked: Q2121 to Q2124, the half unit, published sources other than arXiv 2111.01139 (its abstract does not give the place of the change) and 1902.03908.
