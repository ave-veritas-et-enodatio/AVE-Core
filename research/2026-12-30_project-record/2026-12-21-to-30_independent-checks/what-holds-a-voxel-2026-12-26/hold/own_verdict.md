# Own verdict, written before opening any saved script, output, result note or framing (test note read only)

Own code in WORK/own (foam.py: periodic power diagrams, light, light with whole lines by a Gaussian variational state in the cosine model, plain, electron; gradients by adjoint, tested against differences to 7 digits). Beats, mean room 1.
Reproduces "known beforehand": one-cell springs 41.8 / 1.53 / -6.24 / -11.87; levels 11.82 / 1.07 / -4.64 / -3.72 (note says -4.7, -3.8).
Gap tie means: area/(gap) times a FIXED length s (this is what gives -11.87).

## Counts, Kelvin (known 12 + 4 in place; springs / whole lines at 1/137)
(rooms kept | sizes, places fixed | both free), k-sum converged or Gamma of the box:
- box 2,  area .81: 45.3|52.0|45.3 ; gap .70: 22.8|66|22.8
- box 16, area .81: 45.3|25.0|19.8 ; gap .70: 22.2|32.5|22.0   (area .5: 54|40|31.6 ; area 1.2: 35.6|16.9|13.4 ; gap .5: 29|45|29 ; gap 1.0: 15.4|22.8|15.4)
- box 54, area .81: 45.3|24.0|15.4 ; gap .70: 21.4|30.5|20.1
- box 128: 45.3|23.1|13.9 ; 21.4|28.2|19.7
- box 250: 45.3|21.4|13.2 ; 21.3|25.7|19.3
- long-wave limit: about 12 (area .81), 18.5 (gap .70); area .5: 18; gap .5: 23.
- whole lines: 1 to 6 per cent lower everywhere (45.3->44.8, 21.4->21.1, 19.8->18.9, 13.2->12.4). Changes no verdict.
=> Rooms kept: note's 38-55 / 19-28 stands, does not depend on box. Both free: the count FALLS with the box and ends under 24 at all six ties I used. The even Kelvin foam does not bear the known list in the infinite foam.
Why: the points of the power diagram and the walls can be stretched separately. For patches: light goes as [(1+c)(1+g)]^(-1/2), electron by area as (1+c)^(-1). Exact: count = 3/7 of the ratio of levels, not the ratio itself. 3/7 x 31.5 = 13.5.

## Q983 holds by algebra (h = C/s + p s^3). Could not have failed. But the sign of C depends on the pattern: +35/+57 a cell on Kelvin, -99/-85 on cubes, -69/-55 on hexagonal prisms.
## Q984 4/9 rule: exact for light, plain, area tie IF points and walls scale together. For the gap tie (fixed length) the electron spring is 2.1 to 2.35 times 4/9 of its level: the count is 17.5 at .70 (24 at .5, 12 at 1.0), NOT 37 to 40. With points free to lag: 13.5 (area .81). So "bears 30 to 32 by area" only for scaled-together patches; "37 to 40 by gap" is wrong. Row sums: 146-672*4.64 = -2973, 146-672*3.72 = -2352: inside -2300..-3200. Known sum +35 / +57 on Kelvin: ok. It could have failed for the gap tie, and does.
## Q985 holds (45.3 and 21.4; ties .5-1.2 give 54-36 and 29-15). Could have failed.
## Q986 with places held still: 25 (box 16) falling to 21 (box 250) at .81, 32.5 falling to 26 at .70. With places free to follow: 19.8 falling to 12, and 22 falling to 18.5. So lower ends of the stated ranges break; "24 to 45", "30 to 60" are box-of-16 numbers with places held. Stretch where sizes hold and places do not: only in the sense "places held still". Could have failed, and does in part.
## Is even Kelvin a rest at 24? No, at neither tie, in the box of 16 already (19.8 and 22). From a small jitter it goes downhill all the way, NO hump: by area a cell runs to nothing (dE < -20 beats a cell and falling), by gap two points meet and the sum falls without end. 4+4 seeds, springs and whole lines, 1 and 4 k-points. No rest nearby found.
## Other foams: Weaire-Phelan box of 8: by area .81 rest is lost between n = 16 and 20; gap .70 between 16 and 20; area .5 between 24 and 30; gap .5 just under 24. Random foams of 20 and 23 cells (5 of them): give way at 12 to 16 at both ties. So Kelvin is not the worst case, the count is lower elsewhere.
## Q990 holds: all thresholds < 672: rooms kept 45/21, sizes 25/32 or less, flattening [100] 229/186, shear 55/31. The row asks 672/45=15, 672/21=31 (rooms kept), 672/13=51, 672/19=35 (all free). Given the known springs it could hardly have failed.
## Q992: 174 GeV 3e-11 beats, vacuum level 2.5e-98, gravity 7e-10, one charge 0.01, push 0.007, exclusion 0.13 to 2.9 beats. Under 5. Holds.
## Patterns, light a cell: Kelvin 14 walls 11.82; Weaire-Phelan 13.5: 10.77; Laves C15 13.33: 10.50; 12 walls (fcc) 9.38; hexagonal prisms 8: 4.45; cubes 6: 2.39. Whole lines: 11.65, 10.63, 10.37, 9.27, 4.41, 2.37: same order. Light (12 kinds) likes cubes by 113 beats a cell over Kelvin. Known list in all: Kelvin +35/+57, fcc +5/+27, prisms -69/-55, cubes -99/-85. Cubes bear 3 to 6 electron-like waves against flattening: with 24 they flatten from the first step and fall without end.
It hangs on counting one way to shake per wall (modes = walls/2 - 1: 6, 5.75, 5.67, 5, 3, 2). A cube pattern jittered by 0.001-0.01 has 16 walls and light 330-99 beats a kind with springs, 124-49 with whole lines, against 2.39 for exact cubes: the model is not continuous there. Every number of the model that is worked on Kelvin's foam (11.8, 146, the counts, the sign of the sum) hangs on this choice.
