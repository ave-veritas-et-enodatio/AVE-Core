# Q1 worked blind: does a two-state part at each corner make ends exclude, for 2, 3, 4 and more, with rings, pairs and turning?

Own code only. Read: `src/QUESTION.md`, `src/prereg.md`, sections 9CG, 9CJ, 9CK, 9CL, 9CM, 9CN, 9CU, 9CV, 9PL, 9PM, 9PN (start), scripts `fp_*.py`
(read, not used). Nothing else of the project was opened.

## 0. How I read the table (fixed before any run)

Words: corner v, seam e = (u,v) with a fixed arrow u->v, n_e the unit vector along it. F are the ends' operators.

**Ends before the part is added.** The note's list of what is "put in" names no rule for two ends on ONE corner. Section 9CL names one ("the voxel's own
rule for two charges"), 9PL says "what is left of exclusion is a rule inside one voxel", 9CG had "at most one on each". So I keep it as a switch:
 - ends on DIFFERENT corners always commute before the part is added (they share);
 - on ONE corner: (a) *own rule*: ends of different sort or spin trade with a minus, no two alike. This is a finite local table on one corner.
   (b) *none*: plain bosons, any number. (c) at most one end a corner.
 By hand (below) the table needs (a). (b) and (c) are run as controls.

**Part.** gamma_a = "turn by T_a = exp(-i 60deg tau.n_a) if the corner holds an even number of ends before the crossing, by T_a^+ if odd" (9CG's rule: right when
the count becomes odd, left when it becomes even). The note's and the sheet's words ("in: forward, out: back") say the same only while a corner has
at most one end. I run the words of the sheet as a control ("literal").

**Tied state.** |s_uv> = (sigma.n_uv epsilon)/sqrt2 on (half at u, half at v) [ties T], or epsilon/sqrt2 [ties C, "simply cancel"]. Both change sign when
the seam is read the other way: |s_vu> = -|s_uv>. "A step along u->v leaves |s_uv>" then means: a step u->v carries X_uv = |s_uv><0| + |0><s_vu| =
|s><0| - |0><s| and a step v->u carries X_vu = -X_uv. With exclusion put in by hand the sheet's X = |s><0|+|0><s| (alike from both sides) is right, as in fp_corner.py.

**Pairs** c+ at the head, d+ at the tail with sigma.n epsilon, minus the same with c and d exchanged. **Rings** -K prod X (by hand), with the part: the same moves an
end makes going round, without the end. **Whole units** by parity of (lit seams + ends) at each corner. **Turning** A L_v(L_v+1).
**Odd number of electrons**: on a closed piece the number of ends is always even, since every seam has two halves. So for 3 electrons one corner (number 0) has to be let
to hold an odd count: a line that leaves by the fourth seam. Its half is taken as outside and costs nothing (switch: count it, too).

**Tables compared.** E: exclusion by hand, no part. S: ends that share (true bosons, any number). P: part. R: reading rule. EX: part and an extra minus by hand for each trade.

## 1. What I expect (written before any run)

1. *By hand:* gamma_a^2 = 1, gamma_a gamma_b = -gamma_b gamma_a, so W_e = gamma_{u,e} gamma_{v,e} square to 1 and anticommute just when two seams share one corner. With the directed
   footprint W_e X_uv has exactly the algebra of (Klein factors) x X_e of true excluding ends. So P = E tensor 2^V (V corners) for EVERY A, K, r, p, price, on every net
   with at most four seams a corner, and R = E without a surplus on every net. Expect agreement to 1e-10 in the levels. Turning can not break it, since L_v touches
   neither the count of ends on a corner, nor the lit/dark pattern, nor the part.
2. So "up to what firmness" is no question about the part. It is one about what ends-with-footprints do in table E itself. Expect: with ties the trade sign turns over once a
   corner is so firm that an end's half is tied to a seam's half. In the limit L_v = 0 two ends at one line have the line's sign -1 on top, so E would there behave as sharing and S as excluding.
3. Threshold (extra minus: all spins alike lowest) on the tetrahedron at r = 0.6 K: guess A/K between 2 and 6 for N = 2, lower for N = 3 and 4 (1 to 4). Prism, pyramid: similar, within a factor 2.
4. Undirected footprint with the part: exact failure on odd rings already at A = 0 (steps get a quarter turn). Literal in/out: right for one end a corner, wrong as soon as two sit on one.
   No own rule on a corner (plain bosons + part): wrong for N >= 2 already on the tetrahedron.
5. With pairs at the price 3r and p = 0.7 K: thresholds move up a little, since pairs hold the seams too.


---
# 2. Log (who did what, what went wrong)

**First attempt** (15:09Z to 15:24Z) wrote sections 0 and 1, `piece.cpp`, `piece.py`, `test_brute.py`, `exact.py`, `scan.py`, and was cut off. **Second attempt** (from 15:24Z) read all of it and kept it.
Slips found and mended, wrong outputs kept in `old/`:
- `scan.py`: the rows S = 1.5 for N = 3 were wrong from A/K = 0.05 on. Rounding lets levels of another total turning in, and they grow in the run if they lie lower.
- `test_brute.py` stopped at table PL, which the brute code did not have. Added; it now agrees too.
- My first `thr.py` could stop on a level that is not the lowest near the crossing (seen because the "lowest" level fell when A rose, which can not be). Its thresholds for 4 ends on the tetrahedron and for the pyramid were too
  high by 1 to 5 in 100. Replaced: every total turning S is started from a vector of that S and followed for itself, and is projected on S again every 12 steps where a higher S lies lower.

- One stored level (E, N = 4, S = 0, A/K = 30) came out at -9.86, below its value at A/K = 10, which can not be. Since then every kept level is worked out again from its own vector, and `check_rise.py` tests all stored branches: they must rise with A and
  be concave. 464 levels, one break left, and it is understood: at A = 0 exactly the ties of the seams are kept, so a run started with all seams tied can not reach untied ones (E, N = 4, all alike, A = 0: -4.0 is the lowest with tied seams, not of all).
- **Outside my own work:** twice (about 16:09Z and 16:20Z) I stopped my own queues with `pkill -f e.sh` and `pkill -f b.sh`. The dot matches any letter, so these patterns also fit "claude/shell" and "bash" and must have hit shells of other workers on this
  machine that were running just then. Python programs that they had started went on; loops and queues of shells may have stopped. Whoever ran a queue at those times should check that it is complete. After that I stopped things by process number only.

# 3. The codes and how they were tested

| file | what | tested by |
|---|---|---|
| `piece.cpp`, `piece.py` | the full table: ends (of one kind and its opposite), five states a seam, two states of the part a corner, whole units, rings, pairs, turning; either tie; all tables | hermitian to 1e-13 (`test_basic.py`); against a second, separate code of plain Kronecker products (`test_brute.py`: out/test_brute*.txt, 42 cases on triangle and tetra; to 5e-14 where all levels were worked, else to the 1e-9 to which they were rounded); against free ends worked by hand (`check_free.py`) |
| `sz.cpp`, `szpiece.py` | second solver for ties C, one total turning S at a time, no part | lowest levels against piece.cpp to 2e-10 (`test_sz.py`); S kept to 1e-13, branches found among all levels with the right number of copies (`test_S.py`) |
| `map.py` | the exact statement as an identity of operators | |

Pieces: tetra (4 corners, 6 seams, 4 walls), pyramid (5 corners, 8 seams, 5 walls, one of them a square), prism (6 corners, 9 seams, 5 walls, three of them squares), and "five" (five corners, all joined: ten seams, ten
three-sided walls, four seams on EVERY corner; no turning there). Also a triangle for tests. Corners with three seams have their fourth one shut.

# 4. The exact statement: the part gives exactly the table with exclusion by hand, 2^V times over

**Claim.** On any net with at most four seams at a corner: H(part) = G ( H(exclusion by hand) x 1 ) G^+, with 1 on the 2^V states of the parts and G a turning of the parts alone that depends only on which seams are lit.
It holds for all strengths of every step, pair and ring (each its own), any price, any number of ends, kinds and pairs, either tie, and ANY function of L_v at the corners, so A L(L+1) at every A and the note's F(L).
With the reading rule the same with no copies, on any number of seams a corner. **So the firmness A/K up to which the part does its job is without limit.** What ends at some A/K is a property of ends that exclude anyhow.

**Proof.** (i) With whole units the parity of the ends on a corner is fixed by the pattern l of lit seams. (ii) The terms of H are of two sorts. Price and turning leave l and the count on every corner alone. Steps, pairs and rings
switch seams. (iii) Write the excluding ends as f_v = (-1)^(ends on earlier corners) a_v, with a_v that anticommute on one corner and commute between corners (the corner's own rule). A step or a pair on seam e = (u,v) in
table E is then X_e x (sign j_e(l, direction)) x (product of two a's), in table P X_e x (sign of the footprint's sense) x (turn at u) (turn at v) x (the same product of two a's). (iv) Their ratio W_e(l) is a turning of the parts and does not
depend on whether an end goes u->v, v->u, or a pair is made or taken: the turn at v is T_e if the count there was even and T_e^+ if odd, whoever comes or goes; and j_e turns its sign with the direction just as the footprint |s_vu> = -|s_uv> does.
(v) W is flat on the cube of all patterns l. Out and back on one seam: T_e^+ T_e = 1 on both corners, and the two signs agree. Two seams with no corner in common: all commutes in both tables. Two seams with one corner in common: the
order matters by T_a^+ T_b = - T_b^+ T_a, which is the statement that T_b^+ T_a has no trace (half a turn), and in table E by the minus between two products that share one f-place. The two minuses cancel in W. Two seams with both corners in common: plus in both.
(vi) A cube has no holes beside its squares, so W_e(l) = G(l with e switched) G(l)^+ for one G. (vii) A ring is a product of crossings, so G carries it over as well. Turning and price do not touch the parts or l, so G passes through them. QED.
*What it uses:* whole units; at most four seams (two states carry at most four turns with T_a^+ T_b without trace for all pairs: the units 1, i, j, k); **the corner's own rule** (two ends on ONE corner, of any sort or kind, count minus: this stays put in
by hand, and for all 24 kinds together); **the footprint's sense** |s_vu> = -|s_uv>; **the part turned by the count** (forward when the corner's count becomes odd, back when it becomes even); the part itself pays no turning cost and nothing else sees it.
*If at most one end may sit on a corner the own rule is not needed* (P1c = E1). *Literal words* "in: forward, out: back" do not do (table PL), see section 7.

**Checked** as an identity on random vectors, with random strengths, random A between 0.3 and 3 K on every corner, parts set in any frame and of either hand (`run_map.sh`, out/map.txt): |H_P G x - G H_E x| / |H x| between 3.4e-16 and 5.4e-16 in all
35 cases; two ways to build G differ by at most 1.2e-15.
- all turning, five states a seam: part on the triangle (N = 2, 3 with a pair), tetra (N = 1 to 4, up to 1 pair, N = 2 also 2 pairs; ties T and C; up to 19.8 million states), pyramid (N = 2, 27.0 million); reading rule on tetra, pyramid (N = 2, 3, 4, and 2 with a pair), prism (N = 2, 3).
- nothing turning: part on tetra with pairs of ANY number (N = 2, 3, 4), pyramid (up to 2 pairs), prism (N = 2, 3, 4, 1 pair), five (N = 2, 3, 4, 1 pair).
- table E itself against free ends by hand (levels of q for every pattern of ring signs, added up): the 5 lowest levels agree to 1.2e-13 in ten cases, among them tetra with pairs of any number (out/check_free.txt).

# 5. The test with an extra minus: up to what A/K, and why it ends

**What "extra minus" has to mean.** If a minus is added for every trade of ends that exclude, they become ends that share, ANY number on a corner (table S). Then all spins alike must lie lowest. For A = 0 and no pairs that is proved on any net: with
r, K >= 0 no matrix element of H is positive, so the lowest state is the one with every end in the lowest wave, and its turning part is the one that is alike. By continuity it holds up to some A/K > 0 on every finite piece.
*The test misleads if it is done by halves, even with exclusion put in by hand:* with the corner's own minus left (N) or with "no two alike on a corner" left (S1), all alike is NOT lowest at A = 0 already
(tetra, N = 3: N has -7.0 against -5.8 K for all alike; N = 2 in S1 -7.6 against -6.4). With at most one end on a corner (S1c against E1) it works.

**Ties C** (halves simply cancel): the total turning S of the piece is kept, so there is a sharp crossing. Table S, r = 0.6 K, uniform:

| all spins alike lowest up to A/K = | N = 2 | N = 3 | N = 4 |
|---|---|---|---|
| tetra | 1.214 | 1.366 | 1.315 |
| pyramid | 1.142 | 1.264 | 1.234 |
| prism | 1.022 | 1.149 | 1.101 |

Error of the crossings: 0.002 (the secant), checked by the branches being monotone and concave in A (`check_rise.py`). Above the crossing the lowest S is 0 (1/2 for N = 3), at once and not step by step.
*With steps:* tetra, N = 2, 3, 4: 0.937, 0.998, 0.929 at r = 0.3 K; 1.483, 1.728, 1.799 at r = K; 2.144, 2.612, 2.943 at r = 2 K.
*At most one end on a corner (S1c against E1), r = 0.6 K:* tetra 0.976, 0.723 (N = 2, 3); pyramid 0.955, 0.810 (N = 2, 3; N = 4 stopped, not worked); prism 0.810, 0.819, 0.612 (N = 2, 3, 4).
*Random strengths* (each seam, wall and corner times 0.7 to 1.3), A/K = 0.3, ties C, table S: all spins alike lowest in 10 of 10 draws for tetra N = 2, 3, 4 (next S higher by 1.7 to 2.2 K), pyramid N = 2, 3 (1.6 to 1.9 K) and prism N = 2 (0.9 to 1.3 K). At A/K = 1 on tetra still 10 of 10 for N = 2, 3, 4 (0.15 to 1.2 K).

**Why it ends** (ties C). At the crossing (out/why.txt) the branch with all spins alike wins 2.7 to 6.4 K more from steps and rings, and holds sum L(L+1) = 3.3 to 5.4 where the other one holds 0.5 to 1.3. *Proved:* S <= sum of L_v and L(L+1) >= 2L for whole
L, so all spins alike (S = N/2, N even) pay at least N A, while a state with L_v = 0 on every corner pays nothing for turning. So on any finite piece **the crossing lies at or below (E_hard - E_soft)/N**, E_soft the lowest level at A = 0, E_hard that at
A without limit; tetra N = 2: 3.0, found 1.21. **The test ends for ends that exclude by hand just as for the part, at the same A/K** (section 4). What goes is not the minus. It is the loose half: on a firm corner an end's half cancels with a half of a lit seam, and
"all spins alike" is no longer a thing the ends can be. For a large net this bound says nothing, since E_hard - E_soft grows with the net.

**Ties T** (half-turned, the sheet's reading): the total turning is not kept, and no crossing was seen on the grid of A worked. The lowest level goes over smoothly. Measure: c = (S^2 - sum S_v^2)/(N(N-1)/4), which is what the ends' halves on different corners know of each other.
*Proved for either tie:* c -> 0 for A without limit, since S_u takes a state with L_u = 0 out of L_u = 0. Table S, r = 0.6 K, c at A/K = 0, 0.3, 1, 1.5, 2, 3:
tetra N=2: .750 .750 .639 .426 .219 .069 (half gone at 1.6); N=3: .750 .752 .675 .528 .352 .155 (1.9); N=4: .750 .753 -- .490 .248 .064 (1.7); pyramid N=2: .793 .790 .662 .424 .210 .064 (1.6); pyramid N=3: .793 .792 .693 .519 .332 -- (1.8); prism N=2: .833 .829 .644 .334 .152 .056 (1.4).
At A/K = 0.3 in random draws (tetra) S^2 of the ends is 0.995 to 0.9985 of that of all alike, 30 of 30 draws.
*Ties T at firm corners:* one step from or into a corner with no other lit seam leaves no overlap with L = 0 (the trace of sigma.n is 0), nor does a flat three-sided ring. So on tetra all energies go to 0 as 1/A (-1.70 K^2/A for N = 2) and the ends stand still. With ties C they keep half of a step (-1.56 K).

**The trade itself.** Two ends, spins alike, started on the two corners of one lit seam; Z = <start| exp(-beta H) |start> = D + X with the extra minus, D - X with exclusion (= with the part); X: all ways in which the two have traded. X > 0 at every A tried (0 to 30 K): the sign is that of ends
that exclude at every firmness. Its size X/D against A = 0, at beta K = 2: ties T, A/K = 0.3, 1, 2: tetra .95 .57 .07; pyramid .95 .53 .06; prism .92 .29 .02 (seam of a three-sided wall) and .94 .62 .19 (upright seam). Ties C: tetra .95 .74 .45; pyramid .95 .70 .39. Half is reached at A/K between 0.8 and 1.7 (T) and between 1.2 and more than 3 (C),
depending on beta K (1 to 8; a longer beta forgives more). *At 0.3 more than 0.8 is left in every case.*

**Three ends, the odd half.** On a closed piece the number of ends is even. For N = 3 one line leaves at corner 0; its half is taken as outside. If that half is counted on corner 0 as well (`tail.py`), ties C still turn over between A/K = 1.0 and 1.5, and ties T lose half of c near 1.6 instead of 1.9.

**With pairs** (tetra, p = 0.7 K, up to 1 pair, ties C, table S): the crossing moves UP, at price 1.8 K (= 3 r) to 1.46 (N = 2, from 1.21) and 1.62 (N = 3, from 1.37); at 3 K to 1.41 (N = 2). Read off straight lines between A/K = 1, 1.5 and 2, +- 0.03. With up to 2 pairs at A = 0 the gap is 2.36 K. N = 4, 1 pair, price 1.8 K: 1.57 (from 1.32); at A/K = 0.3 all alike lowest by 2.27 K.

**The note's own turning cost** F(L) = (4/3)p(sqrt(m^2+4L(L+1)) - m), K = 1.45 p, r = 0.6 K, ties C (`fl.py`): F(1) = 2 A means A/K = 1.30, 1.09, 0.92, 0.67, 0.41, 0.22 for m = 0, 0.5, 1, 2, 4, 8.
All alike lowest: tetra N = 2 from m = 0.5 up (not at m = 0: -0.14 K; at K = 1.5 p -0.02, at 1.4 p -0.26); N = 4 at every m; pyramid N = 2 from m = 0.5 up; prism N = 2 from m = 1 up (m = 0.5: -0.13 K). So on bare small pieces only m below about 1 is too firm.

# 6. The part against exclusion by hand and against sharing, lowest levels in K (r = 0.6 K, uniform)

| | A/K | ends that exclude by hand = with the part = reading rule | ends that share, any number |
|---|---|---|---|
| tetra N = 2, 3, 4, both ties | 0 | -7.6, -7.0, -6.4 | -7.6, -9.4, -11.2 |
| tetra N = 2, 3, 4, ties T | 0.3 | -6.0493, -5.5982, -4.9853 | -5.9186, -7.6616, -8.9251 |
| tetra N = 2, 3, 4, ties C | 0.3 | -6.0703, -5.6102, -5.0010 | -5.9102, -7.6394, -8.8850 |
| pyramid N = 2, 3, 4, ties C | 0.3 | -6.9342, -7.0371, -6.9018 | -6.8021, -8.6856, -10.0911 |
| prism N = 2, 3, ties C | 0.3 | -6.4339, -7.1180 | -6.3235, -8.0726 |

For tetra the part was also run as it stands (P, 16 times as many states: same six decimals, out/controls.txt). Elsewhere the first column is table E and section 4 says that it is P.
At very firm corners (A/K = 30, tetra, ties C) E and S lie at -2.040 / -1.584 (N = 2), -1.898 / -2.136 (N = 3), -1.985 / -2.045 (N = 4): there the sharing ends no longer win anything by crowding.

# 7. What the part does not do by itself (tetra, out/controls.txt)

- **No own rule on a corner** (plain sharing there, PB): wrong. A = 0: -6.4, -7.0, -7.6 K for N = 2, 3, 4 where exclusion has -7.6, -7.0, -6.4 (N = 3 agrees by chance).
- **"In: forward, out: back" taken literally** (PL): wrong as soon as two ends can sit on one corner: -5.658, -5.654, -5.913. Right with at most one end on a corner. Forward and back have to go by whether the count becomes odd or even.
- **Footprint without a sense** (X alike from both sides) with the part: a three-sided ring move is then minus its own reverse, so H is not even hermitian and such rings cancel. The same for the sense without the part. That is Q1870, on any net: n neighbors in a ring of n that trade places with a minus give (-1)^n when the order is turned.
- **At most one end on a corner:** the part alone gives E1 to six decimals (N = 2, 3, 4), with no own rule. With 24 kinds and 8 to 9 ends on a corner that is no way out.
- **The axes** (out/axes.txt). Half a turn for every way needs the four axes at the foam's own 109.47 degrees. The seams of Kelvin's net as the sheet gives it are straight, with 90 and 120 degrees between them: about THOSE axes the ways miss by 0.25 and 0.125
  (cosine of half the turn), ring moves are no longer their own reverse, and two ends on tetra lie at -7.29 K instead of -7.60. So the part's four axes have to be its own fixed frame (or the curved seams' directions right at the corner), one axis to a seam, in any frame and of either hand.

# 8. The lines of the note this bears on

- **Q1868 holds** (by hand and to 1e-15). One degree off in the angle: the cosine of half the turn is 0.0123 and not 0, a way is 181.4 degrees.
- **Q1869 holds, proved for every net with at most four seams a corner** (section 4: under G the ring moves are products of X, which agree, square to one, and multiply to one round a voxel, since each seam lies on two walls of it). Not run on foams here, only on five small pieces.
  Over is just one two-state part a corner: every level 2^V times. With the reading rule nothing is over.
- **Q1870:** the sign (-1)^corners for each alone holds on any net, by hand. The count of odd walls was not worked. **Q1871** not worked.
- **Q1872:** its first half holds (levels of ends that exclude for N = 2, 3, 4, pairs of any number, to 1.2e-13). Its second half holds only if "a minus for each trade" also covers two ends on one corner and lets ends alike sit together (then proved without pairs, for every draw; with up to 2 pairs seen,
  gap 2.36 K). With the corner's own rule left in place it FAILS already with exclusion put in by hand.
- **Q1873 holds** as far as worked: A/K = 0.3, r = 0.6 K: tetra N = 2, 3, 4 in 30 of 30 draws (ties C), S^2 over 0.995 of all alike in 30 of 30 (ties T); prism N = 2 in 10 of 10 (ties C), N = 3 with uniform strengths by 1.13 K, N = 4 from its crossing at 1.10 only (not run at 0.3). Trades keep the sign of ends that exclude and 0.83 to 0.99 of the size.
- **Q1874 holds, but only just, and it is not a line about the part.** The end of the extra-minus test lies at A/K = 1.21 to 1.37 (tetra), 1.02 to 1.15 (prism), 1.14 to 1.26 (pyramid), at r = 0.6 K, 3.4 times 0.3 and more. With weaker steps (0.3 K) it is 0.93 to 1.00, with at most one end on a corner
  0.72 to 0.98 on tetra: under 1. The sign itself is not lost at any A/K.
- Section 4 of the note, "Why it can not go wrong on a whole foam": right, and now with turning as well. "Ties plus a minus can turn exclusion into sharing": not for the part against exclusion by hand (identical); at very firm corners exclusion by hand does lie lower than sharing with two ends (tetra, ties C, by 0.46 K at A/K = 30),
  not with three (0.24 K higher), so what is left there is neither.

# 9. What I expected and what came out

1. As expected: P is table E 2^V times for all A. 2. As expected in kind. 3. **Wrong:** I guessed 2 to 6 for two ends on tetra and less for three and four. It is 1.21, and three and four hold a little LONGER (1.37, 1.32). 4. Right for the plain sharing and the literal words; the footprint without a sense fails harder than I had said (H is not hermitian).
5. Right: pairs move the crossing up, by 0.2.

# 10. Weakest places

- The half of the third electron's partner (N = 3) is a choice; the pieces' corners have three open seams where a foam has four, so seams are held by 2 walls and corners have fewer ways. The numbers of section 5 are for small pieces and are no numbers for a foam. Only section 4 is for any net.
- For ties T there is no crossing, only a smooth fading. "Half gone" is my measure.
- Section 4 leans on the corner's own rule. It is a minus put in by hand on one corner, for all kinds. The part does not make it.
- Nothing was worked in which the part itself pays for turning, or in which something can tell its two states apart. Then section 4 no longer holds.
- Sharing ends with pairs were cut off at one or two pairs. Without a cut and at a low price they have no lowest level.
