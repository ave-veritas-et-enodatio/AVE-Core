# skeptic_one: numbers and quotes (N2 N3 N4 N6 N7 N8 N11 N15, short part 2,4,5,6)
Start: Sun Dec 27 06:29Z 2026. Read first: CHECK.md, author_result.md, QUESTION.md, FLIP_RULE_SETTING.md. Nothing else yet.

## My guess, before any output is opened (Sun Dec 27 06:29:24 UTC 2026)
- N3: that doubled seams make it dear is probably right in the costly limit (1/x against 1/x^3), but "only because" is likely too strong at x=3. Five corners has rings of three: not a fair stand-in either (triangles, and per N3 itself the frame/quarter matters; foams have walls of 4,5,6). 0.85 at a half is an interpolation, 6-end cut. "some 0.9 with all ends" is scaled by D, a guess.
- short part 2 quotes 85 to 91; probably mixes laws and cuts.
- N6: overlap argument is weak: second order in ties runs over ALL intermediate states with one wrong corner; the sum rule gives T^2/(32 D) times <flicker of flipped seams> overlap only if one goes to the ground state of the other ring sector. But virtual energy lowering is not the thing; what's compared is ring energy N*eps against tie matrix element. For N kinds the ring energy goes like N, the tie matrix elem ~ (N T')^2/(N D)*O^N. But a mix of non-ground states can do better than ground-ground overlap. So a guess: the overlap argument misses the partial-relaxation (polaron/strong coupling) route, where T large pins x and flicker of each kind adjusts. The strong bound is mean-field: the all-lit/all-dark state against right vacuum by energy. "2.3 pairs a kind" probably from there.
- "21,200 J looks safe" = more than the evidence bears, my guess.
- N7: likely right in sign for costly electron, but "every net without doubled seams that we tried" = 2 or 3 small nets; cut on ends.
- N8: numbers likely fine; "then a trade counts a plus" single point.
- I expect 2 to 5 wrong numbers in the list.

## Read of the outputs, Sun Dec 27 06:33:18 UTC 2026
- Read: all WORK.md, mine/*.txt, *.py, onekind o*.txt, refute out/*. Slip: one full process listing (ps aux) made with uptime at 06:29Z; nothing touched.
- First catches (from disk only): (a) N7 "with the other sign ... down again at price 3": onekind o5b_K44_x3_m and refute k44_x3_N6 both have +0.1106 (UP) at 6 ends, +0.115 at 4 ends. The -0.0204 is another net (mine, cyclic coloring) at 4 ends.
  (b) N3: five corners with "own directions" (mine/one_five8.txt) D = 1.836 at price 3 for t'=+0.75, not mentioned in the list. (c) N4: one seam turned costs 0.249 on 128 corners (dia2.txt), same as the author's 0.249.
  (d) N2 "five ways": limit2.txt has three ways at favor 0.2. (e) N6 overlap.py, lim5.py have no output on disk. (f) D=0.58 stands in the author's own table (-6.704, -6.124).
  (g) N6 "for the share only": the note has a strict limit for the rings, too (0.45).
- SLIP: sk.cpp first did not compile (name arg), repaired. Sun Dec 27 06:35:02 UTC 2026
- sk.cpp (own program, own quaternion tables, lit patterns modulo "all seams flipped", F=+-1) reproduces box -5.70150/D .7717, five corners -6.00595/D .3171. Author's sign: conv=1 sp=+1 (= conv=0 sp=-1 on even nets). Lowest state of five corners at T=0 lies in F=-1. Sun Dec 27 06:35:23 UTC 2026
- Sun Dec 27 06:39:38 UTC 2026 box T .5/1: 0.98627/0.86454 right (list 0.9863/0.8645: stands). Five corners N<=4: .25 F=-1 lowest 0.951; .5 F=+1 lowest 0.737: stands; the two F sectors cross just below T=.5 there, a real crossing on the piece.
- own directions on five corners (N<=4): D = 1.366 (sp+), 0.228 (sp-); other hand of carriage 0.746 / 0.162. So "five corners" gives anything from 0.16 to 1.8.
- ov.py (own free-end sums, 54 and 128 corners): clean overlaps 0.64-0.69 at price 3, 0.896-0.901 at 6. 0.47 (and 0.06, 0.01) only on the uniform closed net where the gap is nil (zero mode). 24 kinds: 2e-5..1.5e-4; 0.07-0.08.
- By hand on second order for N kinds: amplitude = int dtau [g(tau)]^N, g(0)=z; at tau=0 dln g/dtau < 0 since <s'|q1+q2|s> = 0 and the other two seams lose (1-.707) each. So states in between do not lift the overlap z^N. What the overlap leaves out: the flicker of all kinds can bend together (kappa < 1), not suppressed by N. That needs a mean field on a wide net: mf_wide.py.
- Sun Dec 27 06:42:19 UTC 2026 mf_wide.txt (very many kinds, wide net of four ports, uniform kappa; bodies+seams on box, five corners, star as strict lower level): at half a pair a kind, price 3: kappa .998, wrong 0.0025; the right vacuum holds to 2.8-3.0 pairs a kind (author's sign), 2.5-2.75 (other); price 6: 1.35-1.5. The list's "somewhere below 2.3" is an upper bound with no source on disk.
  With 24 kinds the ties between ring signs, J = 2 (T/8)^2 z^24 / (24 x 0.985 or so): price 6 rings go near 0.3 pairs a kind (author's sign), so 21,200 J lies ABOVE there. Price 3: far beyond the mean-field limit.
- five corners N<=6, T=.5: F=+1 lowest, right 0.845 (list "some 0.85": stands).
- five corners, OWN directions, N<=4, T=.5: right 0.9925 with the author's sign, 0.655 with the other. No doubled seam there!
- Sun Dec 27 06:51:23 UTC 2026 eight corners (Klein coloring = the readers' net), at most 4 ends, OTHER sign, price 3: one right among wrong -7.6438 against -7.7591: UP by 0.115 (readers with 6 ends: up 0.111, two programs). So "down again at price 3" in N7 is WRONG for this net. Author's sign: down 0.0236 (x=3), 0.0104 (x=6): stands.
- lim5.txt (just finished by the list's author): five corners, half a pair a kind: at most 0.788 of the wrong sort: "says nothing" stands. BUT the readers' sharper limit of N2 for one free corner, 1/(1+(2D/T')^2), with D=0.58 gives at most 0.157: at least 84 in 100 for ANY number of kinds. The list has it and does not use it.
- mf_wide: skeptic_two finds the same one-seam cost 0.248 on the wide net.
- Sun Dec 27 07:01:59 UTC 2026 box, half a pair a kind, favor .2, law cos: five ways of standing ends (0000,0011,0101,1001,1111) now all run by me, 0000 lowest -5.35384 -> 0.9171: stands (the list's file has only three). Law square, favor .25, 1111: -5.74269; with one kind's mean cost 0.308 T that is the author's 0.928, with 0.3125 it is 0.920.
- eight corners, cyclic coloring, other sign: down 0.0204 (x=3), about 0.010 (x=6, all-wrong run not settled). So the other sign goes up on one coloring at BOTH prices and down on the other coloring at both.
- Slip: the sleeps in the shell stood still for a while; two status calls came back with the same clock time.
- Sun Dec 27 07:07:35 UTC 2026 five corners, author's sign and frame, half a pair, law cos, at most 8 ends (62 million states, F=+1, res 5e-3): right 0.883 (4: 0.737, 6: 0.845). So with all ends some 0.89, not 0.91: scaling by D alone overshoots.
- Sun Dec 27 07:12:15 UTC 2026 five corners, half a pair, at most 6 ends: law SQUARE right 0.986 (F=+1 lowest); own directions, law cos right 0.9957. So on the smallest whole foam the author's "99 in 100" comes out with the square law and, if the spin is carried along the true directions, with cos, too. The list's 85 to 91 is law cos, one frame only and does not say so.
- Sun Dec 27 07:17:57 UTC 2026 eight corners (Klein), author's sign, price 3, at most 4 ends, F=+1: every further right corner goes down on every step run (0:-7.434 1:-7.458 2:-7.566/-7.599 3:-7.679 4:-7.795/-7.839/-7.891 5:-7.927/-7.940 6:-8.077 7:-8.219 8:-8.423). "Downhill all the way" holds there; the list had only the first and last step.
- D on five corners at 8 ends 0.554. Share at half a pair with all ends by extrapolation 0.89.
- Stopped my own q5.sh and its N=10 run by pid (too long).
## Closing, Sun Dec 27 07:19:31 UTC 2026
- star (reader hand's program springy.py, copied to h/, only T changed; cross-check use): one free corner between fixed neighbors, no rings, half a pair, author's sign: right 0.850 (cos), 0.864 (square). So "0.85" is a fair number for a corner without short rings; "0.91" is not on disk anywhere, 0.883 at 8 ends / 0.89 by extrapolation is.
- five corners WITHOUT the quarter, price 3, at most 6 ends (own): all right -6.0856, all wrong -5.4945, one right -5.2578, two -5.4105, three -5.6022: a hump of 0.24 on a net without doubled seams. So N7 also hangs on the quarter; and at price 3 right still wins by 0.59, which N8 leaves out.
- N11: one electron beside a wrong corner on five corners: cheaper only at price 3 with the author's sign (0.09/0.32); dearer with the other sign (0.47/0.23) and at price 6 (0.29/0.17; 0.49/0.07). On the box cheaper at both (o12 files).
- N8: star.out: minus with right sort -2.5412 lies below plus with the other sort -2.4924 (price 3), -1.3172/-1.3096 (price 6): the minus is also what the vacuum picks by energy, as the author's own table row says for 9CX.
- N6: 24 kinds, price 6, net of four ports, by hand: J = 2(T/8)^2 z^24/(24 x 0.8..0.985), ring energy 24 x 0.0015 a corner = 6J -> 0.27 to 0.33 pairs a kind, some 13,000 J. ESTIMATE, factor 2; more on Kelvin's foam (ring energy 7 times larger).
- N6: strict, one free corner on five corners, any N: 1/(1+(2x0.580/0.5)^2) = 0.157 wrong at most.
- N3: law square, five corners: the list has only the 4-end number 0.927.
- Guess against outcome: right that five corners is not a safe stand-in and that "21,200 J safe" needed more than overlaps; wrong that it fails (it is better supported than the list says at price 3). Right on 2 to 5 wrong numbers: N7 other sign, "2.3", "0.47", "five ways" (file has three), 91.
- Not done: five corners with all ends at a cost (6 GB), eight corners all free with a cost, mean field with ring patterns or for 24 kinds exactly.
