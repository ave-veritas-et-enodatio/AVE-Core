# The cage of seven round one: the trapped sphere does not hold a (2,3). It pulls every frame into agreement and removes even the one turn a bare chain holds. One test fails as I worded it, so by the letter the rule reads HELD in one case; that is not earned — RESULT

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Sums over fixed frames, least values of
fixed tables, static searches for the resting states of a fixed energy of a few frames. No
engine code, nothing stepped in time, no KB or manuscript edit, no claim minted, no matrix
row, no status changed.

Prereg-file: research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_prereg.md
Prereg-commit: 8e9fec99cf08027cd20b5426856c8a29d63798ba

**What this is.** The result of the step Grant chose by card on 2026-12-23 03:13Z ("Test the
cage of seven round one"). The earlier note fixed the cage, the laws and the tests, and was
committed before its tests were run; what was worked before that is declared in its §5.
Every figure below is filled by script from stored output. §3 holds what was added after
the tests were run.

**Tags.** Kind: a test of a defined object. Where: one cage of eight spheres (local, three
grains). How fast: static. How strong: whole turns, a large signal. Depends on our net:
not on the net. The srs net does not contain this cage, and the laws used see only which
spheres touch, so every figure here holds for any seven equal spheres in a closed chain
round an eighth.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this branch.
**F** is the frame law, **T+** the two-valued law, **T−** the two-valued law with a sign
built into one contact of the chain, as fixed in §1 of the earlier note.

## 0. One screen

**By the letter of the rule fixed beforehand: HELD IN THAT CASE (the law T−), because test
K5 fails there. That is not earned, and I do not claim it.** K5 asked that the turns round
the chain all be the same turn. The one state found under T− has unequal turns, but they
are all about one axis and add up to exactly one whole turn: the sign that was put into the
contact by hand, gathered next to that contact. It is one count, not two. Test K6, which
reads the counts directly, finds no (2,3) in any case. **My reading of the outcome: BROKEN.**

1. **The trapped sphere cannot feel the pattern.** With the (2,3) evenly spaced on the
   seven, the pulls on the trapped sphere cancel. Its energy is the same whichever way it
   faces (10.5 $J$ under F, 7 $J$ under T+). *Exact* (K1).
2. **It pushes the pattern off all the same.** In every case, for every frame of the
   trapped sphere tried, the seven are pushed: the largest first difference never falls
   below 0.36 $J$. With the tilt held, the bare chain is at rest and the trapped
   sphere is what pushes it (K2).
3. **It pushes the tilt the wrong way.** Under F the energy of its seven contacts is
   highest at the middle tilt, where a (2,3) has to sit (K3).
4. **The cage holds nothing but agreement.** Under F and under T+ every one of
   600 searches ends with all eight frames agreeing. Under T− every search ends
   on the one state described above, at 1.9348 $J$ (K4).
5. **The bare chain holds more than the cage does.** With no trapped sphere, a chain of
   seven under F also rests with one whole turn shared evenly round it (2.6356 $J$),
   and with the tilt held it rests with one count on either phase. Put the eighth sphere
   in and all of those are gone (§3).
6. **Larger cages are the same.** Eight round one and twelve round one: all frames agree,
   or, with a sign built in, the same one turn at 1.9333 $J$ (K7).

So under the plainest law, a sphere locked inside a cage ties every frame round it to one
common frame. It is the opposite of a holder. What the test did not use is the law that
touching spheres obey when they roll on each other, which knows the direction of each
contact; with it, neighbours do not prefer to agree.

## 1. His choice

*Grant* (card, 2026-12-23 03:13Z): chose "Test the cage of seven round one" on "Choose the
next paper step now that the electron's object is defined". Not a ruling that the cage is
the electron, nor that the medium contains cages.

## 2. The tests, one by one

Closed forms for first and second differences were checked once against central
differences at a random state: they agree to 3.0e-9 and 1.4e-6.

- Frozen (K1): "K1 what the trapped sphere feels: with the evenly spaced (2,3) on the chain at the middle tilt, the energy of the seven contacts to the trapped sphere is the same for every frame of the trapped sphere (spread over 2000 random frames below 1e-9 J) in the cases E under F, K under F and K under T+, where it equals 10.5 J, 10.5 J and 7 J; in the case E under T- it is not the same (spread above 1e-3 J)"
  **Holds.**

| Case | Least, $J$ | Greatest, $J$ | Spread, $J$ |
|---|---|---|---|
| E under F | 10.5000 | 10.5000 | 7.1e-15 |
| E under T− | 3.7300 | 10.2455 | 6.5155 |
| K under F | 10.5000 | 10.5000 | 7.1e-15 |
| K under T+ | 7.0000 | 7.0000 | 3.6e-15 |

- Frozen (K2): "K2 never at rest: in each of the four cases the evenly spaced (2,3) at the middle tilt is not a resting state of the cage for any frame of the trapped sphere tried: over 2000 random frames and 200 searches for the frame that makes it least, the largest first difference stays above 1e-6 J, both when every turn of the eight is allowed and when the seven keep the middle tilt and only their two angles are free"
  **Holds.** Least value found of the largest first difference, in $J$:

| Case | Every turn allowed | Bare chain, the same | Tilt held | Bare chain, the same |
|---|---|---|---|---|
| E under F | 0.5210 | 0.4230 | 0.4849 | 0 |
| E under T− | 0.6436 | 0.7622 | 0.3568 | 0 |
| K under F | 0.6548 | 0.7622 | 0.6681 | 0 |
| K under T+ | 0.4798 | 0.3392 | 0.4895 | 0 |

- Frozen (K3): "K3 the tilt is pushed away from the middle: under F, with the trapped sphere at its best frame, the energy of the seven contacts to it at tilt t equals 14 J (1 - max(cos^2(t/2), sin^2(t/2))/2) to 1e-9 J for t = 10, 20, ..., 170 degrees in both readings, which is highest at the middle tilt; under T+ in reading K it is 7 J at every one of those tilts for every one of 200 random frames of the trapped sphere, to 1e-9 J"
  **Holds.** Worst difference from the formula 4.4e-15 $J$ under F; from 7 $J$ under T+,
  1.8e-15 $J$. Under F the energy runs from 7.053 $J$ at 10° to 10.500 $J$ at 90°.
- Frozen (K4): "K4 report, the cage's resting states with every frame free: for each of F, T+ and T-, every resting state found by a standard minimiser from 600 random starts, grouped by energy to 1e-6 J, with its energy, the size of the turn between neighbours round the chain and between each of the seven and the trapped sphere, the number of motions that cost nothing, and how many starts ended there"
  Reported.

| Law | Resting states found | Energy, $J$ | Starts ending there | Motions that cost nothing | Turns round the chain | Turns to the trapped sphere |
|---|---|---|---|---|---|---|
| F | 1 | 0.0000 | 600 of 600 | 3 | all 0° | all 0° |
| T+ | 1 | 0.0000 | 600 of 600 | 3 | all 0° | all 0° |
| T− | 1 | 1.9348 | 600 of 600 | 5 | 8.46°, 8.46°, 16.97°, 16.97°, 43.13°, 43.13°, 222.89° | 0.00°, 8.46°, 8.46°, 25.42°, 25.42°, 68.56°, 68.56° |

  No search ended on a state that was not at rest.
- Frozen (K5): "K5 no resting state carries two counts: in every resting state found in K4 the turns from each sphere of the chain to the next are all the same turn, to 1e-6"
  **Fails, under T−.** Under F and T+ the turns are all the same (all zero). Under T− they
  differ by 1.264 in the measure used. See §0 and §3.1.
- Frozen (K6): "K6 report, tilt held at the middle: for each of F, T+ and T-, with the seven confined to their two angles and the trapped sphere free, every resting state found from 600 random starts and from 100 starts at and near the evenly spaced (2,3) of the matching reading (kicks up to 0.05 radian), with its energy and its two counts in both readings; and whether any has the counts of a (2,3)"
  Reported. **No resting state has the counts of a (2,3).**

| Law | Starts | Resting states found | Energy, $J$ | Counts of the two phases | Direction, twist | From random starts | From starts near the (2,3) |
|---|---|---|---|---|---|---|---|
| F | 800 | 1 | 0.0000 | 0, 0 | 0, 0 | 600 | 200 |
| T+ | 700 | 1 | 0.0000 | 0, 0 | 0, 0 | 600 | 100 |
| T− | 700 | 1 | 1.9348 | 0.5, 0.5 | 0, 1 | 600 | 100 |

  The starts themselves read: reading E, direction 2 and twist 3;
  reading K under T+, phases 2 and 3; reading K under F, direction
  1 and twist 2 (see §3.4).
- Frozen (K7): "K7 report, larger cages: the search of K4 with 300 starts on eight round one in a zigzag chain (8 contacts round the chain, 8 to the trapped sphere) under F, T+ and T-, and on the shell of twelve round one (24 contacts among the twelve, 12 to the trapped sphere) under F and T+; whether any resting state other than the lowest exists, and whether any has unequal turns round a chain"
  Reported.

| Cage | Law | Resting states found | Energy, $J$ | Starts ending there |
|---|---|---|---|---|
| eight round one | F | 1 | 0.0000 | 300 of 300 |
| eight round one | T+ | 1 | 0.0000 | 300 of 300 |
| eight round one | T− | 1 | 1.9333 | 300 of 300 |
| twelve round one | F | 1 | 0.0000 | 300 of 300 |
| twelve round one | T+ | 1 | 0.0000 | 300 of 300 |

  No state other than the lowest in any. Under T− on eight the turns are unequal in the
  same way as on seven.
- Frozen (S1): "S1 verdict: if K2 and K5 hold and no resting state in K6 has the counts of a (2,3), the verdict is BROKEN, meaning the trapped sphere does not hold a (2,3) under these laws and the cage of seven has no resting state that carries one; if K2 and K5 hold and such a state is found in K6 only, the verdict is HELD ONLY IF THE TILT IS HELD BY SOMETHING ELSE; if K2 or K5 fails, the verdict is HELD IN THAT CASE, with the case named; K1 and K3 say how the trapped sphere acts on the pattern and K7 says whether a larger cage differs"
  K2 holds, K5 fails under T−, and K6 finds no state with the counts of a (2,3). By the
  letter: **HELD IN THAT CASE, the case being T−.** Not earned; see §0 and §3.1.

## 3. Added after the tests were run (not fixed beforehand)

1. **What the state under T− is.** Its seven turns round the chain are all about one axis
   (their axes differ by 4.7e-15, seen from the sphere, and 5.5e-15, seen from outside),
   and so are the turns to the trapped sphere (3.8e-15). Taken with their signs they are
   43.13, 16.97, 8.46, 8.46, 16.97, 43.13, 222.89 degrees and add to 360.0000. Across the signed contact the two frames are
   137.11° apart; the others step by 43.13, 16.97 and 8.46°. Of its 1.9348 $J$,
   1.3656 $J$ sits on the signed contact. So it is one whole turn about one axis,
   which is the sign put in by hand, and the trapped sphere has gathered it beside the
   signed contact. K6 reads it as direction 0, twist 1.
2. **Where my test K5 was wrong.** I had written that a state whose turns are all the same
   turn carries one count, and then tested for "all the same turn". Unequal turns about
   one axis also carry one count. The right test was "all about one axis", and the state
   passes that. The test as fixed fails and is reported as failed.
3. **The chain of seven with no trapped sphere.** The same searches, 300 with every turn
   allowed and 600 with the tilt held:

| Case | Resting states found (energy in $J$; starts) |
|---|---|
| every turn allowed, F | all agree: 0.0000; 200 · one whole turn shared evenly, 51.43° a contact: 2.6356; 100 |
| every turn allowed, T+ | all agree: 0.0000; 300 |
| tilt held, F | phases 0, 0 (direction 0, twist 0): 0.0000; 522 · phases 0.5, 0.5 (direction 0, twist 1): 2.6356; 78 |
| tilt held, T+ | phases 0, 0 (direction 0, twist 0): 0.0000; 374 · phases 1, 0 (direction 1, twist 1): 1.3178; 108 · phases 0, 1 (direction 1, twist 1): 1.3178; 96 · phases 1, 1 (direction 0, twist 2): 2.6356; 22 |

   So the bare chain holds one whole turn under F, and with the tilt held it holds one
   count on either phase under T+. With the trapped sphere present none of these is found
   in 600 and 700 to 800 searches.
4. **A (2,3) of reading K on seven, under F, is not a (2,3) of frames.** Noticed while the
   test script was being written, after the test was fixed. The frame law does not see the
   sign of the form, so the two phases may each be shifted by a half turn at any step. On
   seven the steps of 103° and 154° are then the same frames as steps of 77° and 26° the
   other way, which reads as direction 1, twist 2. As frames the pattern is direction 1,
   twist 5, and a twist of 5 needs more than ten spheres. The count of seven in the
   earlier result stands for the two phases under a law that sees the sign, and for
   reading E under either law. A dated line is added to that result.

## 4. What it means (*mine*)

1. Under a law in which touching neighbours prefer to agree, a sphere touched by all the
   others is a common tie. It lowers its energy by making them agree with it and with each
   other. A winding is the opposite of agreement, so it goes.
2. The same was found for eight and for twelve round one, and the reason does not depend
   on the number, since the law sees only which spheres touch. It is not a fact about
   seven and not a fact about our net.
3. "Neighbours prefer to agree" is the law of a field of arrows. It is not what two
   spheres that touch and roll do: rolling ties their turning rates through the direction
   of the contact, and neighbours then turn opposite ways. That law was used for the first
   medium on this branch and was not used here. With it the shape of the cage matters, and
   it may matter whether the chain is odd or even, as it does for a ring of gears. Seven
   is odd. Not worked here.
4. So this result does not close his second candidate. It closes it for the plainest law.

## 5. Where my expectations were off

K1, K2, K3, K4 and K7 came out as expected. K5 was expected to hold and fails, for the
reason in §3.2. In K6 I had written that I did not know whether small counts rest with the
trapped sphere present: none does. Not declared and found afterwards: the bare chain under
F holds one whole turn; and §3.4.

## 6. For Grant

1. Whether the law for spheres that touch is to be rolling (the first medium's), agreement
   (a field's), or something else. The two give opposite answers for a trapped sphere.
2. The four rulings asked in the result on the electron's object still stand open.

## Sources

None beyond the two notes named above.
