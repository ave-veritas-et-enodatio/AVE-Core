# Rerun and number check: bending set

Rerun on copies (rerun/, matchrun/; saved/ is the untouched copy, diffed equal to src/scripts). Pool set to 2. numpy 2.5.3, scipy 1.18.1.

| set | what was run | result |
|---|---|---|
| bd_smooth | full | 48 fields identical |
| bd_ticks cube | full | 30 fields identical |
| bd_ticks foams, noise | full (cheap, more than the asked subset) | agree to 2e-16 |
| bd_bend thrown | first 10% of each size (476 of 4,808) | 80 group means within 3 errors (worst 2.0); fitted slopes within 1.2 |
| bd_bend stirred x4 | first job of each size (112 of 1,192 per evenness) | group means within 3 errors (worst 2.9); slopes within 1.1 |
| bd_slide thrown | first 32 of 320, 8 of 80 | 125: 2.5 to 2.7 errors high (inside 3); 216: 1.2 |
| bd_slide stirred x4 | first 24 of 96 | within 1.5 errors |
| bd_match on saved outputs | full | 201 fields identical |

Single foams are not saved, only group means, so subsets could only be compared as means.

Frozen lines: all ten are word for word those of the prereg. bend.md equals bd_note_template.txt with its placeholders filled.

No high fault: every headline number in bend.md and section 9UD that has an output agrees with it.

| id | severity | where | fault | what is true |
|---|---|---|---|---|
| F1 | medium | 9UD "any dial moves one and hardly the other"; bend.md s1 "sliding falls while bending stays" | contradicted by the outputs | ticks 0 to 1: bending 1.70 to 0.86. Evenness 0.6 to 0.9: bending 1.98 to 1.47 (plain 2.60 to 1.73, -33%; sliding -32%) |
| F2 | medium | bend.md s1, s6, s7; 9UD | "dial has to be right to 1 part in 6,000" | 6,000 is for the ratio of the two shares, on the slow side only (3e-15). Fast side (7e-16): 1 in 25,000. As settings: price 1 in 2,000 to 2,900, tick about 1 in 4,000 |
| F3 | medium | bend.md s10, s12 (outside 1-9) | checks claimed with no saved script: 120-corner solid, chain of ticks | not found in bd_*.py; cannot be rerun |
| F4 | low | bend.md s4 | plain-spring ratio "runs from 0.64 to 0.81" | rows give 0.63 (a=0.9) to 0.81; 0.64 is the a=0.6 end |
| F5 | low | bend.md s6 | merger bound tied to "130 million years" | the paper's bound uses 26 Mpc (85 million light years); 40 Mpc is used for the hours |
| F6 | low | bend.md s9 Q1442 | "-5/3 with a sharp edge" and "Holds" | sharp values are typed constants in bd_smooth.py, not computed; the prereg calls the line an identity, the result does not |
| F7 | low | bend.md s4 against s3 | smooth-time sliding 3.37 and 3.34 with no word why | 160 foams against 320 |
| F8 | low | bend.md "By the rule"; s1 "climbs" | evenness change 0.49 to 0.64 is 2.5 errors (3.1 only from the a=0.8 liquid to 0.95); "only by hand" for ticks uses a rule written for evenness | |
| F9 | low | bend.md s1, s7; 9UD | ticks "0.21" | straight-line interpolation of log ratio between ticks 0 and 0.25; no run at 0.21 |
| F10 | low | 9UD table and "The size is a half" | no word that this is with whole lines | with plain springs: 0.66, and 0.63 to 0.81 |

## Numbers not in any output
Reproduced by arithmetic: price 2.3 to 3.3 beats (only in bd_mknote.py's check list); 2e-27 m (whole lines; plain 1.6e-27); 17 to 21 beats in J (15,000 to 19,000); 5.3e-12 J/m3; 4 and 2 parts in 1e11; 9e9 J/m3 and 2 parts in 1e11 (needs Earth mean density 5,514 kg/m3, not stated); 7.5 to 28 (from 0.119, 0.443 of section 9WC); 210 to 790; "hard balls freeze at 0.98" (textbook packing 0.494).
Not traced: "N/2 or more" beats (tagged by head); "over some 100 beats" (9UD, another lane's hand sum); the independent check's body-centred foam result (CHECK.md not provided).

## Could each line have failed
| line | verdict agrees | could it have failed |
|---|---|---|
| Q1442 | yes, with its mark | no: standard sum, identity |
| Q1443 | yes (0.492; 0.522) | measured half yes; plain-chance 0.52 was worked beforehand |
| Q1444 | yes | yes |
| Q1445 | yes (-0.07, -0.03) | yes |
| Q1446 | yes (3.34; 81%) | yes |
| Q1447 | yes (0.66; 0.51) | yes |
| Q1448 | yes, fails (factor 1.3) | yes |
| Q1449 | yes | first half no (identity); second half yes |
| Q1450 | yes (4.6) | yes |
| Q1451 | yes (2,000 to 2,900) | first clause yes; second follows from it (lag as 1/s^2) |
