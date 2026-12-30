# Audit of the step "a line that ends inside a closed shield" (Q1615 to Q1624), section 9XA and the page

Order kept: test note first, own derivations and code (own/), own_verdict.md written, then scripts and outputs, then the result note, then section 9XA and the page.
The step before it (lineend) was only read for its headlines.

## What I ran
- own/radial.py, split.py, elec.py: the wave along the radius, own staggered net, two kinds of end condition, unequal strengths, an electric pull.
- own/sea.py, seawall.py: the sea by zeta and two soft cuts, and the full sum over all radial levels for walls of finite strength with two radii.
- own/hole.py, hole2.py, pipe.py: two faces joined through a hole, with and without a rim; the true decay along a pipe of finite width.
- own/net.py: own cubic net (16 steps a side), round and lumpy shells, 0/1/2 lines, and the bias counted the other way round.
- own/plane.py: a flat wall without an edge with the end of N lines beside it.
- rerun/shell: sh_leak, sh_port, sh_sea, sh_depths, sh_walls gave byte for byte the saved outputs; sh_net only shell 0, same numbers. Their other shells, quarter turns and net holes: read, not rerun.
- rerun/flip_sign.py (their net with the sign reversed) was too slow with their solver and is not used; own/net.py answers that question.

## Lines
| line | mine | could it have failed? |
|---|---|---|
| Q1615 | holds with the end condition they use: 0.0836/0.1691, 0.0024787, 1.414 rounds within 1.5 % | only through the end condition: with the other hand-keeping one there are three near nought |
| Q1616 | holds; index per face. 4 own lumpy shells 0/1/2 | hardly (index), except leakage on a small net |
| Q1617 | holds; the hand is tau_y, not left/right of the 3-D wave | no |
| Q1618 | M e^{-x} for equal strengths; else 2 M2 e^{-x} sqrt(M1 M3/((M1+M2)(M2+M3))). "Whatever the radius" fails as they say | yes |
| Q1619 | holds, j=(N-1)/2 | no |
| Q1620 | first and third clause hold; the second (1e-16) does not | yes, and it does |
| Q1621 | 0.265096, 0.673153; 0.95 to 0.985 of the sum at finite strength | first half no |
| Q1622 | holds, 137 | yes, range |
| Q1623 | holds | no |
| Q1624 | holds, for a line felt as a whole turn | a summary |

## Faults
**S1, high. Two kinds of line under one word.** All "yes" results (one wave per face and line, hands, spin, 1.2e16) are for a line that the wave feels as one whole turn of phase: flux h/e, the
magnetic kind for the wave's charge. The line whose end is an electron (question 138), whose end is hydrogen and on which the W ends (page, first part), is the electric kind. For that kind their own
Q1622 says: nothing near nought, shift alpha of a round, 137 needed. The result note says so in its section 1 and 4. Section 9XA has it as half a sentence under "Spin", and "Put in" omits it. The page
does not have it at all, and says "Two halves do appear when the end sits inside a closed wall" right after the W. For the page's own line that is false. The note also slips: "In this picture it is the charge"
(section 4) of the count that a closed wall shows; that count is the magnetic number, not the electron's charge.

**S2, high. What is built next does not inherit the count.** On a wall without an edge N lines send N/2 through it. The waves at nought behave as rho^(l-N/2); normalizable are only those with l < N/2-1: none for one line, none
for two (log), one for three and four. Own levels: lowest rate times size of the wall 1.57 for one line; for two 1.04, 0.72, 0.57 at sizes 30, 300, 3000. And without any line such a wall has waves of any low rate (2.40 over its size). So "each line leaves
one on each face" holds for closed faces only. Between two kinds of cell the bias changes sign once: one face, one hand, no partner for it to leak to. Two halves need a wall with a thickness of a third state, or
the second kind of cell as that thickness. Neither note, section nor page says any of this; they recommend the step because "it fits the foam" and "both halves can run".

**S3, medium. 12.7 depths belongs to the wrong case.** M e^{-x}=2.935e-6 M gives 12.74 when the wall itself (of strength 174 GeV) joins them. If only a uniform weak field joins two waves that the wall keeps apart, the rate is that field
times the overlap of the profiles, (1+x)e^{-x} for equal strengths, 2x e^{-x} for hard outsides: 15.5 to 16.2 depths, 135 to 141 dB (14.6 for a soft outside). sh_depths.py line "(1)" writes bias*exp(-x). 111 dB stays right as the ratio of the weights,
not as the wall's thickness. The 42 depths, 365 dB case is right (x e^{-x}).

**S4, medium. The opening.** 9.1e-17 of the radius (marked "Holds") is worked for a wall of no thickness. Any wall that keeps the halves to one electron weight is 42 depths; a hole of 1e-16 radius is then 1e-14 of a depth, far outside the
formula, and harmless. Exact decay along a pipe: a hole may be about 0.8 depth wide, 0.2 to 0.9 per cent of the radius. "Four ports of a tenth join at a fifth of a round" is also for no thickness: 0.13, 0.06, 0.03 for walls of
0.1, 0.3, 0.5 radius. Near the depth the law exp(-w/2d) is off: at 12.7 depths a hole of two depths gives 5.4 times and not 9, one depth 4 per cent and not 18. The headline "wider than a depth or two lets more through" stands.

**S5, medium. Hand of a face is not left/right.** Face hand = tau_y. Left/right of a three-dimensional electron = tau_x. A face wave is exactly half left and half right. The page's "picture the left half on one face and the right half on the other"
and the spin list "as an electron at rest does" are a likeness in counting. The caveat given is about the weak force's label, which is a different and weaker statement. Q1623 uses the other meaning of left and right in the same text.

**S6, medium. 9DL's wall is another geometry.** There the depth is an extra direction (sheets) and a face is all of three-dimensional space (Shamir's domain wall); here the depth is the radius and a face is a surface. On a three-dimensional face one line
leaves no trapped wave: that is Q1623. The table's row "wound left on one side and right on the other: yes, one on each face" was not worked in this step (sh_walls has bias, plain, wound pairs only).

**S7, medium. "Exactly" leans on the end.** With the bias of the same sign and the other hand-keeping condition at the end there is a third wave exactly at nought at the core and the pair moves to sqrt3 e^-6. A general end holds a core level anywhere in the gap.
On a net the same happens if centre and outside are the "turned over" kind as counted by the term that removes the doubled waves: own net, one more exact wave per line at the core (0.67 of it within half the inner radius). The note names
only the pinned and the hand-turning end and says there is no third path; the removal of the doubled waves is not mentioned.

**S8, medium. The bill is not the whole.** The kind of line that works, if it is light's magnetic one, stores N^2/(8 alpha)=17.1 rounds outside radius a: 3.8e17 electron weights, 32 times the seas. The note's ledger says "not worked out"; page and section give 1.2e16 as the weight of end and shield. The verdict "not an electron" only gets stronger.

**S9, low.** Table 5: 0.00029 is a coarse-net value; exact 0.00045 (and 0.024, 0.18). Same ledger uses radius 3.5e-29 for the held end (4.0e13) and 1.75e-29 for the shield; at one radius it is 8.1e13. Net leak 0.0004 to 0.0006 against e^-5=0.0067 is not commented on.

By-head line for the next step ("half an electron weight"): for an open wall with the end at distance h second order gives 0.025 N^2 per face and round of h, not 0.265; own field of a magnetic line at the electron's length would be 17 electron weights. Not supported either way.

## Protected or only checked?
The count on each closed face is an index as long as the bias has no part along tau_y; the pair may split only by leakage. A part m5 along tau_y lifts the two faces to +m5 and -m5 with no wall factor (exact: rates sqrt(E^2+m5^2)).
The measured bias has four numbers, so that direction is there.

## Verified directly / inferred
Directly: levels, splitting for unequal strengths, both end conditions, count on own net, 0.265/0.673 (own, and Borokhov-Kapustin-Wu read: per complex two-component flavour, sum with exponential cut, vacuum set to zero), finite walls, hole with and without rim, electric line, flat wall.
Inferred: second-order cost beside a flat wall; pipe through a wall near one depth (exact decay rate, simple prefactor); overlap case (profiles by hand); foam statements by counting sign changes.
Not checked: their quarter turn and net holes by rerun; graphene and percolation sources; the first step beyond arithmetic of 26.63 ppm, 1.1656, 157,000, 4.0e13, 9.08 TeV against known values.
