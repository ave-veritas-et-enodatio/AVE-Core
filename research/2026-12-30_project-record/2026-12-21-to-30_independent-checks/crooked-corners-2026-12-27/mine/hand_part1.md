# 157q part 1 by hand, Sun Dec 27 11:29:41 UTC 2026, before anything of the author's was opened. Checked by crooked4.py on three crooked corners, all five digits.
One corner, pulls g_a, steps t_a, unit directions n_a, price x large, at 1/x^3, no walls of three or four.
G = sum over the six pairs of g_a^2 g_b^2; *v = sum of g_a t_a n_a* (a vector); h = sum of g_a^2 t_a^2.
Above the flip rule with positrons alike:
positrons alike: (+ - +) G; (- - +) 2G - v^2; (+ - -) 3G - v^2.
other sign: (- - -) h - 2 v^2; (+ - +) G + h - 2 v^2; (- - +) 2G + h - v^2; (+ - -) 3G + h - v^2.
Invisible at even corners: v, as four equal seams at even angles add to nought there.
So: with positrons alike the closest rival (+ - +) *never* wins at any corner. (- - +) wins where v^2 > 2G. Turning the positron's sign pays where 2 v^2 > h, soonest: h = 4 g^2t^2 against v^2; two strong seams at an angle below a right angle will do.
v: a corner that is pulled sideways hands an end on sideways; the electron's own drift.
