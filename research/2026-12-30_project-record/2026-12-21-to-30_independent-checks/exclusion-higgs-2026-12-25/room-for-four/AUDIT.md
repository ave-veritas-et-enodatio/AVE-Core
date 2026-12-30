# Side test: does a second voxel that does not turn, beside the first, lie lower when a voxel has room for FOUR?

Own code only, in own/. Nothing of the saved scripts was run. Energies in plain hops. Unless said: store 4, two charges a voxel. "Turnless" = no seat on the voxel. Expectations written first: own_verdict.md.

## 0. Answer in one sentence
For room for four, "a second turnless voxel beside the first lies lower" does NOT hold: the second raises the level in every group I could work at swaps 0.5 to 2 (closed blocks of four and six, groups
without rings of 4 to 8 voxels) and in the endless net's weak-swap limit from 54 voxels up. It costs less than the first, so turnless voxels attract each other. Open: the endless net itself at swaps of 1 to 2,
and patches of more than five there.

## 1. The model and the trick (own/mix.py)
- Seat operator of a crossing by port c, after a turn of the seat's frame that depends only on the voxel's odd or even count: port 0 gives 1, ports 1 to 3 give -i P sigma_c (P = +1 even, -1 odd, before the crossing).
  So every hop is (plain-commuting hop) x (parities of voxels) x (Pauli string on the seats). All strings that commute with every hop are split off as static signs, by elimination over 0 and 1. All of them lie
  inside the real space of seats, so no unphysical state is let in and no half of the patterns has to be chosen by hand.
- What is left dynamic: one label of two states for each turnless voxel among turning ones (one in place of 2^5 seats on the block of six; two for two neighbors by a single contact). None turnless: free charges. All turnless: no label.
- Checked against brute force written as the note words it (own on-site signs, 120 degree matrices, no algebra): ALL levels for 1, 2 and 3 charges, both closed blocks of four, 0 to 4 turnless, and the block of six
  (1 and 2 charges): largest difference 6e-13, and the number of levels agrees. The four saved levels (still.json) and the star's 0.754 come out too.
- Closed blocks named by the cell offsets of the four ports: four (0,0,1,1) is the study's; four (0,1,1,1); six (0,0,1,2) is the study's in section 9CG. Lanczos to 1e-3 or better on six, 1e-6 on four.
- Eight voxels without rings: DMRG (tenpy 1.1.1, bond 250). The all-turning level is known exactly there and is met to 1e-5; chain of four met to 1e-5 against exact levels.
- The conserved spin projection (tau_z sigma_n on nets that use two ports only) exists, but was not needed.

## 2. Closed block of four (question 1): lowest level above all-turning, over all seat states
| swap | 1 | 2 neighbors | 2 opposite | 3 | 4 |
|---|---|---|---|---|---|
| 0.5 | 0.156 | 0.307 | 0.238 | 0.466 | 0.662 |
| 1.0 | 0.772 | 1.346 | 1.278 | 1.973 | 2.574 |
| **1.5** | **1.922** | **3.101** | **3.229** | **4.451** | **5.493** |
| 2.0 | 3.485 | 5.372 | 5.868 | 7.628 | 9.095 |

Levels at 1.5: -42.33202, -40.41029, -39.23070, -39.10301, -37.88154, -36.83905. The claim is right: each further one raises the level. In the sense "costs more than the one before" it is NOT right: the steps are 1.92, 1.18, 1.35, 1.04.
The other block of four (0,1,1,1), swap 1.5: 1.184, 2.013 (neighbors by three contacts) or 2.858 (by one), 2.150 opposite, 3.834, 5.135. Rises at 0.5, 1 and 2 too.

## 3. Closed block of six, twelve charges (question 2)
Above the all-turning level that the seats allow (-61.60495 at 1.5; it has half a turn through 12 of the 36 six-rings) / above the all-turning level with every six-ring at rest (-61.95395; the script's seats,
right-handed about the way out on both kinds of voxel, do not allow it at an even number of charges; with one kind left-handed, which is how the note's formula reads if the direction is that out of A for both, it is the allowed one; own/hands.py):
| swap | 1 | 2 neighbors, single contact | step of the second |
|---|---|---|---|
| 0.5 | 0.083 / 0.142 | 0.154 / 0.212 | +0.070 |
| 1.0 | 0.422 / 0.620 | 0.837 / 1.035 | +0.416 |
| 1.5 | 1.029 / 1.378 | 2.054 / 2.403 | +1.025 |
| 2.0 | 1.843 / 2.302 | 3.678 / 4.137 | +1.835 |

At 1.5 also: neighbors by the double contact 1.829 (step +0.80); three 2.924; four 3.732; five 4.636; six 5.142 (above the allowed one). At 0.5 and 1.5 all kinds of sign sectors were screened, the lowest two worked out;
at 1 and 2 only the three that came lowest in those screens. Two of one kind and the other two blocks of six were not worked.

## 4. Without rings (question 2)
End voxels have one contact; whether they turn plays no part (checked). Two on-site terms: "same" = store 4 everywhere; "balance" = as many hops as the voxel has contacts.
Swap 1.5, cost of the first / of a second beside it (step):
| group | same | balance |
|---|---|---|
| star of five (first only) | 0.754 | 1.995 |
| chain of four | 0.170 / +0.139 | 0.813 / +0.370 |
| chain of five | 0.166 / +0.140 | 0.610 / +0.506 |
| six, both inner voxels with three contacts | 0.427 / +0.349 | 1.310 / +1.017 |
| six, inner voxels with four and two contacts | 0.749 / +0.101 | 1.833 / +0.230 |
| eight, both inner voxels with all four contacts | 0.735 / +0.619 | 1.657 / +1.440 |

Chain of six, patch of 1 to 4: 0.166, 0.302, 0.449, 0.593 (same); 0.617, 1.022, 1.644, 2.179 (balance). Eight voxels, same: swap 0.5: 0.036 / +0.033; swap 2: 1.435 / +1.202.
All signs are the same at 0.5, 1, 1.5 and 2 (eight voxels: at 0.5, 1.5 and 2). Chain of four at eight stores (0 to 2 a contact) and eight swaps (0 to 5): never negative (nought where there is no swap and the store is 1 or more a contact). Here the pair always lies below twice the first: they attract.
On closed blocks they mostly do as well, but not always: on the block of four (0,1,1,1), neighbors by one contact lie above twice the first (2.858 against 2.367).
Sum over all ring-free pieces of the endless net up to five voxels, store 4 (an estimate without rings, own/nlce.py): first voxel 0.048, 0.284, 0.74 at swaps 0.5, 1, 1.5; pair minus two singles -0.004, -0.040, -0.003 (after -0.299
one size before). At a swap of 2 the sum does not settle.

## 5. Half turns through short rings (question 3)
- On the study's block of four the lowest state has half a turn round the block (through its rings of two and four contacts) and every six-ring at rest, with 0, 1 and 2 (neighbors) turnless voxels. With the six-rings at rest and the
  way round the block free, all the costs of section 2 are the same.
- If NO ring may have half a turn, the short ones round the block included, the sign turns over there: first voxel -0.29, -0.86, -1.43, -1.97, and a second beside it -0.002, +0.04, +0.10, +0.14 (swaps 0.5, 1, 1.5, 2) on the block of four; opposite ones both together -0.42, -1.20, -1.94, -2.57. On the
  six the first lies at least 0.9 lower at 1.5. Reason: all-turning voxels then have four levels at nought on the block and lose their gap, while a turnless voxel lets the rings through it go their own way.
- That is the size of the block, not the medium. Weak swap, rings at rest, worked to second order in the swap s on blocks up to 432 voxels (own/weaknet.py, weak2.py, weak4.py; per voxel -1.2453 and -1.0880 s^2 for all and none turning, as in
  9CH; tested against exact levels at s = 0.02 on the block of four):
| voxels | first, no half turn round the block | second | first, half turn round it | second |
|---|---|---|---|---|
| 16 | -0.620 | -0.32 | +0.502 | -0.23 |
| 54 | +0.106 | +0.054 | +0.623 | +0.218 |
| 128 | +0.347 | +0.180 | +0.682 | +0.283 |
| 250 | +0.466 | +0.231 | +0.716 | +0.312 |
| 432 | | | +0.739 | +0.324 |

  (times s^2, last figures good to about 0.005.) So on 16 voxels the second one DOES lie lower at weak swap, and from 54 on it does not. Patch of one voxel and its neighbors one by one (54 voxels): 0.623, 0.841, 1.284, 1.694, 2.111. Every step up.
- Hence small closed blocks can give either sign for reasons of their own. The ring-free groups and the large weak-swap blocks carry the answer.

## 6. Room for ONE charge, own brute force (what section 9CG says)
| closed block | first | then the lowest next one touching the patch |
|---|---|---|
| 6 | +0.637 | -0.232, 0.581, -0.081, 0.427, -0.588 (all) |
| 8 | +0.526 | +0.163, 0.405, 0.125, 0.241, -0.193, -0.457, -1.381 (all) |
| 10 | +0.323 | -0.148 for any neighbor; all ten -1.926 |

Without rings already the FIRST turnless voxel lies lower: star of five -0.450, eight voxels -0.290, and two together -0.643. One turning voxel among turnless ones costs 0.924 on 8, as quoted. A whole unit costs the same 0.526.

## 7. Faults in the living document as it stands
- M1 (high) 9CG, bullet "The medium keeps its kind as it grows". True for the first newcomer on that block of 8 only. The bullet names neither the block nor its size. The second beside the first gains 0.36 there and the two lie below all-turning on 6 and on 10. All turnless lies
  1.38 lower. Without rings the first one lies lower too. The bullet two further down ("The medium would rather not turn") says the opposite. It should say: room for one, one newcomer, block of 8; for room for four it does hold in all I tried.
- M2 (low) 9CH, "So the rule spreads by itself": 1.04 and 1.92 are right, and the steps between, not given there, go down as well (5.49, 4.45, 3.10, 1.92, 0). But the size of the first step belongs to that block. In the endless net at weak swap a first turning voxel
  among turnless ones gains 0.036 s^2, on the block of four 0.78 s^2 (swap 0.5). At a swap of 1.5 the ring-free sum for that first step does not settle (-1.05, +0.60, -1.84), so its gain in the endless net is open.

## 8. Not checked
The endless net at swaps 1 to 2; closed blocks of 8 with room for four; two more kinds of block of six; two of one kind on six; patches above five in the weak-swap net; the strict floor of 0.14; fillings away from two a voxel; stores
other than 4 on closed blocks.

## 9. Time and files
About an hour of wall time on a machine shared with other jobs. own/: mix.py + kern.c (model, brute force), check0.py, b4.py, flux.py, flux4.py, run6.py, six.py, sixsel.py, trees.py, patchtree.py, scan.py, dm.py, dm8.py, nlce.py, nlce_on.py,
weaknet.py, weak2.py, weak3.py, weak4.py, weakchk.py, weakchk2.py, one.py, one10.py, hands.py and their .out files. venv/ holds tenpy.
