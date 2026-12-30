# Audit: one block of voxels in neat rows, stepped in time (Q2226 to Q2234, section 9ZB)

Order kept: test note, own work, own_verdict.md, then scripts and outputs, then result note, then 9ZB and the size lines of 9YA. Nothing stepped: levels, slopes, sums over waves, Dirac and Maxwell in smooth space. The saved scripts were read, not rerun (another helper does that). The five recorded runs themselves are therefore known to me only from the saved outputs.

## What I ran (own code, this folder)
own_rule/own_fast (8x8 rule, two-tick matrix, levels, slopes), own_light (rings, leapfrog), t1 (top speeds), t2 (unlike dials on the two kinds of voxel), t3/t11 (slide), t4 (levels in an even magnetic field), t5 (cloud by levels), t6/t13 (Dirac), t7 (Maxwell in the closed box), t8/t12 (real size, muon), t9 (dial scan), t10 (gap against the reading formula).

## What I derived
- Rule = e^{-i mu}P1 - e^{i mu}P2 + e^{i delta}R. For long waves: H = beta(m + r k^2) + alpha.k/3 + cot(delta)k^2/9, r = -1/(9 sin delta).
  So the electron's own top speed is (1/3)(1 - mu/sin delta). Slow electron, delta = -90: c^2 = (mu/9)(cot mu + 2 tan(45deg - mu/2)).
- mu = (contact)/(3 electron lengths). The shift is FIRST power of weight x voxel. |1/sin delta| is never under 1, so no dial takes it away. Only +-90 keep electron and positron alike.
- Unlike dials (0 and 180) on the two kinds of voxel remove it, but split the two spins in the first power (2.3 % at mu .01): no cure.
- Three-tick energy reading is short by omega^5/30.
- Sideways slide by Dirac = v/(2c) electron lengths.

## Numbers against the lines
| | own (levels / smooth) | run |
|---|---|---|
| light's number, mu .1 / .05 | .36172 / .34869 | same |
| end speed axis / contact, against Einstein | +.3 / -4.0 % (one wave +.36 / -3.94) | +.14 / -4.2 % |
| contact against axis, half voxel | -4.28, -1.29 % | -4.36, -1.39 % |
| way of the cloud, Einstein / Dirac | 32.00 / 31.89 contacts | 31.95 |
| root(S^2-P^2): Dirac's own cloud / run axis / run contact | -1.34 % | -1.28 % / -4.92 % (fine -1.30 / -2.36) |
| unused share | .064 -> 2.34 %, fine .67 | .060 -> 2.33, .67 |
| gap at the end from omega^5/30 | .056 keV, fine .0035 | .054, fine .0058 |
| light field, closed box | .14 -> about .41-.44 keV | .138 -> .413 |
| flash: one wave / its own mix | .9885 / .98175 ; fine .9969 / .99504 | .98165 ; .99501 |
| slide, Dirac / net alone | .4177 / .345 centre wave | .340 with flash, .332 without |
| magnet g, coarse / fine | 1.54 / 1.74 | not looked at |

## One top speed?
Not on this block. Light .3617 long wave. A weightless walker .3333. The electron along a contact tops out at .855 c (p = 2.4 mc) and then slows; along an axis it reaches .99 c, and from p = 2.45 mc it is faster than light of the same wave length. On the finer block, along an axis, it passes even long light from p = 5.4 mc. The push stops at 1.73 mc.
At a real size: tuned to the electron, slow and fast electrons (1 >> k >> mu) agree with light to second power. Untuned miss mu = 3.0e-17 at 3.5e-29 m. Published: electron faster than light by at most delta 5e-20 (arXiv 2204.02956, opened; 2.5e-20 in speed) -> 600 to 1200 times too much. A muon under the same rule keeps 206 mu = 6.2e-15 after the tuning. The 120 PeV muon of KM3NeT (arXiv 2502.13201, opened, gamma 1.15e9, lower .57e9) allows 4e-19 to 1.5e-18 (my estimate, 1/(2 gamma^2)); that asks for contacts under 2e-33 to 9e-33 m. The project's "7e-32 m with the best trim" is for one electron and light only; it leaves the muon 8 to 33 times over.
Better way to set it once: light = 1/3 for all, and mend the shift inside each particle's own rule; or a tie whose first power is nought. What is left then: second power, by direction (electron less light +.069 k^2 axis, +.014 k^2 contact, in omega/k).

## The dial
+90 instead of -90, coarse, one wave at sqrt3 mc: axis +4.85 %, contact -6.8 %, contact against axis -11.1 %, unused 4.2 %, light's number .2936, reactive part +3.1 % along the axis. So Q2227 and Q2228 would fail and Q2230's numbers double. Near -101 the contact miss is nought at this ONE speed, but then the axis is about 4 % fast and electron and positron have unlike inertia. No value removes contact against axis: the weightless walker itself runs +.0185 k^2 along an axis and -.0555 k^2 along a contact at +90 and -90 alike.

## Faults
F1 high: "Light's speed had to be set by hand once" (In short, section 5, 9ZB, row 271). It was set twice, .3617 and .3487, 3.7 % apart, because the number hangs on weight x voxel. One number serves one weight. A partner twice as heavy on the finer block misses by 3.7 %; a muon see above. The note does not say so, and builds its "calibrate once" test on it.
F2 medium: section 5 "one number", and the axis law to .2 %, hang on the second dial's sign too (-90). With +90 the axis miss is 4.7 to 4.9 %. The result and 9ZB say only "a quarter turn", without sign or consequence. The test note does say it.
F3 medium: "The weight is the reactive power in the run too: stays put to 1.3 %" and "Q2228 Holds" are for the axis run. In the contact runs, saved output, it falls 4.9 % and 2.4 % (Dirac's own cloud 1.3): over the line's 1.5 % on both blocks. Not said in the note or 9ZB. (P/S against v along a contact is given in section 5.)
F4 medium: the flash is stepped without the electron's current (vb_run: light_tick(R.pulse, 0.0)). So nothing the electron does can change it: "keeps its 1,827 keV to 1e-12", its speed and "goes through" could not fail. Legitimate, as light is linear and the answer goes into the other field, but not said. The "0.12 in the flash" of 9ZB's ledger is 7e-5 of 1,827 and so contradicts 1e-12: it sits in the overlap of the two light fields, which was not summed.
F5 low: at rest the middle, read from where the cloud is, shifts .059 contact in y and in z (saved, "middle_seems_to_move"), over the line's .05. Only the other reading, 0.000 by currents, is given. It is the tails that meet round the block, not a drift.
F6 low: the run's slide .340 and .378 holds a push of about .008 from the flash, which is polarised along that same y. Without it .332 and .370, so 21 and 11 % short, not 19 and 9.
F7 low: the two-column table of section 5 does not say that the electron's magnet was not looked at. From the levels g = 1.54 and 1.74: 23 and 13 % short, first power (3 mu), a larger miss than the slide.
F8 low: the test note's own field of .35 keV at the start is for open space; in this block it is .14. Section 6, "a mistake in the test note", names only the half tick. And "five runs and no others" stands beside three runs at rest and two along the axis (disclosed in section 6).

## Could the lines have failed?
Only by a slip in code, or by the coupling: Q2226 way/share/energy, 2227, 2228 (Dirac put in; levels worked beforehand), 2230, 2234. Q2232 identity. Q2229's gap: the light half is exact algebra, the electron half is "slope of the level = speed"; so it tests code and meter. Q2229's range, Q2226's width and Q2231's speed could fail and did, because the yardsticks were wrong. Q2233 a true miss, known beforehand.
What the run adds beyond the levels: the coupled stepper is coded rightly and the back action is small (31.950 against 31.954).

## Direct / inferred / not checked
Direct: rule, levels, dials, light's speed, Dirac way and slide, Maxwell field size, reading error, magnet, pulse mix, saved numbers against the note.
Inferred: the runs' truth (from saved outputs and agreement with levels), muon bound (own estimate).
Not checked: rerun of the scripts, the picture, 9YA beyond order of magnitude of its sizes, timing.
