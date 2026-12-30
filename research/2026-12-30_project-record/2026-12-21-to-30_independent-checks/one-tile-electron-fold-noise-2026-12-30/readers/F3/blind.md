# Blind estimate, written before opening after_one_level.py, after_mirror.py or result.md
(known only: SHEET2.md and the task text)

1. Inside a stretch the 24-link grid treats four directions alike (symmetry of the grid), so noise there can only
   change the electron's step rule by a common factor and a mass. No shift of c_e against c_light from the bulk.
2. A fold is a plane defect. Noise of short waves (links long) sees it only within a layer or two. At long waves the
   only things it can leave on the plane, to first order in wave number, are  psibar g_t d_t psi  and  psibar g_i d_i psi.
   One mix is removed by rescaling psi at the plane, the other is T_tt: the fold looks to the electron as if it were
   thicker or thinner by delta_e (in links), and to light by delta_g. Nothing makes the two alike.
   So  dc/c = (delta_e - delta_g)/(length of stretch) = (1/137) * C / L.  Additive over folds: exactly 1/L in lead,
   corrections from one fold's noise reaching the next should fall faster (guess 1/L^3 or so).
3. Size of C. Noise on a link: e^2 <A^2>/2 with e^2 = 4 pi/137 = 0.092, <A^2> about 0.15 (plain rows, Feynman).
   Near a fold it differs by some 0.05 over one or two layers: 0.046*0.05*(1 to 4) = 0.0023 to 0.009 = (0.3 to 1.3)/137.
   The one-quantum piece usually takes back part of the contact piece. Guess |C| = 0.1 to 1, middle 0.3. Sign: unknown.
4. Price. Limit 2.5e-20 (tighter side): L > C*0.0073/2.5e-20 = 2.9e17*C, so 3e16 to 3e17 layers, middle 1e17.
   At 1.6e-27 m: about 1.6e-10 m (an atom), range 5e-11 to 5e-10. At 1e-31 m: about 1e-14 m.
   The author's 1e8 layers comes from the free wave's (kl)^2/L; the noise has no (kl)^2, so it is about 1e9 times dearer.
5. Points at random with a mirror every T: far from the mirror statistically alike in all directions; at the mirror a
   point and its image are correlated: again a plane defect, again 1/T with a number of order one. A repeat WITHOUT
   mirror would cost less (power, no plane).
6. Cancel by a setting: yes at each order, by changing the hop weight at the fold (one number). It must be right to
   (2.5e-20 * L) relative, and each kind of charged particle and light needs its own. "Nobody sets 19 digits": becomes
   19 minus log10(L) digits, per species, unless L alone is some 1e17.
Program plan: exact one-loop electron self-energy (rainbow + contact) and light's own shift from the electron loop.
Net as list of links, faces; momentum sums; check with mass shift of Wilson's rule on plain rows (known -0.3257 e^2),
gauge independence, zero shift for four like directions.

(Added after the sums, nothing above changed: found |C| = 1.37 for 24 links with folds, 1.3 for strewn points, so my middle guess 0.3 was four times
too low. 1/L, the plane picture and "no shift without a plane" came out. My 1/L^3 guess for the correction was wrong, it is 0.7/L^2.)
