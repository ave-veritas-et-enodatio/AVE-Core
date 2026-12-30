# Challenge of the check of the row inside a port (Q2249 to Q2255, 9ZD) and of the hypotheses TR-C4 to C11

26 December 2026. All own code in this folder (a_levels, b_tune, c_symm, d_disk, e_rest, f_second, g_more), copies of the saved scripts run in rerun/. Nothing else written. Beat = 5.638e12 GeV (voxels 3.5e-29 m apart). Nothing stepped in time.

## What came out different from the check
1. **What pins the two halves is not "a mirror that swaps the ends".** The row as put in keeps, wave by wave, a rule that turns the hand's sign over together with the wave number (tz H(-k) tz = -H(k): charge exchange, inversion and time reversal in one). If a strike at ONE end keeps that rule, that end's resting wave number and its level both stay at nought (moved 1e-23, 20 strikes), whatever the other end does. Time reversal alone pins the wave number (level moves up to 0.05 beats); charge exchange with a mirror alone pins the level (wave number moves up to 0.06). The weak force's one-sided grip breaks the plain mirror, not this rule. The published bounds (|b~| 1.5e-22 eV, 0808.2673; |b0| 7e-15 GeV, 1409.2564) are tests of exactly this rule. The top speed is pinned by none of them (0.87 to 1.11 in all cases).
2. **"The notes do not say" is wrong for the speeds.** The result puts in "one top speed for all"; the living document sizes it: row 88 (weak force on one side parts the two speeds by 1 per cent, 2e22 times too much) and the table line on two depths (allowed 5 parts in 1e25). Only 9ZD does not point there.
3. **"Longer pieces do not help" is wrong.** The electron's weight there is (leak of a piece)^2 over the partner's weight. 64 to 68 waves a piece give 0.004 to 7.6 MeV for ties of a wave on itself from 0 to 0.1 beats, even or odd, 66 a piece 0.574 MeV at 0.01, 1.05 at 0.043, 1.26 at 0 (0.0095 at 0.02, near a nought). A shift of 1 per cent there changes it by 2 to 3 per cent. No exact zero, no odd count. Price: 130 waves, the partner stays at 143 to 145 GeV, and the weight FALLS by 1 per cent when the coat rises by 1 per cent.
4. **28 cut evenly does not serve** (14 + 14: 5.6e9 GeV, no light electron, the check's own point 3). 13 + 15 gives 1.27 MeV.
5. **A strike without a mean does not simply average out.** If the kind of strike is the same everywhere and only size and sign are drawn (0.1 reach), second order leaves a mean: level 1e-4, wave number 3e-4 beats. If the kind is drawn anew in each voxel the second-order mean is nought (trace 4e-18).

## Point by point
- **R1/TR-C4.** Text: section 5 "Our half can not be detuned", 9ZD "It can not detune our half ... only finds another wave number". Rerun of the copy: level moved by up to 0.0307 reach (4th number of `kept`, not returned), wave number 0.0543 (a wave number, not a share of the reach). Gap gone at 2 x 0.511 MeV = 1.813e-16 beats, 0.0543 is 3.0e14 times that. Section 8 of the note says the like for pairs ("they have to beat that distance first") and does not draw it for the electron's own tie. Stands; the remedy is changed (1 above).
- **R2/TR-C6.** The note speaks of closed rows, "every picture here", "a cut". Its words are true of rows. Source 2312.01494 confirmed: disk, single boundary, "no mirror fermions"; the angle round the rim is one of OUR directions. Own sheet of 553 places: 26 of 26 levels one way; with a hole 38 one way outside, 12 the other way inside. So the row "in each port" would have to be as deep as the world is wide over 2 pi: it is no row in a port, and both halves sit on one rim, so 0.511 MeV would no longer come from a leak. TR-C6 "two extra directions" is wrong: one.
- **R3.** 110.6 under 174.1 GeV, 320.9 under a beat. For the note's row 80 waves 316.9, 82 waves 324.7 dB (check: 317.4, 325.2, from rounded steps). `waves_without_the_coat` 82.4 in pair.json, not in the note. Section 9 disclaims "any weight ... as a number".
- **R4.** 0.1498 MeV / 103.0 GeV and 0.5168 MeV / 145.1 GeV confirmed. Closed form: electron = weak middle step x 0.833 x (b/a)^14, partner = strong middle step x 0.833. So they hang on two different ties. The note says "as one counts it" for the partner only.
- **R5/TR-C10.** 1e-12: 0.482, 3e-12: 0.205, gone at 3.86e-12, 1e-11: 2.95 MeV, 1e-9: 28.9 GeV, same for both signs. At rest a rule (ladder label (-1)^n tz) forbids the tie, but the wall tie t(3 - sum cos k) breaks it for other waves. The shift by light's noise in the check of 9UC is 0.043 beats: 15 + 15 then gives 2.7e9 GeV. With partners taken out there is no balance: 0.517, 0.499, 0.252 MeV at 0, 0.01, 0.043. So the older figures fit together.
- **R6/TR-C5.** One charged lepton partner with all weight from the coat: 0.599 (103 GeV), 0.616 (145), 0.632 (without end); three 0.10 to 0.15. Measured 1.10 +- 0.06 (Particle Data Group page read today): 8 uncertainties. Only some nine or ten would bring 1.10 back. The note says "A coat can not hide it (section 9HE)", but 9HE worked quark twins. "Never above" the joint is what the note says and is right.
- **R7.** 27, 29, 81 waves: leak under 1e-75. "27 do" is a value between 26 and 28 on a line.
- **R8.** Own way: 0.374 beats at rest, 1e-14 over all waves.
- **R9.** No script adds an electron. By the model it is an identity.
- **R10.** Not said in words; "the wave number at which it rests" has a meaning only if every voxel is struck alike.
- **R11.** 0.633/0.258 and the two ladders are in section 5; 0.703 and "both hands in every wave" only in the script.
- **TR-C8.** Said in the head, section 2 table, sections 3, 8 and 9. Only the title and two bullets lack "in this picture".
- **TR-C9.** Section 6: "Most are identities or known results met again". "At one end" is said.
- **TR-C11.** Cut row: 0.2096 beats a voxel = four times 0.0524, 189 J; the ledger names two ends.

## New
- **NEW-A.** Long pieces (3 above): the note's "either something hides the partners, or the count is odd and the zero sits exactly right" leaves out the third case; and an odd count does not remove the partner.
- **NEW-B.** "Up to 0.3 of the reach": the script scales the sum of four tables, three of which vanish at rest. At the resting wave the strikes were at most 0.176, in the middle 0.078.
- **NEW-C.** Question 273: a carbon chain's steps alternate from place to place, the row's differ by hand. At rest both patterns cost the same to all digits; place by place gives no lone half (0 levels or both hands at one end). Over all waves the wanted pattern lies 0.0194 beats a wave deeper (5.0566 against 5.0372; all alike 5.0248). So the filled levels do lean the right way, but both have to be compared.

## Rerun
ends, ways, table, rounds, cost: same to the last digits (ends and rounds differ in rounding only). kept/pairs: 0.0543, 1.1e-12, 90 of 100. pair: 82.4 waves, 121.3 dB.

## Not checked
9HE, 9DR on leptons; S; whether real forces on a net keep the rule of point 1 exactly; the dispute over the one-rim sheet with forces on (abstracts only of 2404.16372, 2402.09774, 2412.02024).
