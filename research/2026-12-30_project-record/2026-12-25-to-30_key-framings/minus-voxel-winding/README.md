# What winds the minus voxels as mirror images, worked again (test 2b of the plan)

For the uneven ports thread's result told on December 26 at 23:46 Pacific (branch commit 49c6ca9, section 9VB, question 311), framing 82 of the framings doc.
Own script of the thread "Document the key vacuum framings" (Claude), not copied from the authors. No person has read it. A second look at the main numbers and no check of the whole.

- `winding_numbers.py` tries the mirror rule on 2,000 random pairs, winds plus and minus voxels alike and opposite on the cubic and the plain four-port net (80 settings each), and lets 16 voxels of Kelvin's foam settle from chance starts (32 runs). 46 seconds: `python3 -I winding_numbers.py` (needs numpy and scipy).
- `winding_numbers_out.txt` is what it printed.

**Put in:** Planck's constant, light's speed, a beat of 903 J at a voxel 3.5e-29 m wide (the widest that light allows, not measured), the same half turn of a wave at every wall, voxels that are round inside.

What held

- Two halves that meet at one wall lie lowest as mirror images with plus and minus traded: no exception in 2,000.
- Wound opposite ways lies lower in 80 of 80 settings on the cubic net, by 0.045 to 668 J a voxel, and in 74 of 80 on the plain four-port net (80 J the wrong way at worst).
- With the first test's voxels, which reach past the wall into the next one, it is the other way round in all 160. So the old figures (0.044 to 83 J to be paid) are explained and gone.
- In Kelvin's foam all 32 runs ended with every voxel wound, minus against plus, all the same way round, 41 to 2,750 J a voxel lower than unwound.

Not worked here: foams without order, walls and ports that may choose for themselves, the speeds of the unseen twin (the thread says it stays).

**Energy, at the widest voxel.** In: nothing. Stored: nothing extra, the vacuum's filled levels lie lower. Out: up to 670 J a voxel while it winds, and nothing found takes that up. So a new voxel has to come in wound already: wound up afterwards, growing space would give off 3.3e146 to 7.3e149 W, and dark energy takes some 4e52 W. One wound wrong costs 0.05 J or more, 2e19 times what 2.7 K can pay.
