# WORK, blind second reader, parts 1, 3, 5 (hand-over)

## 0. Guess, written Sun Dec 27 13:44:18 UTC 2026 (before any program; honest note: written after reading the three sheets and turning the question over in my head, so the hand argument of part 1 was already half there)

Read: QUESTION.md, FLIP_RULE_SETTING.md, SETTING_SECTIONS.md (9CU, 9CX fully, 9QB only its first 5 bullets). Nothing else.

Part 1
- G1. A way over m seams (outer ones counted in) with m-1 corners between, gone twice the same way, counts (-1)^m a^(m-1). For a=- always -1, for a=+ it hangs on whether m is even.
- G2. So with footprints a hand-over exists only if ALL corners, old and new, have a=-. Swap both ways and new voxel. 95 %.
- G3. Then there is exactly one, up to one overall factor, and it puts the new inner ring(s) in one definite ring sign (an even mix of ring lit / ring dark). 85 %.
- G4. Quarter factors in the map don't help (the square of a way doesn't care). 90 %.
- G5. Without a footprint it is turned round: only a=+ works. 90 %.
- G6. Mixed signs at the new corners never help. 85 %.
Part 3
- G7. Of the eight rules only (a=-, one corner -, second sort steps like the first) passes. 85 %.
- G8. The one-corner sign follows only if one asks for it with two ends in the place at once: weaker than a must. With c=+ a box looks less and less like a corner with c=+ the more corners it has: box of 4 in between, 16 nearer to minus. 75 %.
Part 5
- G9. Pinched off by the hand-over map: signs right, footprint need cost nothing. 80 %. Seams that come up dark from nothing: every new independent ring is right only with chance 1/2 (swap 1/2, new voxel 1/8), and if lit seams cost nothing it stays so for good. 75 %.
Extra
- G10. Backward: works only for a wall of three with the right ring sign; a wrong one can't go away without a trace. 85 %.
- G11. End in the place at the moment: signs can be kept, strengths not (it has to be put on one of the new corners or spread). 65 %.

## 1. Hand work, part 1 (before the first program)
Reading I use. Step over seam e from i to j: S = (quarter: lit<-dark gets +o, dark<-lit gets -o, o=+1 along the seam's arrow, -1 against) x (for each of its corners v with a_v=-: a minus for each LIT seam at v that stands after e in a fixed order of v's seams) x (with two ends: one-corner sign, a minus for each other end at v standing before this one, if that sign is -). That is 9CX's flip rule with the four seams on one side of the ends, cut into its two halves.
Facts: S_e S_e = -1 (same way twice), S_e(back) = -S_e(forth) = inverse. S_e S_f = a_v S_f S_e if they share just corner v. A way W = S_m...S_1. Turn the second factor round: W W = (product of a over the corners between) x (-1)^m.
 - all a=-: W^2 = (-1)^(m-1) (-1)^m = -1 for every m. all a=+: (-1)^m.
 - without quarter: W^2 = a^(m-1): a=+ always +1, a=- hangs on m.
 - general quarter phase th per step: e^(2 i th m) a^(m-1), free of m only if e^(2 i th) = a: no footprint with +, quarter with -.
Hand-over: V W_old = W_new V for all ways => V W_old^2 = W_new^2 V, both are plain numbers => they must be equal or V = 0. Any linear V, also with quarter factors, also spread over many states.
 - swap: a1->b1 old m=3, new m=2: old -a_A a_B, new a_1. a1->a2 old m=2, new m=3: a_A = -a_1 a_2. So a_1=a_2=a_3 (from all three b-ways), a_A = -1, a_B = -1, then a_k = -1. All five corners minus. (mixed signs: no.)
 - new voxel: a_O = -a_i a_j for all six pairs, and over a third corner a_O = +a_i a_j a_k. First line: four signs with all products alike => all alike => a_O=-1. Second: a_i^3=-1 => all minus.
 - Direct ways only: four PLUS corners would pass this test of squares (-(+)(+) = -1); they fail since ways 1->2 and 1->3 anticommute at the old corner and commute at the new ones.
Number: two routes with the same outer seams differ by an inner ring operator R; V W_old = both => R V = V. R^2 = (-1)^3 a^3 = +1 for a=-, so R = +-1 and V|s> sits on R=+1 of each inner wall: one state per outer pattern s, and all s hang together through ways => exactly ONE map up to one factor. For a=+: R^2=-1, R=+-i: a wall of three then keeps a quarter, left or right.
Run p1.py (p1.out), about a minute: all 32 choices of signs at each corner x several orders of seams, both changes. With quarter: ONE map, only for all corners minus. Without footprint sign: ONE map, only for all corners plus. "All ways" (every inner seam at most once) and "direct ways" give the same. (A message said the kernel killed some process for lack of memory during this; my program was not it, it finished; it used under 200 MB.)
p1b.py, p1c.py (outs beside them), some seconds each:
 - the one map: entries all of one size; one old state goes to the even mix of 2 (swap) or 8 (new voxel) lit/dark patterns, = the one state in which every inner wall has the right ring sign. It keeps lengths (V^T V = const). It is exactly the projector on "all inner walls right". Swap: 32 of 64 new end-free states, voxel: 8 of 64.
 - backward: again one map, the same one turned round; on a wall with the wrong sign it gives 0.
 - outer seams free to change: 32 and 8 maps, again only for all minus: the one map times flips of the outside. Nothing new.
 - to ONE PLAIN new pattern (each inner seam simply lit or dark): 0 maps for all ways, 0 for the direct ways; if only ways over one tree of new seams are asked (3 and 16 trees): 2 and 8 maps (= the setting of the loops). So "one old state to one new state" works only if the new state is a mix over the inner walls, or if ways round the walls aren't asked.
 - sharing ends (a=+) can be handed over only if a WAY may take a quarter more; then every new wall of three counts +i or -i round it, a left or a right: a trace. 
Slip of guess: none so far (G1 to G6 hold).

## 2. Hand work, part 3
Steps of two sorts over seams e and f that meet at one corner v: the seam part gives a, the end part gives the one-corner sign c (both steps touch v), so S1_e S2_f = (a c) S2_f S1_e. Same seam: c^2 = +. Seams that don't meet: +.
 - c = a: all steps of sort 1 commute with all of sort 2 => every order = "one after the other" => the one-end map does everything. Proof for the flip rule, any place, any number of sorts.
 - c = -a: old corner, order 1in 2in 1out 2out counts -(one after the other). New voxel, four different seams, direct ways: the two never touch, counts +. No map can do both. 
 - second sort the other way: each of its ways gets (-1)^m, m changes by one at a swap or new voxel, and the map is already fixed by sort 1 => fails with ONE end in the place.
 - so with a=- forced by single ends: only (-, -, like the first).
Short form for a box (all inner walls right, a=-): c=-: two free walkers. c=+: the same, but sort 2 gets a minus when it steps on or off the corner where sort 1 is. Checked against the full operators for the box of 4 (box2.py, 1024 states, all levels).
Programs: p3.py (all 8 rules, both changes, all 6 in/out orders, all simple ways, all mixtures of inner steps), p3b.py, boxlib.py + box.py + box2.py.
Results part 3
 - with footprint quarter: only (a,c,second sort) = (-,-,like) passes, 0 misses in 864 (voxel) and 600 (swap) in/out orders. (-,+,like): misses all orders in which both are in the place at once (576 of 576; swap 400 of 400), none when one goes after the other. (-,.,other way): fails already with the second sort alone (36 of 60 ways voxel, 30 of 54 swap). All four with a=+ : no map for one end. Other orders of the seams at the corners: the same (check.py).
 - without footprint sign: only (+,+,like) passes (both changes).
 - SLIP seen: for the swap under c=+ my first count called all 400 orders wrong. In 288 of them the OLD place already gives both signs, by where in it the two ends meet. p3b.py sorts it: 112 orders had one sign before and both after, 48 both before and one after, 240 both before and both after. So "what it counted before" isn't even one number there. At a new voxel (one old corner) it is always one sign before.
 - box from outside, ratio (c=+)/(c=-), a=-, ends come in by different seams, order 1in 2in 1out 2out, waits summed over time, all inner steps t, price x: one corner -1 always. 4 corners: +0.98 (short stay) to +0.14 (long stay) if all four seams differ; -0.19 to +0.79 else; mean +0.46 to +0.10. 16 corners: +1.00 to +0.63; else -0.04 to +0.99; mean +0.70 to +0.48. With c=- it is one corner's count exactly, for every size.
 - counted by orders of inner steps (box of 4, 1->2 and 3->4, simple ways): 306 of 721 count minus, all of them met; none that didn't meet.
 - what is left of c=+ in a big box is a push between the two when they meet: extra level 2.00 t (4 corners), 0.304 (16), 0.046 (64), 0.0071 (256). In the lowest state the sign seen is minus from 16 on; at 4 the two kinds tie at -4 t.
 - by hand: two ends that are ALIKE can't both be in one old corner, but can in four new ones: the exclusion itself makes a cut show, whatever the signs.

## 3. Part 5, backward, end in the place
p5.py, p5b.py, check.py.
 - pinch 1->2 with two new seams between (four at each): one map, only all minus (with quarter). Same as swap and voxel.
 - By hand: "right" = going round the new wall counts +1 = lighting the wall round changes nothing. That is what "the parts are still one spot" means, so the hand-over state is born right and stays (ring signs are fixed as long as a lit seam costs nothing). No footprint cost needed. A cost L per lit seam would harm: the hand-over state has 1, 1.5, 3 lit new seams in the mean (pinch, swap, voxel) and would no longer be a level.
 - seams that come up dark: chance right 1/2 (pinch, swap); voxel: 1/8 none wrong, 6/8 two wrong, 1/8 all four wrong. This also holds for a corner pinched off whose new seams start dark: pinching alone isn't enough, the state counts.
 - a way to help the dark ones, by hand: lone wall, levels -K R + L (lit seams). Start L >> K (dark is lowest), let L go to 0 slowly: gap 2 sqrt(K^2+(3L/2)^2) >= 2K never closes, ends right for sure, gives off K. So for seams from nothing a cost WHILE YOUNG (and a taker) is what helps.
 - which sign does the flicker like? Four-port net, x=3, t=.75 (250 corners; -1.2877 a corner, the sheet says -1.290 endless): right lies lowest. Swap: wrong costs 0.41 pairs more. Voxel: two wrong 0.66 to 0.71, four wrong 1.46. x=6: 0.11, 0.22, 0.45 (128 corners). One geometry of mine for the new corners.
 - backward: the map gives 0 on a wrong wall: no linear map at all. By hand: a wrong wall can go only if the minus is handed on, by a flip of sign with one lit seam of the wall (Z of c12): then the two other walls round that seam turn wrong. A trace, next door.
 - end in the place: new voxel: signs can be kept, the end has to be spread evenly over the four new corners; each way out has 1/2 of its strength (chance 1/4). Swap: only the even mix of the end on both old corners has an image (strength 0.816), the odd one has none: 32 of 64 states. 
 - how often is that so? light electron, four-port net: a corner is empty 0.64 of the time, both corners of a seam 0.45; costly (x=6) 0.90 and 0.83.

## 4. Slips, failures, doubts
 - guess G8 said box of 4 "in between": it is, but already on the minus side for four different seams.
 - a second reading of (a): if ends exclude by decree only and the crossings of footprints commute, the place's own operators don't know a at all; they count (-1)^m, and no hand-over exists for either sign (with quarter), and one for either sign without quarter. So the hand-over asks for "crossings that meet at a corner anticommute", not for "ends exclude" as such. The task text fixes the first reading.
 - the first p1.py has a dead line; no effect. One pid file caught the wrong pid; all programs ended by themselves.
 - not done: other nets or geometries for the levels of part 5. Part 3 without footprint ran through for both changes after all: only (+,+,like) passes.
 - nothing of anyone's answer seen. The question sheet itself says its picture shows part of the answer; I did not open it.
