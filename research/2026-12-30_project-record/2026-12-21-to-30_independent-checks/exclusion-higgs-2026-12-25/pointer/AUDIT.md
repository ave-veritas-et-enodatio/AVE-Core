# Independent check of the step "a pointer on each voxel" (Q479 to Q487, section 9CJ)

Order kept: test note, own work, own verdict (`own_verdict.md`), saved scripts and outputs, result note, living document. One leak: the file NAME of the
result note (a title) was seen while listing a folder, before my own work. No result was read before `own_verdict.md` was written.

## 1. What I ran
Own code, from scratch, in `own/`:
- `alg.py`: the four clicks, their algebra, the 24 exchanges, the 12 turns, the mirror, the junction.
- `model.py`, `opt.py`, `runopt.py`: star of five voxels, own search (alternate lowest state / best unitary). `pair.py`, `block.py`, `gen.py`, `gopt.py`: two voxels, closed block of four, any net.
- `q481.py`, `q486.py`, `q487.py`; `jw.py` (exclusion on the block of four written with signs only); `noown.py`, `place.py`, `placemid.py`, `placeexact.py`, `placeswap.py`, `general.py`, `gencheck.py`, `trcheck.py` (moves that know the place; own rule off; film backwards).
- `five.py`, `multi.py`, `htree.py`: larger groups with two middle voxels.
Reruns of copies in `rerun/` (numbers compared by `rerun/cmp.py`): ways, whole, levels, parts, paths, search alike 3, search free 9, search whole 10, search one 3, search free with 9 and with 6 charges,
closed pair alike 1-6, closed pair half 7-12, closed block one 1-6, strength 3.0, left 20. All agree with the saved files, worst difference 1.3e-7 (in entries of the moves of one search, levels to 1e-10 or better).
Three points of the map redone with the copied code: click -42.332021, next one -41.770578, no pointer with best signs -40.395844, as saved. Not rerun: the other 17 points, closed block alike / free / half, hu_check known/searches/closed/map, the other seeds. I read those files only.

## 2. Line by line
| line | result | could it have failed? |
|---|---|---|
| Q479 | holds. Two voxels: all levels for 1 to 7 charges, 2e-13, each 4 times, over the half of the patterns whose signs multiply to minus for odd and plus for even counts (mirror voxels), the other half if both turn the same way round. Block of 4: 4096 levels of one charge to 2e-13, lowest of 2 and 3: -16, -21.556338 | only by a slip. W_a^T W_b + W_b^T W_a = 2 delta_ab fixes it |
| Q480 | holds. -43.430244 (no pointer, third alone, minus alone), -44.184169 (both, and exclusion) | "minus alone" could not (a sign on a tree is a change of names); "third alone" could |
| Q481 | holds, 1.3e-13 | only by a slip (the second set of four matrices) |
| Q482 | holds for moves that know port and count only: 6 own starts end +2e-7 to +1.7e-5, none lower (saved: 12 starts, 2e-7) | yes |
| Q483 | holds likewise: 11 own starts within 3.3e-7, none lower | yes |
| Q484 | holds: +0.2843 (4 own starts, saved 12) | yes |
| Q485 | first half FAILS, as the note says: -21.437488 against -21.166010, 0.2715 lower (own dense diagonalization). Second half: saved map read, not rerun; own searches with every voxel free (no pointer, two ways) all end at -42.33202, none lower | yes, but see section 4 |
| Q486 | holds: opposite -21.166010, next alike -21.042057, 0.1240; same way round: +0.2396 | first part hardly: with mirror voxels both halves are turned alike, so an opposite pair does not notice |
| Q487 | count fails (four, not three), rest holds. Own group count: 16 sign actions, 4 classes, sorts (even,odd) = (1/2,1/2) twice, (1/2,0), (0,1/2) | yes in its count |

## 3. Faults
**P1 (high). "A voxel among its neighbors settles on the click by itself. Out of all loss-free ways to move its pointer all 24 starts end at charges that exclude, and none lower."**
The search lets a move depend on the port and on the count only. It may not know which PLACE the charge takes, although the note's own Q481 uses just such moves. Allow that, same star, ten charges, same settings (exclusion: -44.184169):
- voxel's own rule kept, pointer with four ways, neighbors without pointer, a loss-free pointer move for each port, count and place: -44.244187, **0.060 lower** (an explicit example, unitary to 6e-16, lowest state to 1e-9); a short downhill run from near it reaches -44.3102, **0.126 lower**, and was still falling when stopped after 60 rounds.
- no pointer at all, only a phase for each port, count and place, own rule off: -44.643895, **0.460 lower**, reached from every random start and confirmed with an explicit matrix and another routine. At swaps 0.5, 1, 2: 0.114, 0.318, 0.516 lower.
- a unitary that may also move the charge among the four places: ports free, own rule on, no pointer -45.1239, **0.940 lower** (explicit matrix confirms -45.1217 for a shorter run); with the ports ALIKE (carried round by all 12 turns), own rule off, no pointer -44.4059, **0.222 lower**; ports alike, own rule on, pointer with four ways -45.9008, **1.717 lower**. (Ports alike, own rule on and no pointer stays above: +0.263.)
Against this, letting exclusion have the same freedom of the contact (any count-blind unitary on the places) does not lower it: -44.184169 is its best. So the gain is not a better contact for charges that exclude; it comes from leaving exclusion.
True statement: among moves that know only the port and the number of charges, with the voxel's own rule for two charges put in, exclusion is lowest at ten charges.
"Settles" also means only that one Hamiltonian of a family has the lowest ground level. No state relaxes, and nothing in the model lets the rule of the move change.

**P2 (medium). Exclusion between voxels is handed on from the rule on the voxel, which is put in.** Same search, moves by port and count, but without the own rule ("two charges on one voxel count minus"): three own starts (two and four ways, free and alike) end at NO pointer, -44.091791 (0.092 above exclusion), and all crossings commute. The click then costs 0.616 (-43.475705). With the own rule the best pointer is the one that undoes the sign of the order on the voxel. The living section's list "Still put in" leaves this rule out. The result note has it in its head but says "Q481 shows how to do without"; no search was made for that version, and P1 shows how it would end.

**P3 (medium). "The electron's own half unit need not be put in either / can come from the same pointer."** Nothing in the Hamiltonian changes; only the matrices called "a turn of the voxel" are chosen differently (signs at the ports that cancel). The steering of the swap by the charge's half unit (i s tau_x c.sigma) stays in the contact. And the two headlines do not hold together in one reading: if the pointer is whole at every count, a voxel with 1 or 3 charges is a half; in both readings in which all 64 states are whole (seat half/whole with loose half "half", or whole/half with "whole", see whole.json) the pointer itself carries half a unit at odd counts. It is a correct count of what is possible (section 7 of the result says so), not a source.

**P4 (medium). The half unit is re-expressed, not gone.** 4 = 1/2 x 1/2 = 0 + 1. The model is that of section 9CH with an idle spin 1/2 added to each voxel (commutant of the four clicks: dimension 4). What makes the minus is the same algebra of four anticommuting moves. What is put in instead: four places, a third of a turn, a minus at the port crossed, and its reversal with the count. The note says most of this itself ("half a unit does the work", "another half is left over"); "need not be put in" is fair for the unit under turns of the whole voxel only. The turns are respected exactly, with no sign that depends on the count (error 0 for 12 turns x 4 ports); a mirror turns the click into its reverse.

**P5 (low). Film run backwards.** The rules used are exactly alike if the film is run backwards (own check 3e-14; saved 1.4e-14); done twice it gives minus at 1 and 3 charges, as for any electron. What cannot be had is "all states whole" together with it. The living section's "nature itself is not alike in that way either (B mesons)" leaves out that the measured effect is that of the weak force and comes with a broken mirror, while here the mirror is to hold and plain exchange of electron and positron is to fail; no such effect has been seen. The result note adds that the rules show no difference and that such terms start at dimension seven (I read that in the paper). With the mirror exact, electric dipole moments (electron, neutron < 1.8e-26 e cm) do not bear on it directly.

**P6 (low). "It comes only if the charges fill their levels just up."** Not enough as a rule: two voxels with four charges are filled just up too (next level 10.6 hops away) and the pointer goes 0.271 below there. With 5 and 9 charges my own search finds the same lower levels (-0.077, -0.068), with 6 the rerun does (-0.110); 7 and 8 only read. "Some two hops divided by the number of voxels" for a spread electron has no working behind it.

**P7 (low). Sections 9CH and 9CI, closed block of four.** The correction is right and can be made sharper: the four voxels form a ring, so by Jordan and Wigner a sign that depends on one voxel's own count gives exclusion exactly, pattern by pattern (checked: -42.33202098 and -40.93363771). Two places still carry the block without the remark: 9CH, "Open" (4.8 on a block of four), and 9CI, "What failed" (in a closed block it gains 1.04).

**P8 (low). Voltage wave.** The minus is that of a shorted port, yes. The third of a turn sends the other three ports round one way, as a circulator does; the framework's junction (half the sum minus the own one, `src/ave/core/k4_tlm.py`) is even in all ports and does not do that. The junction drops out: it equals minus the change of sign of the still way. "Works on just these four amplitudes" is true, a likeness and no support.

**P9 (low). Count of four in Q487** holds if two sets of signs count as the same when they differ by an even number of minus signs. If any signs that cancel at both ends of a contact are allowed, the 16 solutions fall into two classes (8 and 8), since one odd sign turns the way (half, whole) into (whole, half).

**P10 (low). As many ports as positions** needs "all moves real", as the test note says. With complex amplitudes two positions serve four ports (1, i sigma); that is the half unit itself.

## 4. Larger groups
- Tree of five with two joined middle voxels (three and two contacts), 10 charges, two ways: two starts end 3e-4 above exclusion, none lower. With 5 charges 0.026 lower.
- Closed net of five, two voxels each joined to the same three, 10 charges (184,756 ways to stand): exclusion -46.412733 with the best signs, -46.467329 with the best phases. Phases alone end 0.117 to 0.122 ABOVE exclusion (4 starts), so unlike the block of four this net does tell. With two ways of the pointer on the two voxels that have three neighbors and phases on the others, moves by port and count: two of two starts
  end at -46.4663, 0.001 above exclusion with the best phases when cut off, and crossings by two ports count opposite to better than 0.01. **This supports the note**, within the family of P1 and with the own rule
  put in, on a net with closed rings. The note says that such nets are out of its reach; this one is not.
- Tree of six, two joined middle voxels with three contacts each, 12 charges (2.7 million ways to stand, two ways of the pointer on each middle voxel): two starts, stopped at the time limit
  while still falling toward exclusion (-53.278853) from above: 0.0022 and 0.0039 above, crossings by two ports failing to count opposite by 0.03 and 0.13 at most and shrinking. None lower. Not settled, but it
  points the same way.

## 5. What was said and what I can say
- "Exact, for every choice of ports": confirmed. All 24 ordered choices of three ports, voxel starting at an even or an odd count: six crossings give minus one times the unit matrix. The comparison is the right one (Levin and Wen): the same three hops made in the order in which one charge alone goes round give plus one. The saved code tests all 24 as well, and longer random ways (rerun, same tallies).
- "All 64 states can have whole units only": confirmed by my own count for the twelve turns, two ways of eight if the charge has half a unit.
- Block of four: "2, 3 and 8 charges lie lower by 1.72, 0.78 and 1.94": confirmed from the rerun levels and my own exclusion levels.
- 0.253 hop for the same miss on the block of four: rerun gives -42.078939, yes.
- Published: BABAR 2012, direct observation of time reversal violation in B mesons, yes (abstract). Dimension seven, yes (paper). Wen 1612.01418, a model of plain parts whose fermion is a Kramers doublet, yes (abstract). Heckel 1.5e-22 and 4.4e-21 eV, yes (paper). Ryu: four states a site, two spins of one half or one of three halves, yes; his model is invariant under a film run backwards. Sikora not opened.

## 6. Verified directly / only inferred / not checked
- Directly, with my own matrices: Q479 to Q484, first half of Q485, Q486, Q487; exchange; P1, P2, P4, P7; film backwards on two voxels.
- By rerun only: the map (3 points of 20), other swaps for the pointer (one file), the random paths, the 64 states with film and exchange together.
- Inferred: that the levels go over to the endless net (from the algebra, not from a level). That moves which know the place would also win on the endless net: NOT shown, I have it for one star only.
- Not checked: the gain of a spread electron "by head"; the last part of section 10 of the result (what joins the left-over halves); block of six; eight ways to stand, 7, 8 and 15 charges on the star (saved files read only).
