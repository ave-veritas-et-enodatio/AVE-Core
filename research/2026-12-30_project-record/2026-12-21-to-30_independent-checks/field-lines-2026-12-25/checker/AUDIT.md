# Independent check of Q1800 to Q1807 (field lines in place of the pointer, section 9CL)

Order kept: test note -> own work and own_verdict.md -> saved scripts and outputs -> result note -> living document 9CL. Section 9CK of the living document, read for definitions, holds one "since, in 9CL" line that gives part of the outcome away; seen before my own work.
All own code is in own/. Nothing outside this folder was written. The saved scripts were read, not rerun (another helper does that); every saved number quoted here was met by own code unless it says otherwise.

## In one line
All eight fixed lines hold. The exact part is right, and right for any net and any order of the ports. What does not hold as worded is the headline "settles on the minus by itself, on one condition": it settles there only if a crossing may do no more than count a phase and if that phase is blind to the place the charge takes on the voxel. Let it read the place too and something else, not exclusion, lies 0.15 to 0.75 hop lower; let it move the charge among the four places and it is 1.17 hop lower.

## What I derived
1. Exact map. Hop with the rule: T_e = U_e s_x s_y. Two T that share one voxel anticommute, others commute. So do A_e = i g_x g_y with one real fermion per voxel. T_e A_e commute with each other and raise the same line: an ordinary field. b g is a fermion. Kirchhoff's law takes the g away again. Holds for any graph, double contacts, any order at each voxel. It is a change of names, so no level can tell on which side the minus "sits".
2. Ring of n contacts, lines odd or even: product squared = (-1)^n.
3. U = (sqrt3/4) e^2, K = (sqrt3/4)/e^2 in hbar c/d (cross-section 4d^2/sqrt3 per contact and per ring); 0.0794 and 9.44 hops; U/K = e^4 = 0.0084; the wave speed of that net is c along three axes (numerically, 1e-7). Jitter: cage 1.94-1.96, endless net 3.05.
4. Q1807: full turn = (-1)^charges x (-1)^lines = 1 by Kirchhoff. Film run backwards: twice gives (-1)^charges, and no number at a line's end can mend that. In my own verdict I had written that mirror and film-with-exchange cannot both be whole. That was wrong: a number i at one end of an odd line and -i at the other mends it (seen in the saved script, then checked with my own matrices). So "all at once" stands.
5. Three families: 3 x (3 quark pairs + 1 lepton pair) = 12 ends; without the lepton 9. Odd would change the count of matter from odd to even: this is Witten's condition of 1982. The remark in section 4 is right.

## What I ran
| | own number | theirs |
|---|---|---|
| star, exclusion / nothing read | -44.184169 / -43.430244 | same |
| Q1800, 24 orders | 4.6e-15; 8 + 8 | 6.0e-15; 8 + 8 |
| Q1801, 192 levels | 9e-15 **with the rule, and 9e-15 without it** | 8.9e-15 with |
| Q1801, eight charges | -42.332021 with, -40.395844 without | -42.332021 |
| Q1802 | rule = exclusion <1e-9; distance 0.640/0.637/0.644 against 0.657 | same |
| Q1803 light alone, 20 loads | 5e-14 | 3e-13 |
| Q1803 cost | 0.9950 | 0.9950 |
| Q1804, Q1805 | 12 of 12, 12 of 12, 1e-7 | same |
| Q1806 | 0.7463, 0.6825 | 0.7463, 0.6825 |
| room at a port 1, 2, 3, 5 | 0.09, 0.74, 0.91, 0.97; cost 0.33, 0.83, 0.94, 0.99 | same |
| charges 5, 8, 9 (reads the number) | -0.0881, -0.000013, -0.0352 | same |
| no own rule, swap 1.5 | +0.0920 | +0.0920 |
| 14 random nets, odd rings and double contacts | 1e-14 with a quarter turn in odd rings | three nets, 6e-14 |

### The search, widened (one voxel, four neighbors, ten charges; level against exclusion, in hops)
| a crossing may | level | starts |
|---|---|---|
| count a phase that depends on the lines | 0 | 12 of 12 |
| ... and on the place on the neighbor | -0.0176 | 5 of 5 |
| ... and on the place on the middle voxel | -0.151, -0.152 | 2 |
| ... and on both places | -0.746, -0.747 | 2 |
| move the charge among the four places in any loss-free way, by the lines | -1.166, -1.166 | 2 |
| the same move without reading the lines | +0.654 | 2 |
| lines + place on the middle voxel, without the voxel's own rule | -0.460 | 2 |
| any loss-free move by the lines, without the own rule | -1.466 | 1 |
| any loss-free move by the lines, eight charges | -2.40 | 1 |
| floor for phases: all hops of one sign, this choice of places | -1.293 | |
The last searches were stopped at 400 rounds and still fell slowly: the true lowest is at or below these.
Is what lies lower still exclusion? No. For the note's own six-step swap the product of the six phases is -1 for exclusion. At the optimum with the place on the middle voxel its mean is +0.33 and 94 per cent of the weight is more than 45 degrees away from -1; with both places +0.81. With the place on the neighbor only it is -0.89. Nor is it exclusion with other hops: the best excluding charges with free phases by place on the middle voxel lie at -44.184169 exactly.

### What the star can tell
A neighbor has one contact there. So the lines at the four ports are the numbers of charges on the four neighbors, less two, and with the total fixed that is how all charges stand. 1,056 free phases = one for every possible hop between two ways of spreading the charges. "Reads its lines" and "knows how all charges stand" are the same thing on this piece.
So I ran a piece where they differ: the closed block of four, eight charges, lines odd or even, every voxel with its own phases by its own four lines only, rings present, no light term. 2 of 2 random starts end at -42.332021, the level of the rule. That speaks for the note. (Section 9CJ calls this block a weak test.)

### The missing sign in light's ring currents
0.995 is for one place of the balancing charge and one order of the ports on all voxels. Balancer on any of the ten voxels: 0.979 to 1.003. Orders that differ from voxel to voxel: 0.79 to 1.38 (6 draws). Larger pieces, light taken as stiff: 1.38 (32 voxels), 1.54 (57), 1.67 (113), 1.74 (159), 1.84 (370); endless net 2, from -4 to -2: the end can run only along one zigzag line of contacts, those of the first and the last port. So the cage gives the sign of the effect and half its size.

## Faults
- **F1 (high).** Heading of 9CL and title of the result: "settles on the minus by itself, on one condition". There are more conditions: phases only, blind to the place of the charge; the voxel's own rule; 4, 8 or 10 charges. The first is nowhere stated. Without it the lowest is not exclusion, by as much as or more than the 0.754 hop that the rule gains.
- **F2 (medium).** Not said that on the star the lines are nothing but the neighbors' charge counts. The search is no evidence that it is the lines that are read.
- **F3 (medium).** "By itself", "left to itself" (picture): the phases are settings of the rule book. A computer lowers the level over them. Nothing in the model lets a voxel change them, and "rounds" are steps of the search. Neither the note nor 9CL says this in so many words.
- **F4 (medium).** "What keeps two electrons apart is not on the electrons. It is in the lines", "Nothing has to be added to a voxel". That no two share a place, and the sign on one voxel, are put in on the charges. And the map is a change of names, so where the minus sits is a way of writing. The lines supply the sign between voxels, and only that.
- **F5 (medium).** 0.995 hop is used in section 4 as what nature would pay ("about one hop higher, some 10^12 GeV"). It is the ten-voxel cage; the endless net gives twice that, and it depends on the order of the ports.
- **F6 (medium).** "This step shows one thing that can decide it: the electrons that fill the vacuum" (the sign of a full turn). The search is about a swap only, on five voxels, with half spin and the own rule put in. The tie of swap to full turn is borrowed from another model (Q405).
- **F7 (low).** Q1801: the 192 levels of two charges come out without the rule as well. Only the eight-charge number tests it. "Exact, on every small piece worked" leans on both.
- **F8 (low).** "Known by hand: Q1800, Q1801, Q1807 and half of Q1803. Could have gone otherwise: the others." The main sentence of Q1802 (rule = exclusion beside light) could not have failed either.
- **F9 (low).** The way out, a line that every piece of matter ends, is a gauged odd-or-even count. It brings strings of half a turn that neutrons and neutrinos feel as well. Wen's paper names them. Not said at that place.
- **F10 (low).** "From about three lanes on" is read off the cage, jitter 1.94. On the endless net it is 3.05, so about five lines either way.
- **F11 (low).** The check on two joined voxels (5,756 states) has neither the rule nor the numbers at the line ends in it (they cancel there, says the script). That all rules stay the same follows by hand, not from this check.

## Literature
Opened as pages or abstracts: Zohar-Cirac (any dimension; signs also in the magnetic term; "will still be local, but will break the 90-degree rotational invariance"; needs a group with odd/even in it): quotes right. Wen 2003: both quotes stand in the abstract. Pace et al.: more than ten times 1/137. Wang-Senthil: 7 families. Amorphous chiral liquid: content fits, exact sentence paraphrased by the tool. New SU(2) anomaly: tells of the familiar one. Not opened: the neutron paper of 1975, Yao-Kivelson, Levin-Wen.

## By hand only, not run
In a foam with lines in whole numbers (not odd or even) the quarter turn of an odd ring can be moved into light's own phase; then the hand is set by the rule and not picked by the vacuum. The note's test covers odd or even only.

## Verified directly / inferred / not checked
Directly: all eight lines, tables of rooms, 5/8/9 charges, no own rule at 1.5, foam statement, strengths, jitter, speed of light.
Inferred: endless-net cost of 2 hops (stiff light, pieces up to 370 voxels); that the lowest state of the widened search is not exclusion in every sense (judged by the six-step factor).
Not checked: 4, 6, 7 charges and swaps 0.5, 1, 2 (saved outputs only); sections 9GD, 9GL, 9UA, 9TA that the note leans on; the endless vacuum.
