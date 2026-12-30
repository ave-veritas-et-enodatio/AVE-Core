# Blind answers, P1 (written before opening the page's section or the scripts)

1. Proof. Net of positive ohms, S = 1/2 sum w (f_i - f_j)^2, mirror t to -t, repeat L. A repeat plus a mirror always gives a SECOND mirror at L/2.
   Every spot above the mirror is nearer to an upper point than to its twin, so rooms never cross the mirror; the only links that cross
   are twin to twin (i, i'), wall in the mirror, weight w_i > 0. So the crossing part is DIAGONAL and positive. That is the mechanism.
   Between mirrors integrate out: half-repeat map R, other half its transpose. T = R*R, so z in [0,1], beat = -ln z / L real, one per z, no folding.
   Same at the closing mirror. Points lying in a mirror: cell cut in halves, fine too.
   What is needed: positive links + crossing part positive as a matrix. With links i to j' (not only twins) positivity can FAIL
   ([[0,1],[1,0]] has eigenvalue -1). So "any points" is true only thanks to the nearest-room rule.
   Light: Voronoi faces in the mirror are dual to flat four-sided loops i j j' i'. Choose zero on the twin links (always possible, they are a matching):
   term = w (A_ij - A_i'j')^2, again positive diagonal. OK, but only for loop quantities. Longitudinal levels: any gradient is free, det = 0 at every z;
   has to be fixed by hand, leaves z = 1 (still charge field). "Every wave" must exclude these and the constant.
2. z = 0. Number of beats = smallest number of parts through which every path across the repeat must go (Menger), at most the number of rooms touching
   the emptier mirror. NOT all parts: with N parts per repeat and L several spacings, only about one slab's worth N/(L/a). Rest never beat.
3. One law = -ln T / L. Read only once per repeat; inside, the number of parts changes, nothing beats evenly; cut at 0 or L/2: same beats, other shapes.
   Reach: w^2 as a function of k is analytic to z = -1, that is k = i pi/L. With an uneven pattern a gap opens there, so tail length about L/pi:
   reach GROWS with the repeat, strength small (square of unevenness). For an even pattern reach is under one spacing whatever L.
4. Order without repeats: at best one mirror, no repeat. Then T is a product of different steps, no eigenvalue per repeat, no conserved beat. Only through
   repeating stand-ins (approximants), limit not proven, and mirror stand-ins need choosing.
5. Theorem: Osterwalder and Schrader 1973/75; lattice gauge Osterwalder-Seiler 1978, Luscher 1977. Weights wall/distance, loop: Christ, Friedberg, Lee 1982.
   Known: reflection positivity on hypercubic. New at most: applied to a mirrored random net, easy corollary.
6. Without mirror: K(k,z) has z to 1/z* only. Expect complex z (decay plus turn). Long waves still exact at order k^2 since sum wall*distance n n = volume*unit
   (divergence theorem), so complex part should come in as a small share ~ (k a)^2 or higher; short waves clearly. A point inversion does not help. Space mirror gives pairs z, z*.
7. Third row: 120 directions = 600-cell; first uneven term degree 12, by SYMMETRY in the mean (H4 invariants 2,12,20,30), so power should survive several lengths;
   the coefficient not. Repeating stand-ins break the symmetry: uneven at degree 4 with small size. Mirrored random points have no such symmetry at all.
8. 19 digits: free waves, order k^2 exact for any points (divergence theorem), so nothing to set. With forces/noise the weights change with length: only the
   symmetry in the mean (time included) protects. For mirrored random points not protected. Noise that is still in space and lasts breaks it.
9. Ask of a material: the net is a resistor-like net in four directions; its solutions FADE with depth. The beat is the fade read as a beat (Wick turn).
   No material sitting in space does that by itself: parts would have to appear and vanish once per spacing, and the turn i is put in by hand. BORROWED.
10. Pumping: leapfrog steps tau1, tau2 uneven, space weight (tau1+tau2)/2: trace = 2 - s^2 u + s^2 u^2 t1 t2/4, growth for u between 2/(1+d) and 2/(1-d)
   (tau = 1+-d): band where the repeat holds half a wave. Property of taking wall/distance ohms at finite step (a stepped line with a mismatch), not of the clock:
   exact steps of one still law, however uneven, never pump. "Ohms alike" for all k is not possible with only near links: check.
