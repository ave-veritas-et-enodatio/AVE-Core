# Question sheet (26 December 2026). Work it blind.

Project: a paper model of the vacuum as a foam of voxels. Paper and small level sums only: nothing stepped in time except imaginary time in a sampling at rest, no engine runs, nothing on any branch changed.

## The table (Hamiltonian)
Kelvin's foam (body-centred net): voxel has 14 neighbors, 8 through six-sided walls at distance (sqrt3/2)a and 6 through square walls at distance a. d is the mean neighbor distance over the 14 walls. Strength t_w of a wall: *alike* t=1 everywhere, or *by area* t_w = wall area / mean wall area.
Ends: N=24 kinds. Each kind has an electron (2 spin states) and a positron (2 spin states) on each voxel, fermions. Energies are in units of p, the strength with which a pair is made on a mean wall. For one kind the sea has h=[[0,q],[q+,0]] with
 q = P_eff - r * sum_w t_w X_w (plain hop between the two voxels) + sum_w t_w X_w (sigma.n_w pair part, minus its conjugate the other way); the ends' levels are the singular values of q, and the energy of the filled sea against the empty foam is sum(P_eff*2 per voxel) - sum of singular values. In bulk with X=1: e(k)=sqrt((P-r M(k))^2+|V(k)|^2), M=2 sum t cos(k.d_w), V=2 sum t sin(k.d_w) n_w (over 7 walls), level a voxel = 2P - 2<e>. Steps are r times the pairs.
Walls: X_w switches the TIED PAIR of half units on wall w on and off: a wall is dark (|0>), or it holds two half units, one on each of its two voxels, made in the state where they cancel (|s>); X=|s><0|+|0><s|. The turning of voxels can take the pair out of |s> into the three other states (triplet); X does not act on those directly, the turning has to bring them back.
Every step of an end over a wall and every making or taking of a pair of ends at a wall carries one X_w. (So a full round trip leaves a ring of tied pairs, "footprints".)
Turning: L_v = sum of all half units on voxel v: those of its lit walls (the near half of each) and those of the ends sitting on it. L_v is always whole.
Light's speed fixes hbar c = p * (sum over a voxel's 14 walls of t_w*d_w)/3. Call hop = hbar c/2d: 2.3333 p (alike), 2.264 p (by area).
OLD law, a slow flywheel of inertia I (in hbar d/c): a voxel with L_v = J costs hop*J(J+1)/I.
**NEW law:** a ring of weight m (in beats hbar c/d = 2 hop) at radius d/2:  F(J) = 2 hop * ( sqrt(m^2 + 4 J(J+1)) - m ).  For large m it is a flywheel with I = m/4.
Price: every end has a BARE price P0 (without any turning), the same everywhere; what its own half does to the voxel's turning is counted through F. (The old notes write E = P0 + 3/4 hop/I and call E the price.)
The price is SET by asking that ONE electron at rest in the full vacuum (the vacuum full of rings, all walls nearly open) costs nothing: its own level, with its half turning against the halves already on its voxel, is zero.
Steps r: 0.850 (alike), 0.849 (by area).

## The two vacua
RINGS (full): every wall is lit and dark at once, X near 1, ends of all kinds in their sea.
DARK: next to no wall is lit; pairs that come and go lower it. A pair made on a dark wall leaves, on each of its two voxels, an end's half and the footprint's half: no unit one time in four, a whole unit on both three times in four.

## Known before, for testing your code (old law, I=1.035 alike, 1.065 by area)
Price E where an electron is light 12.30 / 12.27. Rings about -27.4 to -27.6 / -32.7 to -33.0 a voxel, dark about -24.8 / -29.4 (against the empty foam), rings lower by 2.6 to 2.8 / 3.3 to 3.6; two ways of adding up differ by about 2. <L(L+1)> in the rings vacuum about 4.3 / 4.6; ends a voxel 3.6 / 4.0. With nothing turning and a fixed cost of 3.38 (alike) or 3.19 (area) a lit wall, a sampling of 16 voxels gives rings lower by 0.7(2) / 1.5(3) at E=11.95 / 11.90.

## Asked
Q1. For m = 0, 1, 2, 4, 8 and both wall rules: by how much does the rings vacuum lie under the dark one (or over it), at the price where one electron is light in the full vacuum? Give both energies, the price, <L(L+1)>, and how far the number may be off, and from what.
Q2. From which m on is the lead more than it may be off by? Is there an m where the two are level?
Q3. Is the law itself right for a voxel? What does light's speed really forbid or allow for a body that turns with J units at a rim r=d/2 (ring, shell, ball; what holds the ring in and what that costs; light ring m=0)? Is there a least cost or a most cost of turning, and does light's speed set a least inertia after all in some cases?

## Useful files (allowed)
Old code (saved scripts and an earlier checker's): /home/user/audit25/chk/rerun/footprints/fp_common.py, fp_full.py, fp_dark.py; /home/user/audit25/chk/own_price.py, own_balance.py, q2136.py; settling: /mnt/project-files/independent-audit/footprints-2026-12-26/settling/. All with the OLD law built in. Copy before you change anything.
## Not allowed
Do not open: the git repository /home/user/ave-core or any newer branch content, the project's memory, /home/user/audit26/mine, /home/user/audit26/own, other workers' folders, anything with Q2140 to Q2144. Do not contact other threads. Write only in your own folder.
