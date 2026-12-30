# L3, my own sum, written before any script of the study was opened (16:47 UTC). Read by then: result.md, questions.md, the five papers.

Own tools (this folder): shape.py (the solid from Figure 3 of 2609.19214), net.py (unit cubes, one link per wall, one alike coil per seam; the hand from
one steady field per axis, checked against direct levels on a small threefold box: 0.0042271 against 0.0042269), t3.py, t4.py, burst.py.

1. Shape. My rebuild gives 2,388 neighbor poses, 44 legal, none mirrored; colors only: 611 legal, 310 mirrored. Same as print. The solid has no
   mirror symmetry of its own, the bare seven-cube outline has three mirrors. So the SHAPE is handed, and only through its keys.
2. New to me: one of the three mirrors (swap x and y) takes the solid exactly to itself WITH EVERY BUMP TURNED INTO A DENT of the same size, all 192
   features. And the rule of eight children goes into itself under that mirror. So the filling seen in a mirror is the same filling with bumps and dents
   exchanged. The hand sits only in WHICH SIDE has the bump.
3. So: outline only gives none EXACTLY, by symmetry (mine: 1e-20). And links that feel the keys strongly, but as a wall's own size or roughness, equal
   from both sides, also give none exactly (mine: 1e-20, also for "two sizes of key", links 2 against 0.7). Only a law that tells a contact from
   its mirror contact (bump into this part, or into that one) gives a hand.
4. Size when each pair of panels gets a strength drawn between a half and two: 30 draws, half-spread 1.3e-4 to 7e-4 or 1e-3, extremes 1.4e-5 to 3.2e-3.
   Settles with the box (8, 16, 32, 64 cubes) in two of three draws; one is still falling at 2.7e-5.
5. Fading. If the outline is also felt (links inside a part 1.5): in step with the keys (power 1). If nothing but the keys is felt: as the square
   (power 2), and as the cube (power 3) when a contact and its mirror contact differ oppositely. "In step" is a condition, not a law.
6. Bursts. Phase between the hands = hand x width x k0^2 x c times the integral of (1+z)/H. Hand times width at most 2.8e-50 m (1301.5367, burst 100826A,
   its redshift from a spectral rule), 5.6e-50 m (1303.4186 as printed, reduced Planck mass), own rework of 061122 at 33 percent: 1.9e-50 m at redshift
   0.57, 0.8e-50 m at 1.33, with a falling spectrum. For a hand of 3e-4 to 7e-4: width at most 4e-47 to 9e-47 m, some 10^12 times below a Planck length.
   At 1e-31 m the hand may keep a share of 4e-16 to 9e-16, not 2e-15.
7. No dodge by an unlucky starting angle here: two round waves turn every straight one alike, so one burst is enough (unlike L1's straight waves).
