---
name: The EE map of known physics (plan, template, where each step stands)
description: Read before work on circuits for particles, decays, or fewer settings
---
# Known physics on the electrical engineer's bench (2026-12-30, 21:57Z)

STATUS: paper and small scripts, by thread "Map known physics onto electrical engineering". PLAN APPROVED BY GRANT (card tap 15:38Z, "Yes, all six steps"). ALL SIX STEPS HAVE THEIR PAGE.
1 particles, settled: `/weight-charge-and-light-in-circuit-terms.md`. 2 decays, settled, fails by its own rule on one of 14 kinds: `/decays-in-circuit-terms.md`. 3 fewer settings (tap 18:03Z), settled, NO SETTING SAVED: `/fewer-settings.md`. 4 what makes a weight (tap 19:31Z), settled, NO SETTING SAVED: `/what-makes-a-weight-six-ways.md`. 5 leptons as one board, checked, FAILS BY THE AGREED LINE (nine known misses of 120): `/leptons-as-one-board.md`. 6 one unmeasured number, checked, FAILS BY ITS OWN LINE, no number of ours: `/one-number-nobody-has-measured.md`.
Checks by Claudes only, no person has checked any. No try spent, nothing changed in AVE-Core.
WHOSE: Grant, typed 14:42Z (map it all to EE's tools), 14:46Z (bias), 14:53Z (particles, stable first, "the circuit identity that scales"), 14:55Z (decays second), 15:03Z (the three rungs). Aiming at fewer settings is the coordinator's and mine.
WHERE: https://claude.ai/artifact/6YpBG8nmSi1ZCDkzXVbReC (tabs Plan, Step 1 with its pages, Steps 2 to 6, Toolbox, All particles). Files: `/mnt/project-files/ee-map/` (`template/README.md` first). The template is the law the sweep and SPICE threads use; it's BORROWED LAW and can only answer "calibrate". Version 0.3 since 19:21Z (27 tests, T23 is a miss); old calls give the same numbers, 0.2.1 is kept in `template/older/`. 0.3 itself is unchecked.

## What holds after the checks
- WHAT SCALES on all 18: beat² = rest beat² + (pace/wavelength)², the power triangle. 4,108 ohm on six rows only (one whole charge).
- One second-order high-pass, corner at the W (80.4 GeV), runs through the slow decays. They fix its strength, its corner only faintly; the corner shows in electrons fired at protons, the W's own door and the top quark.
- THE WEIGHTS DON'T SCALE: twelve numbers, no rule. The circuit has as many settings as known physics, 26 stay 26.
- WHAT CAN MAKE A WEIGHT: the 174 GeV bias through a turns ratio, and Grant's isolation transformer (`/isolation-transformer-barrier.md`) is one thing that ratio could be made of.
- UNEVEN PUSH on three lines: 3 % moves the weights by up to 2 %, 10 % by up to 20 or 30 %.
- CATCH IN THE EE HYPOTHESIS: any hardware whose lightest charge is the electron, alike in every direction, gives the same first-order math. Large signal, noise and the count of states tell kinds apart, but three of seven kinds haven't got far enough to say.
- PREDICTING before there's a whole model: a direction, but not for every medium (two circuit rules plus two assumptions about empty space that a net can break); a size only from a part somebody has read.
- A MEDIUM'S OWN SHARE of light's bend has hardly any room: the electron's own magnet wants it faded below some 0.1 MeV (step 6's note).
- A SHORT TEST LIST for any kind of vacuum: 15 readings (step 5's note).
- MIRROR AT A BLACK HOLE: AVE-Core's −1 at 7 GM/c² would ring at 0.4 to 0.6 of the pitch, heard right to 4 %; EXACTLY at the edge the echo never comes (arXiv 2610.12429).

## Next
Suggested to Grant, not answered yet: put step 6's two numbers and step 5's 15 readings to every kind of vacuum on the hardware map. Mapping, no try.

## Don't say
"Same ohms" as a finding. "A linear circuit can't make a weight". "Weight needs two phases" (charge does). "The filter is new" (1930s).

## Energy
Tank: in = stored, out = nothing while it lasts, all when it goes. Light's noise stays an open bill.
