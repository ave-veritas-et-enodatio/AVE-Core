# U1: rows on line 3, and partners just as heavy

**1. Rows 3, in part (6 of 7), no trim: HOLDS IF the box says what runs.** The rule forbids two top speeds to every order: only "the fields and the gauge coupling constant" get reset (hep-lat/9908013, page 2). 1106.6346, page 2, doubts two things.
- "A Lorentzian lattice with equal time and space steps has no such enhanced symmetry." That stands: a net whose real clock steps lacks the rule.
- "A lattice propagator has an analytic structure not consistent with unitarity." Answered for plain electrons with light: "a positive transfer matrix, and hence a self-adjoint Hamiltonian" (2611.20084, page 10): positive energies, a unitary law. Page 4 has far-reaching grips without light.

A meter sits in rows with a running clock. The grid is a way to compute.
Replace "time comes in steps, too, and is treated like the three directions" with "the rows' running law is taken from a grid of four like directions. The clock itself doesn't step."

**2. Rows with a running clock and short grips of their own: trimmed, 19 digits. HOLDS.** With unequal steps light and matter each need a setting (0803.3960, page 1). Counter-case: a law taken from the grid needs none.

**3. One version on all lines (R9, A4): FALLS.** The marks stay, because long waves agree.
- Line 12's runs use improved light, and such grids "are not reflection positive" (2611.20084, page 3).
- Line 8's magnet run divides sixteen electrons by 16 (2103.10106, page 5).
- Line 7's 2503.07708 has a running clock. For far-reaching grips with light the proof is left "for future study" (1005.3751, page 1).

In A4 write: "Neat rows: plain light and a finite stack without balancing fields, on a grid of four like directions. Lines 8 and 12 come from other grids with the same long waves." On line 7 strike "or grips that reach past the neighbors".

**4. `step_like_space.py`: HOLDS IF cited only for the stack's forward step.** My test agrees (`step_sign.py`). Without noise it can't show one top speed. Light's share is 1/12, not 1/24, by its own table. Electrons lag, so `light_ahead` sets the limit: 4.5e-31 m.
Replace "only by hand here, and nobody has checked that" with "in print, too (1005.3751, page 6)".

**5. A5 on strings: HOLDS as an open point.** 2507.03076, page 1, says "N = 1 supersymmetric", with breaking "not addressed". Equal weights follow by textbook. 1903.00009 only lists particles. hep-ph/9702342, page 2, fits. Strings 5, 8 and 12 stay. Taken literally, `bursts_low` misses by 35 errors. Add to R4: "A step the authors say they left out is open."

**6. A5 on links: FALLS.** No source is given. 0706.3978 is about quarks, one case without that symmetry (page 14). Strike "and links". Links 5 stays in part, but `never_alike` waits for line 7: "no edge with gravity has our electron."

**7. Charged once, treated alike: FALLS.** On line 11 nothing carries the partners: `no_twin` is "in", and the five open ones need the 174 GeV anyway. On strings I'd set:
- `no_twin` open (line 11: 2 of 8).
- `light_neutrinos` wait 11: the Z would count 4.5 (line 13: 2 of 6).
- `proton_weight` wait 11, like `proton_reach` (line 12: 1 of 7).
- `electron_weight` wait 11, for the 174 GeV (line 7: 3 of 4).
- `two_waves` wait 11: light's partner makes it 3.75 (line 2: 4 of 6).

Line 10 isn't touched: it rests on the quantum rule.

**Not checked:** the proofs behind page 10, and whether the running law's grips stay short with light on. 4.5e-31, 4.5, 3.75 and 35 are my own sums.
