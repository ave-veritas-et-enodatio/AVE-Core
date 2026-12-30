Sun Dec 27 09:44:01 UTC 2026
# WORK, blind reader "one", parts 4, 6 (sums), and sharpness

## 0. Guesses, written before any sum (time above)
Reading of the setting. A turn g = cos(f/2) - i sin(f/2) u.sigma, forward out of an even corner and g^-1 out of an odd one,
is one unit 4-vector a = (cos f/2, u sin f/2) for each port: the port operator is a.Gamma with four matrices that anticommute.
Two ports i,j: G_i G_j + G_j G_i = 2 a_i.a_j. So all that counts at a corner is the 4x4 table of a_i.a_j (and one handedness).
120 degrees about the four seams: a_i.a_j = 1/4 + 3/4*(-1/3) = 0, all four at right angles.
Guesses:
- G1 (part 4): one kind alone gets to the level of ends that exclude (four dials at right angles at every corner),
  70 % for all starts, with now and then a start that hangs elsewhere.
- G2: on the box (all seams doubled) not every dial ends at right angles, but what is left is free (no cost):
  one free angle for each pair of seams between the same two corners, 85 %.
- G3: on five corners each joined to each: all right angles, no free dial besides the turning of a whole corner's four dials, 65 %.
  Risk: for ONE kind the levels of other ring signs lie near, so mixing them could make right angles not the lowest (25 %).
- G4 (part 6): with a plus the dials go together: a_i = + or - a_j at every corner (the turn is the same at all ports, i.e. nothing
  that matters is left of the half unit), 75 %.
- G5: resting place: curvature of the level of order 0.05 to 0.3 for each dial and radian^2, in units of the pair strength, 60 %.

## 1. Tests of the program (all by full sums, Lanczos; t1.py t2.py t3.py)
- Box of four corners, 120 degree dials: all ends -6.28751118, at most 4 ends -5.70150356, for tp = +0.75 and -0.75 alike. Both as given.
- Free ends with a sign on each seam: box -6.28751118. Eight corners: -1.4244289 a corner (each even corner i joined to odd corner i xor k by
  direction n_k; the other way to lay it out, i+k, gives -1.40082 / -1.31056). Net of four ports with 16 corners: not checked yet.
- SLIP 1 (caught by the test): the free sums with tp=+0.75 gave -1.33223, with -0.75 gave -1.42443. By hand: when the corners commute and the port
  operators carry the minus, the hop gets a factor i on each seam; taking that away on a net of even and odd corners turns the sign of tp.
- Five corners each joined to each (directions from unit quaternions, n_ab = direction of q_a^-1 q_b, n_ba = -n_ab, four at a corner tetrahedral: checked).
  Free, all ends, best signs: -6.70355 (tp +0.75), -6.23933 (tp -0.75).
- By hand: with right angles the half units themselves hold the ring signs; the kept seam signs only matter through ONE number,
  the product of all seam signs (times handedness of all corners). Seen: box <=4 ends -5.70150 against -5.18677 with one seam sign turned.

## 2. By hand: doubled seams leave a free dial
Two seams 1,2 between the same corners A,B. At right angles the lowest state psi can be chosen (in the enlarged space) with definite signs of
b_A1 b_B1 and b_A2 b_B2, so b_B1 psi = (phase) b_A1 psi, same for 2. Tilt a_2 -> cos a_2 + sin a_1 at A and b_2 -> cos b_2 -/+ sin b_1 at B:
the two cross terms cancel on psi and the straight ones add to cos^2 + sin^2 = 1. So the level stays an exact level for EVERY tilt: free dial, no cost.
One free angle for each doubled pair of seams (box: four). At 90 degrees tilt the two seams' dials are simply equal.

## 3. Box, at most 4 ends, one kind, tp=+0.75 (run1.py box 4 0.75 0 -1 3 1)
near0 x3: start -5.0175..-5.0206 -> -5.7015036 each time. Between seams to different neighbors a_i.a_j = 0 to 1e-3 or better; between the two seams
to the same neighbor -1 or +1 or 0.81..0.95, opposite in sign at the two corners (as by hand). By lot: -5.7015036, too, with a_i.a_j = 0.48,-0.24 / -0.48,...
- SLIP 2: run1.py on five corners broke once (Lanczos started from an exact lowest state for 3 levels does not converge); now started with some noise.
  For about 95 s that run went at the same time as my box run (two programs at once, against the rule).

## 4. Fast program (mv.c, fast.py) checked against the slow one: same H, same pulls, Hermitian (t4.py)

## 5. Five corners each to each, at most 2 ends (run2.py; o_k5_2.txt, o_k5_2b.txt), best of all 64 sign patterns at start and end
q = with the factor i for each crossing. "right angles" = better of both seam-sign products.
| tp | q | no turn | right angles | near-0 starts end | by-lot starts end | kicks 0.4 |
| +0.75 | yes | -4.08028 | -4.46286 | -4.45811 (5/5), NOT at right angles (0.785 .766 .766 .473 .204 .204 at every corner) | 2 of 5 there, 3 of 5 at -4.46286 | from -4.45811 about 1 in 3 kicks goes to -4.46286, never back |
| -0.75 | yes | -4.14781 | -4.09004 | -4.23209 (4/4), not at right angles, BELOW right angles | same 4/4 | stay |
| +0.75 | no | -4.46286 | -4.08396 | -4.46480 (nearly all turned alike) | same | stay |
| -0.75 | no | -4.09039 | -4.15408 | -4.22202 | same | stay |
So with at most 2 ends G3 is WRONG: right angles win only for tp=+0.75 with the quarter cycle, and even there a second real resting place 0.0048 higher
catches every start with nearly no turn.
- SLIP 3: first run with at most 4 ends on five corners had needlessly sharp settings (one start > 4 min); I stopped it (own process 13275) and loosened: signs ranked to 1e-3, four best refined.

## 6. Five corners, at most 4 ends, tp=+0.75, quarter cycle (o_k5_4a.txt, o_h4.txt, sv.py)
right angles -6.00595 (one product of the seam signs; -5.87069 for the other); no turn -4.70144.
near-0 starts 3/3: -4.76 -> -5.92598 and there they REST, 0.0800 above right angles. By lot: 2 of 3 -> -6.00595 (after looking at the signs again: -5.954 -> -6.006), 1 of 3 -> -5.92598.
Kicks of 0.4 from -5.92598: 3 of 4 to -6.00595, 1 ended at -5.9217. Kicks from right angles 2/2 come back.
What the other resting place is: at every corner the four dials lie in ONE PLANE (third and fourth singular value 0): all four turns about one and the
same axis, only different amounts. Same for all the not-right-angle ends with at most 2 ends.
Curvatures (level per dial-radian^2, second derivative): right angles <=4 ends 0.224 (15x) and 0.236 (15x), 30 flat = exactly the 6 turns of each
corner's whole set; <=2 ends 0.116 (15x), 0.124 (15x), 30 flat. One-axis state: no negative one either, softest 0.0044 (<=4), 0.0047 (<=2). So both are
real resting places: a true trap, small cost, not a free dial.

## 7. Five corners, at most 4 ends, tp=-0.75, quarter cycle (o_k5_4b.txt, o_h4b.txt)
right angles -5.61387 (-5.51793 for the other product of signs); no turn -4.80274. near-0 starts: -5.58362 and -5.56935; by lot 2/2 -5.58362. Kicks: 3 of 4 on to -5.61387.
All curvatures there positive (softest 0.047 and 0.011): real resting places, 0.030 and 0.045 above right angles. Dials there not in one plane only:
three-dimensional (1.276 1.171 1 0) at four corners, (1.146 1.146 .828 .828) at one. So several kinds of traps on this net.
With 2 ends right angles were NOT the lowest (tp=-0.75), with 4 they are the lowest seen. More ends = more trades at a corner = right angles win.

## 8. By hand: costly electron, one kind (order 1/x^3), c = a_i.a_j of two ports of one corner
Two crossings i,j in the order i j i j give G_iG_jG_iG_j = 2c^2-1 (scalar part), in the order i j j i always 1. Two pairs on seams i,j that meet at a corner:
different ends there trade once in i j i j, so weight -(2c^2-1) with the minus rule. Count: e-e and p-p with spins unlike 2+2, e-p 2*4=8, sum 12 (exchange
terms vanish for unlike spins since M M^+ = 1). E4(c) = +24 (2c^2-1)/(16 x^3) -> + 3 c^2/x^3 for each two ports of a corner.
Make - hop - hop - unmake in the order i j i j adds -/+ (2/3) t tp c^2/x^3 = -/+ 0.375 c^2/x^3 (n.n' = -1/3; sign with tp and with even/odd net).
So E = const + (3 -/+ 0.375)/x^3 * sum (a_i.a_j)^2: lowest exactly at right angles, curvature 2*3/x^3 = 0.22 a dial-radian^2 at x=3.
With the PLUS rule the same term turns over: - 3 c^2/x^3: lowest at c = +1 or -1, all four dials alike (up to a sign that is a kept seam sign).
Rings compete: a ring of three comes already at 1/x^2, a doubled seam at 1/x, a ring of four at 1/x^3. On five corners there are ten rings of three, so
one kind alone can rest where the turns make a middling ring phase (all about one axis). In a foam with rings of 4, 5, 6 this should be weaker (guess).

## 9. Five corners, at most 6 ends, going on from the one-axis trap with a small kick 0.05 (up6.py, o_up6a.txt), tp=+0.75
right angles -6.50018 (other product of seam signs -6.43291). Start -6.20983 -> -6.44283: the dials leave the plane by themselves (singular values from
1.5 1.3 0 0 to mostly 1.05 1.05 .95 .94). So the one-axis place that is a trap with at most 4 ends is none with at most 6. It ends near right angles with the
OTHER product of seam signs, a little below that level (-6.44283 < -6.43291), 0.057 above the best.
(small slip: my wait loop looked for the word "end" and stopped at once at "max ends"; no harm.)
tp=-0.75 (o_up6b.txt): right angles -6.11013 (other product -5.95457). From the 4-end trap: -5.98562 -> -5.99503, still a trap with 6 ends, 0.115 above the best,
dials three-dimensional as before. So on this net the outcome hangs on tp and on how many ends are let in.
Looking at the signs again there (o_up6sa.txt, tp=+0.75, 6 ends): turning any one seam sign costs 0.02-0.03 at first, but going on from there: -6.50138,
that is 0.0012 BELOW the right-angle level -6.50018, dials almost but not exactly at right angles (singular values 1.06 1.06 .93 .93).
So on this net one kind alone does not have its lowest place exactly at right angles once 6 ends are let in. (Expected risk in G3: other ring signs lie near
and a tilt mixes them in.) To be checked: start AT right angles with a small kick.

## 10. Box again, five more near-0 starts (o_box4m.txt): 5/5 to -5.7015036, kicks come back; left over only the doubled-seam angle (free).
By lot 5/5 there, too; tp=-0.75 (o_box4n.txt) 8/8 the same. All box runs so far: 22 starts, 22 at -5.7015036 (difference below 1e-7).

## 11. PLUS in place of the minus (part 6)
Box, at most 4 ends (o_box4p.txt): 10/10 starts end with ALL FOUR DIALS ALIKE (|a_i.a_j| = 1 for every pair), level -5.5839449 = exactly the level with no turn at all
and best signs. Right angles would be at -4.90570. Best with the minus: -5.70150, i.e. 0.118 lower than the best with the plus.
Five corners, at most 2 ends, plus (o_k5_2p.txt): 8/8 rest in the one-axis place, -4.45986 (with 2 ends the trade rule hardly counts, ring phases decide).
- left out for time: five corners, plus, without the quarter cycle, 4 ends (stopped by me, own process 15795)
Five corners, at most 4 ends, plus (o_k5_4p.txt): 4/4 end with nearly equal dials (|a_i.a_j| 0.98 .98 .90 .80 .80 .66), level -5.6129 / -5.6103; no turn -5.48418;
right angles -4.89813. The rest of a tilt is again a ring phase. With the minus: -6.00595.

## 12. Box with ALL ends, minus, near-0 starts (o_box0.txt): -5.216 -> -6.2875112 and -5.212 -> -6.2875112 (= right angles), left over the doubled-seam angles only.
- I stopped my first queue (own shell 14962) after this to put more telling runs first: "plus, box, all ends" left out.
Third start (by lot): -6.2875112, too. Curvatures on the box (o_hbox.txt): 28 flat directions = 24 (turning each corner's whole set) + exactly 4 = one for each
doubled pair of seams, as said in 2.; the 20 others 0.25 to 1.10, none negative.

## 13. Eight corners each even to each odd (no doubled seams, no rings of three), at most 2 ends (o_big2a.txt, o_big2b.txt)
right angles -5.7990546; no turn with best signs the SAME -5.79905: with 2 ends this net does not tell the rules apart. A start with nearly no turn just stays (all alike).
By lot (o_big2b.txt): -5.80823, a one-axis place 0.0092 BELOW right angles. So with one pair only, ring phases beat right angles here, too.

## 14. Is the right-angle place itself at rest on five corners with at most 6 ends, tp=+0.75? (ra6.py, o_ra6a.txt)
Kick 0.03 from right angles (-6.5001786): slides to -6.5015800, 0.0014 lower, singular values 1.07 1.07 .92 .92 / 1.06 1.05 .95 .94.
So there right angles are a saddle, not the floor; the floor is a few degrees beside it, 0.02 % lower. (Levels at right angles with other ring signs: -6.433, -6.382,
-6.367, close by: a tilt mixes them in.) Compare: with at most 4 ends right angles are a floor (all curvatures 0.224 to 0.236).
- Eight corners, at most 4 ends (3,752,192 states): right angles -8.686135 (other product -8.385901). Going down with a full level at every step was too slow
  (one step over 60 s); I stopped it (own processes) and let level and dials go down together (big2.py: 5 Lanczos steps, one step of the dials, and so on).

## 15. Eight corners, at most 4 ends, one kind, start with nearly no turn (o_b2a.txt; tp=+0.75)
no turn about -7.7604; right angles -8.68614. 200 rounds: the small turns grow by themselves (pull first grows 0.004 -> 0.025), the level falls to -8.224 and creeps on;
the dials are then in a ONE-AXIS place again (singular values 1.50 1.33 .00 .00 / 1.46 1.37 .00 .00), 0.46 above right angles. Goes on in o_b2a2.txt, then a kick.
Second leg (o_b2a2.txt): settles at -8.23064, one axis, singular values 1.42 1.41 0 0 at every corner (1.414 1.414 = the four dials spread as evenly as a plane allows).

## 16. By hand: why the start with nearly no turn runs into ONE axis first, and why that is no trap when only the corner cost counts
(a) Near "all alike" the dials are a_i = (1, d_i), d_i small in 3 directions. The pull is linear in d and treats the 3 directions alike, so the fastest growing pattern v_i
is the same for all three: d_i = v_i w with one chance direction w. One pattern wins -> all turns about ONE axis w. (If two patterns grow equally fast, as with doubled seams, more.)
(b) If the level is const + k*sum (a_i.a_j)^2 (costly electron, no short rings, section 8), then right angles are the ONLY resting place that is not a saddle. Proof: at rest
S = sum a_i a_i^T has S a_i = l_i a_i. If the four are not at right angles some direction w has S w = 0 and some value l > 1 has more dials than room, so
sum b_i a_i = 0 among those, sum b_i^2 = 1. Tilt a_i by b_i e toward w: first order cancels, the sum changes by 2 e^2 (0 - l) < 0. Downhill. QED
(Evenly spread in a plane: sum over pairs 2 instead of 6 for all alike and 0 for right angles.)
(c) So a trap needs ring phases. Rings of 2,3,4 come at 1/x, 1/x^2, 1/x^3, longer ones later. Five corners have 10 rings of three, eight corners 36 rings of four (4.5 a corner);
Kelvin's foam has 1/2 ring of four a corner, the net of four ports none below six. Guess: there the one-axis place is a saddle even for one kind; not shown by sums.

## 17. Kick on the eight-corner place (o_b2k.txt)
0.15 on every dial (about 15 degrees of tilt): level up to -8.165, then back to -8.23071, one axis (1.415 1.413 0 0). So it is a real resting place for one kind on this net,
0.4554 pair (5 %) above right angles: a cost, not a free dial.
- My queue was cut off by the tool's 30 minute limit in the middle of the all-ends run on five corners (all5.py); restarted in another form (all5b.py).

## 18. Five corners with ALL ends (5.9 million states), tp=+0.75 (o_all5b.txt)
At the tilted dials that won with 6 ends the level is -6.69719, ABOVE right angles (-6.70355, free sum). Going down together from there: -6.703486 and still falling,
dials going back to right angles (singular values 1.005 1.004 .996 .995). So the slide off right angles in 14. comes from cutting the ends at 6; with all ends
right angles are where it goes back to (approach seen, not run to the very end).
tp=-0.75, all ends (o_all5c.txt), from the 6-end trap (three-dimensional dials): right angles -6.23933. Level -6.07714 -> -6.07760; the pull first falls (0.0009), then GROWS
steadily (0.0015): a saddle, not a trap, once all ends are let in. Followed on with a kick in o_all5d.txt.

## 19. Eight corners, at most 4 ends, PLUS, start with nearly no turn (o_b2p.txt)
-8.66107 -> -8.67932, rests, all four dials ALIKE at every corner (singular values 2.000 .001 0 0). (Minus at right angles: -8.68614, just 0.0068 lower.)
Signs looked at again at the one-axis end of 17. (o_sg8.txt): same signs -8.2307; any one seam turned -8.034; twelve patterns by lot -7.70 to -7.93. None helps.

## 20. Five corners, ALL ends, tp=-0.75, from the trap of 4 and 6 ends with a kick of 0.12 (o_all5d.txt)
-6.0493 -> -6.078 (slow, near the saddle) -> pull grows 0.0026 -> 0.037 -> -6.23503 and still falling toward right angles -6.23933; singular values 1.04 1.02 1.00 .94 and nearing 1.
So with all ends let in the trap is gone and one kind alone gets to exclusion on this net. The traps belong to cut-off numbers of ends (few ends = few trades at a corner,
ring phases count for more). Not done: a start with nearly no turn with ALL ends from the first step on (only via the 4-end place).

## 21. Eight corners, at most 4 ends, minus, start BY LOT (o_b2l.txt)
-8.027 -> -8.686134, rests, all singular values 1.000: exactly right angles (-8.686135), no dial left over but the turning of each corner's whole set. So this net without doubled seams
does get there from a start by lot; from nearly no turn it hangs at one axis (0.455 above).

## 22. Sharpness in plain units (computed curvatures; second derivative)
At right angles, one kind: five corners <=2 ends 0.116/0.124, <=4 ends 0.224/0.236; box <=4 ends 0.25 to 1.10 (and four free); by hand, costly electron: 6/x^3 = 0.22.
These are for the tilt of a dial's 4-vector, which is HALF the turn angle: for the turn angle itself a quarter, about 0.057. In joule (1 = 1,770 J): 0.23 -> 410 J a radian^2 of tilt;
a turn wrong by 10 degrees at one port costs 1/2*0.23*(5 deg)^2 = 0.0009 = 1.6 J for one kind.
No flicker amplitude can be given: the setting gives the dials no weight (inertia). With a weight I the spread would be 1/(2 sqrt(0.23 I)) for each direction and kind.
Right-angle levels of five corners by product of ring signs, all ends: tp +0.75: -6.70355 / -6.53011; tp -0.75: -6.23933 / -6.05504. A wrong product costs 0.17 to 0.18.
Sun Dec 27 12:42:59 UTC 2026

## 23. Last check and score
Net of four ports, 16 corners, free sums with signs: -1.301669 (free tp=-0.75, that is +0.75 in the port form, see SLIP 1) = the given -1.30167; the other sign of tp -1.302430.
G1 (gets there): RIGHT on the box and by lot on eight corners, WRONG with few ends from nearly no turn on nets without doubled seams (one-axis trap); right again on five corners when all ends are let in.
G2 RIGHT (four free angles, no cost). G3 half right (see 5, 14, 18, 20). G4 RIGHT (box, eight corners exactly; five corners nearly). G5 RIGHT (0.11 to 0.24, box up to 1.1).
Not done: near-0 start with all ends from the first step on five or eight corners; eight corners with more than 4 ends; box, plus, all ends; tp=-0.75 on eight corners; other prices x.
Blind: opened only the three sheets and my own folder. Process lists showed other programs' names (queue1.sh), no numbers.
