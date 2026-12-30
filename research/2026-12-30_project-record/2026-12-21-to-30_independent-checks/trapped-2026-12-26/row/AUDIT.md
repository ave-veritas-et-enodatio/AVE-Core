# Audit: the row inside a port (Q2249 to Q2253, Q2255, whose half turn, the second place)

Independent check, 2026-12-26. Everything run is in `own/` (own code) and `rerun/trapped/` (copies). Order kept: test note, own verdict (`own_verdict.md`), scripts, result note, living document 9ZD/9DP/9DQ.

## Short answer
A long row holds one left half at one end and one right half at the other. That is right, and it is standard (Kaplan 1992, whole-number class with charge kept in four directions). "Safely" is only true for ONE half looked at alone. For an electron made of BOTH, four more things are needed that the notes do not say or do not size:
1. the two resting places must agree to 2 x 0.511 MeV = 1.8e-16 beats (at 3.5e-29 m) just to have an electron, and to about 3e-44 beats to agree with measurement;
2. both ends' waves need the same top speed, and the same as light's;
3. in the cut row (15 waves a piece) a wave's tie on itself must be nought at rest to about 3e-12 beats;
4. the partner at the cut must be got rid of: with its weight from the coat it is not just "unseen" but ruled out.
A second place always follows for a row or a closed row. It does not always follow: a sheet with one rim has one half and no second rim (published, disputed only on what happens once forces act).

## What I ran
| Point | Own result | Saved result |
|---|---|---|
| leak of the row (60 digits) | 26 waves 106.74, 28 waves 114.53, 30 waves 122.31 dB under a BEAT; 27 and 29 waves: exactly nought | same |
| zero of the scale | under the reach 1.0 dB less, under the strong step 4.0 dB less (28 waves: 110.7 with 0.258/0.633) | under a beat |
| 0.511 MeV | 110.6 dB under 174.1 GeV; 320.9 dB under a beat, that is 82 waves; 28 waves leak 1.06e7 GeV | 82.4 waves is in pair.json, not in the note |
| closed row, least level | 0.375 beats | 0.374 |
| halves at the eight corners | one place of eight (needs the tie at the wall over 0.445 beats, 0.703 used) | same |
| charge kept, 0.3 reach | levels touch to 1e-13; moved up to 0.11 in wave number AND up to 0.08 beats in energy; speed 0.89 to 0.99 | touch 1.1e-12, moved 0.054; energy up to 0.027 beats is computed in the script and dropped |
| same, time-reversal symmetric | wave number not moved at all; energy up to 0.12 beats; speed down to 0.78 | not asked |
| pairs | their 100 draws again with a longer search: 90 over a thousandth | 90 (line asked 95) |
| both ends struck, own weight 2.4e-3 | at 0.1 reach the electron's gap closes in the middle case; with time reversal or the three half turns it stays | not asked |
| voxel-to-voxel strikes | split of the resting pair falls as (number of voxels)^-1/2 | not asked |
| ways without closing | hand-keeping: closes 100 of 100. A tie of a hand to itself: gap 0.32 beats at the resting wave all the way, closes at another wave | 300 of 300, hand-keeping, one wave per cell, resting wave only |
| ends' cost | 0.0524 beats; 0.02 to 0.115 on other nets of the same kind | 0.0524 |
| cut row | see below | 14 and 15 waves |

## Two ends that move against each other
H = [[s.(k-k1)+e1, m],[m, -s.(k-k2)+e2]]. Shift in wave number D: gap = 2m - D, gone at D = 2m (checked by levels). After that there are weightless points again. Shift in energy: the gap stays 2m, but the lowest place is a shell |k| = D/2 instead of rest.
At 3.5e-29 m: 2m = 1.8e-16 beats. The note's own disturbances move one end by up to 0.054, that is 3e14 times too much. Published: spin-dependent shift of the electron under 1.5e-22 eV (Heckel and others, arXiv 0808.2673) = 2.7e-44 beats; its time-like partner under 7e-15 GeV (Roberts and others, arXiv 1409.2564) = 1.2e-27 beats.
What keeps them together: for the wave number, time reversal or half turns about two axes of the net. For the energy, a mirror that swaps the two ends, or charge exchange together with a mirror. The weak force grips one end only, so the swap is not a symmetry of nature. For the speed: nothing in the row.
Random strikes with no mean average out over the electron's 1.3e48 voxels; a mean does not.

## The cut
174.1 GeV on each of the two middle steps, 3.5e-29 m: 13 a piece 3.10 MeV, 15 a piece 0.517 MeV, partner 145 GeV in both. 14 a piece: both levels 5.6e9 GeV, no light electron. 13 with 14: one half exactly weightless.
If 174.1 GeV is the SUM of the two steps, as the script counts it, 15 a piece gives 0.150 MeV (121.3 dB) and a partner of 103 GeV. So the reading of "the joint's strength" is worth a factor 3.4 in the electron's weight; the note gives 121.3 dB without saying that the electron needs 110.6.
Fine setting: a tie of each wave on itself of 1e-12 beats changes the weight by 7 per cent, 1e-11 makes 3 MeV, 1e-9 makes 29 GeV. The steps themselves may be off by 10 per cent (0.35 to 0.93 MeV).
Partner under the joint: yes, always, if "joint" is the full tie (Weyl's inequality; 20 random ties agree). But the tie is coupling times 174 GeV. Coupling 2 gives 290 GeV, 5 gives 725 GeV.
Measurement: L3 2001 over 100.5 to 102.6 GeV for a mirror lepton. A charged partner with all its weight from the coat pulls the Higgs' decay to two light quanta down to 0.60 (103 GeV) or 0.62 (145 GeV) of standard, three families to 0.1; measured 1.10 +- 0.06 (Particle Data Group). A coupling above one does not help, the pull does not fall with the weight. (Own one-loop sum; no other new particles.)

## Does a second place always follow?
Row, or closed row: yes, a count. True mirror in the joint: still even, because the count of a wave with both hands goes over into its opposite. (My first ring, with one hand a wave, gave one half at the resting point; it has seven more at the other corners. I withdrew the objection.)
Sheet with one rim: no. Own disk of 553 places: 22 levels in the gap, all run the same way round. Kaplan, arXiv 2312.01494, and Kaplan and Sen, 2312.04012, say it in as many words. The price: one of our own directions runs round the rim. Objections: Golterman and Shamir 2404.16372 (a conserved current too many); Aoki, Fukaya, Kan 2402.09774 (with a flux a zero wave of the other hand appears inside). Answer 2412.02024: open. The test note cites 2312.01494 only for the two-wall statement, and neither result nor living document mentions its main claim.
Row without end: one half, the other is infinitely far.

## Faults
- **R1 (high).** Result sections 2, 5; living 9ZD, row 273: disturbances "only move the wave number at which it rests", "our half can not be detuned". Not so. They also move its energy (saved script: up to 0.031 reach, computed, left out) and its speed (own: down to 0.89, 0.78 with time reversal). And two ends that move apart by 1.8e-16 beats have no electron left.
- **R2 (high).** "Flips come in twos ..., so there always is one", "ends come in twos", "no accident", living 9DQ "why there are always two": true for a row. A sheet with one rim has one half. The test note cites the very paper (2312.01494) for the older two-wall statement and does not say what it claims.
- **R3 (medium).** The count of 28 waves is under a beat, the electron's 110.6 dB is under 174 GeV. A row that leaks straight needs 82 waves. The script has 82.4, the note leaves it out. Living 9ZD: "the leak between them ... is the weight".
- **R4 (medium).** Cut row: "121.3 dB under the joint" is 0.15 MeV, not 0.511, and hangs on how 174 GeV is shared between two steps. Not said.
- **R5 (medium).** "The zero sits exactly right" is not sized: 3e-12 beats. Section 2 and 9ZD speak of a half that whole charge holds; the test was made on an uncut row of 48 waves.
- **R6 (medium).** Partners "nobody has seen", "never above" the joint: in truth ruled out if their weight is from the coat, and "never above" needs a coupling of one or less.
- **R7 (medium).** Q2249 "holds" and "27 do": rows of 27 and 29 waves do not leak at all, by the saved output itself. The first row that meets 110.6 dB with a weight is 28 (114.5 dB).
- **R8 (low).** Q2251 was run for one wave per cell at the resting wave with steps that never tie a hand to itself. With such a tie a way stays open at that wave (0.32 beats); it closes elsewhere. The verdict stands, the test was easier than the words.
- **R9 (low).** Q2255 second half ("nothing more when an electron comes or goes") was not worked by any script; it is put in by taking free electrons in a fixed row.
- **R10 (low).** That a half is held in a disturbance alike at every voxel is in the code only. (It holds for uneven ones too.)
- **R11 (low).** The row's definition (both hands in every wave, wall tie 0.703 beats, no tie of a wave on itself at rest) stands in the script only, not in test or result note.

## Next steps, warnings
Do not build on "whole charge holds the electron". It holds each half without weight. Ask first what keeps the two resting places and the two speeds alike once the weak force takes one end only. Give the coupling and the share of the joint's two steps before quoting dB. Look at the one-rim proposal before saying that partners are unavoidable.

## Directly verified / only inferred / not checked
Verified: all numbers above marked own. Inferred: what symmetry nature could use; that disturbances of the strength tested would really occur; the Higgs figure assumes nothing else new. Not checked: 9HE (coat cannot hide a partner), 9UC (foam), the bench paper 2602.02612, the junction lines Q2244 to Q2248, the picture's pixels.
