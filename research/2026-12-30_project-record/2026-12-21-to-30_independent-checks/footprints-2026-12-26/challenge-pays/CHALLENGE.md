# Challenge of the check of 9PM, "does it pay"

Unit: steps, a voxel. 24 kinds, steps as strong as pairs, inertia hbar d/c, Kelvin's foam, unless said. Codes here are mine unless marked (copy).

## The point that decides: the price (P1, BA-C3, AU-C3)
Tried to refute it four ways; it stands.
1. Text. The table counts A L(L+1) over ALL halves on a voxel. With 3/4 A in the price, a lone electron still brings 2A s.L'. Section 5 counts that term for the vacuum's own ends (-1.48), but the price leaves it out. AU-C3 admits the mean; the result note does not say it.
2. Sign, by proof. The mean of s.L' is nought in the vacuum. The lowest level is concave in the strength of an added term, so a term with zero mean can only lower it. The price must go up.
3. Size, `own_price.py` (own net, own voxel with 8 + 6 walls, ends' halves in): second order 0.54, full local scattering 0.61, own kind 0.115. By area 0.51, 0.57, 0.125. The by-area case had not been worked by anybody.
4. Size, `exact_dress.py`: one voxel with 14 walls and an electron on a closed chain, all states: 0.64, 0.66, 0.68 for 5, 9, 13 places, second order 0.56.
Rule price 13.60 and 13.64 (the notes 13.55 and 13.59). Light at 14.25 and 14.26 (`last.py`).

| | rule price: margin | light price: margin | the notes' own parts at 14.25 (`yard.py`, copy) |
|---|---|---|---|
| walls alike | 2.93 | 1.74 | 1.60 |
| by area | 3.58 | 2.37 | 2.19 |

Two voxels sharing a wall add 0.17 to the rings (`pairvox.py`); the seam's missing part takes 0.08 off. So 1.6 to 1.8 and 2.2 to 2.5.
Kinds needed (`own_balance.py`): 18 and 16 (by the rule, same code, 15.6 and 14.0). With 22.5 kinds 1.29 and 1.90.
Inertia at which 24 kinds are level: 0.70 and 0.59. At half: -1.9 and -0.7. Steps 1.5 times as strong: -0.3 and +0.1.

## The yardstick (P2)
Best margin against the difference of the two ways named beforehand, the notes' own parts at 14.25: 1.60 against 2.39, 2.19 against 2.73. "Not decided" by the note's own rule.
Narrower than stated: with the 2.30 quoted in the note, my 2.37 by area is just over it. And both ways named beforehand put the rings lower by 3.3 to 5.7 (alike) and 4.1 to 6.9 (area); but the second fails Q2131, which is why the note took the full voxel instead. The best count still leans to the rings.

## Upper limit (P3)
Saved output: -1.831, -0.656, +0.043 at 13.00, 13.59, 14.00. Crossing 13.98. At 14.25 some +0.5 by area, +1.4 alike. The text gives no price.

## Rim (P5)
Rim speed over light's: L/2, or sqrt(L(L+1))/2. L = 2 gives 1.00 or 1.22. Shares (copy of the checker's code) 18, 59, 21, 2. There is no cap on L, so there is no strict floor either.

## Corner (P6)
Hop over shut cost for 24 kinds: 2.33/9.01 to 2.33/8.13 = 0.26 to 0.29. There the piece is dark and the miss is 16 to 18. "1 to 4" is from 0.03 and 0.10. The dark error of the corner does not carry over either: in the bulk the notes' dark sum is too HIGH by about 0.1.

## Foams without order (P7, NEW-1)
1.75 over a slope of 0.35 a kind gives 19 by the rule. The same shortcut (one mean sort of wall) run on Kelvin's foam gives 3.03 and 3.99 in the saved output, where the main sum has 2.83 and 3.43. The note does not say so. Taking off 0.2 and 0.65 x 1.75, alike leaves about 0.4 to 0.6. An estimate.

## Strands (P8, BA-C2)
`flux.py`: swing round a seam 1.240 g^2 (54 voxels), 1.241 (128): factor 0.746. 18 x 0.309 x 0.254 = 1.4 steps at one price for all. The note's half a step over its own slope (0.32 a kind) is 1.0 to 1.6 kinds, not "under one".

## Seam in the dark vacuum (P9)
`seamsign.py`: ring sign turned for ONE of two kinds, so only the shared round trip changes: -4.76e-5 (185,609 states), -4.83e-5 (936,327). Times 276 x 12: 0.158 and 0.160, against 0.076.

## Third states (BA-C5)
`patterns.py`, 54 voxels, walls and sea settled against each other (pull tested to 1e-10): starts with some walls shut, one sort shut, or nearly all dark all run to "all open". Frozen random ring signs stay 4.5 to 6.7 above. Product states only.

## Sampling (WAYS)
One kind's weight is real and positive for any sudden walls and any turning of the voxels: exchange of the two halves of the table, times half a turn, times complex conjugation, commutes with it and squares to minus one. 12 random histories: sign +1. So the ends bring no sign trouble for any number of kinds. The walls' own weight is not worked.

## A lower bound for "either side"
The two vacua are two states of ONE table. Only its lowest level has a bound from below; "the dark vacuum" as a state that hangs on has none of its own.

## A slip of mine, mended
The first pattern search had the pull on a wall with the wrong sign; its numbers are thrown away. At steps of 1.5 the long-time overlaps ran out of digits; cut at 0.8, and the main case is the same to 0.01.
