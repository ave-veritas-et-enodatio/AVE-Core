# Audit: back reaction of light on the moving unit

## Bottom line
Every number in the RESULT reproduces. Eight frozen tests hold and B4 fails, as reported. The frozen tests and
thresholds were not moved. Four things in the words or the extra numbers are wrong or too strong (below).

## What I ran (all in /home/user/audit/run2/backreact/)
- own.py, run_own.py: own net from textbook I4_132 positions, own ten-ring search, wave-vector (Bloch) sums. Saved code uses
  whole real-space blocks, so the method differs. L = 6 to 48. Outputs own_out.json, own_out2.json (summ.py tabulates).
- check_real.py: brute-force real-space check of my formula, L=3, agreement at about 1e-15.
- own_verdict.md: verdicts written before the saved scripts and RESULT were opened.
- rerun/: saved scripts unmodified. All four JSON files reproduce with no entry differing by more than 1e-12 (rerun/cmp_outputs.py; run times excluded).
- tail_own.py, tail_own.log (written AFTER reading the RESULT): infinite-net tail by spherical quadrature, and large-L limits.

## Frozen tests, own numbers
| test | own verdict | numbers | could it have failed? |
|---|---|---|---|
| V1 | pass | 0.045702 turn at L=10 | method check; target was already known |
| V2 | pass | 0.8699 alpha (line in 1/L), 0.8688 (large-L fit) | method check; the same lattice sum summed on blocks |
| V3 | pass | 0.9549, 0.9745, 0.9836 | yes, narrowly at L=6; it is the lattice bending |
| B1 | pass | waves 0.2033 alpha x 3t, bound 3 | weak: bound is 15 times loose; sent-and-returned term is exactly 0 at rest |
| B2 | pass | 0.1539, 0.1740, 0.2266 %; L=8 to 10 moves 0.6, 0.8, 1.2 % | yes, though the size bound is loose |
| B3 | pass | ratios 408, 93, 47; 1721 | decided by the chosen U and t |
| B4 | FAIL | strict wave number 9.35, 10.36, 12.04 %; with the shell at exactly 10 d 11.2, 12.3, 14.2 % | yes, and it failed |
| B5 | pass | 1.5e17, 3.1e16, 9.3e15 | no real risk: 1/t at the grain's energy scale is put in |
| B6 | pass | slope 1.273 alpha; 1.10 x (4/3 infinite-net still), 1.19 x same-block still, limit 1.19 | yes, wide band |

## Discrepancies
**D1 (medium). The extrapolated sent-and-taken-back inertia is too low.** RESULT 2.3 gives limits 1.49, 1.44, 1.32 alpha
from a line in 1/L^2. Leaving out the q=0 wave from a sum that goes as 1/q^2 gives an error going as 1/L, not 1/L^2. My blocks
already pass those "limits" by L=24 (1.520, 1.463, 1.344 at L=24; 1.545, 1.484, 1.363 at L=48, k near 0). Limits: 1.568, 1.503, 1.382.
Hence the headline "1.65 to 1.47 times the still field's energy" compares an L=10 inertia with an infinite-net still energy.
Consistently in the limit it is 1.80 to 1.59, or 1.35 to 1.19 times four thirds, not 1.24 to 1.10. The RESULT marks the limits "extra"; the ratio is in the headline list.

**D2 (medium). The added inertia is not one pure power of wavelength.** The headline says the share follows 10.2 (d/w)^2
and that "a pure power has no length in it". That formula was derived for the jitter term only. The total is a 1/w^2 part plus a 1/w part.
The RESULT's own table contradicts the formula at 20 d: 3.7, 4.4, 5.4 % against 2.6 %. On the infinite net at 80 d the total is
0.26, 0.52, 1.01 % against 0.16 %. The two parts become equal near 8 to 10 d for t=1/12, 20 to 28 d for t=0.025 and 80 to 160 d for t=0.005.
So the sum has a bend, at a length set by the hop. This does not show a slow envelope: both parts are smooth powers and
the 1/w part is exactly the ordinary field of a moving charge (my in-band part matches 4 alpha k/3pi to 0.1 % beyond 40 d).
But the argument given for "no size" does not hold as written.

**D3 (medium). "Inertia and rest energy stay unrelated ... 47 to 1,721" reports a choice of inputs.** The ratio is essentially (1/t)/(U/2-3t+0.0063),
with U and t put in by hand. The model's own range J <= U/6 allows other U: at the edge the ratio is 2 at U=4.9, exactly 1 at U=6.9,
and 1/2 at U=9.8. B3 would fail there. The unrelatedness is real (two free constants), but B3's pass does not test it, and the RESULT does not say so.

**D4 (low). The B4 miss is understated for the genuinely new part.** The RESULT says the jitter term is already in every earlier hop,
and is not new weight. The new part alone has 20 to 21 % from waves over 10 d on the block (stated only in 2.7), and 24 to 26 % on the infinite net.
For the total, the infinite-net shares by wave number are 11.1, 12.8, 15.5 %, so B4 fails at every hop without the edge-shell question.

**D5 (low). Agreement of three wave vectors to 1e-13 is listed as a check.** The three are equivalent by the crystal's symmetry,
so it tests round-off only. The next two distinct wave vectors, which I tried, change the L=10 inertia by under 0.5 %.

**D6 (low). B1 and B5 are reported without saying how little they risked** (see table).

## Code review
No hard-coded answer, loosened tolerance, swapped test or hidden failure. The saved run measures wave length by frequency, which puts the shell at exactly
10 d on the "longer" side; the RESULT discloses this and gives the other reading. At U=0.25 only t=0.005 is in range; also disclosed.

## Verified directly / inferred
Directly: all nine test outcomes and their main numbers, the exact zero at rest, the large-L limits, tail shares, unit conversion
(7.72e14 electron rest energies at 5e-28 m), and that jitter is <a^2>/2 at every hop.
Only by rerun or reading: the gauge cancellation script, that the frozen file preceded all computing (git shows the commits 11 minutes
apart, frozen first, frozen file unchanged since; it cannot show when computing began), the four-thirds and g=2 textbook statements, and the earlier notes' F.
## Limits
Second order in charge, one unit, no pairs. I took the frozen model as given and did not judge whether it describes nature.
