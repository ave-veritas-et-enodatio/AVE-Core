# WORK, blind second reader, parts 2 and 3 (strings between corners)

## 0. Guess, written before any sum. Sun Dec 27 06:46:13 UTC 2026
Read so far: only QUESTION.md, NEW_CORNER.md, FLIP_RULE_SETTING.md and the task text. No answer seen.

Notation: F_i = one full turn of the body at corner i (+1 wrong, -1 right). Full turn of ALL bodies F_all = product of F_i.
A string costs T(1-q_i.q_j)/2 or T(angle/360)^2; both only know the relative turn.
So F_all stays for good at any T. "The one left over" = lowest level with an odd number of wrong corners minus lowest with an even number.

Guesses:
- G1 (part 2): a string's s_i s_j part carries a wrong corner from one end of the string to the other. So the cost falls at once,
  in a straight line in T at first: box 1.113 - a T, a about 1.2. Half gone near T = 0.4 to 0.5, under a tenth of it near T = 1 to 1.5;
  for large T it goes to nought as a power of 1/T, never exactly nought. Angle-squared law: same shape, about 10 to 30 percent more T needed.
- G2: K5 (0.317 at 4 ends): gone sooner, half at T about 0.1 to 0.15.
- G3 (walls): a wall with one wrong corner has a ring sign whose square is turned over: it reads a quarter of a cycle, +i or -i, equally often;
  walls that share a seam at that corner can't both be definite; so every level with one wrong corner is at least double at T = 0.
- G4 (one alone / two that trade): trading at corner i counts F_i, nothing else. So in the leftover's state the mean trade count over N corners
  can't be better than -(1 - 2/N): box -0.5, K5 -0.6. In a foam of N corners the one is spread thin.
- G5 (part 3): on small pieces NO: where the cost is under 5 percent of a pair the trade counts weaker than about -0.4.
  In a large foam YES in a window just past a tipping point T_c about 0.3 to 0.5 pair: wrong corners come and go in the vacuum, the cost of
  one more goes to nought with the size, and the trade there is still about -0.8 to -0.9, not -1.
- G6: danger: the strings also spoil the ring signs of the walls (one electron alone). Perhaps the rings go before T_c; then no window. 60:40 that rings hold on to T_c.

## 1. Program and tests
foam.py + mv.c: state = (ends, lit seams, one sign s_i a corner), common full turn split off (F_all = +1 / -1), strings diagonal in s. Lowest state by Lanczos (scipy).
- T1: free electrons in fixed ring signs, box, all right: -6.28751118. OK (both positron signs).
- T2: box, at most 4 ends, bodies: -5.70150356, OK; lowest state of the other F_all has exactly one wrong corner.
- SLIP 1: pair phase. First I gave a pair +i whichever way round it lay. On the box this only swaps the two positron signs; on K5 it is wrong
  (lowest states then have 3 or 4 wrong corners). By hand (right sort at corner = anticommuting signs b_a; seam sign u = i b_i b_j turns over with direction)
  the phase must be +i with the electron at one end and -i with it at the other. Fixed.
- One run of the box with all ends was cut off by my shell's time limit; repeated in the background.
- ACCIDENT (06:54Z): while looking for my own process I listed all command lines, and `ps` printed the full text of another reader's program
  (run/hand, kept3.py). It holds no results, but its comments show that it tests two kept signs, "F_tot" (which I had before, see guess) and a "D"
  (all seams swapped lit/dark). I had NOT thought of D. I don't use it as a find of my own; where it matters I say so. From now on I list process names only.

## 2. Tests passed, first tables (07:00Z)
- T3: K5: cost of one wrong corner 0.19432 (2 ends), 0.31705 (4 ends). OK, with the same positron sign as sg=+1 here.
- T4: trade through a corner by any three of its seams, all 24 orders: the six crossings turn the body by exactly one full turn (product -1 exactly). So the trade count at corner i IS F_i.
- Box, at most 4 ends, cosine law (box.jsonl, show.py). cost / trade count in the vacuum / trade count in the leftover's own state (mean of 4 corners):
  T 0: .7717/-1/-.50; .1: .682/-.996/-.476; .2: .553/-.978/-.383; .3: .382/-.926/-.265; .4: .208/-.762/-.183; .5: .091/-.449/-.134; .7: .021/-.145/-.083; 1: .0060/-.055/-.051; 2: .0011/-.018/-.017; 5: 8e-5.
  (The box with 4 ends has 0.7717 at T = 0; the 1.113 of the test sheet is with all ends, see below.)

## 3. A large foam (07:06Z): mean field, box as the piece that flickers, every string feels the mean of its far end (mf.py, cosine law, 4 ends)
M = mean of (body . common direction), F = trade count, T = h/(2M):
h .02: M .0109, F -.9997, T .920; h .1: .061, -.992, .825; h .2: .162, -.955, .618; h .3: .329, -.850, .456; h .4: .538, -.639, .372; h .5: .706, -.408, .354; h .6: .792, -.267, .379.
M grows FASTER than h. So no smooth tipping: a jump. The unordered vacuum (trade -1) would only give way by itself at T = 0.92; the locked one, with trade -0.2 to -0.3, lies lower from about T = 0.39 on.
My guess G5 (a window with trade -0.8 to -0.9 and no cost) is then WRONG in mean field. To check: other laws, K5, strings inside the piece kept exactly.

## 4. By hand (07:09Z)
- H1 (strict): full turn of all bodies F_all commutes with everything at any T and any string law. So "even" and "odd" number of wrong corners are two separate worlds.
  In every odd state the mean number of wrong corners is >= 1, so the trade count, averaged over the N corners, is >= -(1 - 2/N). Box -0.5, K5 -0.6. It can't be a clear minus at every corner of a small piece.
- H2 (strict, T = 0): ring sign of a wall = turn every seam of the wall over + turn each body on it from the right by R_b^-1 R_a (a unit like i, j, k). Its square = product of F over the wall's corners.
  Walls all right and even: +1 or -1. With ONE wrong corner: +i or -i, a quarter of a cycle. Two walls that share a seam at the wrong corner: order matters, W1 W2 = F_i F_j W2 W1 = - W2 W1.
  So they can't both be definite, each wall there reads nought on the mean, and every level is at least double.
- H3 (order of the fall at large T): at a corner a closed path that makes a full turn needs at least 4 crossings (a,b,a,b); one seam there and back gives nothing. Each crossing serves 2 corners.
  To turn all N bodies once takes at least 2N crossings, so the cost falls at last as T^-(2N-1): box T^-7; in a large foam faster than any power.
- H4 (strict): body operator Z_i odd under F_i, |Z_i|<=1, and F_i anticommute, so <Z_i>^2 + <F_i>^2 <= 1: the better the bodies are locked in turn, the weaker the trade count.
- H5 (strict upper limit): O = sum of Z_i. E_odd - E_even <= <[O,[H,O]]>/(2<O^2>). Top is at most const x N; if the bodies hold together over the whole foam, <O^2> >= m^2 N^2, so cost <= const/(m^2 N) -> 0.

## 5. Other string laws on the box, 4 ends (07:17Z), laws.py, laws.out
The string can only tell apart 0, 120, 180, 240, 360 degrees here. Law (a,b,c) = cost at 120, 180, 240 as share of T.
Best that each does where the cost of the leftover is about 0.2: trade in the vacuum / in the leftover's state: cos -.76/-.18, angle^2 -.71/-.15, (0,.5,1) -.71/-.18, (0,0,1) -.32/-.12.
Cost under 0.05: (1,1,1) T .4: .024, -.20/-.11; (0,1,1) T .4: .037, -.28/-.15; (0,.5,1) T .6: .038, -.23/-.11; (.5,.5,.5) T .6: .048, -.26/-.10; (0,.5,.5) T .8: .020, -.15/-.09.
(0,0,0) = pays only when exactly one full turn apart: cost never falls far, .528 at T = 2, trade -.88/-.43.
No law gives a small cost and a clear minus in the leftover's own state. The sharper the change, the better the VACUUM looks near the crossing: that is the trap of two different states.
Slip: H3's power holds only if rest is the only place without cost. On the box 7 other places (all bodies turned alike from the right) cost nothing too, so the exponent there is not proved; found: slope 3.0 at T = 3-5, 4.6 at T = 20-40.
For (0,.5,1) and (0,1,1) at T = 2 the cost came out -0.0003, -0.0004: the odd state may even lie lower, but only where the trade counts -0.02.
Mean field with 2 ends: useless, the box with 2 ends doesn't tell right from wrong (vacuum F = +0.4). Thrown away.

## 6. Large foam, mean field for any law, 4 ends (07:25Z); mfgen.py, mf_all.out, mf_b.out
Bound = the bodies hold together over the whole foam, so the leftover costs nothing. F = trade count in that very state. "Wall" = ring sign of a two-corner wall.
| law (120,180,240 as share of T) | where the bound state gets lower | trade just past it | wall |
| cosine | T = 0.41 | -0.21 (jump from -1) | -0.28 (from -1) |
| angle^2 | T = 0.64 | -0.20 (jump) | -0.34 |
| (0,.5,1) | T = 0.34 | -0.23 (jump) | -0.30 |
| (0,0,1) slack to 180 deg, then full | T about 0.48, SMOOTH | .5: -.92 (M .22), .55: -.66 (M .46), .6: -.44 (M .60) | -.89, -.73, -.60 |
| (0,0,.5) slack to 180 deg, then T(-cos) | T about 0.7, SMOOTH | .7: -.98 (M .11), .9: -.64 (M .46), 1.2: -.26 | -.90, -.70, -.50 |
| (0,0,0) only at exactly one full turn | never | -1, the leftover goes on costing | walls go instead |
So G5 is wrong for the two laws of the question (a jump, no window) but right for a string that is SLACK up to half a turn. Mean field only. Next: half the strings kept exact.

## 7. Same with half the strings exact inside the piece (cl.py, cl_all.out) (07:31Z)
Cosine: jump stays, now at T = 0.42; trade just before -.975, just after -.29 (T .45: -.21, .40: -.34 but there it already lies higher than the unbound state by .011 a corner).
Slack law (0,0,.5): T 1.1: trade -.66, M .41, bound and lower. Smooth as before; the tipping point moves up.
More laws in plain mean field: (0,.25,1): jump at about .42 to -.25; (0,0,.25): smooth, T 1: -.96 (M .14), T 1.4: -.62 (M .44).
Pattern: what kills the window is a cost at 120 to 180 degrees. One crossing already turns the two ends of a string against each other, so such a cost stops the flicker; bodies then freeze at rest all at once.
Slack law (0,0,.5), half the strings exact: T .7: -.971 (M .02), .9: -.825 (M .28), 1.1: -.66 (M .41): smooth, bound state lower. Walls there: two-corner wall -.94, -.82, -.73; four-corner wall .64, .29, .15 (they pay).
(0,0,1): not yet bound at T = .6 in this version (plain mean field said .48). Angle^2: jump at about T = 0.68, from -.96 to about -.26.
K5, 2 ends, cosine: T .05: cost .125, trade -.98; T .1: cost .0029, trade -.14. Even sharper than the box.

## 8. K5 and electrons beside the leftover (07:38Z); k5.jsonl, q.jsonl
K5, 2 ends: cost / trade vacuum / trade leftover. Cosine T .05: .125/-.98/-.24; .1: .0029/-.14/-.065; .2: 4e-5/-.026/-.025. Angle^2 T .05: .171/-.99/-.51; .1: .100/-.95/-.15; .2: .0013/-.063/-.037.
Electrons in the box (same head-room: vacuum + up to 2 pairs), T = 0: cost of the leftover .772 with none, .215 with one electron (a fixed end stands in for its partner, since ends are even in number on a closed piece),
1.271 with two electrons. So here one electron alone draws the leftover to it (gains .56), a pair pushes it off (.50 more). With two electrons the right sort holds much longer: T .5: cost .955, trade -.96. Tiny piece, sizes not to be carried over.

## 9. The trap, seen on K5 (2 ends, cosine), k5f.jsonl
T .06/.07/.08/.09: cost .092/.057/.026/.0079; trade in the vacuum -.96/-.92/-.75/-.33; trade in the leftover's OWN state -.16/-.12/-.09/-.08.
At T = .08 one could say "cost nearly gone, trade -.75": but the minus is the vacuum's, the low cost is that of another state, in which all bodies are already bound.
Slack law on small pieces: change is slow. K5 T .1: .134/-.94/-.42; .2: .077/-.71/-.26; .5: .017/-.19/-.04. Box T .9: .46/-.88/-.37; 2.5: .26/-.51/-.20. No window on small pieces for it either.
K5 with 4 ends at T > 0: stopped after 8 min (levels too close), not done.
- T5: box, all ends, T = 0: -5.17407114, cost 1.11344. OK (1.113).
- H6 (strict, all T): a wall's ring sign squared is the product of F over its corners. If all walls are definite (+1 or -1) that product is +1 on every wall. In the box that forces an even number of wrong corners.
  So there no odd state has all walls definite: the leftover always shows in the walls.

## 10. Box with all ends, cosine (t4.out) (07:53Z)
T: cost / trade vacuum / trade leftover. 0: 1.1134/-1/-.50; .3: .760/-.976/-.340; .4: .571/-.942/-.249; .5: .376/-.855/-.186. Same course as with 4 ends, tipping about 0.1 to 0.15 later.

## 11. Large foam, plain mean field, cosine, ALL ends (mf_all_ends.out)
h .7: M .750, F -.339, T .466, e -1.0425 (unbound -1.1055 lower); h .85: M .824, F -.212, T .516, e -1.0244 (unbound -1.0558 lower).
Bound branch rises with slope 1 - M^2, about .3; so they cross at T about 0.56 (carried on by hand from T .516), trade there about -0.17. A jump again; only the point moves (0.41 -> 0.56).

## 12. Verdict (07:58Z)
Part 2: cost falls from the first bit of T on, nearly gone past a tipping point, never exactly nought on a small piece except where it changes sign far out (trade -0.02).
Part 3: cosine and angle^2: no. Small pieces: never in the same state. Large foam: mean field says a jump, on one side trade about -1 and a cost, on the other no cost and trade -0.2.
A string slack up to half a turn: mean field says yes in a large foam, trade -0.8 to -0.97 with the leftover free, T about 0.7 to 0.9 pair; walls pay. Not proved, not seen on small pieces.
Guess check: G1 right in shape (nearly gone from T .7 on, sooner than I said), G2 half right (K5 half gone at .07 with 2 ends), G3 G4 right, G5 wrong for the two given laws, right for slack strings, G6 open: walls and corners give way together.
