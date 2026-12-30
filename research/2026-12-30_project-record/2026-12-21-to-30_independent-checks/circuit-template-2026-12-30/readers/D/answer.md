# D. A mirror at a black hole

Units are G = c = M = 1, l = 2. "Pitch" means the slowest tone's pitch over that of Einstein's hole without spin (0.37367 - 0.08896 i, Q 2.10). blind.md was written before I opened a project file. The script reruns exactly.

## 1. The plan's sentence is about another object than the books'
**Said** (PLAN.txt:403): "AVE-Core's books put theirs at 7 GM/c². There the hole would ring at 0.4 to 0.6 of its pitch, and the pitch heard is right to 4 %."

**Found.** The place is the books': "The shear/bulk channels **reflect totally**" at r_sat = 7GM/c² (claim-quality.md:104, 122, 123, 127). The ringing isn't. The script puts a mirror into Einstein's empty space. The books have a medium whose stiffness for sideways waves falls to nothing at 7. They give two ringings, and the plan names neither:

- **The rule 18/49** = 0.3673 (claim-quality.md:196-200), pitch 0.98, Q 2. It isn't a solved wave: l wavelengths of a "surface wave" run around a circle at light speed (scale_invariant.py:428, orbital_resonance.py:388-389, 453-456). The circle is at 49/9 = 5.44, inside their own wall, where they say such waves can't run.
- **Their own wave equation.** The echo file quotes a band from a "certified axial pole" (echo-delay-v2 result:235-239). Read back, it is 0.2648 - 0.1439 i: pitch 0.71, Q 0.92. I solved flat space with stiffness sqrt(1-(7/r)²), constant density and a free surface at 7, and got the same number to four digits.

So this sum doesn't strike the books' rule, and their own wave equation doesn't give that rule: it misses Einstein's pitch by 29 %. In the files here it is solved for the odd kind, without spin, on one of two density branches (the other: "ROOT-NOT-CERTIFIED").

**Verdict:** STANDS ONLY IF the sentence says "a perfect mirror in Einstein's empty space, no spin". As a statement about the books it isn't fair. Sure.
**Rests on:** B (Einstein's field up to the mirror), P (perfect, still mirror), R (measured pitch, read through Einstein's law for a spinning hole).
**Mend:** "AVE-Core's books put a mirror for gravity's waves at 7 GM/c². In Einstein's empty space, without spin, a perfect mirror there would ring at 0.4 to 0.6 of the pitch. The books don't use that space: their rule gives 0.98, and their own wave equation, for one kind of wave, gives 0.71 with a Q of 0.9."

## 2. "The conflict stands for a mirror outside the edge" is too wide
**Said** (PLAN.txt:478; README.md:53).

**Found.** The counter-case wasn't tried, so I tried it. With slope zero at the mirror, the slowest tone lies within 4 % of the open pitch for r of about 2.85 to 3.5 (odd) and 2.75 to 3.3 (even), with Q 2.3 to 3.1. The damping time is then 12 % or more too long, which narrowly strikes these two. With another phase (dpsi/dr* = 0.04 psi, odd) at r = 3.5, pitch is 0.98 and damping time 0.99. At 3.3 they are 1.01 and 1.03. The slowest tone can't tell such a mirror from an open hole. Whether other tones or echoes could, I didn't work out.

At 7 the conflict in Einstein's space is firm: over all phases I scanned (odd), the pitch never passes 0.64.

**Verdict:** STANDS ONLY IF limited to the two places tested. Sure for no spin; N with spin.
**Mend:** "The conflict stands up to 0.1 GM/c² outside the edge, by echoes, and at 7 GM/c² in Einstein's space, by pitch. Between them it isn't shown: at 3.3 to 3.5 GM/c² a mirror of the right phase copies the slowest tone."

## 3. Does the script carry "0.4 to 0.6"?
| Mirror at 7 | all tones found | pitch | Q |
|---|---|---|---|
| odd, psi = 0 | 0.1419 - 0.1653 i | 0.38 | 0.43 |
| odd, slope = 0 | 0.2201 - 0.0703 i; 0.0569 - 0.2137 i | 0.59; 0.15 | 1.57; 0.13 |
| even, psi = 0 | 0.1342 - 0.1596 i | 0.36 | 0.42 |
| even, slope = 0 | 0.2112 - 0.0683 i; 0.0515 - 0.2043 i | 0.57; 0.14 | 1.55; 0.13 |

I counted zeros over the plane (real up to 1.3, minus imaginary up to 0.85). There is no slower tone, so five guesses were enough, by luck. The odd kind alone doesn't carry the claim: a merger's main tone (l = m = 2) is of the even kind. The even sum closes that gap.

**Verdict:** STANDS, as rounding of 0.36 to 0.59. Sure.
**Mend:** add the even kind and a zero count to the script.

## 4. "Reflection -1" needs its quantity
**Said** (out_mirror_ringing.txt): "reflection -1" for psi = 0, "reflection +1" for slope = 0.

**Found.** That is the sign for the odd master function. For the odd kind the strain goes with the slope, so -1 of the strain is nearly slope = 0. For the even kind it is nearly psi = 0. A metal wall does the same: -1 for E, +1 for B. With the wall's own metric held fixed I get 0.50 (odd) and 0.34 (even). A stress-free wall, which is what the books describe ("free surface"), is odd psi = 0 and even slope = 0.

**Verdict:** BY LABEL. The range covers both signs.
**Mend:** print "psi = 0" and "slope = 0" instead of the signs.

## 5. The ledger row "A wave falling onto a horizon" skips the hump
**Said** (PLAN.txt:574 on): in "All it came with", stored "At least 99.65 %", out "Under 0.35 %".

**Found.** A wave from far away meets the hump near r = 3.3 first. At the ringing's pitch (no spin, l = 2) the hump lets 47 % of the power in and turns 53 % back. So the row is false for that wave. I didn't read the paper behind the 0.35 %.

**Verdict:** STANDS ONLY IF the wave is already past the hump. Sure (T, from Einstein's field).
**Mend:** "A wave that has reached the edge of a horizon".

## 6. What stands
- **"Right to 4 %"** STANDS (R). GW250114 (arXiv 2509.08099) gives 0.02 ± 0.02 for the pitch and -0.01 +0.10 -0.09 for the damping time, 90 % credible, against Einstein's hole with the weight and spin read from the inspiral.
- **"Q of 2.1"** STANDS ONLY IF "without spin" is added. The heard tone (251.7 Hz, 4.09 ms) has Q 3.2.
- **Echo delays** STAND: 0.209 s at 1e-31 m and 0.230 s at a Planck length, for 63 suns, no spin. A full mirror's echo wouldn't be faint: one pass outward leaves 0.68 of the amplitude at that pitch.
- **"Exactly at the edge the echo never comes"** STANDS (T, still mirror).

**Energy.** With a perfect mirror, all that the merger leaves outside goes out, and no gap needs paying. At 7 the mirror stands outside the hump, so nothing holds the wave in.

**Limits.** No mirror was worked out with spin, though the holes heard do spin. That is the largest open condition here. After the blind part I made one web search, for arXiv 2610.12429, which my sheet didn't clearly allow, and saw only its title.
