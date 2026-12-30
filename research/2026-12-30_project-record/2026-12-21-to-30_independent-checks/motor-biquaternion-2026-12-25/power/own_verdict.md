# Own verdict, written from the two test notes only (before scripts, outputs, result note, framings, living document)

Own code: /home/user/audit13/run/power/mine (a_line, b_axes, c_push, g_lz, e_machine, f_line, f_3d) with .out files.

## Port note
- Q2205 HOLDS as arithmetic (could not fail). 1-b and 1+b: sum 2. sqrt((1-b)/(1+b)) = (1-b)/sqrt(1-b^2). Limits I would want stated:
  (i) only the two RATES. In a machine the pole pitch (wavelength) is the same for stator and rotor; in a boost the wavelength
  changes by the same Doppler factor as the rate, already in FIRST order (b=0.1: motor pitch 1/1; boost 0.905/1.106). So "to first order a drive
  has this knob" is right for rates and for E, wrong for lengths. (ii) b is rotor speed over synchronous speed, which can be 1 or more; v/c cannot.
  (iii) back EMF v x B is one HALF of the first-order boost of E + IcB; the other half is cB -> cB - (v/c) x E, which a machine drops (magnetic limit).
- Q2207 table HOLDS as an identity (1000 random, 9e-15). Naming: flux<->rate of change, current<->halves, L_sum<->a level common to both (qphi), L_delta<->w0, 2theta<->phase of the tie.
  Left over in the machine: passive machine needs L_sum>|L_delta|, electron has common part nought; resistance; inertia; torque (partner would be 2 Im f*b, for an angle that is no moving part).
  Also: table is algebraic (flux from current), Dirac is a rate equation; only with capacitors does the machine get a clock.
  Capacitor half COULD HAVE FAILED. Own circuit: LD/LS=1 %, no loss: 0.99976 of the power backward after 50.0 cycles (=1/(2*0.01)); round rotor 0 (3e-29).
  With loss: hand-over needs Q >> LS/LD: left at the swap Q=1000: 0.73, Q=100: 0.043, Q=30: 3e-5. So on a bench NOT with 1 % saliency; LD/LS=0.3 and Q=10-30: 1.6 cycles, 60-94 % left, share 0.97-0.98 (never 99.9).
- Q2209 HOLDS (hermitian tie), identity.
- Q2210 HOLDS: at .6c n^2=2, mean 1.25; strengths of densities (S grows by gamma); both halves share exp(ikx). Identity.
- Q2212 HOLDS in one direction: factor = M/sinh M for steps of constant tie (0.850918 at M=1; own transfer matrix speed 0.850914, offset 0.850918). Could have failed for other shapes (impulse ties: 1/cosh M=0.648).
  Both = top speed AND offset (rest rate). Then inertia in kg = d F/(cF)^2 = d/F goes UP.
  THREE DIRECTIONS: does NOT carry over. Balanced checkered cubes: to second order speed (1+A/3)/(1+A) and offset (1-A)/(1+A), i.e. offset falls three times as fast (cube law).
  M=1: 0.98719 and 0.96156 ; M=3: 0.9129 and 0.7387 (line: 0.8509 and 0.2995 for both).
- Q2216 HOLDS numerically for a smooth ramp: shares 0.79999991/0.20000009, ledger residue 2e-11, tie 408.799, motion 229.949, total 638.749 keV. Chance exp(-pi E_c/E) HOLDS (ratio 1.0000)
  ONLY for a full run from far against the push, through rest, to far along it, in a constant field. For a push switched on on an electron at rest: E=E_c 0.0642 not 0.0432; E=2: 0.137 not 0.208; 0.5: 0.0197 not 0.0019.
  "leaves it in the other standing wave ... making of a pair": the pair comes out of the filled negative levels (vacuum); an electron already there does not itself go over (filled levels), it blocks.

## Power note
- Q2218 HOLDS, identity. NOT the S,P,Q of volts and amps at a place of a real line: with V=f+b, I=(f-b)/Z: P=|f|^2-|b|^2 at every place, but Q = 2|f||b| sin(2 beta z + arg) :
  runs from +0.8 to -0.8 within half a wavelength, nought at crests/nodes, mean nought; |V||I| from 0.6 to 1.0. S=|f|^2+|b|^2 is energy density times speed, the biggest |V||I| along the line. So weight = largest reactive reading, not "the" reactive power.
- Q2219 HOLDS, identity. (f+jb),(f-jb) = same line read one eighth of a wave further on. The electron has no such place, both halves share a wavelength, so it is a naming. With V=f+b, I=f-b: PF=1 always.
- Q2220 HOLDS for the numbers IF "one axis" = real part of f with real part of b turned by a quarter; with plain real parts of f and b both rise and fall together and nothing is handed over.
  Split hangs on the free phase: turn whole wave by 45 deg and the hand-over shifts; each axis alone is half electron half positron level (0.5/0.5), so cannot be seen on one electron.
  FAULT in words: "goes round between the axes" is wrong for strength: each axis keeps its own balance (continuity of one axis alone 6e-11; at rest each axis holds 0.5 at all times). The exchange is inside each axis between forward and backward half. Only the FLOWS of the axes cancel.
- Q2221 HOLDS: along the travel 0.4984 (rest), 0.3208 (0.6c) in units of E/E_c vs 0.5, 0.32. Across travel, port along the push, averaged over spin: the same 1/(2 gamma^2): 0.3193. But spin square to both: 2 Im f*b = -+0.597 with no push at all (moving moment), so "at steady speed nought" only at a port along the travel. Lone half share 0.64 at 0.6c, 2 maxima per beat: holds.
- Q2222 HOLDS: 6.02 dB, 199.09 dB, 2.47e-20. Collinear only.
- Q2223 HOLDS. For a grid what adds is P + jQ (Boucherot/Tellegen); for particles S and P add. So the weight fails the defining book-keeping rule of vars.
- Q2224 HOLDS: 638.7, 383.2, 511.0, 408.8, 229.9.
- Q2225 HOLDS, identity.

## Main question, before the result note
v/c = net flow / (strength times c) is exact and is a "power factor" in the sense P/S with S=|f|^2+|b|^2. The weight as "reactive power" is a renaming: it is the biggest reading of vars along a standing wave, has no sign change for the electron, does not add like vars,
and is total energy at rest and not a difference of magnetic and electric store as vars are. A real standing line at rest reads Q of both signs with mean nought.
Person's question: the tie IS equal from both sides (mutual). "Opposite" is right for strengths/rates in motion (n^2, 1/n^2), not for wavelengths of the tied halves; mean gives gamma.
