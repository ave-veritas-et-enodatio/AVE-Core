# Written before any run at half filling (only the 1-, 2- and 3-charge spectra against brute force were seen, and the four saved levels in still.json)
Known from still.json: block of four, 0 / 1 / 3 / 4 turnless: 0, +1.92, +4.45, +5.49. Two turnless not known.
Expectation by head:
- Block of four: rises all the way; the two-turnless values (neighbors, opposite) between 1.9 and 4.5.
- Order counting for a large store: second-order terms do not see turning. The first terms that do (fourth order, two contacts of one voxel used crosswise) add up voxel by voxel
  where no two contacts join the same pair of voxels. So without rings the second turnless voxel should cost nearly what the first costs, and the pair may bind weakly or not at all.
  So "the second one lies lower" should NOT hold for room for four without rings; sign of (E2 - E1 - E1' + E0) open.
- Swap: cost goes with swap squared or higher; sign the same at 0.5, 1, 1.5, 2. Least sure at 2 (charges then run in step without turning).
- Room for one: on trees the turnless voxel should lie LOWER already as the first one (plain hops of hard-core charges on a tree are not frustrated).
- Closed blocks: with all sign patterns free the turnless voxels can use half turns through short rings; may lower their cost. Could change the size, hardly the sign.
