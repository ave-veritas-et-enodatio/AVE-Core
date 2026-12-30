# Challenge of the port check (F1 to F11, PO-C1 to PO-C8, ANSWER, NEXT)

Own code in own/c1 to c8, outputs beside it. Saved scripts rerun from copies in rerun/: 484 stored entries, none differs.
Nothing was stepped in time but two complex numbers in one ordinary equation (c2). The strips in c6 are levels at fixed wave numbers.

## What survived and what did not

**ANSWER: partly.** Confirmed with own code: one equation, electron 1.0e-14 and light 1.0e-14 on 1,000 random sets each; 8 real numbers commute with turns and boosts, 4 keep the strength, 1 passes the tie; voxel table unitary 4e-16; levels +-mu; long-wave speed one third; zone of 85,184 wave numbers clean for 7 values of delta, full of further waves at 0 and 180 degrees.
Two sentences go too far.
1. "No lossless part turns a standing wave into a running one." True for a two-port set INTO the line (2,000 random ones, 1.5e-15). Not true for a coupler with f and b on two separate lines: a hybrid turns (1,1)/r2 into (1,0), and one set to 18.4 degrees gives the shares 0.8 and 0.2. It keeps f^2+b^2. That is also what really happens under a push: f and b are turned opposite ways and the tie hands strength over (c2: 0.8006, 0.1994).
2. "V and I in one number: only alike." By the note's rule (every symbol named, no limit) V is E and Z0 I is cB, an exact pair. The note says itself that the sorting by travel and by hand differ. So the five rows are three exact, one alike (slip), one a matter of writing.

**F1, upheld, high.** A real transformer keeps f^2-b^2: from rest P stays 0 for any ratio; the boost keeps f b. Searched for a saving reading: the note does say "out times n, in over n", so what is multiplied is stated; and section 11 does say that P goes from 0 to 383 keV with Q fixed. Neither makes it a transformer in a driver builder's sense, and framing 60 says "In EE words that knob is an ideal transformer". The note's own "Known before" has the right name: the Doppler factor.

**F2, upheld, medium.** Sum = 3 x zero part, vector = 1.5 x (alpha, beta), rows at right angles 2e-16, 3 numbers of 3, and a Park turn about the shaft leaves the scalar alone (all in c5). The i,j,k writing is published (arXiv 1601.01557, its equation 12); the paper the note itself cites (O'Rourke) says that the usual derivation has the axes in one plane, 120 degrees apart. Section 5 of the note is conditional ("written as i, j, k"); title, section 2, framing 60 and the closed row in section 6 of the living document are not.

**F3, partly, medium.** Right: slip is "only alike" by the note's rule, so "four exact" is wrong; and ur_equation.py makes its "motors" from Dirac's R and L. Too far: "two exact" (see ANSWER 2), and "left over". L_sum has a partner, an even voltage: levels phi -+ w0 against L_sum -+ L_delta. Torque has one too (added row). Inertia and the line d/dn have none. The table does say "to first order in the drive".

**F4, upheld, high.** in/out at the port ahead = (kd/6 sin delta)^2 (fits at .3, 45 deg, 1, 90 deg, 2.6). Speed from the slope of the level: 90 degrees (kd)^2/6 short, else (2/3)cot(delta) kd, first power. The note's "half of what the half lacks in speed" is right for k over rate, (kd)^2/18, and not for the speed a packet has, (kd)^2/6. Pitch 3.3e-32 m and not 5.7e-32. All four ports together give the packet's speed to 1e-10. New here: over random directions the best port of a top-speed electron reads 8.4 dB in the median, and only 0.04 per cent of directions have a port above 40 dB. Section 6 never names delta. 2.3 PeV is backed by arXiv 2204.02956 (read here; the checker had only the abstract).

**F5, upheld, medium.** A = (R+L)/2 and B = i(R-L)/2 to rounding. So for the electron's own wave the four-port sum IS the in-step part; the note's own added line "at rest pure A, a positron pure B" says the same and contradicts "not the same split". Saving reading for "the scalar is the charge itself": it is right for outward field and for the source rho - I J/c on light's side.

**F6, upheld, medium.** Waveform test: Park by .4 turns (f, b) by (-.4,-.4) and (f, b*) by (-.4,+.4); a time shift the other way round. Saliency needs (f, b*); "Park = charge's phase" needs (f, b). No one list of names makes both rows exact. Detail: the mass term's phase turns the two motors of one port opposite ways, c A_n turns both the same way.

**F7, partly, low.** The page says "Written this way" and "The currents never show it". Only its heading "A drive already has the electron's sign" is too strong.

**F8, partly, low.** "Where it stops" in framing 52 does say that the electron takes its two fields "from two windings, not from one". The title still says single-phase, and that nothing pulses at rest is said only in framing 66.

**F9, upheld, low.** A frame that turns multiplies Phi from the left and so adds a term there (elementary: L^-1 dL/dt). No script has gravity in it. The living document says elsewhere that dragging and gravity's waves are outside; so little hangs on it. Published formula for the drag term: could_not_open (page cut).

**F10, partly, medium.** Shift cot(delta) k^2/9 confirmed for 8 values and 3 directions. delta is not among the things "put in". Two corrections. The 1.4 per cent at 45 degrees is only half the shift: 0.72 is shift, 0.72 is a real change of the speed by the tie. And Q2214 does say "no twin at its level"; section 3 alone drops the last three words.

**F11, partly, low.** 16 of 28 confirmed; but the result says which seven were tried. det -1 goes away if two ports swap names. Room printed twice: true. Worse: "lone half" is a typed-in 0.0 in ur_rows.py and was never worked. Majorana levels +-1.204 confirmed.

**PO-C1** partly: same as F1, but section 11 does say that real power goes from 0 to 383 keV. **PO-C2** partly: the result's table keeps the three sums apart; framing 60 does not. **PO-C3** partly: the line says "four alike ports"; four random ports still give 4 of 4 numbers but rows off right angles by 0.93. **PO-C4** as F7. **PO-C5** partly: right, but c A_n is like a rotor in each motor by itself, not the mass phase of the whole port. **PO-C6** partly: L_sum and torque have partners. **PO-C7** partly: the 46,656 cover the whole zone, up to kd 3.0. Only delta missing among the inputs stands. **PO-C8** partly: "ahead", "long waves" and "light beside it" are in the text; delta, group speed and direction are not (F4).

**NEXT, partly, medium.**
- "A transformer lowers P/S of a moving electron": only one that steps volts up. At 0.6c a step-down of 1/r3 takes P/S from 0.6 to 1.
- "Use two dependent sources": n and 1/n raise the electron's amount to 1.25 at 0.6c. One electron needs 1.265 and 0.632, or a push that turns f and b opposite ways.
- "Starting all voxels at the same tick feeds two sets of levels": wrong way about. A smooth start on both kinds puts 0.9999 into the electron's set; a start on one kind puts 0.5 in each.
- Light: a one-number net runs at 1/r3, but light with two crosswise parts at 1/2 (own code, and section 9HA). So 1/2 against 1/3 is the pair to match.
- The other warnings hold.

## New
- **NEW-1.** For light the factor on the fields is n^2, not n: at 0.6c volts and amps of the wave ahead x2, behind x0.5, front to back 12.04 dB and not 6.02. The living document's row on a moving source says n "for one electron and for light".
- **NEW-2.** The line equations at a port hold only if nothing changes sideways. With slopes in all directions half of the rate of change is left over; for a steady 0.6c electron along x a port misses up to 0.35 w0. The missing term ties the forward line of one spin to the backward line of the other. The test used slopes along the port only.
- **NEW-3.** The letter I has two jobs. In the equation I turns the halves opposite ways (I Phi = (iR, -iL)); a wave's time phase is a turn by k from the right. In the voxel law I is the time phase. The test note says that an engineer's j is I; for the electron it is not.
- **NEW-4.** "With light's Park angle on every contact" was tested with an even potential only, which can not fail. Own levels in a steady field: 3.4 per cent off at mu .03, 1.7 at .015. So the clause is right for long waves, but it had not been tested.
