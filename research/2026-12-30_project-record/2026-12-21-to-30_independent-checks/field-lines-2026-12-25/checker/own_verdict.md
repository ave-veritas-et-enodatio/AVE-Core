# Own verdict on Q1800-Q1807, written from the test note alone, before any saved script, output or result note was opened
(definitions taken from the test notes of 9CH and 9CJ and sections 9CG-9CK of the living document)

Own code: own/star.py, descent.py, fast.py, mv.c, free.py, cage.py, q1802.py, q1803.py, graphs.py, q1801.py, block8.py, q1800.py, q1806.py, q1807.py, jitter.py, exch.py, block_search.py

## Standard statement
Voxel = site; charge = matter with 1 or 4 orbitals per site; between sites everything commutes. Integer (or Z2) electric field E_e on links, Gauss law.
Rule: hop b_x^+ U_e b_y gets s_x s_y, s_x=(-1)^(sum of E on legs before e at x). That is Zohar-Cirac 2018. Claim = matter with this sign == fermions + ordinary gauge field.

## Exact part, proof (any graph, any order at each vertex, multiple edges allowed)
T_e = U_e s_xe s_ye. Two T's that share exactly one vertex: exactly one of the two contains the parity of the other's line -> anticommute. Share none or two vertices: commute.
A_e = i g_x g_y (one Majorana per vertex) has the same table. So V_e = T_e A_e commute with each other, raise the same line: an ordinary gauge field. b_x g_x = fermion. Gauss law (parity of n = parity of lines) removes the g's again. qed.
Ring of n contacts: product of the T around it; T_j, T_j+1 anticommute, so reversing gives (-1)^n: W^2=(-1)^n for odd/even lines. n even: ordinary fermions with 0/half turn. n odd: +-90 degrees.
Checked on 14 random graphs (4-6 sites, double contacts, random orders): levels = fermions with hop i (oriented), 1e-14; with real hops only if no odd ring (misfit 0.4-1.0 otherwise).

| Line | own verdict | numbers | could it have failed? |
|---|---|---|---|
| Q1800 | holds | all 24 orders, real orthogonal map to R+L pointer, 4.6e-15; eight states each hand | no: Cl(4) + parity has two 8-dim real irreps, trace zero -> once each |
| Q1801 a (192 levels, two charges) | holds, 9e-15 | BUT the same 192 levels come out WITHOUT the rule (9e-15). So this half says nothing about exclusion | no; and it does not tell the rule from no rule |
| Q1801 b (-42.332021) | holds | -42.33202098; without the rule -40.395844 | no (theorem), but this one does tell |
| Q1802 rule = fermions | holds | misfit <1e-9 (three places of balancers) | no (theorem) |
| Q1802 jitter 1.5-2.5 | holds | 1.94-1.97; springs 1.963; endless net 3.05 | little (known by head as near 2) |
| Q1802 < 15 per cent | holds | 0.6567 -> 0.640 / 0.637 / 0.644 (2-3 per cent) | yes |
| Q1803 light alone | holds | 1e-14, 20 loads | no (theorem; any choice of ring signs gives the same) |
| Q1803 cost 0.8-1.2 | holds on this cage, same order at all voxels | 0.995; balancer elsewhere 0.979-1.003; orders different from voxel to voxel 0.79-1.38; stiff limit sqrt6-sqrt2=1.035. Larger pieces: 1.38 (32), 1.54 (57), 1.74 (159), 1.84 (370) -> 2 in the endless net | yes; the number is the cage's and not the net's |
| Q1804 | holds | 12 of 12 at exclusion to 1e-7, 21 rounds, factor -1 to 1e-4 | yes |
| Q1805 | holds | 12 of 12, 1e-7 | the "none lower" half follows from Q1804 |
| Q1806 | holds | 0.7463 at 1/137, 0.6825 at ten times | hardly: U adds at most a small part |
| Q1807 | holds in the parts | turns+mirror: exact linear rep on 128 states; S (film backwards with exchange) S^2=1; T^2=(-1)^n, cannot be repaired by signs on lines. Mirror and S anticommute on odd states: each is whole, both together are not (as for Dirac: parity of particle and antiparticle opposite) | algebra |

## What the search on the star can and cannot tell
On the star the lines at the four ports are n_1-2,...,n_4-2, and the total is fixed, so they are the complete list of all voxels' charges. "A phase for each way the lines stand" = "any phase that depends on how all charges stand". The star cannot tell the two apart.
The phases are parameters of the Hamiltonian over which the lowest level is minimized. Nothing relaxes.

Widened (own search; exclusion -44.184169):
- phase also by the place on the neighbour: -0.0176 below exclusion
- phase also by the place taken/left on the middle voxel: -0.152 below
- phase by both: -0.747 below
- any loss-free (unitary) move among the four places, depending on the lines: -1.166 below
- best free excluding charges with phases by place on the middle voxel: exactly -44.184169, so these are not excluding charges in disguise
- without the voxel's own rule: phases by the lines reach -44.0922 only, i.e. 0.092 ABOVE exclusion, and are then practically plain charges (-44.0918): no exclusion comes
- nine charges in place of ten: 0.0352 BELOW exclusion (exclusion not lowest). eight: 1.3e-5 below
- floor for all phases (every hop of one sign, this basis): -45.476696, 1.293 below exclusion.

## Strengths
Derived: cross-section per contact 4d^2/sqrt3 (electric) and the same for a ring's area; U = (sqrt3/4) e^2, K = (sqrt3/4)/e^2, 0.07944 and 9.4415 hops, U/K=e^4=0.00841; speed of light checked numerically along three axes = 1.
Q1806 has only U in it, no ring term: half of light.
- five charges in place of ten: 0.088 BELOW exclusion. phase by place on the middle voxel and without the voxel's own rule: 0.460 below.

## By head, before the result note
- (d) If light's ring term lacks the signs, a crossing no longer commutes with it: each crossing by a middle port leaves half turns in the rings beside it, cost 2K each. A line end then runs only through contacts that are first or last at both ends: in the endless net with one order everywhere, one zigzag line (top gain 2 hops of 4). Rings made by the line ends themselves (a virtual end round a ring) carry the signs automatically.
- (e) one electric line, excludes: electron, muon, tau, proton, charged quark-made fermions. Even number (0) of electric lines but excludes: neutron, three neutrinos. Odd number but does NOT exclude: W+-, charged pion, deuteron. So the electric line alone fails both ways. A line that every piece of matter ends (fermion parity / 3(B-L) odd): quarks 1, leptons 3, W and photon 0: works, known (Wen 2003: neutrons and neutrinos carry a charge of a new discrete gauge field). If only odd/even: no light goes with it, but strings of half a turn (gauge flux lines).
- (f) SU(2) with an odd number of left-handed doublets is inconsistent (Witten 1982). Standard model: 4 per family. It is a condition on left-handed pairs, not a derivation of exclusion.
- (g) foam: odd rings give +-quarter turns: levels of excluding charges, but the net is not alike under a film run backwards unless the partner state is there; "square is (-1)^n" is right for odd/even lines.
