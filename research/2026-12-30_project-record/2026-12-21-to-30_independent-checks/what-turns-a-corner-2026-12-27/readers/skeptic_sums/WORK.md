# WORK, skeptic over the draft list (R1 R2 R4 R5 R7 R9 R11). Started Sun Dec 27 14:52:27 UTC 2026
Read: CHECK_draft.md, AUTHOR_NOTE.md, src/*, mine/answer_sealed.md + programs, run/{hand,many,one,refute}/WORK.md, co_wind.py, table_wind.txt.

## 0. First look (14:53Z)
- The checker's re-runs (co_out) hold an ELEVENTH job, done 14:51Z, after the draft (14:49Z): ports2, stiff=0.005, cold. It ends at -1.2625 (1209 rounds, .969 at right angles); author's table has -1.2726 (1221, .984). So 0.010 a corner HIGHER, not "the same to 1e-6". R1 doesn't know it.
- co_wind.py wind_many: with `own` off, s = best*sign(x) every round, y = s*x: ring strengths always carry the signs of `best`; `exact` is worked with the same `best`. So "level = exact rule" says: every seam at full strength; the ring pattern is put in on both sides.
- `best` comes from a sorted list only for the regular nets (foam1/2, ports2); for foams 1,2,3 it is np.ones: "all alike, as in question 157g". No search in this script there.
- after 60 rounds with no new low (k>260) the signs are frozen ("held").

## 1. Own free-ends program (nets.py, t0.py, cell.py, signs.py), box, K(4,4), net of four ports 16 and 64 corners, Kelvin 96
- One live seam a corner: -0.32456 for one sign of the positron's step, -0.34326 for the other. Author's cold level on ports2 is -0.3246: so HIS sign is the first ("tp=-" of the reader many). The checker's own cold starts are with the other one (-0.34326) on box, K(4,4), 16 corners.
- Kelvin, all signs plus: -1.32231; author's best -1.3315 with 18.8 % minus (y in the re-run). So on Kelvin "all alike" is NOT the best pattern. On the foams without order the script takes "all alike" as best, unsearched here.
- FOUND (15:00Z), ports64 = author's net "ports2", his sign of the positron's step: from signs by lot (-1.2532 to -1.2587, that is his `own` level -1.2586) turning over ONE footprint at a time, only when the level falls, ends at -1.29268 = his "exact rule" level in 7 or 8 of 10 tries, else at -1.2918 (0.0009 above). While the seams grow from weak to full: 9 of 10 on it. So on this net the best signs are NOT a hard search: footprints that may turn over find them by themselves. 16 corners: 25 tries, mean -1.2916, best -1.3024, worst -1.2705 (small net: sticks more).
  (cell.py: signs that repeat with the cubic cell give no better than all plus, -1.27557; the best pattern has a larger cell.)

## 2. R2, more (15:07-15:15Z)
- Own dynamics (dyn.py, t1.py): with own signs every run (K(4,4), 16, 64 corners) ends with all seams at 1.0000 and right angles, and its level is that of ends that exclude WITH THE RING SIGNS IT HAS, to all digits (-1.260545 = -1.260545 ...). So exclusion and its level do come; what is missed is only the best ring pattern.
- Kelvin 96, one footprint at a time: from by lot -1.248..-1.268 to -1.3018, -1.3016, -1.3050, -1.3028; author's best -1.3315. So 0.027 to 0.030 stay. From all plus (-1.3223) nothing moves. My own foam without order (97 corners, foam.py): by lot -1.242..-1.253 to -1.3029..-1.3046; all plus -1.3191 and no single one helps. So there about two thirds of the gap goes by itself, the rest is a hard search (or needs shaking).
- So: signs frozen: 0.03-0.11 too high; signs free one at a time: 0 to 0.001 (net of four ports), 0.015 (my foam), 0.03 (Kelvin).
- The gain with own signs (author's table `own`): 0.939, 0.901, 0.934 against 0.989, 1.001, 0.968: 90 to 97 % of it.
- Checker's own number "up to 0.10" does not fit his files: sg_eight.txt -1.2450 against -1.4244 = 0.18, sg_box.txt -1.3976 against -1.5719 = 0.17; the skeptic had 0.34 on the box (tp=-).

## 3. R5 (law.py, one corner)
- "a tenth weaker" in the checker's and the skeptic's laws is a tenth at HALF A TURN (180). At a third of a turn it is 5 % (his) or 7.5 % (skeptic's). Really a tenth weaker at a third: 101 to 104 degrees, overlaps 0.17 to 0.21.
- stronger: 128 degrees only in the law straight in the cosine of the turn; in the law straight in cos(half) the corner goes to no turn + three half turns, exactly square.
- cost and a rise in strength can cancel: rise .05, cost .05 of the pull: 120.0, overlap 0.0000. What must vanish is the sum of both slopes at a third of a turn, not each.

## 4. R9, R11 (box1.py, one kind, all ends, no turn, all 32 ring patterns, exact)
- plus: best signs -1.492970 (both signs of the positron's step); ALL SIGNS PLUS -0.838341: that is where the author's plus runs start (-0.8408). minus: best -1.302165, all plus -0.741563 (his start -0.7447).
- So -1.4930 holds, same net, same prices, but only with footprint signs chosen for it. In his dial space a sign is a full turn at one port, so it is a place his run could reach.
## 5. trade.py: half trace of a trade of two alike round one empty corner: -1 at 120, -.48 at 90, 0 at 75, -.585 at 150. So at 90 degrees a trade still leans to a minus but turns by 119 degrees, no clean minus; 30 off is a yardstick for "nearer to exclusion than not", not exclusion.

## 6. R4, by reading and by hand (15:15Z)
- (a) formulas hold against his table: 0.080-0.083 at 0.1, 0.151-0.168 at 0.2. He prints the tilt himself (105 degrees at 0.2 ...), but nowhere says "then not exact".
- (b) "up to 12 times for the last seams" is a misreading: in many/x1,x2,x4 12 to 16 are values at which it FAILED (.03/.05^2 = 12 no; .01/.025^2 = 16 no; 0 of 54 corners in). All corners in: 1.2 to 4.8 times. A bigger cost can't bring in "the last seams". And the factor is no constant: the checker's own thr_eight.txt (K(4,4)): in at .001 for .0052 rad = 37 times, .01 for .017 = 33, .07 for .052 = 26, .45 for .17 = 15.
- with the author's 10 degrees (half: up to .0873 rad) the draft's own rule gives .008 to .023: his "some 0.01". So (b) agrees with him and adds the law.
- (c) mixes nets: 0.16 is one kind on the net of FOUR corners; 0.6-0.7 is very many kinds on 16 corners. On the four corners, very many kinds: checker's p5_box: wound -.8605 at .45, -.6950 at .6, no turn -.8313: about 0.47. So three times less room, not four.
  Also: 0.16 is where wound stops being the LOWEST; raised in steps it still stands at .2 (k1.py). The author's 0.4 is about where it stands. Two different limits.
- 30 degrees: 91 degrees at 0.4 (his table) misses a third by 29: arithmetic right. By my trade.py the trade then turns by 119 degrees, not 180. So "still exclude" can only mean "still nearer to exclusion"; I have no 9CY here. Loose, not wrong.
- 15:20Z boxk.py, very many kinds, four corners, cost k(1-|cos half|) = footprint signs may be chosen anew: the two ports of a doubled seam then go to ONE dial (85 degrees at k=.1, not 113), all seams still live, and wound stays below no turn at .8 still (by .13). With signs kept as they were (checker's p5_box) it crosses at about .47. So on this net the doubled seams make being wound up much cheaper, if the footprints' signs are chosen for it. k1.py (one kind) chose the best signs for "no turn" but left them all plus for "wound". => 0.16 must be tested with the signs chosen for both. (own queue stopped by pid: 20655, 20880, 20881)

## 7. The 0.16 of R4(c) is wrong as "the lower one only up to" (one4.py, 15:25Z; one kind, all ends, four corners)
no turn, best signs -1.302165. Wound:
| cost | 120 degrees, signs all plus (k1.py's way) | doubled seams share a dial, signs chosen for it |
| 0 | -1.57188 | -1.57188 (same exact level) |
| .1 | -1.39228 | -1.46699 |
| .15 | -1.31556 | -1.42333 |
| .2 | -1.24621 (above no turn) | -1.38478 |
| .3 | -1.12722 | -1.32186 (still .020 below no turn) |
| .4 | -1.03221 | -1.28553 (.017 above) |
So with the footprints' signs chosen for BOTH vacua, wound stays lower up to about 0.35 pairs (610 to 620 J), twice the draft's number. The draft's 0.16 compares best signs (no turn) with signs left plus (wound). It is also a matter of this net: only doubled seams can share a dial (free dial, half a turn cheaper: 4(1-cos45)=1.17 in place of 2 a corner).
- five0.py, one kind, ALL ends, five corners WITH the quarter, no turn, best signs: -0.95515 (tp +), -0.97635 (tp -) a corner; right angles -1.34071 / -1.24787. So gain 0.386 / 0.272; by the hand rule 2k - 1.5k^2/A (A about 1.3) wound is the lower one up to about 0.22 / 0.15. One kind: 0.15 to 0.35 by net and sign, not "0.16".
- cold.py, 64 corners (his net ports2), HIS sign of the positron's step, signs put back each round, first turns up to 3 degrees (half: .026 rad): cost .00007, .0002, .0007 (= 1 x square): all corners in; .002 (3 x): 0.11 of the corners after 700 rounds; .007 (10 x): none. His table at 10 degrees: .005 nearly all, .02 nearly none. So the square law holds in his setting too, with factor 1 to 3 of the largest half turn. (10 and 30 degrees cut by me for time.)
- But rings of four: his own table, Kelvin, cold, cost 0.2: 104 of 148 ports on live seams turned by 79 degrees; reader many, 16 corners, his sign: limit .11 to .3 even from .0125 rad. So "from nearly no turn the limit goes to nought" is for corners held in twos only.

## 8. R7
- What stands behind "with all ends let in every start comes home": reader one, TWO runs with all ends on five corners (one for each sign), both begun at the place where a run with few ends had stopped, one with a kick; both still falling when stopped (-6.70349 of -6.70355; -6.23503 of -6.23933). No start with nearly no turn, none by lot. He writes "Not done" himself.
- Traps with few ends: 0.080 (at most 4, tp +), 0.030 and 0.045 (tp -), 0.115 (at most 6, tp -), 0.057 (6, +). And eight corners, no rings of three, at most 4 ends, from nearly no turn: 0.455 for the net, stays after a kick. The draft leaves the last two groups out ("0.03 to 0.08").
- With at most 6 ends right angles are a saddle WITH the quarter too, .0014.
- k5q1.py: own table with the quarter; test at most 4 ends: -6.00594/-5.87042 (+), -5.61387/-5.51793 (-): the known numbers. Run with all ends (5.9 million states) from nearly no turn (.1 rad half angle), tp +: going (k5q_p.txt).
- 15:35Z RESULT, k5q_p.txt: one kind, all ends, quarter, five corners, tp +, from nearly no turn: -4.795 -> -6.185 (step 8) -> -6.6434 (16) -> -6.6995 (40) -> -6.70123 at step 48, largest overlap .83 -> .074 -> .025 and shrinking, on its way to -6.70355. No hang. So the draft's sentence is right for this start too, though nobody had run it. (tp - going, k5q_m.txt.)
- k5q_m.txt, the same with tp -: -4.898 -> -5.993 (16) -> -6.2186 (32) -> -6.2293 (36), largest overlap .76 -> .017 -> .011, on its way to -6.23933. No hang either. So R7's sentence about all ends holds from nearly no turn, both signs (one start each, mine); what is left out is the size of the traps with few ends.
- At cost .3 the leaning vacuum of section 7 has overlap .50 between its two dials, .34 at .2: still the lowest, but far from right angles.

## 9. Verdicts
R1 partly (eleventh job; five nets, not eight; one own run stood still; "only place to rest" is for very many kinds, all four seams pulling). R2 partly (fact right, headline and rank too strong). R4 partly ((a) right, (b) misread factor and too wide, (c) 0.16 wrong). R5 partly (a tenth at half a turn, not at a third; stronger: hangs on the law). R7 partly (all ends: yes; traps left out). R9 yes, one clause missing. R11 partly (nets mixed).

## 10. Slips
- First command after the draft: my sign search ran over the tool's 2 minutes and went on in the background; nothing else of mine ran beside it but small file work.
- Listing processes with full command lines showed me lines of another reader's work (audit36). Not used.
- boxk.py: cost with |cos| in place of cos; that is not the author's cost with signs kept, but his with the footprints' signs free. It led to section 7.
- cell.py: signs that repeat with the cubic cell do not hold the best pattern of ports2 or Kelvin; author's -1.3315 for Kelvin not reached by me.
- Paused my own long run (by pid) for a 6 s test; so two of my programs were in memory, one ran.
Sun Dec 27 15:43:22 UTC 2026
