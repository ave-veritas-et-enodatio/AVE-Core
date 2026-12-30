# Check of "speed as a power factor, weight as reactive power", and of the drive rows beside it

Order kept: test notes, own code and derivations, own_verdict.md (22:31Z), then scripts and outputs, then result note, framings, living document 9ZA.
Own code: mine/*.py with *.out beside each. Rerun of copies: rerun/unrolled (ur_machine, ur_line, ur_power): 285 saved numbers, every one back to the last digit.

## Short answer
- The sums are right. All fourteen lines come back in my own code. Most could not have failed.
- v/c is a power factor in one exact sense: net flow over (strength x c), with S = |f|^2+|b|^2.
- "The weight is reactive power" is true only under a naming. On a real lossless line with V = f+b, I = (f-b)/Z:
  P = |f|^2-|b|^2 at every place, Q = 2|f||b| sin(2 beta z + angle), |V||I| = sqrt(P^2+Q^2).
  At the 0.6 c shares (0.8/0.2): Q runs +0.8, 0, -0.8, 0 within half a wavelength, mean nought; |V||I| runs 0.6 to 1.0; the power factor runs 1.0 to 0.6.
  2|f||b| is the biggest reading of vars along the line, found one eighth of a wave from a crest, with the other sign a quarter wave on.
  The electron has no such place: its halves share one wavelength, so V=(f+jb)/sqrt2, I=(f-jb)/sqrt2 is a choice of names. With V=f+b, I=f-b the electron's power factor is 1 at every speed and the vars are nought.
  Also, vars measure magnetic less electric store and add load by load; the weight is the whole energy at rest and does not add.
- The answer to the person's question is right: the tie is mutual, equal from both; in motion the strengths go opposite ways (2 and 1/2 at 0.6 c), the wavelength of the two halves is one and the same, the mean of 2 and 1/2 is 1.25.

## Line by line (own numbers)
| Line | Own finding | Could it have failed? |
|---|---|---|
| Q2205 | sums right; 0.9/1.1 against 0.9045/1.1055 at b=0.1 | no |
| Q2207 | table 9e-15; tank 1 %: 0.99976 backward after 50.0 cycles (plain start), round 3e-29 | table no, tank yes |
| Q2209 | hermitian tie | no |
| Q2210 | n^2=2, mean 1.25 | no |
| Q2212 | speed 0.850914, offset 0.850918, M/sinh M 0.850918 | yes |
| Q2216 | shares 0.79999991/0.20000009 with a smooth push; books 2e-11; chance ratio 1.0000 for a full run | shares and chance: a little |
| Q2218, Q2219 | 1e-15; 53.13 deg; SWR 3 | no |
| Q2220 | flow S/2(v/c+cos 2(wt-kx)) derived and seen; continuity of ONE axis alone 6e-11 | hardly |
| Q2221 | 0.4984 and 0.3208 (E/E_c), rule 0.5 and 0.32; lone half 0.64, two maxima a beat | the size of the angle: yes |
| Q2222 | 6.02 dB, 199.09 dB, 2.47e-20 | no |
| Q2223 | 0, 0 -> 0.8; beams 0, 0 -> 2 MeV | no |
| Q2224 | 638.7, 383.2, 511.0, 408.8, 229.9 keV | no |
| Q2225 | follows from sum n n = 4/3 | no |

## Derivations worth keeping
- Handing over. i f' = b, i b' = f (at rest). With B = -jb: f' = B, B' = -f, all real. So the real part of f and the IMAGINARY part of b make one closed pair. f=cos, B=-sin: the pair's strength stays 1/2 all the time and goes f->b->f twice a beat.
  With the plain real parts of f and b both rise and fall together and nothing is handed over. Turning the phase of the whole wave by 45 degrees shifts the hand-over by an eighth of a beat. One axis alone is half electron level and half positron level.
  In one axis the swing is S/2 at ANY speed, for light too (Q=0), so the swing is not the mark of the reactive part. The mark is that the flow turns negative, down to (v/c-1)S/2.
- Load angle. Bloch picture: the axis turns at w0^2 (E/E_c) w0/w^2, the wave goes round it at 2w: 2 Im f*b = (E/E_c)/(2 gamma^3), over 1/gamma gives 1/(2 gamma^2).
  Across the travel, port along the push, all four numbers of Dirac: the same, 0.3193 at 0.6 c, for spin in the plane or averaged over spin.
  With spin square to travel and push 2 Im f*b is -+0.60 with no push at all: "nought at steady speed" is for a port along the travel.
- Line of plus and minus ties. At k=0, d=0 two states e^{+f}, e^{-f}; speed and offset both get their overlap, 1/sqrt(<e^{2f}><e^{-2f}>) = M/sinh M for steps. Impulse ties would give 1/cosh M (0.648 at M=1).
  Three directions, balanced cubes, A = sum |M_G|^2/(cG)^2: speed (1+A/3)/(1+A), offset (1-A)/(1+A). The offset falls three times as fast as the speed.
  Levels by plane waves: M=1 speed 0.9872, offset 0.9616; M=3 0.913 and 0.739 (on a line 0.851 and 0.299 for both).
  Inertia (curvature of the level) is d x offset factor / speed factor^2: on a line UP by 1/F (1.175 at M=1), in three directions DOWN a little (0.987).
- Hand-over in the salient tank. Time = pi / |wq - wd| = 1/(2 x saliency) cycles. Left at that moment: exp(-pi/(Q x saliency)), Q = wL/R.
  1 %: Q=1000 73 %, Q=100 4.3 %, Q=30 3e-5. 0.20/0.22 mH, 100 uF, 50 mOhm: 9.55 ms, 10.5 cycles, 10.3 % left (the note says nine tenths lost: right).
- A salient rotor that TURNS. Driven at r times half the split it hands over 1/(1+r^2): 0.641 at r=0.75, 0.200 at r=2. That is the electron's rule with r = momentum/(mc).
  So on the machine whose saliency is the weight, rotor speed is the electron's MOMENTUM, and 0.6 c is 0.375 % of the ring rate at 1 % saliency. In the slip row 0.6 c is 60 % of synchronous speed. These are two machines, not one.
- Pair chance from rest. Push put on an electron at rest: 0.0642 at E_c (rule 0.0432), 0.1370 at 2 E_c (rule 0.2079). In at 0.6 c against the push and out at 0.6 c: 0.161 and 0.298. The rule is for a run from far to far.
- Floor of the voxel, own code from the formula in Q2214: in/out = (kd/6)^2 / sin^2(delta). 0.02778 kd^2 at 90 degrees, 0.0552 at 45.

## Faults
See the list handed over (P1 to P12). In plain words:
- P1 (high) "The motor's equations and the biquaternion's are the same equations term by term, with nothing left over on either side" (result 1; living 9ZA and line 225). What is the same are Dirac's equation in f and b and Dirac's equation in Phi, called a motor. Of a real machine these stay over: mean inductance (a passive machine needs L_sum > |L_delta|; the electron's common part is nought), resistance, rotor inertia, the rotor's own equation of motion, the capacitors that make the table a clock.
- P2 (high) Framing 66, title and table: weight IS reactive power "on an AC line", "exact", without a word on which volts and amps. Living 9ZA leaves the meter out too.
- P3 (medium) Result 11 does name the meter (item 2), but not that a real line reads Q of both signs with mean nought and P/S between v/c and 1, and it calls the sum "the rule for a forward and a backward wave on one line".
- P4 (high) "Speed is an ideal transformer" (title, 1; framing 60 "in EE words"). A real ideal transformer in the line keeps |f|^2-|b|^2 and mixes f and b: a full standing wave stays P=0, |Gamma|=1 at any ratio. The boost keeps f x b and brings |Gamma| from 1 to 0.5. True only if out-wave is called volts and in-wave amps.
- P5 (medium) Slip and back EMF. First order for the rates only. Pole pitch does not change; in a boost the wavelength does, already in first order. Real machines run at b near 1: at 3 % slip the "common factor" is 4.1, at synchronous speed infinite. Back EMF is the E half of the first-order boost; -(v/c) x E on cB is missing, and the script never compares that half (it works out Fn[1:].imag and drops it).
- P6 (medium) The slip row and the saliency row belong to two different machines (see above); the text reads them as one dictionary of one port.
- P7 (medium) Q2212 "speed and weight both 0.8509": the rest rate falls, the inertia rises to 1.175. And the common factor is for one direction only.
- P8 (medium) The chance exp(-pi E_c/E) stands without its condition; the fixed line even starts it from an electron "brought from rest". And the pair comes out of the filled levels, not out of the electron that is there.
- P9 (medium) Framing 52: "the two fields hand the same energy back and forth", "the swing goes over completely", single-phase. For an electron at rest nothing is handed over in the whole (Q2220, Q2221, framing 66).
- P10 (medium) Section 6: (kd/6)^2 holds for the third phase at 90 degrees only, not said.
- P11 (low) "Does the reactive part slosh? One axis does": the swing is as large for light. One axis alone is half positron, said only of the lone half. Framing 66 does not say that an axis cannot be picked out.
- P12 (low) Conditions left out: "saliency 1 %" is L_delta/L_sum, so Lq/Ld = 1.02; decibels add for speeds along one line; 2 Im f*b nought for a port along the travel.

## What is said well
"Known physics in other words", "no support for voxels", identities marked as identities, the loosely worded "goes round between the axes" put right by the authors themselves, the adding-up rule, losses put in, the bench tank with its nine tenths of heat.

## Verified directly / only inferred / not checked
Directly: everything with a number above. Sources opened: Akagi 1984 (the three reactive powers sum to nought, eq. 23; no contribution to the flow), arXiv 0708.3519 (abstract), 2.3 PeV for the Crab (IHEP news page).
Inferred: that the pair does not come from the electron present (standard: filled levels); that one axis cannot be seen on one electron (standard: charge selection rule and free phase).
Not checked: the stepped block of 360,448 voxels in framing 66, the bias figures in framing 52, Q2213 to Q2215 except the floor of section 6, the other sources.
