# Rerun check of swapped-wires and lopsided (copies only; nothing outside this folder written)

## Reruns
| set | ran | compared | result |
|---|---|---|---|
| swapped-wires (sw_all.sh, one at a time; picture left out) | 17 of 17 | 17 files, 707 numbers | all match; only the rounding-noise "miss" entries of corner.json differ |
| lopsided (lp_all.sh) | 74 of 102, incl. all 13 asked | 74 files, 3148 numbers | all identical |
| not run | 21 lp_first (foams 0 whole, 1-5), 7 lp_room (foams 2 at 4.5-6.5, 3, 4, 5) | - | their figures traced to saved outputs only |

The source copy lacks folders twoends and flowing_net that jo_common imports: every script first failed. Taken with git archive from c55d125c (the other folders are identical to that commit).

## Other checks
- Q2073-Q2078: word for word in the test note. Test note file identical to commit 22fd8a26b (01:53) and before result e6f0c33f (03:13). c55d125c has no test note and says so.
- Judging: one verdict per line (two halves for Q2075, Q2077). Q2073, Q2074 first half: identity / theorem, could fail only by a bug. Q2074 room half, Q2075 first half, Q2076, Q2077, Q2078 could have failed. Q2075 second half follows from the proof. Q2073: the sqrt(E^2+F^2) clause was not computed on Weaire and Phelan.
- Gyrator page: says what is taken (passive, linear, lossless, two-port; current to voltage; Tellegen 1948).
- hep-ph/9911532: the abstract page does not mention Weingarten; the full text does (pion lightest, positive measure).
- Lieb 1989 (Princeton abstract page): ground-state spin theorems; nothing about weights without negative values.

## Faults
| id | sev | where | says | is |
|---|---|---|---|---|
| F1 | high (headline wording, no number differs) | ph s.1 bullet 1, title; pi s.1 and s.6 row 2 | nothing both wires share brings the right sign, any foam, any strength, by proof | ph s.2 excludes limited room and a turning voxel from the proof; those rest on ordered foam, price 6.5, strengths 14 and 16; turning voxel on uneven foams not worked; turning voxel does make lopsided fillings (Q2077) |
| F2 | high | pi s.4 bullet 2 | on two uneven foams least weight comes down to 0.0005-0.002 | grid step 0.1 artifact: levels are exactly nought (1e-16) at 4 to 7 prices for each foam and sign (bal_uneven2.py) |
| F3 | medium | pi s.5 "one family, one whole number t" | every exchange turning up into down is in it | only if nothing stays in its wire. mix_check.py: whole, pairing-keeping, alike-wires exchange with up->down that mixes the wires. Corner count covers only the family |
| F4 | medium | pi s.4 cubes bullet | bonds closing after two rounds need rings of odd number | needs an odd number of swaps round a ring; odd ring only if every bond swaps |
| F5 | medium | pi s.5 table last row | light electron alone in 17 of 25 if the ways weigh unlike | 19 of 25 have a light balance; 17 needs an unstated cut "next level > about 0.05"; computed with one way fully shut |
| F6 | medium | ph s.8 "By the rules I had fixed" | quotes the "If all hold" conclusion | Q2075 and Q2077 failed in part, so that rule was not met |
| F7 | medium | pi s.4 | a single pair of levels each time | not in any saved output (true at the exact balances of F2) |
| F8 | low | ph s.4 | right sign 14 to 15 in 100 weaker | 12 to 13 weaker (strongest is 14-15 stronger) |
| F9 | low | ph s.1 | up and down part by up to 4.5 hundredths | lowest pair, voxel shared; higher pairs up to 33 hundredths |
| F10 | low | ph s.6 | stay alike to 5e-14 | ten lowest only; all levels up to 1.6e-13 |
| F11 | low | ph s.7 row 1 | 3,700-4,400 J (20,000-22,000 ordered) | 3,700 is from uneven (8.2); ordered 8.8-9.7 is 4,000-4,400 |
| F12 | low | pi s.7 | 151 J (770), 600 J (1,900) | odd-in-wires case only (even: 0.65); pair 0.6, first of four balances, one way shut; light-speed factors not saved |
| F13 | low | pi s.5 foam rows | 80 corners, ranges | corners with a wall store under 0.02 dropped first (script), not said |
| F14 | low | ph s.2 | Lieb cited for no-negative-weights | the opened abstract page does not show it |
