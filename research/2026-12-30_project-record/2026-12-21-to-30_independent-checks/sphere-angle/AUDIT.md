# Audit: One angle on each sphere (key sphere-angle)

## Bottom line
All six frozen verdicts follow when the frozen method is applied, and every quoted number checked reproduces. "Moves with light free" holds, but S1 and S3 largely follow from assumption A. "Not yet the electron" holds, and S5 alone carries it. The words "for every J and I" on weight, and "less than twice its rest energy", hold only below an ESTIMATED edge J=U/6 in first order. My Monte Carlo finds the light-free state going on to about 0.24 U, with a much smaller rest energy there.

## Procedure
Own verdicts were written (own_verdict.md) before the scripts, output or RESULT were opened. The frozen file is identical to commit 0d648e1 (13:44); the result commit 58348c1d is 13:57.
For definitions I read two earlier frozen notes. A grep for the inputs T and f also showed me a few lines of the earlier whole-turns result.

## What I ran (all in this folder)
- own.py: srs net from Wyckoff positions, my own ring search (no ring below 10; 6 ten-rings per cell), C, D, ten motions, 96^3 band survey, T, G(0).
- own2.py: exact diagonalisation of a closed ring of contacts for the second-order formula; exact small clusters of counts for the unit's rest energy.
- own3.py: constants and S4-S6 arithmetic. cone.py: slopes at crossings.
- wolff.c: Monte Carlo of the count/angle model with the contact field left out (256 and 864 spheres, srs net, time step 0.2/U, not extrapolated).
- rerun/sa_sums.py unmodified: sums.json byte-identical to the saved one. Script and numbers in the RESULT appendix match.

## Tests
| test | own work | real test? |
|---|---|---|
| S1 holds | agree (paper) | No. exp(ib) with [theta,pi] and whole turns is a charge hop by construction; A was chosen for it. RESULT says the angle is put in, not that S1 could not fail. |
| S2 fails | agree, 1.4e-15 at 600 wave vectors | Standard identity (Anderson); the frozen note already predicted it. |
| S3 holds | agree; formula matches exact ring to about 1e-4 relative | Mostly built in: M2 forbids a rest-frequency term while the counts are gapped. RESULT section 4 says nearly this. |
| S4 fails | agree for first order and J<=U/6; not shown nearer the true edge | could have gone either way near the edge |
| S5 fails | agree: curvature 1/2, inertia 1/t | real |
| S6 fails | agree for first order and J<=U/6 | a one-band hop always has a ceiling; built into the frozen method |

## Discrepancies
**D1 (medium).** Rest energy "above 0.869 alpha hbar c/d for every J and I" and span "less than 1.994 times rest" rest on first order in J plus an estimated edge U/6. Monte Carlo rest energy without the field, in U: 0.228 at J=0.167U, 0.18 at 0.19, 0.13 at 0.21, 0.067 at 0.23 (stable from 256 to 864 spheres, so still gapped there), 0.03 at 0.25 (one size only). First order gives 0.155 at 0.23. So the light-free range goes past U/6 and the rest energy falls toward zero at its end. At 0.23U the span over rest is of order ten, not two (span itself estimated). Also, the self-consistent argument used for the edge itself gives omega^2 = U^2/4 - (JU/2)eps, zero rest energy at its own edge.
What this does NOT show: that S4 passes. The field energy f was not in my Monte Carlo. Falling below f, let alone to 1.3e-15 hbar c/d, would need the last sliver before the edge with the field included, and extreme tuning. That it can be reached is an inference from standard theory; a weak jump at the edge could stop it. S4 should read "fails in first order below J=U/6; not examined nearer the edge".
**D2 (low).** RESULT section 4 says that including the field moves the edge to W/6. With that edge its own formula gives a rest energy of 0.68 to 0.79 f as U goes to 0, contradicting "above f for every J and I". Conclusion on S4 unaffected (d falls only from 2.45 to about 1.7 fm).
**D3 (low).** Section 9 says the largest group speed sits at a straight-line crossing and each grid approaches it from below. The maximum sqrt(8/3) is at (1/6,1/6,1/6)2pi/A and its equivalents, where the four levels are all distinct (-1.732,-1.070,0,2.803). The unshifted grid hits it exactly. The value is right.
**D4 (low).** Section 9 says two radii remove the next term in the curvature. The script uses weights 16/15,-1/15; the right ones are 4/3,-1/3. That is why it quotes 0.49998-0.49999; correct weights give 0.49999999998. The exact 1/2 stands.
**D5 (low).** Section 6 point 1 presents a band that ends as the general consequence of a whole count that hops. Near the edge the same model is expected to give E^2 = rest^2 + (v hbar k)^2 at small k, with the unit's own speed v, not c. S5 still fails, since v=c needs a choice. (Inference from self-consistent theory.)

## Verified directly
S1 algebra; S2; second-order formula; levels, ranges, slopes, curvature 1/2, top speed sqrt(8/3); F=0.998503; constants; d=2.448 fm; 4.9e12; 1.738 and 671 fm; 1.994; 0.612; maximum slowing 0.0123; Monte Carlo above.
## Only inferred
G(0) to full digits (my grids 0.76870, 0.77545 are consistent with 0.7822) and T extrapolation (0.06531 on a 24^3 grid); T and G0 are typed into the saved script from the earlier result. Light's bound 5e-28 m was taken as given. Behaviour with the field at the true edge. Literature statements were not checked against the papers.
