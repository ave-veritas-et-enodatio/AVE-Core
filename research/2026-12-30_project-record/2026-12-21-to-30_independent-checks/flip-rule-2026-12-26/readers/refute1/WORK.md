# Skeptic's work (refute1), 2026-12-26

I had the readers' claims (their summaries) in my task text before starting, so I am not blind to their numbers. I open their folders only after
my own first sums. Question read from src/QUESTION.md only.

## Model as I read it
End operators O_m, one per corner and sort, hard core (O_m^2=0), trade signs eta(m,m'): electrons at two corners a, at one corner b, the same for two
positrons, electron with positron at one corner c, at two corners d. H = x*(number of ends) + sum over seams u_e*[ t e+e + s t p+p + e+ (n.sigma i sigma_y) p+ + h.c.],
u_e = +-1 (their ring products are the ring signs), total number of ends even (closed piece).

## Guess before any sum (with reasons)
1. b = -1: O(axis)^2 = alpha beta (1+b) O_up O_down. But b=+ is not a contradiction if up+down is itself forbidden: then the corner holds at most one
   electron and one positron. I expect this to be a legitimate extra family that the list of eight misses. Also a sign that depends on
   singlet/triplet of the two ends (trade with spin swapped) is isotropic; expect it to be a different law too.
2. Costly: a pair of seams at a corner is the smallest place where the trade matters: 4 moves, so 1/x^3. I believe 7/13/19/25 will survive.
   Weak spot I expect: "equal real cost turns the order" matches only the bottom of one electron's band. The pair strength's own change is of the same
   order 1/x^3, so the claimed -3 is not a full answer. Expect the claim to be convention, not result.
3. Light: exclusion lowest on 4-corner boxes and tree. Expect the numbers to hold within a few 0.001 on the tree; expect the error bar on the
   endless diamond number (0.165 +- 0.012) to be the softest: ring part taken one ring at a time at the point where the gap closes (x = 4t).
4. Switches: 1 order in 14 (5!*4!/8!) looks right; expect the count to hold. "All seams on one side" gives free fermions. 
5. Angle: tan^2(phi/2) = -1/(n1.n2) = 3 -> 120, 240. Expect to hold. 
6. Part 4: 0.0007 is so small that I expect "undecided" for the endless net.

## Files (python3 X.py, OMP/OPENBLAS threads 2, each < 20 min) - all own code; first sums (t1-t10, t13, nlce) made before opening the readers' folders
gcc -O3 -march=native -fopenmp -shared -fPIC lan.c -o liblan.so -lm      # for big.py
| script | what | result |
|---|---|---|
| core.py, big.py/lan.c | any trade signs on a finite piece; free fermions as check (1e-13) | |
| t1.py | 1/x^3 from one seam + pairs of seams | 7/13/19/25 - (6+2s)t^2 per corner; cost per pair of seams 1/2/3/4 for any angle; one end only: 28, a drops out |
| t2.py | ring of four; at most one electron AND one positron | flat square: -(4 s t^2 - 2a) as claimed; extra family: 14 (c*d=+) and 26 (c*d=-) at t=0, tie in a |
| t3.py | boxes of 4, all 32 ring sign choices, charges 0,+-2,4 | light reader's numbers to 1e-6 |
| t4.py, dfl.py, kfree.py | (- - -) on endless diamond and straight Kelvin net, ring signs searched | diamond -1.2901, -1.2064; Kelvin -1.3304 (s=+), -1.2158 (s=-); random ring signs average to the tree value (-1.2536, -1.2048) |
| nlce.py way s 4 | endless tree, up to 4 seams | (+-+) -1.111/-1.080; (--+) -1.029/-1.007; (+--) -0.962/-0.943 (Shanks, s=+/-) |
| kel.py +-+ s | Kelvin net: trees to 4 seams, square, square + one leg | (+-+) s=-: square part -0.054 alone, +0.046 back with one leg; s=+: below 0.001 |
| t7,t8,t9 | literal switches, all levels | 96/48/576 of 720; chain of three corners tells all ways apart: seams on one side = (- - -) with step turned, nothing else |
| t10.py, t15.py | turning thing: 1/x^3 and tree to 3 seams | const + (9-2st^2)cos2theta exact; lowest at 120 for both steps in the scan 90,105,120,135,180 |
| t11.py | light, extra family | tree -1.096 (s=+), -1.066 (s=-): 0.015 above (+-+), below (--+) and (+--) |
| t12.py 6 | Part 4 on the tree | -2.25/x^5 exact; light differences by Shanks -0.0011,-0.0005,-0.0008 (s=+), -0.0011,-0.0005,-0.0008 (s=-) |
| t13.py | c turned corner by corner; one electron's second-order move | +12 per corner, +1 per unlike seam holds also at t=.75; for a=+ the move v->u through w has the opposite sign |
| t6b.py, t18.py, t20.py | K_{4,4}: tries to make another way win at 1/x^3 | never; lead falls to 1.33 (labels i xor j) and about 1.1 by hill climb, from 6 |
| t16.py | boxes of 4: same REAL cost of an electron | see fair.txt: (+-+) lower each time at cost 2 and 5; at x=3 exclusion's electron costs 0, (+-+)'s 1.07-1.39 and cannot be brought to 0 |
| t19.py | boxes of 4 at x = 8 and 5, larger t | boxes_x.txt |
| t17.py | order on straight Kelvin net with the full list | s=+, t=.75: next is one-electron-one-positron exclusion (+7), then (+-+) (+8) |
Dropped: t6.py (slow; replaced by t6b), t14.py (too slow, stopped). First t6b.py wrongly took the t^2 ring part as odd in s; its own check line caught it.

## How the guess did
1 right (extra family exists). 2 numbers right; the "equal cost" turn-round is firmer than I guessed (box, t16) but remains a convention: for a=+ one electron's
band has the opposite 1/x part, so no real pair strength makes the two bands alike. 3 right. 4: count of orders right only for "free fermions"; for the question's
exclusion law it is 1 in 35. 5 right. 6: tree part confirmed, endless net undecided, as guessed.
