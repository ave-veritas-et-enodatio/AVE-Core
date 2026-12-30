# Trace of figures and sources, 9PL (no scripts rerun; saved outputs compared)

No headline figure differs from its saved output. Q2117 to Q2124 are word for word the test note's (all 8 compared); the test note equals its committed form at 8e510c0e (08:15:50Z), before scripts and outputs 8d9125be (08:27:53Z), pull 93f7aaa6, mixed ff6c681d, reader 7341fba5. Verdicts 6 hold / 2 fail follow from the outputs. Git shows commit order only, not that nothing was run earlier.

| id | severity | where | fault | what is true | evidence |
|---|---|---|---|---|---|
| F1 | medium | living 9PL bullet "What is left of exclusion"; row 259c | "give ... the table of Q2082 to 10^-13" with no condition | only where lines and halves cost nothing; with their costs Q2124 failed (up to a quarter of the spread) | Q2123 text; corner_table.txt; corner_walk.txt |
| F2 | medium | result 13, arXiv 2111.01139 | "the change between the two vacua sits where lines and rings trade places", no dimension or net given | paper: 3+1d, hypercubic (Hamiltonian form on cubes); Z2 self-dual point; says numerics suggest first order (a jump); does not itself say the transition sits at that point; nothing on Kelvin's foam | arxiv.org/abs and /pdf, page reader |
| F3 | medium | result 9, last bullet (and "1.4014" in first) | "some 150 hops", "a quarter", "1.4014": second reader's figures | in no saved output of the note | search of rings/out |
| F4 | low | result 4, Q2118 | "two thirds to all of what a leash of 59 J asks for (section 5)" | section 5 has no such figure; follows as 0.256 x 59 = 15 J, unstated | result 5 |
| F5 | low | result 4, Q2121 | "At least 0.997" | least is 0.99693 | corner_tied.txt |
| F6 | low | result 5, living | "13 or 6 J" | not in an output; follows from 903 J x (row - ring)/|ring|, step unstated (mixed.txt is in units of J) | mixed.txt |
| F7 | low | result 1, living row 1440 | "14 to 23 times" | only for 3.5e-29 to 1e-31 m; 13.7 to 17.7 at 3.5e-29; up to 31.8 at Planck's length | tipping.txt |
| F8 | low | result 5 and living, "If rows may cross" | no condition on walls | shown for walls alike only | Q2117 text, rg_leash.py |
| F9 | low | result 4, living status | "Six hold" without saying which could hardly fail | test note: Q2117, Q2119, Q2122, Q2123 "could hardly fail"; 0.256 was already in the test note by hand | prereg 4, 5 |
| F10 | low | living bullet, row 259c | change at 0.256 stated flatly | it is where two second-order sums cross (result 4 says "two sums") | rg_tipping.py |
| F11 | low | result 13, Yao-Fu-Qi | "its title is ..., and not as I had it in the test note" | the test note gives no title | prereg 3 and 7 |
| F12 | low | result 13, Yao-Fu-Qi | loose ends "run free" | paper body: expected/supported on the decorated honeycomb only; plain honeycomb expected critical; loops fill every site | arxiv pdf, page reader |

## Lines that hold: could they have failed?
- Q2117: hardly (worked by hand in the test note). Clause 1: bounds 0.0345 and 0.0657 >= 0.03. Clause 2: 0.665 below nothing, 0.595 below rings.
- Q2119: no (0.256 and 0.500 already in the test note, same recipe).
- Q2120: yes (hand estimate 14 to 16 against a threshold of 10). 13.7-17.7, 17.5-23.1.
- Q2121: yes (open). tied >= 0.9969; four states within 0.029; next >= 32.17.
- Q2122: hardly. 0.004 to 0.021 < 0.1.
- Q2123: hardly. 128 levels to 8.9e-14.
- Q2118 fails (9.9 to 15.2 J > 8; with one kind of end it would be 5 to 7.6, under 8). Q2124 fails (0.16 to 0.24 > 0.03).

## Sources
- 1012.4470: abstract says it (see F11, F12).
- 1312.3922: says it (square, honeycomb critical; kagome gapped; 2d).
- cond-mat/0302460: abstract says it (title and summary by page reader).
- 2111.01139: see F2.
- PRL 59, 799: publisher page could not be opened. A university record's abstract does not give the contact's form; Wikipedia gives it as the spin-2 projector and cites this paper.
- PRB 48, 3844: publisher page could not be opened; university record's abstract gives 1.401484038971(4).

## Not checked
"80 seconds", "run twice" (the 2,031 count does match the JSON), Grant's quotes and times, the second reader's message, hand proofs, figures "by head", section 12.
