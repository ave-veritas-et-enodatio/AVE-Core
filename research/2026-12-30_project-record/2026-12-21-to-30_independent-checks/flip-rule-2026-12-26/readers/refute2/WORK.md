# WORK.md - refute2 (the skeptic). Units: pair strength = 1, energies per corner

## 0. Guess, written before any sum of mine and before opening the other readers' folders
(I had read QUESTION.md and the three claims as handed to me in the task, not their files.)

1. Endless nets, t=0.75, x=3: I expect (- - -) to survive for both step signs. Reason: at 1/x^3 it is lowest
   by 6/x^3 = 0.22 before rings, and the claimed gap (0.12-0.17) is much larger than any plausible error of a tree sum.
   What I expect to be weak: the size of the gap on Kelvin's net, and everything beyond first place.
2. Closed pieces: "lowest on closed pieces" is too strong as a general statement. The two-corner piece is a tie.
   I expect that at least one small closed 4-valent piece (double seams, triangles) or some x < 3 / t > 1 shows
   another way at or below (- - -). Reason: with short rings each way picks its own ring signs, nothing protects (- - -).
3. Charged sectors: at x=3, t=0.75 the bottom of the band is at x-4t = 0, so charged sectors are close. I expect them to be
   level at best, not lower, at that point; but lower for t > 0.75 (then the "vacuum" is a question of which charge is meant).
4. Part 4: difference 0.0007 on the tree out of 0.93 is so small that I expect the statement "a=- lies lower" to be
   true on the tree and undecided on real nets. I expect the closed pieces to give both signs.

## 1. Own code (no other reader's file opened before section 4)
- `ed.py` (+`app.c`,`app2.c`): any net, any exchange-sign table, exact lowest level by Lanczos. `t1.py`: (- - -) equals the
  one-body sum to 1e-13 in charge 0, 2, -2 for both step signs; b=- levels do not move when all directions turn, b=+ do; (c,d)=(-c,-d).
- `nets.py`: all closed 4-valent nets without self-seams on 2..6 corners, with random directions that add to nought.
- `t2_closed.py`, `t4_closed4.py`: closed pieces, all ring signs. `out_n3.txt`, `out_n4.txt`.
- `diam_free.py`, `kel_flux.py`: (- - -) on endless diamond and Kelvin nets (free fermions, wave-vector sum, ring-sign search).
- `tree.py`, `t5_tree.py`, `t10_tree4.py`: tensor network on the endless tree, energy by exact contraction = upper limit.
  Test: (- - -), s=+: D=18 gives -1.25252, exact -1.25512 (own recursion `tree_free`).
- `one.c`, `one.py`: Part 4 (one end per corner); test in `python3 one.py` against ed.py.
- `t9_ring4part.py`: strength of one ring of six inside its surroundings (cluster series for the logarithm). Test mode `free`.
- `t6_cost.py`: what one more electron costs in each way (diamond pieces, all ring signs +).
- `t7_kelvin6.py`: one cell of Kelvin's foam closed on itself, all 128 ring-sign patterns (14 kinds).
- `lb_free.py`: how tight strict lower limits from balls of the tree are.
Run `gcc -O3 -march=native -fopenmp -shared -fPIC -o app.so app.c; ... -o libapp2.so app2.c; ... -o libone.so one.c` first.

## 2. Results (pair strength 1, per corner; t = 0.75, x = 3 unless said)
**2a. Order 1/x^3 (exact sum, any net, any ring signs; `t11_costly.py`, `t12_scan.py`, `t13_k44.py`, `t14_climb.py`).**
Constants 7, 13, 19, 25 and the ring part come out as claimed; the ring formula equals the full fourth-order sum on K4,4 for all 8 cases.
Pieces of diamond (up to 16 corners) and Kelvin (12): the lead of (- - -) is at least 4.0/x^3; random nets 3.1. Hill climbing over
directions on K4,4 (every pair of seams in three rings of four) drives the lead to 0 only in the limit where all directions lie on one line and t = 0
(0.0002 left, never negative). With t = 0.75 it stays above 3.7. So no closed piece was found where (- - -) loses at high price.
**2b. Light electron, closed pieces, all ring signs, random directions (out_n3.txt, out_n4.txt; 121 cases + two corners).**
(- - -) lowest in every case; exact tie of all four ways on two corners (36 cases). Smallest lead at the light point 0.078.
SECOND place is not fixed: 23 of 121 cases have (- - +) or (+ - -) second, at the light point too
(four corners, s=+, shape 0: (- - +) -2.27182 against (+ - +) -2.27143; -2.39455 against -2.38403).
**2c. Endless tree (tensor network, upper limits, out_tree_p.txt, out_tree_m.txt), bond 18; exact (- - -) -1.25512 / -1.20482:**
| way | s=+ | s=- |
|---|---|---|
| (- - -) | -1.25252 | -1.20009 |
| (+ - +) | -1.10883 | -1.08075 |
| (- - +) | -1.03126 | -1.00779 |
| (+ - -) | -0.96694 | -0.94823 |
True values lie 0.003 to 0.005 lower if the error is like that of (- - -). Same as reader "light" (-1.112, -1.032, -0.969; -1.083, -1.010, -0.950).
**2d. Endless nets, (- - -) exact:** diamond -1.2901 / -1.2043 (all rings +). Kelvin (straight seams) -1.3302 (all +) / -1.2158 (best of 128
patterns of one cell; larger cells give nothing better) (out_kflux.txt).
**2e. Kelvin's net, the point no reader had done.** One cell closed on itself (6 corners, 128 sign patterns, `t7_kelvin6.py`):
(- - -) -1.43471 / -1.21628 (s=+/-), (+ - +) -1.20479 / -1.11010: lead 0.230 / 0.106. Mean of (+ - +) over all patterns -1.1102 / -1.0828 = the tree value.
Strength of one ring of four in its surroundings (`t15_square.py`), (+ - +), s=-: bare 0.112, with 1 leg 0.042, 2 legs 0.041 (log series) / 0.049 (plain).
Half a square per corner, so (+ - +) gains about 0.022, not the 0.053 of the bare ring. ESTIMATE for the endless net: (+ - +) about -1.12 (s=+), -1.107(8) (s=-),
lead of (- - -) about 0.21 (s=+) and 0.11 (s=-).
**2f. Charged sectors.** t=0.75, x=3: charge 2 lies far higher (out_n4q.txt, out_n3.txt), no missed vacuum. At t=1.5, x=3 the lowest level of
some pieces carries charge 2 for (- - -) and for (- - +): there "the vacuum" is not neutral. This never helps another way past (- - -).
**2g. Equal real cost (`t6_cost.py`).** Diamond pieces, all ring signs +: one more electron costs exactly x-4t = 0 in (- - -) at this point, but in (+ - +)
1.07 / 1.39 (4 corners, s=+/-) and 1.35 / 1.27 (6 corners). (- - -) with an electron that dear needs x = 4.3: level -0.90 / -0.89 on the diamond net,
against -1.11 / -1.08 for (+ - +) at x = 3. So at equal real cost of an electron at the bottom of its band the order is the other way round, by about 0.2,
for the light electron too. (Computed on 4 and 6 corners, carried over to the endless net: estimate, but the sign is far from the edge.)
At FIXED ring signs (all +) (+ - +) can also lie below (- - -) at equal x: 4 corners -0.6146 against -0.6055 (s=+), -0.7366 against -0.7122 (s=-).
**2h. Lower limits** (`lb_free.py`, test on (- - -) where all is known): balls of 5, 17, 53 corners give -1.77, -1.48, -1.40 for the true -1.255. A strict
limit that could prove the order at x=3 needs three shells or more. The order at the light point is computed, not proved.

## 3. Part 4 (one end per corner; labels a=+ / a=-)
Tree, tensor network bond 24 (out_tree4.txt): s=+ -0.92609 / -0.92678, s=- -0.90928 / -0.90999: a=- lower by 0.0007 both times (reader "angle" has the same).
Higher price (out_t17.txt): difference times x^5 = -0.83 (x=6), -1.35 (x=9) for both s: fits a limit near -2, i.e. the claimed -2.25/x^5, slowly.
Ring of six in its surroundings, net of four ports, s=+ (out_ring1p.txt; 0,1,2,3 legs): a=+ 0.0034 0.0010 0.0015 0.0014; a=- 0.0059 0.0011 0.0025 0.0019.
Two rings per corner: a=- lower by about 0.0007 + 2(0.0020-0.0014) = 0.002(1). s=-: rings 0.0002 or less, a=- lower by about 0.0007(5).
Check: 8 corners, all rings of six +, mean over 8 twists: -0.92354 / -0.93060; the ring strengths predict -0.9232 / -0.9306 (out_t8.txt). 10 corners (out_t8b.txt): -0.92375 / -0.93072 (s=+), -0.90966 / -0.90976 (s=-).
With the best ring signs this gives a=- lower by 0.0023 (s=+) and about 0.0005 (s=-) on the net of four ports.
Kelvin's net (`t16_square1.py`): ring of four with up to 4 legs, both series settled: s=+: a=- 0.0252, a=+ below 0.0003; s=-: a=+ 0.0229, a=- below 0.003.
Half a ring per corner: s=+ a=- lower by about 0.013; s=-: a=+ LOWER by about 0.010. So with the turned step the answer of Part 4 turns over on Kelvin's net, light electron too.
Lowest over both steps: a=- with the same step, on both nets.

## 4. After my own sums I read light/WORK.md and angle/WORK.md. No number of theirs was used above except for comparison.

## 5. How the guess did
1 right (lead even larger than thought on Kelvin). 2 half wrong: only ties, no closed piece where (- - -) loses; right that second place moves.
3 right. 4 right on the tree, and on Kelvin's net the sign does turn over for one step.

## 6. Weak spots
Tensor network values are upper limits on the tree only. Ring strengths come from up to 2-4 legs. Equal-cost numbers from 4 and 6 corners and one ring-sign pattern.
Closed pieces N=5 and random directions at N=6 were not run. Real (curved) Kelvin seams not treated.
