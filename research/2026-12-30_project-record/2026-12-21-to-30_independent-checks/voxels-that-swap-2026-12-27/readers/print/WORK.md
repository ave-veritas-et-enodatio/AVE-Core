# WORK, blind second reader, folder run/print
Sun Dec 27 13:40:05 UTC 2026: sheets QUESTION.md and FLIP_RULE_SETTING.md read, SETTING_SECTIONS.md only its title so far. No sum done yet.

## 0. Guesses (before any sum and before any search)
G1 (part 1). A step gone twice the same way counts -1. A way over m seams gone twice: m minuses from the steps, m-1 reorderings of neighbours along the way.
   With minus between corners: (-1)^m (-1)^(m-1) = -1 whatever m. With plus: (-1)^m, so it shows how many seams there were.
   So at a swap and at a new voxel (ways of different length side by side) hand-over only for a = -. Plus: none.
G2. How many: handfuls, a sign per seam/corner = gauge freedom, times ring signs fixed by outer ones; unique up to a "re-naming" sign. Factors of a quarter do not rescue plus with one end; but a sign per corner might (c(v) with a gauge) - guess: a corner-picked sign fails too because every corner is passed both by long and short ways.
G3. Fairness: it is fair as a demand but it is a strong one (exact invariance under refinement = topological rule). It is close to putting spin and statistics in by another door: the -1 for "twice the same way" is the turn of the half unit; the refinement demand is what ties it to exchange. I'd say: the sheet's result is a lattice spin-statistics link; needs the minus footprint as input; the mirror case (no sign on footprint, plus) passes just as well. So it decides the LINK, not the minus itself.
G4. In print: Levin & Wen 2003 (statistics from hopping operators) nearest; Chen-Kapustin / Chen 3D bosonization any triangulation; Walker-Wang for the fermion sVec with framing sign; generalized statistics on lattices (Kobayashi, Hsin, Chen et al. 2024) invariance. Expect: independence of path length in Levin-Wen; NOT in print: the two-element argument "W^2 = -1 for any m" as a must for hand-over between foams with a spin singlet on each edge.
G5. Boson version (plain 3D toric code, invariance under moves): in print for sure (Aguado-Vidal and later; state sums of Dijkgraaf-Witten type / Turaev-Viro/Crane-Yetter).

Sun Dec 27 13:44:32 UTC 2026: SETTING_SECTIONS.md read (9CU, 9CX, 9QB). First three searches run (titles only seen). Now by hand.

## 1. Part 1 by hand
Step over seam e from i to j: S = u K_e x (end moved). Footprint: lights with +, puts out with - when gone i to j; so S applied twice the same way = -1 (u*u = -1), and step back = inverse.
At a corner v two crossings trade with sign s_v (+1 or -1). K_e*K_e = 1.

### 1a. A way over m seams, m-1 corners between, gone twice
W W : put the second run in the opposite order. Each pair of neighbours on the way trades once: m-1 signs. Then every seam meets itself: m times u^2.
  W^2 = (u^2)^m * prod(s_v over the corners passed) = (-1)^m * s^(m-1)
  minus: -1 for every m.   plus: (-1)^m.
Whole unit (u^2=+1): plus gives +1 for every m, minus gives (-1)^(m-1).
So exactly two of the four pairings do not show m: (footprint with a sign, minus) and (footprint without, plus).

### 1b. Swap (corners P,Q, seam p; three outer seams a1..a3 at P, b1..b3 at Q -> corners 1,2,3 in a ring, a_k and b_k at corner k)
 a_j->a_k: old m=2 (corner P): W^2 = s_P. New: direct m=3: -s_j s_k; round by l, m=4: s_j s_k s_l.
 a_k->b_k: old m=3: -s_P s_Q. New m=2: s_k; round the ring m=5: - s_k s_j s_l (corner k passed twice, s_k*s_k... see slip below).
 Direct = round: s_l = -1 for every l. Then s_P = -1, then s_Q = -1. ALL five corners minus. No choice left.
### 1c. New voxel (one corner O -> four corners, one outer seam each, all joined)
 a_j->a_k: old s_O. New direct -s_j s_k; by l: s_j s_k s_l; by l,n: -s_j s_k s_l s_n. So s_l=-1 all, s_O=-1.
 Note: the two NEW ways side by side (direct, and round by l) already force it, without the old place. That is the same as asking the ring of three to have a definite sign +1/-1 instead of +i/-i, i.e. section 9CU's "the seam closes".
### 1d. No linear map helps
 If V is ANY linear map with W_new V = V W_old then W_new^2 V = V W_old^2. With plus: W_new^2=-1 (direct) and W_old^2=+1: V=-V=0. So no hand-over, also not one that takes a state to a mixture, nor with any phases in V, nor with something carried away (V into new place x rest, as long as the ways act on the new place alone). "One old state to one new state" is therefore not too narrow for this no.
### 1e. With minus: there is one, up to one overall factor
 Swap: G_a = k(P,a), G_b = i*k(Q,b)*K_p : six things that anticommute pairwise and square to +1. Every old way x->y is -G_y G_x: a_j->a_k: i^2 G G = - ; a->b: i^3 k K k = i^3/i G_b G_a = -G_b G_a. OK the same form.
 New place: same with ring sign +1 (ring op squares to (-1)^3(-1)^3 = +1, so it is +1 or -1; it trades with + with every outer crossing). Ring +1 needed so that direct = round. Then all relations between ways are the same as before, all 2^5 = 32 outer patterns are linked by ways, so factor is fixed from pattern to pattern: exactly ONE hand-over up to an overall factor; in the other ring sector none.
 New voxel: 2^3 = 8 outer patterns, three independent rings, all +1: one again.

(slips) 1b: a_k->b_k round the ring passes corner k twice; I count its two passages as s_k-type trades; with all s=-1 it gives (-1)^5(-1)^4 = -1, agrees with the others. Not used for the force of the argument.
One of my turns was cut short by a filter of the system just after section 1 was written; nothing else was lost that I know of.

### 1f. One line for all of it
 With minus and the quarter a step is g_i g_j (two anticommuting things that square to 1). A way telescopes: g_A g_v g_v g_w g_w ... g_B = g_A g_B, whatever its length, and (g_A g_B)^2 = -1.
 With plus and no footprint sign a step is h_i h_j with commuting h: telescopes too, squares to +1. These are the two twins.
### 1g. A hidden choice in the sheet
 "Exclusion" can be put in two ways: (A) crossings anticommute at a corner (the flip rule), (B) by decree on the ends, seam flips commuting. In (B) a way over m seams is u^m x flips x (end moved), so the factor from pattern to pattern is u^(m'-m), and there and back asks u^2 = +1: with (B) the footprint must have NO sign. So (A)+sign = (B)+no sign, and (B)+sign fails though its ends exclude. "a = -" alone does not decide; the sheet must say (A).
### 1h. A hand at each corner (sharing ends, a phase q(in,out) for each passage, q(out,in) = 1/q(in,out))
 New voxel, corners 1..4, g_ab = value of the direct way. By one corner: q_l(a,b)/(q_l(a,o)q_l(o,b)) = g_ab g_bl g_la. By two corners then: g_an g_nl g_lb g_ba = 1 for every round of four. The three rounds of four multiply to (g12 g23 g31)^2 = 1. So every ring of three is real: the corners must exactly undo the footprints' sign. Left/right quarters (+i or -i at the old corner) fail.
### 1i. Footprints not all alike
 If each seam has its own e = +1/-1 (sign or none): e_jk e_jl e_lk = s_l. Plus passes if every ring of three has an even number of signed seams. So "all seams alike" is needed.
### 1j. What is NOT asked
 The demand is on signs only. Strengths differ (t^2 against t^3), so there is a trace anyway.

## 2. Print (pages fetched with the web tool; shell is refused by the network rules for arxiv.org, 7 refused calls, no way round tried)
 Quotes came through the fetch tool's reader, not from my own look at the page.
 arxiv.org/pdf/cond-mat/0302460 (only paraphrased by the tool), 1807.07081, 2412.01886, 1409.3216, 1104.2632, 1208.5128 (sec. VII not read), 1404.4385, 1505.05856, 1810.05274, 1910.11353, 0712.0348, 1510.08126 (cut), 1202.3618, gr-qc/9905020 (paraphrased), gr-qc/0609040, 2110.14654 (cut), homepages.math.uic.edu/~kauffman/spinnet.pdf, math.ucr.edu/home/baez/spin_stat.html
 Guesses against finds: G1, G3, G5 held; G2 held for one end (corner-picked signs fail); G4: nearest is not only Levin-Wen but the edge operators of 1810.05274 and Penrose's signs.
Sun Dec 27 13:47:44 UTC 2026
