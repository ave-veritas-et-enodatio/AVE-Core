# Challenge to the "signs" check (faults S1 to S8, hypotheses SI-C1 to SI-C4, the answer, the warnings, the ways not covered)

Own table (mine.py: own Voronoi cells, own steps, own cuts; nothing imported from the notes or the checker). It gives the saved numbers of slip.json, alone_kelvin and speed.json to the 4th digit
(0.0264 ... 3.4274; 1.3551 / 0.303; 1.9944 / 1.492; 1.3220 / 0.618; 9PG's mix 6.4746 / 0.389). Prices in steps, waves in 2 pi / cube edge. Only levels of nets that stand still.

## The points that change the verdict
1. **"Plain swap: never light, never nought" is true on Kelvin's foam only.** Kelvin: 0.335 / 0.653 at rest, 0.0174 (price 0.052) / 0.0348 (price 0) anywhere (b4.py). There every level of one whirl is double (miss 1e-14), so a nought asks for
   five conditions and there are four dials. Without a mirror point that is gone. On the note's OWN two foams (uneven 0 and 1, its own one_whirl) one whirl has an EXACT nought at rest at 5 and 7 prices (foam 0), 4 and 4 (foam 1),
   two levels, 1e-15 (b2.py); on three own foams of 12 voxels 22 more (b1.py). Beside such a price it stays: least level 1e-12 at waves off rest at 3.23, 3.17, 3.10, 3.00 (b3.py). The note's "0.0005 to 0.002" is the mesh of its price scan (0.1 step).
   So without order a plainly swapped net does have weightless things, one set for each whirl. The proof (they come twice, no tie) stands and gets firmer. The next level is only 0.012 to 0.09 up, so it is a crowd and no clean electron.
2. **"It is never the first thing to get light" is true for the 25 choices and false in general.** 22 of 25 have something higher at rest, H, N or P; the other three have exact noughts at 3.4031 (seams 1, pair 0.3), 7.8915 (5, 0.6), 8.0566 (5, 0.3) (a5.py, a5b.py).
   But for seams of 0.05 to 0.35 and weak pairs (0.05 to 0.2) no wave has any nought above the four levels at rest (a4.py, a6.py). Reason: there the top of a single end's band is one pair of states at rest (a2.py). It is slow there: 0.002 to 0.025 step x distance.
   That is found from all complex solutions p of det(H + p s) = 0 on a mesh of waves: none with a real part above the balance.
3. **"Partly on surfaces" is wrong.** Walls-only and seams-only nets with the extra minus do have exact noughts at every price 0.25 to 3.45 (1e-15, four levels; gap at 3.85 and above; c3.py). But at each nought exactly TWO of three ways lift it (second strength 4e-5 to 8e-3 step, third 1e-12; c4.py): LINES.
   Along straight lines the least level is an avoided crossing of 1e-7 to 1e-2 step (c2.py). The checker's cut-off of 1e-6 took near misses for hits. True surfaces: only the every-step net with both ways alike (one way lifts).
4. **The saved "lightest at any other wave" is mostly the electron itself** at the edge of the cut-out (speed x 0.3): 0.146 = 0.485 x 0.3, 0.185 = 0.618 x 0.3, 0.582 = 1.955 x 0.3 (d1.py). Without it the count of 25 is 19 above nought, 18 above 0.05, 14 above 0.1, 8 above 0.2 (k2.py). So "7 at 0.2" mostly sorts by speed.

## Fault by fault
- S1. pi.md section 1 itself says "One light electron can be written down with such parts, on the ordered foam", section 5 says when the two ways weigh alike, section 7 has the electron's row. So the existence is disclosed. Missing is the condition in the table row of section 2. Weight 4,695 = 137.036^2/4 is
  the ratio of field energies; as a ratio of tries it needs a middle state dearer than the steps, but two line ends side by side cost 6.6 J against steps of 452 J. The direction (very unlike) stands, the number does not.
- S2. The cut-off is indeed not stated. By the note's own words the count is 19.
- S5. Round a seam three trades taken both ways add to 5e-16 of 1, and only a film reversal with square -1 fits the table (g1.py). So the docstring "that is put in" is wrong for the table, and pg.md says so. pi.md section 5 does name the case: "with lines and gyrators alone ... put the missing sign in by hand".
- S6. The 5.1 is section 9PG's ("it needs steps of 5.1 hops on Kelvin's foam"; joint/out/speed.json 5.14 at 6.47), not only the void electron's. The point stays: E^2-E0^2 = -0.0138 k^2 at 3.54, nothing there to bring to light's speed.
- S7, S8. Text says "at rest", and section 4 says "nothing is light at rest on Kelvin's foam". Wording. "Both heavy" holds on Kelvin only (point 1).
- SI-C1. Own whole-zone search at the best price of each of the 19: nothing else at nought, nothing under the saved numbers but the electron's own cone. Refuted.
- SI-C2. Section 9CC (living, line 4768) has "twice is a full twist", so film twice = minus from the twist rule; pi.md does not mention it. But if each seam's ring of lines counts minus, the corner's levels do not move: 0.5251 hops either way (e1.py), since four rings close to nothing and four minuses make a plus.
- SI-C3. The heading in pi.md says "Lines at one corner, counted whole". The split is one seam's coil, hold/(4 pi push): 0.5249 against 0.5251, 0.0919 against 0.0919; at push 0.035 2.10 against 2.28. So it does not hang on the size of the piece at 0.14 and up. It is for an end that is held in place.
- SI-C4. No on Kelvin, yes without order (point 1).

## Answer, warnings, ways
- Every-step net without order: 2 foams of 12 voxels, 8 strengths, 11 prices each (h1.py): after the first touch no single group of four stands clear while the price falls. (Soft seams 0.3, pair 0.2: a gap of up to 0.5 opens again between 0.8 and 2.1, but the touch at 2.3 is a crowd too, 0.002/0.009/0.016.) Mix of 9PG: 0.005 against 0.325, 0.032 against 0.462 (h2.py). Filled levels: extra minus dearer by 6.8 / 2.2 / 0.41 / 0.057 at 2 / 5 / 10 / 20. All as the checker has it.
- Ways: 1) is section 9PG and its four foams of 30 and 60 voxels, and it is in pi.md's table of section 6. New is only the question whether a wall can be built so. 2) is in the note. 3) A wall that keeps voltage and turns current over takes power in on both faces: for waves it forces the two incoming ones to be equal, so it is no lossless part.
  It balances only if the picture in the wall is turned over too, corner for mirror corner, and then the partner's end does not stay at its corner. 4) With a hand and either sign one dial does not bring a level at rest to nought (misses 0.0004 to 0.007, k3.py); section 9CR: 10^20 over what is measured. srs falls apart by the note's own even rings.
  5) True, but little: wall off the middle by 0.05 of the spacing leaves 0.4 in 100 of a pair in the middle, 3 in 100 at most; by 0.2, 2 and 14 (g2.py); nothing where both corners lie equally far from the line of middles.

## Not checked
48 to 60 voxels of the every-step net; whole zone of boxes without order for the tied nets; winding numbers; the 744 maps; whether the two "unlike" strengths follow from any real wall.
