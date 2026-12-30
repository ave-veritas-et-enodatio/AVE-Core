# Audit: gravity's waves (Q976, Q977, Q978, and that column of the table, Q982)

Order kept: test note first, own work and own_verdict.md, then scripts and outputs, then the result note, then sections 9DT, 9UD, 9WE.

## Answer in short
- **Does good order give gravity's waves a forbidden weight?** For a pattern that stands fixed and can be felt: yes, by some 39 powers of ten.
  Title, table and two lines of the living document drop the words "that can be felt". By the note's own rule 3 (places and moments are only names)
  its own count gives one number and light's pace. So "good order spoils" is a statement about a pattern that is felt. That a net of this kind
  *is* felt rests on one sentence "by head". I worked that sentence for the 24-neighbor net: a plain wave's rest noise alone gives
  0.20 to 0.21 beats a voxel, 1e77 times too stiff. So the conclusion stands for a fixed net with waves on it.
- **How many free numbers?** 10, 2, 1 are right only if moments may be renamed separately at every place. The note says "if voxels last: two".
  Cells that last mark a state of rest (the note's own section 3) and in section 9WE all share one now. Then it is **four**: strength,
  bending against sliding (sets the pace), swelling, slope of the pace. For small waves alone the count is five, on a cube six.
  If not the now but the cell lines are felt: six for small waves (five in the published theory of that kind).

## What I ran (all in this folder)
| script | what |
|---|---|
| own_count.py | 550 unknowns, linear algebra, six choices of what is a mere name, nine symmetries |
| own_modes.py, own_cube.py | which numbers set the pace; the third wave; direction dependence on a cube |
| own_masscount.py | which kind of order allows a weight at all |
| own_weight.py | formula from the action, sizes, a pattern that yields in a time tau |
| own_noise_stiff.py | stiffness from a plain wave's rest noise on stretched nets, walls = area over gap |
| own_mirror.py, own_marked.py | mirror test, 8 and 24 neighbors, five spring laws, wires in time 0.05 to 50 times as strong |
| rerun/ | copies of nl_gravity.py and nl_early.py: same output; eight_along.py: the case they left out |

## Q976
| names that are free | no symmetry | cube in space | round in space | all four alike |
|---|---|---|---|---|
| places and moments, place by place (**the note's case**) | 10 | 2 | 2 | 1 |
| places; moments only for all places at once (one common now) | 58 | 6 | 5 | 1 |
| moments; places once for all times (cell lines felt) | 150 | 7 | 6 | 1 |
| both restricted | 295 | 14 | 11 | 1 |

One common now, round: prices on sliding (KijKij), swelling (K^2), bending (R), pace times bending (N R), slope of pace (grad N)^2.
A law that also holds beyond small waves ties two of them (N times root g times R is one term), which leaves four. The published action
(Gumrukcuoglu, Saravani, Sotiriou 2017, arXiv 1711.08845) has the same four: M, alpha, beta, gamma, and only beta sets the pace of the two waves.
The other two give a third wave, c^2 = xi(2 xi - eta)(lambda - 1)/(eta(3 lambda - 1)) (own; agrees with the published formula), and show in slow
effects near the Sun and in the growth of space. On a cube the sixth number makes the pace depend on direction and splits the two waves (own_cube.out).
- Saved script: correct for what it computes. "Voxels that last" is only a printed label on "x, y, z alike, time apart, all names free".
- 9UD gives sliding and bending a price each. 9WE adds one on swelling. That is three, against two in 9DT's note. Neither names the slope of the pace.
- What survives: "by hand" in the table. A common now makes it more by hand, not less.
- Could it have failed? No, standard mathematics. The choice of what is a name decides the count.

## Q977
Own derivation: (c^4/64 pi G)(hdot^2/c^2 - (grad h)^2) - mu (h/2)^2, mu = kappa hbar c/a^4, gives hbar w = sqrt(16 pi kappa) hbar c l_P/a^2. Formula right.
- Which stiffness: against **sideways stretch in space at fixed room**. Stiffness in time gives these waves no weight (own_masscount.out).
- 1.846e16 eV at 3.5e-29 m. The note writes 1.9; its script prints 1.85.
- kappa = 1: 1.5e-16 eV at the electron's length (3.86e-13 m), still 1e7 too much; passes only above 1.1 nm (limit 1.92e-23) or 1.3 nm (1.27e-23).
- Limits opened: 1.92e-23 eV (GWTC-4.0), 1.27e-23 eV (GWTC-3), both 90 per cent. The note uses the weaker, newer one. Fine.
- Flow: a pattern that yields in a time tau has no weight at slow rates. If the yielding is lossy it gives a drag, m^2 tau = 9e25 per s for tau = one beat, and
  100 Hz waves die in 2 micrometers. If lossless, it adds to the price on sliding (9UD has that). Which of the two is not worked anywhere I looked.
- Only a way of drawing, or summed over all its stretched versions: no weight. Summing over place or direction alone does not remove it (inferred).
- Noise: 24 neighbors kappa = +0.20 to +0.21 in three directions of stretch. 8 neighbors +0.21 along the axes, but for a skew stretch the
  noise falls (about -1.6 at 0.06, -3.4 at 0.03, a kink, since new contacts open). So noise alone does not hold a cube in shape.
- Could it have failed? No, arithmetic.

## Q978
Own derivation: a shift in time turns round in the mirror. In any convergent sum with positive weights the mirrored table then has minus a square on its diagonal.
Round case: -(1/mu + 1/M)/(4k) at nought, mu sideways and M lengthwise. It fails for every net and every spring law. It also fails with wires in time
0.05 to 50 times as strong as in space (40 of 40 each). So "all four directions alike" is not the condition; "moments can be felt, in such a sum" is.
- 24 neighbors, springs along the wires: lengthwise fails at 100 per cent and sideways at 94 per cent (saved output; mine 100 and 96).
  8 neighbors, springs along the wires: the saved script does not run it. Places do not fail there (0 of 125), as nothing ties places from beat to beat.
- Gamma rays (Cline, Jeon, Moore 2003, opened): "Assuming only that ghosts interact at least gravitationally, we show that Lambda < 3 MeV". It is for
  waves of negative energy and positive chances, lighter than the cutoff, with a cutoff on momenta that marks a rest frame. 5.64e21 eV / 3e6 eV = 1.9e15, as the note says.
  The mirror test shows negative chances. Negative chances and negative energy are two readings of one sign, not two findings. The limit speaks to the second.
- Could it have failed? First part no. Last clause yes, on the skew cases.

## The column in the table
| row | judged |
|---|---|
| voxels that last and flow: by hand | right, understated: three ratios by hand, not one |
| good order, 24 neighbors: fails, they weigh | right for a fixed net with waves on it (kappa 0.2); the condition "felt" is missing |
| four ports and own beat: fails | same argument; stiffness of that net not worked by them or by me |
| only reflects: by hand | follows from the same count; not worked for that foam |
| flashes: on the mean | not worked; true only if no pattern is felt |
| netlist, no marks: if space forms | conditional, fair |
| netlist, time marked: by hand | fair; a marked now means the longer count applies |

## Faults
W1 medium. "With voxels that last ... it is two" (result section 5; Q976 "Holds"). Needs moments renamed place by place, which lasting voxels with one common now do not allow. Four, not two.
   "The same in every direction" is then also not true on a cube. 9UD and 9WE already use three prices.
W2 medium. Title, table row 2, living document rows 1233/8008/7538: "spoils", "fails", without "if it can be felt". Row 1233 carries the condition; the title, table, 7538 and 8008 do not.
W3 medium. Section 1, standard words: "A crystalline order in time gives the graviton a mass." Order in time alone does not. The weight is from stiffness against sideways stretch in space.
W4 medium. Table of section 8, Q978: "waves of places do not [fail]". Their own output has them failing at 94 to 100 per cent with springs along the wires. Fixed line's last clause is not reported, and was not run on 8 neighbors, where it is not so.
W5 low. "The net's own noise gives it far more (by head)" carries the whole verdict and was not worked. Mine: 0.20 to 0.21 on 24 neighbors, so true there.
W6 low. "Their energy has the wrong sign" was not tested; the test shows wrong-sign chances. The gamma-ray limit needs the other reading. "Where nodes can be felt" from the fixed line is missing in section 5.
W7 low. 1.9e16 should be 1.8e16 (1.846). "10^39 times what is measured": nothing is measured, it is an upper limit.
W8 low. Q977's formula holds only at rates faster than the pattern yields. Not said; for the flowing foam a possible drag is not mentioned.

## Verified directly
Counts, pace, third wave, formula and numbers, noise stiffness for a plain wave, mirror tests, abstracts of the four papers, reruns of two scripts.
## Only inferred
Lossy or lossless yielding; light's own noise stiffness (about twice a plain wave's on a net stretched along its axes); that a sum over all stretched nets really gives no weight; that a net with waves on it can not cancel its 0.2 by something else.
## Not checked
nl_ledger.py's rows outside waves; whether the six kinds are all; the two published sums over netlists; the four-port net's stiffness; other bounds on the weight than the two opened.
