# WORK, skeptic 2 over the draft (A3 to A8, In short, energy, not done, tone). Started Sun Dec 27 19:15:09 UTC 2026
Read so far: CHECK_draft.md, result.md, prereg.md, QUESTION.md, WORK.md of hand, sums, refute, mine (answer_sealed, before, swing, runs), table_pair.txt, co_pair.py. Nothing run yet.
First suspicions, before any run:
- A7: "the same way round as in A3" looks wrong. A3's way round is electrons alone on every other corner; "room for half a unit" bars two electrons alone if they share (they are open). What it lets in is as many positrons as electrons.
- A3: "no floor below 3.27" holds only if pairs pay nothing; at C = O = 0.1 there is a floor. And -1.277 against -1.2535 is a tree, without rings (rings give the flip rule 0.035 on the net of four ports).
- Note, section 4: "all flip wins 4N(N-1) more" with N kinds: if two of the same charge but different kind are left alone (plus), it should be 2N(N-1).
- Energy: "one open pair at some 200 corners" against the checker's own run (0.0062 at O = 19): one at 160.

## Sun Dec 27 19:16:13 UTC 2026 read stored outputs, two abstracts fetched
- Abstracts (arxiv pages): Nie/Katsura/Oshikawa: free ends that share always lie lowest; never-two-at-a-place ones do if all steps have one sign; else can lie higher. So it hangs on the steps' signs, not on the net. Schoen/Zaikin: odd and even numbers on a small superconductor. Draft fair on both, but "so not on any net" is not the right conclusion.
- Note's numbers in sections 3, 4, 9, 10 held against out/table_pair.txt: 0.48/0.059, 0.44/0.042, 57/51 pairs, 0.026 at 96, 12.1 to 15.7, 26 and 9, 0.35, 119 J, 35 J, 300 J, 6 to 29 J, 900th to 2,200th: all as stored.
- To run: (1) kinds.py: two seams, one and two kinds, is it 4N(N-1) or 2N(N-1)? (2) room.py: "room for half a unit" for sharers, price 3: how many ends pile up, which level on trees.
SLIP Sun Dec 27 19:17:18 UTC 2026: room.py, first run, gave -1.049 where the known answer is -1.256 (three seams): directions at the second corner had the wrong sense. Put right, first output thrown away (kept as room_wrong.txt).
Sun Dec 27 19:19:45 UTC 2026 SLIP: for about a minute two of my own programs ran at once (room.py 26004/26006, pile.py 26298/26300). Stopped all four by process id, after looking up that they were mine (another reader's room.py, 26435, left alone). room.py known answer at three seams -1.25023, wanted -1.25621: to be cleared before it is used.
Sun Dec 27 19:20:17 UTC 2026 Cleared: a path of three seams comes in two bends (6 and 12 a corner, -1.930843 and -1.931341, as in the author's files); I had used one. Single trees agree with free ends to 1e-6.

## Results (Sun Dec 27 19:22:18 UTC 2026)
kinds.txt: two seams, C=O=0, second seed: flip lies lower by 2N(N-1) if two kinds of one charge are left alone (4, 12 for N = 2, 3); by 4N(N-1) (8, 24) only if they count a minus at a corner as well. The note says "leave two of the same charge alone" and 4N(N-1).
room.txt ("room for half a unit", C=O=0, own program; flip side checked: -1.29822 -1.24747 -1.25621 = the author's; hand figures 0.99, 1.48 at price 24):
  price 3, sums to 1, 2, 3 seams: flip -1.2529 -0.9797 -1.0853; share -1.2254 -0.8380 -1.0444; no turn, minus for unlike -1.2254 -0.7689 -1.0518. price 6: -0.6172, -0.5967, -0.5890.
  Letting two alike in (with two of the other charge) moves sharers by 0.005 (alike) or 0.004 at price 3, 0.0004 at price 6. The flip rule stays lower by 0.03 at price 3, 0.02 at price 6. Trees only, still swinging, no rings.
pile.txt: strict limit from below (one seam with its share of the price, sharers under the room rule): settles at -3.1436 as more ends are let in at price 3; falls without end at 2.4. So no heap at price 3.
  => A7's last sentence falls: A3's way round is electrons alone on every other corner, and the room rule bars that.
s = sqrt(32/3) checked. With O = 0.1 there is a floor (coherent heap -0.354 at 2.7 ends). "No floor" is right only at C = O = 0.
A6 algebra: signs on ports (1,-1,-G,G) let the box stand still under a half turn: checked by hand. 2^floor((n-1)/2) right, 64 for 14 right. A5: d.n = 0 for three n not in one plane: right.
Kelvin, second seed, dear electron: walls give the flip rule 2/x^3 = 0.0093 at price 6 at no cost at all; the author's own numbers show it, 0.0162 - 0.0075 = 0.0087. Net of four ports: by hand only 0.0002 pairs at price 6.
Note, "less than a third of the strength": 0.44 on Kelvin by the same formula. Q2475 asks 24 on both nets, our Kelvin number is 23.5 +- 1.2.
Energy: one open pair at some 160 corners at O = 18.7 (mine/runs2.txt: 0.0066 at 18, 0.0057 at 20), 208 J a corner, not 1 in 200 and 170 J; and only in the vacuum that shares.
A3's -1.277 against -1.2535 is a tree without rings. On the net of four ports the flip rule has -1.2885 at C = 0.1 (rings 0.035); what rings give a heap nobody has worked.
Author's own run-on for the same sums: flip lower by 0.064 (three seams, any number), 0.104 (four seams, two at a time): table_pair.txt. The draft's "0 to 0.02" leaves these out.
NOT DONE: light electron with two kinds; room rule with rings or beyond three seams; three alike with both sorts let in; bodies of the papers.
Read from the web: abstracts of 1302.0013, cond-mat/9311051, cond-mat/0207042 (paraphrase only).
