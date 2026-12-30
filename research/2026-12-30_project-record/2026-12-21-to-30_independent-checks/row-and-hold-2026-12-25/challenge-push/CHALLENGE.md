# Challenge of the push check (P1 to P11, PU-C1 to C3, ANSWER, NEXT)

All code here is my own (net.py, pnet.py, scha.py, c2.py, scan2.py, shrink.py, thrown2.py, more.py, mass.py, well.py). No engine, nothing stepped in time: levels of nets that stand still.
The thrown foams use the same draw rule and seeds as the checker (100, 101), so they are the same foams, not fresh ones.

## 1. What came out again
Spring of light 41.85, plain 1.53, direct area over gap at 1: -15.97, a place of the row -6.27 (area) and -11.75 (area over gap).
All bubbles free (frozen waves in boxes of 16 and 54, c2_*.out): seas to tip 44.9 (row, area), 22.8 / 21.9 (row, area over gap), direct .81 area 45.1, direct .70 gap 22.1 / 21.3,
gap at .6 25.5 / 24.8, .5 28.9, .3 38.5, 1.0 15.2. 28 places against 1.87 and 0.91 to 0.95: 15 and 29 to 31. Long shears (c2_shear5.out) tip later (54 and 31), so the short waves set it.
Short one-way rows bear 1.9 to 2.4 places and need 9.1 to 10.6: 4.2 to 4.8 times.
Counterweight: 0.02 (area), 0.20 (gap) left of 87.8 and 164.7. Those are 14 places, HALF a kind; a kind of 28 has 175 and 329.
New bubble: -5.99 and -7.36 over the width.

## 2. The decisive mistake of the check: light's "wall without limit"
The check adds up half of light's rates as if every phase were a spring. On a wall that closes, the phase swings over the full circle and the spring picture ends.
The living document says so: section 9PA (whole lines on each contact) has a hump of up to 6.1 beats, 4.7 to 10.8 for nine in ten; section 9WB and the table at line 1247 have 4 to 22; the table in section 4A says "each small wall put right for whole lines".
I redid light with compact phases in the best Gaussian state (scha.py; an upper bound on the energy). In good order: 11.65 for 11.82, spring 40.2 for 41.9. On thrown foams: 17.3 and 16.5 a bubble for 22.4 and 19.8; section 9PA has 17.
Consequences:
- One bubble pushed through swaps along three ways up to about one spacing (scan2.out, steps of .025): with the row by area the sum of light, plain waves and 672 seas goes down from the first step to about -1,700 to -1,900. The most it has to climb on the way is 0 to 125 beats, never above the start. By area over gap no climb. By springs the same ways climb up to 1,511.
- Force on a bubble in thrown foams (thrown2.out), median: light and like 703 and 1,079 (springs: 3,330 and 6,136, as the check has); row 1,181 and 1,127 (area), 1,942 and 2,014 (gap). So light no longer pushes harder than the row on most bubbles: 11 and 18 of 32.
- One bubble moved along a line in a thrown foam (well.out, one bubble only, run cut by time): light has pockets between barriers of 50 to 170 beats; the row changes by up to about 80 to 100 (area) over the same way. So light does hold there, in small pockets, and is of the row's order. "No hold at all" is wrong; "508" does not carry over is right.
Limits: all 12 kinds are given light's own strength; stronger ones saturate sooner. The Gaussian state can jump from one solution to another.

## 3. Size
Whole foam: every term goes as one over the length, so no size is preferred. Relative size is another matter (shrink.out): one bubble shrunk in place at fixed volume of the box costs
+1 (width .92) up to +74 / +98 beats (width .47) with 24 direct electrons and no row, and falls below nought only under some .43. With the row it is downhill from the first step (-55 at .92, -2,900 at .47).
So without a row equal bubbles sit in a shallow well; the row removes it. The check's "with or without a row" and "+67 over root(width)" both go too far: a new bubble's light peaks near 18 beats a kind and then falls to nought with the width.

## 4. Reading the text
- The restriction to one bubble in good order is in the note: Words paragraph ("springs on one bubble of the foam in good order") and section 11; and in 9UC's Words. It is not in the title, the fourth bullet or the status line.
- Section 6 names the counterweight, says it would have "the electron's levels and light's sort of noise" and that nothing in nature hints at it. 9UC says it right after the mark. In the 2002 paper the field is bosonic and "designed to cancel the contribution of the heavy fermions": a subtraction in a computation. In a vacuum of real voxels it would have to be real.
- Section 6 and 12 name the smaller form of the push from one electron without a row (9WC, 9UB).
- P5: 3,000 to 3,400 is the sea alone for the row, so 100 to 120 is the same thing for a direct tie. The words "leaves ... to be set" are what misleads.
- P11: the test note lists -16.0 at a tie of 1 as known beforehand, so 3 to 14 cannot have been meant for a tie of 1. It is for "either tie" of the trial (.81 and .70).
- P10: at the trial's own tie the table already has 9.1 to 9.2 and 13.4 to 13.7.
- P9: 45 jumps, 9 to 763, median 26, are in sea_close.json; the note's words are "while a gap closes". 9WB tells of jumps of 11 to 227 at four-port corners on the plain hop.

## 5. New
NEW1: the energy table's 260 and 115 for light on voxels as they fell are spring sums. Section 9PA of the same day has 17 beats a bubble. That makes about 205 to 210 and 60 to 70 (two foams of 32), so 180 to 350 beats come free, not 130 to 300. The conclusion gets stronger.

## 6. Not checked
Where a whole foam ends up with all bubbles free to give way; the 24 against 22.5 kinds beyond the margin; other rules for light's contact (the check has 26 to 56); four-port light noise.
