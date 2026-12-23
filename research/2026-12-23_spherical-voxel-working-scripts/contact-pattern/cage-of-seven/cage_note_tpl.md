# The cage of seven round one: the trapped sphere does not hold a (2,3). It pulls every frame into agreement and removes even the one turn a bare chain holds. One test fails as I worded it, so by the letter the rule reads HELD in one case; that is not earned — RESULT

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Sums over fixed frames, least values of
fixed tables, static searches for the resting states of a fixed energy of a few frames. No
engine code, nothing stepped in time, no KB or manuscript edit, no claim minted, no matrix
row, no status changed.

Prereg-file: research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_prereg.md
Prereg-commit: {{prereg_commit}}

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
   faces ({{K1_F}} $J$ under F, {{K1_T}} $J$ under T+). *Exact* (K1).
2. **It pushes the pattern off all the same.** In every case, for every frame of the
   trapped sphere tried, the seven are pushed: the largest first difference never falls
   below {{K2_min}} $J$. With the tilt held, the bare chain is at rest and the trapped
   sphere is what pushes it (K2).
3. **It pushes the tilt the wrong way.** Under F the energy of its seven contacts is
   highest at the middle tilt, where a (2,3) has to sit (K3).
4. **The cage holds nothing but agreement.** Under F and under T+ every one of
   {{K4_starts}} searches ends with all eight frames agreeing. Under T− every search ends
   on the one state described above, at {{K4_Tm_E}} $J$ (K4).
5. **The bare chain holds more than the cage does.** With no trapped sphere, a chain of
   seven under F also rests with one whole turn shared evenly round it ({{B_F_E}} $J$),
   and with the tilt held it rests with one count on either phase. Put the eighth sphere
   in and all of those are gone (§3).
6. **Larger cages are the same.** Eight round one and twelve round one: all frames agree,
   or, with a sign built in, the same one turn at {{K7_8_E}} $J$ (K7).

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
differences at a random state: they agree to {{chk_first}} and {{chk_second}}.

- Frozen (K1): "{{F_K1}}"
  **Holds.**

| Case | Least, $J$ | Greatest, $J$ | Spread, $J$ |
|---|---|---|---|
{{K1_rows}}

- Frozen (K2): "{{F_K2}}"
  **Holds.** Least value found of the largest first difference, in $J$:

| Case | Every turn allowed | Bare chain, the same | Tilt held | Bare chain, the same |
|---|---|---|---|---|
{{K2_rows}}

- Frozen (K3): "{{F_K3}}"
  **Holds.** Worst difference from the formula {{K3_F}} $J$ under F; from 7 $J$ under T+,
  {{K3_T}} $J$. Under F the energy runs from {{K3_lo}} $J$ at 10° to {{K3_hi}} $J$ at 90°.
- Frozen (K4): "{{F_K4}}"
  Reported.

| Law | Resting states found | Energy, $J$ | Starts ending there | Motions that cost nothing | Turns round the chain | Turns to the trapped sphere |
|---|---|---|---|---|---|---|
{{K4_rows}}

  No search ended on a state that was not at rest.
- Frozen (K5): "{{F_K5}}"
  **Fails, under T−.** Under F and T+ the turns are all the same (all zero). Under T− they
  differ by {{K5_uneq}} in the measure used. See §0 and §3.1.
- Frozen (K6): "{{F_K6}}"
  Reported. **No resting state has the counts of a (2,3).**

| Law | Starts | Resting states found | Energy, $J$ | Counts of the two phases | Direction, twist | From random starts | From starts near the (2,3) |
|---|---|---|---|---|---|---|---|
{{K6_rows}}

  The starts themselves read: reading E, direction {{K6_E_dir}} and twist {{K6_E_tw}};
  reading K under T+, phases {{K6_K_a}} and {{K6_K_b}}; reading K under F, direction
  {{K6_KF_dir}} and twist {{K6_KF_tw}} (see §3.4).
- Frozen (K7): "{{F_K7}}"
  Reported.

| Cage | Law | Resting states found | Energy, $J$ | Starts ending there |
|---|---|---|---|---|
{{K7_rows}}

  No state other than the lowest in any. Under T− on eight the turns are unequal in the
  same way as on seven.
- Frozen (S1): "{{F_S1}}"
  K2 holds, K5 fails under T−, and K6 finds no state with the counts of a (2,3). By the
  letter: **HELD IN THAT CASE, the case being T−.** Not earned; see §0 and §3.1.

## 3. Added after the tests were run (not fixed beforehand)

1. **What the state under T− is.** Its seven turns round the chain are all about one axis
   (their axes differ by {{A_ax}}, seen from the sphere, and {{A_ax2}}, seen from outside),
   and so are the turns to the trapped sphere ({{A_ax3}}). Taken with their signs they are
   {{A_turns}} degrees and add to {{A_sum}}. Across the signed contact the two frames are
   {{A_across}}° apart; the others step by {{A_steps}}°. Of its {{K4_Tm_E}} $J$,
   {{A_Esigned}} $J$ sits on the signed contact. So it is one whole turn about one axis,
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
{{B_rows}}

   So the bare chain holds one whole turn under F, and with the tilt held it holds one
   count on either phase under T+. With the trapped sphere present none of these is found
   in {{K4_starts}} and {{K6_starts}} searches.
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
