# Check of field lines as the pointer (section 9CL, Q1800 to Q1807)

2026-12-25. Coordinator's pick. Read and rerun only. Blind checker with own code, then a second checker with own code told to refute, plus a full rerun (98 of 98 outputs the same to the last digit).
Order of authority: this list, then `challenge/CHALLENGE.md`, then `checker/AUDIT.md`. Reruns: `reruns/AUDIT.md` in the folder foam-walls-2026-12-25.

## In one line
All eight fixed lines hold and the rule is exact on any net. "Settles on the minus by itself" does not hold; its author took it back at 20:15Z (commit cd1772d8) after the check of section 9CJ. The figures below are for adding to that correction.

## L1, high: what lies lower than exclusion
One voxel, four neighbors, ten charges, swap 1.5. Level against exclusion (-44.184169), in hops. Two independent codes.
| a crossing may | second checker | first checker |
|---|---|---|
| count a phase that reads the lines only | 0 | 0 (12 of 12) |
| ... and the place on the neighbor | -0.0176 | -0.0176 |
| ... and the place on the middle voxel | -0.170 | -0.152 (stopped early) |
| ... and both places | -0.748 | -0.747 |
| move the charge among its four places, by the lines | -1.169 | -1.166 |
| the same, lines odd or even only | -1.022 | |
| the same, light's own 1/137 in the lines | -1.165 (the rule itself gains 0.746) | |
| the same, kept alike under all twelve turns of a voxel | -1.167 | |
| move it without reading the lines | +0.654 | +0.654 |
- Your 0.111 for "knows the place" is smaller than ours: 0.17 on the middle voxel, 0.75 on both.
- For both places 0.443 of the 0.748 is a better contact that charges which exclude get as well. Only 0.305 comes from leaving exclusion.
- Exclusion is not even a resting place for the wider moves: a turn of 0.01 radian already lies 0.033 lower.
- Symmetry does not save it (line with twelve turns).

## For the note
On a second net (two voxels joined to the same three, two closed rings, ten charges, 739,024 states) a line is no longer the neighbor's count. Voxels that read only their own lines still end on exclusion (4 of 5 starts, none lower). Voxels that read only their own number of charges stay 0.175 above. So it is the lines that do it, among phases, and with rings present.

## The rest
| | weight | what it says | what holds |
|---|---|---|---|
| L3 | medium | "by itself", "left to itself" (picture); "went over from one to the other" | The phases are settings that a computer lowers. Nothing in the model lets a voxel change them |
| L4 | medium | "What keeps two electrons apart is not on the electrons. It is in the lines" | That no two share a place, and the minus on one voxel, are put in on the charges. The lines supply the sign between voxels. Where it "sits" is a way of writing |
| L6 | medium | "the electrons that fill the vacuum" can decide the sign of a full turn | Half a unit of turning on each charge is put in, so the minus of a full turn goes in at the start |
| L5 | low | a lone electron 0.995 hop higher | the cage of ten. At least 2 hops in the endless net for any order of ports (stiff light); pieces of 41 to 525 voxels give 1.3 to 1.8. Your conclusion gets stronger |
| L7 | low | 192 levels of two charges as a test of the rule | they come out without the rule as well. Only the eight-charge number tests it |
| L8 | low | what was known by hand | the main sentence of Q1802 could not have failed either |
| L9 | low | a line that all matter ends | brings strings of half a turn that neutrons and neutrinos feel. In note section 14, not in 9CL |
| L10 | low | "from about three lines on" | read off the cage. Four to six in the endless net, by a guess |
| L11 | low | two joined voxels as a test of all turns | neither the rule nor the end numbers are in it. True all the same: checked with both in, to 2e-15 |
| L12 | low | 8 charges, "reads the number": 0 | -0.000013. So something else lies lower at 8 as well, by a hair |
| L13 | low | "within 1e-11 hop" | 1.4e-11 for one start |

## Stands
The rule (minus if the lines at the ports before are odd in number, at both voxels) gives exclusion exactly, for any net, any order of ports, double contacts and odd rings (then with a quarter turn). A voxel can have whole units under turns, mirror and film run backwards at once. Light's jitter does no harm, but light's ring currents have to carry the same signs. An electric line ends on no neutron or neutrino, so it cannot be the whole answer in nature.

## Could it have failed?
Q1804 and Q1805 could. Q1802 (the 15 per cent), Q1803 (second half) and Q1806 in part. Q1800, Q1801, Q1807 hardly. None of it speaks for voxels.

## Not checked
Whether the wider moves also win where rings are present, or in the endless vacuum. 4, 6 and 7 charges by own code. The neutron paper of 1975, Yao and Kivelson, Levin and Wen.
