# Blind part, Q6. Written 18:20 UTC, before opening the page, the notes, the package or its scripts.
What I, a builder, would test before trusting a package of LTspice sheets for "twenty kinds of vacuum":

1. Values by hand. Cube of edge a, ohms Z, pace c: wall C = eps*A/d = eps*a, seam L = mu*a (dual face / edge).
   With Z = 471.113 ohm and a = 1e-31 m, if c = 299792458 on the net: sqrt(LC)=a/c = 3.3356e-40 s,
   C = a/(cZ) = 7.0803e-43 F, L = Z*a/c = 1.57146e-37 H. (If Z were 376.730: 8.854e-43 F and 1.2566e-37 H.)
   One ladder section: f_cut = 1/(pi sqrt(LC)) = 9.54e38 Hz. Lag at 20 cells a wave = (sin x)/x with x = pi/20:
   1 - 0.41 % along an edge.
   A capacitor of 1e-43 F and steps of 1e-41 s are far under the defaults of any SPICE: abstol 1e-12 A, chgtol 1e-14 C,
   vntol 1e-6 V, gmin 1e-12 S, tiny numbers, "timestep too small" limits. So either a scaling of time
   (SLOW factor) or tuned options; must check that the scaled seconds, F, H and J are told in every place.
   If t is slowed by S with Z kept: C and L both go up by S, joules: V^2 C goes up by S too. So "real joules" is only
   true if the voltage is not real or the meter divides by S. Check.
2. Independent marks: a mark must come from the shape and formula, not from the file that wrote the values.
   If material-*.txt and the marks are both made by one function, an error of shape passes both.
   Test: change one value in a copy (say C by 2) and see if the mark follows.
3. How many readings are independent? Rows which are the same net with the same C and L repeat one number.
4. LTspice against ngspice. Things which I expect to break:
   - .meas syntax: ngspice wants par('...'), LTspice PARAM expr; braces; FIND ... AT; TRIG/TARG; mag(), ph(); LTspice
     .meas ac prints dB and phase unless .options meascplxfmt=cartesian.
   - M means milli in both, MEG; "F" after a number is femto: C=1F is 1e-15 F! Units trap.
   - Inductors in LTspice have a default Rser = 1 milliohm unless set to 0, and a default Rpar for trap damping?
   - .param with spaces, function names, ** vs ^ (in LTspice B sources ^ is XOR/bool in Laplace-free, ** is power; ^ in .param
     is power? In LTspice "^" in B source = Boolean XOR; in Laplace = power).
   - `time` in B-sources OK. In ngspice also `time`. `idt()` / `sdt()` LTspice only.
   - Subckt params `params:` keyword; .lib vs .include; relative paths; symbol pin order (SpiceOrder) against .subckt.
   - LTspice's .ac list syntax: ".ac list f1 f2 ..." ngspice has no list. Check with braces.
   - Trap: modified trap in LTspice; compress waveforms (.options plotwinsize=0) changes .meas accuracy.
   - .step only LTspice; ngspice can't, so not tested by the author.
   - LTspice not run by the author at all? Then every "tested" is ngspice; check whether it's said.
5. Floors: Rser of the coils, parallel leak against real impedance, reltol, max step, method, sum of energies closing.
6. Agreement: README, page, sheet text and table say the same, no sheet says a held charge is an electron.
7. Could any sheet strike a material? A test strikes only if measured data says something about the thing which the sheet reads.
   Expect: the sheets only show what was put in. A smallest test which could strike: put the measured limit in the parts
   (e.g. two swings pace split limit from polarized gamma ray bursts, one part in 1e38 for a hand with the wave) and read if
   the material's own parts go under it; or a count of waves at long wavelength (exactly two).
