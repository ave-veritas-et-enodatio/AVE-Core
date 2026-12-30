# Own verdict, written from the test note alone (before the saved scripts and the result note were opened)

Translation. Diamond net, 4 orbitals a site (2 patterns x half unit), half filling, h = M tau_z + sum_j [-tau_z + i s tau_x c_j.sigma].
plain = hard-core bosons with these hops (a sign-frustrated model); both rules = four-orbital fermions times static Z2 signs on the contacts
(the turning seats are a Clifford algebra of the four ports: R(c_k)^+ R(c_j) is traceless as c_j.c_k=-1/3). turn = bosons on a voxel, fermions between; own = the reverse.
Fermions endless net, M=4 s=1.5: -10.09072 a voxel. No other pattern of static signs lies lower (random patterns -10.04, one flipped contact costs 0.37): the fermion state is compared at its best; extra states of the seats are only sign labels.

Energies of the plain vacuum, M=4 s=1.5 (z / p = direction for up and down)
- linked sums 1..5 contacts, 5+ring: z -10.2275 -9.8332 -9.9393 -9.9062 -9.9137 -9.9093; p -10.2739 -9.8351 -9.9750 -9.9200 -9.9409 -9.9353. fermions -10.176 -10.0087 -10.0456 -10.0359 -10.0389 -10.1061 (net -10.0907).
- closed 4: phase mean -9.958 / -9.952, other shape -9.985; closed 6: -9.92 to -9.96; closed 8 (cube): z special phase -9.9140, eight sign choices averaged -9.9119; p special phase -9.9367.
- so plain = -9.935 +- 0.02 (p), and it lies 0.155 above, all ways within 0.10 to 0.20.
Strict bounds: floor (star) -10.95; ceiling (product of closed rings of six) -9.05. Nothing strict decides the sign.
Order: product states with cells up to 128 voxels, any complex spin texture: -8.200 (s=1.5), -8.98 (s=2). Tile of 4 in a mean field: growth 0.974 at s=1.5, 1.004 at 1.75; tile of 6 (closed ring): 0.873 at 1.5, 1.117 at 2. Larger tile = less order. Best tree states (D to 8): -9.884, order 0; ordered start decays or stays above (D=5: -9.830 without order, -9.774 random start). s=2 (D=5): -10.888 without order against -10.610 with. Gap on 8 voxels for one more charge 3.00 (free 3.00). No sign of a superfluid or other order at s=1.5 that would gain 0.15 a voxel.

| Line | Verdict | numbers |
|---|---|---|
| Q471 | holds | 5+ring: 0.197 (z), 0.171 (p, lower one); against the exact fermion level 0.155. Could have failed |
| Q472 | holds as a sum | 4 contacts, lower direction: 0.0216, about 0.07, 0.116, 0.184 at s=0.5,1,1.5,2. At s=2 the sums swing 0.30/0.02/0.21 (p), so the last is weak; closed 8 at s=2 gives 0.26 |
| Q473 | holds | 0.173 (M=3.5), 0.116 (4), 0.084 (4.5), 0.063 (5). closed 8 at M=3.5: 0.25 |
| Q474 | the line about the sum fails or is meaningless: the sum swings 1.08, -0.05, 1.15 (4 contacts), 5+ring pending. The physical statement does hold: closed 4 0.33 to 0.41, closed 6 0.46 above both rules |
| Q475 | likely holds in range: 4 contacts 0.0255; closed 4 0.032. to second order it is exactly 0 on the net (own pair calculation: turn = both rules to 1e-5) |
| Q476 | fails at s=0.5: turn 0.0255 above both, plain 0.0222, so turn alone lies above plain, not below (closed 4: 0.0324 vs 0.0318, a tie). First half (s=1.5) holds: 1.15, 1.11 against 0.12 |
| Q477 | holds: star rises from -44.092 to -43.69 at 60 degrees (+0.40), ends -44.184; block falls all the way (own runs) |
| Q478 | fails: star cost 0.120 (z), 0.179 (p) < 0.2; block: one voxel GAINS 0.94 (z; -37.573 to -38.516), 1.12 (p) |

Important: the closed block of four is a poor witness. Its plain level -37.573 is at zero boundary phase; plain charges at the best sign of its closed ways reach -42.332, exactly the level of the block with both rules (-42.332). So the whole 4.76 of the block, its downhill slope and the gain of a first voxel there come from the turning voxels being free to choose signs around short closed ways, which gives nothing per voxel in the endless net.
