# Volume 9's nodes and bonds, read as foam

2026-12-25. Answers Grant's question typed at 18:36Z: "look at the vol 9 analysis of the vacuum medium. the nodes vs. bonds view. What are those under our new lens, and does any of the work from vol 9 help us here".

Volume 9 was only read, at AVE-Core main `f16a83ea327b`. Nothing in the repo was edited or run. The checks are my own small scripts (linear algebra, no time stepping) and nobody else has checked them. Foam, the sponge and one potential per voxel are Grant's leans, not rulings.

Line references are to `manuscript/vol_9_vacuum_datasheet/chapters/` unless a folder is given.

## 1. What each word becomes

This uses Grant's words of 18:56Z, "each voxel is a material at the same potential". Then no field is inside a voxel, and field lines cross the walls.

| Part of the foam | Volume 9's word | Its job | Where it acts |
|---|---|---|---|
| Voxel, about 14 walls | node (`01`:41, `03_pin`:45, `05`:19) | sits at one potential; a field line can end here, which is charge | one voxel |
| Wall, 2 voxels | bond (`01`:42, `03a`:218) | the capacitor, area over gap; the line crosses it | joint |
| Seam, 3 voxels, 3 walls | none | the coil: the voltages of its three walls add to the change of the flux along it | ring |
| Corner, 4 voxels, 4 seams | the four-way joint, 4 = 1 + 3 (`03_pin`:74, :98) | flux in equals flux out; four potentials make one shared level and three differences, the field along x, y and z | four voxels |

- Volume 9 puts the same coil and capacitor on the node (`01`:41, `05`:19) and on the bond (`05`:26), then says on the bond only, "no double-booked C" (`03a`:220). The corpus's own check of 2026-06-05 calls this an unreconciled split (`research/2026-06-05_trampoline-metaphor-audit-result.md`, section 2). In foam each part moves one step: the capacitor from the voxel to the wall, the coil from the wall to the seam.
- **The other way round fits light just as well:** lines along the seams, ends at the corners. The rates agree to 1 part in 1e15. Foam science uses "node" that way: "Four channels join in the region between four touching bubbles, which we call a node" ([Koehler, Hilgenfeldt, Stone 1999](https://www.princeton.edu/~stonelab/Publications/pdfs/From%20Howard/foams/KoehlerHilgenfeldtStonePRL99.pdf)). Light can't tell the two apart. Only where a line can end can, and one potential per voxel picks the voxel.

## 2. Why the seam matters

Long waves counted in four or five directions each:

| Parts | Long waves | Tried on |
|---|---|---|
| Capacitor at each node, coil in each bond | 1, like sound | Kelvin's foam, Weaire and Phelan's, an uneven one, and the two sponges below; also Volume 9's bare nets |
| Volume 9's bond at its word: matched lines, joints that store nothing | 1, at 0.577 of the line's own speed on even nets | both bare nets, Kelvin's frame, an uneven frame |
| An arrow at each node, springs on the bonds (a solid) | 3 | both bare nets |
| Capacitor on each wall, coil round each seam | 2 at one speed, light | the same five foams; on the bare nets with a coil round each ring |

The third wave of the solid is the pressure wave, which the books withdrew on 2026-08-11 (`02`:105, `03a`:235).

## 3. What helps

1. **The three-port net (srs) is half of a sponge.** Volume 9 takes one hand of it only, "right-handed" (`11`:21). With its mirror image beside it, and every node swelled until the voxels fill space, each voxel has 17 walls: 3 to its own net (55 per cent of its skin) and 14 to the other net (45). The walls between the nets join into one sheet that runs on in all three directions. Two of the three walls at every seam belong to it, so it never ends and never forks. It lies within 0.07 of a bond of the smooth gyroid and has as many holes. That the gyroid's two sides are threaded by a left- and a right-handed srs net is known ([EPINET](https://epinet.anu.edu.au/page/epinet2_mathematics_g_surface), [Schoen](https://www.schoengeometry.com/e-tpms.html)). So plus and minus differ in hand by geometry, and cost the same because one is the mirror image of the other.
2. **The four-port net (diamond) gives the other classic sponge**, the checkerboard Grant heard of at 19:00Z. Four big walls a voxel (83 per cent of its skin) face opposite voxels, twelve small ones face voxels of the same sign. The sheet between is Schwarz's D surface. Its two sides are alike and have no hand.
3. **The bond as a part with its own capacitor.** Sized by area over gap, light runs at one speed in every direction to 1 part in a million, in two uneven foams of 40 and 80 voxels. With all parts alike the speed varies by 11 and 9 per cent, and light's two waves part by up to 3.5. Volume 9's eps0 times the bond length is the case where the area is the gap squared.
4. **A snapped bond leaves a pair** on its two nodes (`02`:79, `08`:77, `08`:85). One line through one wall leaves minus on one voxel and plus on the next, which fits "the end of a field line".
5. **One-way circulation needs three ports** (`10`:235), and three walls meet at every seam. A field that turns round a seam drives the three walls with phases equal to the angles between them (109.47, 125.26, 125.26 degrees on flat Kelvin voxels; 146.0, 130.4, 83.6 at an uneven seam). In a settled foam those are 120, so it is three-phase. The two orders are light's two hands. This holds for what turns, such as circular light. Nothing here says a quark's thirds are of this kind.
6. **The scope column** (per bond, per node, per cell, collective) is an early form of Grant's local and bulk buckets, though Volume 9 tags the same parts both ways.

## 4. What to leave behind

- **Contradicted by measurement:** the breakdown level of 43.65 kV a node, 1.13e17 V/m (`02`:34, `02`:36), by this autumn's x-ray laser test, for the curve the books use; and a top frequency of 7.76e20 rad/s, 511 keV (`05`:44, `05`:518), since photons up to 1.4 PeV are seen ([Nature 594, 33](https://www.nature.com/articles/s41586-021-03498-z)).
- **Withdrawn by the books:** the pressure wave and its port.
- **Not shown:** the electron as a winding on one bond (`08`:83; `03_pin`:147 and :148 say that no knot assembles and no lock is established).
- **No place in foam:** a packing share of 8 pi alpha, 18 per cent (`09`:55, `09`:192). Foam has no empty space.
- **Either net by itself as the foam's frame of seams.** A foam's walls average under six sides (5.14 for 14 walls). The shortest loops are six in diamond and ten in srs.

## 5. Catches with the wound sponge

- Three ports a voxel, not the four open ports we work with.
- Its ports join voxels of the same sign. "Opposite of its neighbors" holds across the other 14 walls. In the four-port sponge the ports join opposites.
- It is a fixed pattern, and gravity wants voxels that can flow.
- Volume 9 says there is no vacuum with both hands alike (`11`:21) and hangs the weak force's hand on that. This sponge has both hands in equal parts, so it drops that claim.
- Whether an electron cares about the hand of the two sides, and what sets the 12.7 depths, is open. "Test foam walls for a light electron" has it.

## 6. Energy ledger

- In: a light pulse. Stored while it passes: half in the walls, half round the seams (0.500000 each). Out: all of it. No gap, for weak light.
- Not paid for: the walls themselves. In a real foam they cost energy and big bubbles eat small ones. Nothing in Volume 9 holds voxels at one size.

## 7. Put in, or not shown

- Put in: exactly three voxels at a seam and four at a corner; area over gap (the coordinator's working assumption, not Grant's ruling), with the gap taken between the voxels' middles. If the potential is even right up to thin walls, the gap is the wall's own thickness. I did not test that.
- Classical waves only. Nothing here gives a voxel a definite state of its own, and nothing shows when voxels would lock together and mirror light. "Draw the vacuum's ideal circuit" has that.
- The uneven foams have flat walls (Voronoi cells of random points). They are not settled soap foams.
- Voxel or bulk: the sums at a voxel, wall, seam and corner are local rules, and they carry up. The number of waves and their speed are bulk results.
- No support for voxels: any net with these four parts carries light, and the gyroid is known geometry.

Scripts are in `scripts/`, with their output in `scripts/outputs.txt`: `foam_waves.py` (counts, waves), `foam_checks2.py` (lines, uneven foams, the two readings), `foam_checks3.py` (three-phase, sums, energy), `foam_checks4.py` and `foam_checks5.py` (the two sponges), `draw_voxel.py` and `draw_sponge.py` (pictures). They need numpy, scipy and matplotlib.
