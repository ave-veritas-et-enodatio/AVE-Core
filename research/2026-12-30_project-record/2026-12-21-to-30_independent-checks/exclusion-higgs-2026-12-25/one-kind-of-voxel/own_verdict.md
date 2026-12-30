# Own verdict, from the test note alone (written before opening scripts, outputs or the result note)

Own code: /home/user/audit4/run/onekind/own/*.py. Translation: a = four on-site fermion modes (tau, sigma) that commute between
sites, times a seat spin-1/2 operator G_c = rotation by 120 deg about port c, right if the count becomes odd, left if even.
Because c.c' = -1/3, N(c)^dag N(c') is anti-Hermitian for c != c', so G_1..G_4 are four anticommuting square-one matrices:
exactly the Kitaev/Ryu/Levin type Z2 gauge construction on diamond. Then f = a x gauge; H = free two-orbital spin-1/2
fermions in a static Z2 link field, with the constraint (product of all links) = (-1)^N on a closed net.

| Line | own verdict | numbers | could it have failed? |
|---|---|---|---|
| Q462 | holds | both index-2 closed blocks: 32 flux classes, 16 for odd N, the other 16 for even N; one charge 256 levels to 3e-14, two charges 1920 levels to 2e-13; eight charges -42.332021 = lowest even class | algebra; only an error could make it fail. NB lowest class is not the rest class (rest -37.17) |
| Q463 | holds | star -44.18417 turning, -43.43024 not: 0.754. Block: -42.3320 against -36.8390: 1.373 a voxel | yes |
| Q464 | holds as far as run | 0: -43.4302, 20: -43.4880, 40: -43.6412, 60: -43.8392, 80: -44.0227, 100: -44.1445, 110: -44.1746, 115: -44.1818, 120: -44.18417 ; rest of scan running. By head overlap goes as 2q^2-1, q=(1+2cos phi)/3, zero of q at 120 | yes, but forced by the second-order sum |
| Q465 | likely holds; running | S=1: 30: -43.6980, 45: -43.8551; second-order optimum 55.9 deg | yes |
| Q466 | first two parts hold, the LAST PART FAILS as worded | rest lowest of 8 at all twelve (M,s); at M=4,s=1.5 next is +0.0550 a voxel (two kinds), +0.0798 (all four). Random patterns +0.048..0.057. One flipped contact costs 0.372 hop in the endless net (Green function, L=16; 0.389 on 128 voxels): outside the fixed 0.05-0.3 window | yes |
| Q467 | FAILS | at M=4 rest is lowest of the eight at s=2.5,3,4,6,10,40 (next +0.081,+0.088,+0.074,+0.043,+0.042,+0.526). Descents over free sign patterns on 2x2x2, 3x3x2, 3x3x3 cells find nothing lower in the endless net either. Not a proof | yes |
| Q468 | holds, with a definition that matters | M=3: two zero levels per string at kz=0, i.e. one each way; speed 1.687 hop d. Top speed from E^2-m^2 at M=3 is 1.633 (3.3 % off: passes); the bare 4s/3=2.0 is 16 % off (would fail); largest real group speed of the bulk wave is 1.586. M=5: nothing below 1.03, bulk 1.0 | yes |
| Q469 | holds | proof: H = tau_z(M-K1)+tau_x Q, so |E| >= 4-|g0(k)| for EVERY s: one touching at Gamma, four levels, for all s, no script needed. Partners at Gamma +-8, L +-(..) , X all gapped: Wilson mechanism, mass is tuned (M=4), nothing protects it. Half-turn energy falls 2e3 to 1e4 fold from L=6 to 24 | first part no (theorem). Second part: no, any band insulator does it. It is zero Drude/superfluid weight of a free-fermion insulator, not light |
| Q470 | holds | threshold = largest singular value of the hop wave over all k; = 4, 2(1+s) (L point), 4s sqrt(2/3) (W point). Best product states match -2M-(Mc-M)^2/4Mc to 1e-6 (needs a 4x4x4 cell for s>=2). For 1.5<s<1.8 the by-hand formula is slightly too low (s=1.58: 5.2075 against 5.1603, 0.9 %). Mean rest rate 0.0298, 0.0267, 0.0563 c/d for s=1.25,1.5,2. At s=1.5 the stiffness vanishes in TWO of three directions (marginal point) | yes; but it is a mean-field estimate |

Floor for the net without turning (own): H = 1/2 sum over all voxels of a star with full hops, on-site terms h0+4 ho = 2h.
Lowest over all charge counts N=0..20 of the star (particle-hole maps N to 20-N). Centre store 7.5, outer 0.125: N=10 gives -9.94812 a voxel,
all other N higher (N=9 -9.93959, N=8 -9.873, ... N=2 -8.82). With the naive store M/4 outside the bound is only -10.2598 and proves nothing.
Rest pattern of the turning net: -10.09072 a voxel (converged k sum, rigorous upper value). So turning lies at least 0.1426 a voxel lower:
a true strict floor, if the weights are chosen this way and all charge counts are looked at.
Same H, same M and s, N(c)->1: like with like. But the angle is a coupling in H, not a variable that relaxes: "gains by turning" compares two media.

On-site count at rest, M=4, s=1.5: P(0..4) = .011 .165 .649 .165 .011; odd 0.330 (0.108 at s=0.5, 0.243 at 1, 0.383 at 2).

Constraint to look for in the result: on a closed net with an even number of cells a side an odd number of charges always goes with an odd
product of link signs, i.e. at least one flipped contact (0.37 hop). A lone electron cannot be added to a closed net at rest; pairs can.
