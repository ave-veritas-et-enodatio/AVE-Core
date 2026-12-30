# Own search (18:20Z to 18:35Z), before any worker is back, author's note not opened
- sea.py: own table, gradient checked, turning a voxel over changes nothing (0 to rounding). All plus on Kelvin, one kind: -1.4949 p a voxel (54 voxels, 27 wave numbers).
- full.py: every pattern that repeats with the cube (2 voxels, 2^13): all plus lowest at r = .3, .85, 1.2 alike and .849 by area. (0-wrong-seam ones over it are sheets of walls turned over, a coarse-mesh effect.)
- anneal.py: 16 voxels 437 runs, 54 voxels 26 runs, two foams without order (48 voxels) 35 and 20 runs, all from random signs: the ends lie 2.1 to 11.9 p (whole box) over all plus; none lower.
- line.py: the cost goes with the number of wrong seams, .044 to .080 p each on Kelvin and alike without order, from a few to half of all wrong. By area without order from nought (tiny walls) up to .18.
- singles.py: 7,282 single walls turned over on 6 foams without order x 2 rules: none pays. Cheapest: tiny walls by area (nought to 1e-5).
- One wall over on Kelvin costs .30 to .44 p for ONE kind (4 to 6 seams), so 24 kinds 7 to 10 p.
- Proof by hand: shut never pays (norm convex in each sign); the pattern that is best for one kind is best for all (they share the signs).
