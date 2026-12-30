# Audit: is there a window for how long a pattern of voxels lasts?

## Short answer
No window has been shown, at any voxel size. The sentence "over about 100 beats for the electron and under 40,000 to a million for gravity" does not stand.
- The lower end is not a limit of the electron. It comes from one chosen glide of the zero, over a chosen half of the row's range, at a chosen loss of 1e-4.
- If swaps are not events but belong to the vacuum's lowest state (which is what the model's own section 9WB says), there is no lower end of this kind at all. If swaps are real events, 100 beats is far too short, by some 14 powers of ten, and no window is left either.
- The upper end from gravity is no measured limit but a wish ("the swaps' share is under all of gravity"). It depends on a perfect enough match between sliding and bending that nobody has shown. Without the match not even one beat is allowed at any of the sizes.
- The numbers 40,000 and a million hold for 3.5e-29 m only. For an electron with a row the notes themselves (9UC) ask for voxels under 1.9 to 2.3e-32 m. There gravity's cap is 23 to 28 beats (g = 50), 166 to 201 (g = 1), 55,000 to 81,000 (hops).

## What I ran (own code, own_*.py and *.out)
1. own_ramp, own_need, own_route: the 28 levels of one row, zero moved in N beats, eight glides, six routes. My integrator is of a different kind from the saved one; on their glide and route I get their numbers (1.9e-8 and 4.0e-5 at 100 beats).
2. own_tail: the loss at very large N to 110 digits (first order in the shift, 0.09 only).
3. own_net: 48 bubbles as they fell, before and after 12 contacts went and 7 came.
4. own_band: one voxel of a cubic net with its zero moved, how much it scatters or draws in from the light wave (levels at fixed wave numbers, 6, 10 and 14 places).
5. own_swap: one row with filled levels joined to one two-state swap in its lowest state, exact, 5 to 7 places. A toy at ONE site.
6. own_table: all caps by size. Reruns of check.py and row.py (copies) give the saved outputs exactly.
Slip of mine: two of my own processes ran side by side for about two minutes. The framing file was changed by someone else at 23:06:29, before I opened it.

## Lower end
| glide | 0 to 0.09 | -0.4 to 0.4 at N=100 | 0 to 0.8 | 0 to 0.8 at N=100 |
|---|---|---|---|---|
| straight | 63 beats for 1e-4 | 5.0e-3 | about 4000 | 10 % |
| sin squared | 29 | 9.0e-5 | 422 | 5 % |
| saved glide | under 30 | 4.0e-5 | between 200 and 400 | 5.9 % |
| endlessly smooth | 49 | 8.5e-5 | 422 | 11 % |
| error function, 12 widths | 72 | 5.0e-2 | 544 | 33 % |
Sudden: 3.3 % and 95 %.
- The saved script moves the zero from -0.4 to +0.4. There the next level stays 0.35 to 0.40 beat up. The row bears 0.8 EITHER WAY (results/row.md line 21), so -0.4 to 0.4 is half of it. From 0 to 0.8 the next level comes down to 0.126, and at 100 beats 6 % is lost; from -0.8 to 0.8 it is 28 %.
- The fall with N at large N is the glide's: N^-2 for a straight one, N^-4 with one smooth slope. Only the scale, a few times one over the gap, is physics.
- The glide's time is not the hold. The script knows only how long a swap TAKES; the caps speak of how long a voxel KEEPS its neighbors (or of hbar over the amplitude). They are the same only if a voxel is swapping all the time.
- A swap by itself does not move the zero at all. On my net the light level is the same to 1e-10 before, after and halfway, since the row sees only differences (their own identity, Q1430). The 0.09 is what the noise of all known forces does to the even wave as a mean; the 0.8 is what the row can bear. Neither is what a swap does.
- One voxel is not the electron. At 3.5e-29 m the electron covers 1.3e48 voxels. One voxel's swap acts with that much less weight, and there are that many of them, so the size drops out and the loss is P/N a beat. A life of 6.6e28 years is 1.8e73 beats: P must be under 5.6e-74 N, not under 1e-4. With a shift of 0.09: error-function glide about 370 beats from end to end (80 for the middle 80 %), hyperbolic tangent about 290 for the middle 80 %, bump about 8000; a straight one 2e24.
- And that counts only the jump to the next level. Within the electron's own light band there is no gap. A voxel whose zero moves pushes 0.0015 (0.09) or 0.08 to 0.21 (0.8) of its share out of the light wave. As real events that would throw an electron at rest up to 5.6e19 eV, some 1e21 to 1e25 times a second at N = 100 (order of magnitude, estimate c^2/(24 pi^2 N^4) a beat, not simulated). To live 6.6e28 years it then needs N of some 1e16 or more: swaps slower than the electron's own weight. That is over every cap.
- In the lowest state nothing is there to pay. In the toy the light level stays for every pace. Fast swaps (N = 0.1) leave 0.99 of it in one level, and even two patterns that are each out of reach (-1.2 and 1.2) then work, because the mean is in reach. Slow ones need each pattern in reach. So fast is the safe side, the reverse of the framing. Limits of the toy: one site, few places, filled levels of one row.
- What replaces the lower end: the mean of the zero (fast) or each zero (slow) within 0.89; the share of the electron that stays in one level; no swap that costs less than the electron can give.

## Upper end from gravity
Gravity gives sliding the inertia c^2/(16 pi G) per squared rate of strain and cubic meter; the swaps give C hbar/(c s^2). The ratio is 16 pi C (l_P/s)^2. A hop with energy -J cos(k s), J = hbar c/(s N), gives C = N/2 (N/4 if hbar over the hold is the one-way amplitude). A spring gives stiffness times hold squared, g N^2. The two differ by 2 g N, that is 200 to 10,000 at N = 100. Which one applies is not decided, so the cap at 3.5e-29 m is 43,000 or 190,000,000,000.
"Under one" means: less than all of 1/G. With a perfect match only the sum shows and nothing measures the share. Measured is the difference between sliding and bending, 6e-15.
| size m | N with share under one: hops / g=1 / g=50 | N without match: hops / g=1 / g=50 | match needed at N=100: hops / g=1 / g=50 | swap over 3.7 PeV | over 5.7e18 eV |
|---|---|---|---|---|---|
| 3.5e-29 | 1.9e11 / 3.1e5 / 4.3e4 | 1e-3 / 0.02 / 3e-3 | 1.1e-5 / 5.6e-8 / 1.1e-9 | 1.5e6 | 990 |
| 1e-30 | 1.5e8 / 8700 / 1230 | 9e-7 / 7e-4 / 1e-4 | 9e-9 / 5e-11 / 9e-13 | 5.3e7 | 3.5e4 |
| 1e-31 | 1.5e6 / 870 / 123 | under 1e-4 | 9e-11 / 5e-13 / 9e-15 | 5.3e8 | 3.5e5 |
| 2e-32 | 6.1e4 / 175 / 25 | under 1e-4 | 4e-12 / 1.8e-14 / none | 2.7e9 | 1.7e6 |
| 1e-32 | 1.5e4 / 87 / 12 | under 1e-5 | 9e-13 / none / none | 5.3e9 | 3.5e6 |
| 1e-33 | 152 / 8.7 / 1.2 | under 1e-6 | 9e-15 / none / none | 5.3e10 | 3.5e7 |
| 3 Planck | 0.36 / 0.42 / 0.06 | - | none | 1.1e12 | 7e8 |
| 1 Planck | 0.04 / 0.14 / 0.02 | - | none | 3.3e12 | 2e9 |
("none": the share is over one at 100 beats.) Room above 100 beats needs s over 8.1e-32 m (g = 50), 1.15e-32 (g = 1), 8.1e-34 (hops). Where iron rays ask for 0.2 to 3 Planck lengths not even one beat fits.
If the slip has friction: viscosity g N hbar/s^3, damping rate 16 pi G eta/c^2 (Hawking). At N = 100, g = 1, 3.5e-29 m that is 2.5e53 Pa s against the 4e7 the notes allow. Only 3 parts in 1e45 may be lossy.

## Upper end from fast particles
"Costs more than 3.7 PeV" equals "N under beat/3.7 PeV" only for a two-state swap that stands alone and costs hbar over its hold (one or two times that). The notes need a foam that yields to any small push: swaps that join over the foam have waves without a least cost. And 3.7 PeV is light (LHAASO, Cygnus X-3), not electrons; the electrons are 2.3 PeV. The notes' own rule (0.7 of the cost) would make it 5.3 PeV. Cosmic rays go higher: 3.2e20 eV as iron is 5.7e18 a nucleon, N under 990 at 3.5e-29 m (by head, composition not known).

## Faults
- W1 (high) The window sentence is written without a size. Its numbers belong to 3.5e-29 m. An electron with a row asks for under 1.9 to 2.3e-32 m (9UC); there gravity's cap is 23 to 28 (g=50), 166 to 201 (g=1).
- W2 (high) The lower end treats a swap as an event that happens in time. 9WB says swaps tremble and do not happen one by one. In a lowest state there is no such loss. The author's own note says "nothing pays for the next level", yet the 100 beats stay in the headline.
- W3 (high) "One swap shifts the row's zero by 0.09 or 0.8": it does not. A swap leaves the even wave's zero alone (identity; my net: 1e-10). 0.09 is the mean of the noise, 0.8 is what the row can bear.
- W4 (high) Gravity's upper end is a choice, and the headline drops its condition. With no match not one beat is allowed at any size under 1.05e-27 m; the match has to be 1.1e-5 to 1.1e-9 at 100 beats and 3.5e-29 m, and nobody has shown any.
- W5 (medium) row.py moves the zero from -0.4 to 0.4 and calls it "all it bears". The row bears 0.8 either way. From 0 to 0.8 with the same glide 5.9 % is lost at 100 beats, from -0.8 to 0.8 28 %, not 4e-5.
- W6 (medium) One glide only, not named as a choice; time of a swap taken for time between swaps.
- W7 (medium) 1e-4 is no measured limit. As real events a swap may lose 5.6e-74 N, and kicks within the light band (not looked at) ask for some 1e16 beats.
- W8 (medium) "To a million for gravity": the million (1.5e6) is the fast-particle cap. Gravity's three caps are 4.3e4, 3.1e5 and 1.9e11.
- W9 (medium) "Costs over 3.7 PeV" is the same as "N under beat/3.7 PeV" only for a lone two-state swap; a foam that yields to any push has swap waves with no least cost.
- W10 (medium) "Comes down to one number": at least five are needed (time of a swap, hold or amplitude, least cost, stiffness g or the law for C, match in bending, share lost to friction).
- W11 (medium) The update "under some 6,000 to 40,000" mixes a whole turn (37,000) with the hold (5,900) and with gravity's 43,000 at g=50. By the note's own definition of N the least cap counts: 5,900.
- W12 (medium) The clash recorded in 9UC is another one: the row's filled levels push voxels apart 8 to 15 times harder than light holds them. The framing does not name it and puts "some 100 beats" in its place. Holding 100 beats does not cure it.
- W13 (low) 3.7 PeV is the highest light, not the fastest electrons (2.3 PeV).

## Verified directly / only inferred / not checked
Directly: all ramp numbers, both saved outputs, the table, the swap identity on one net, c on a cubic net, the toy, four published figures (3.7 PeV light, 2.3 PeV electrons, 6.6e28 yr, -3e-15 to 7e-16), Hawking's rate as quoted in arXiv 1707.05192.
Inferred: the kick rate within the light band; that the toy speaks for the spread electron; N needed at a shift of 0.8 over a whole life; the friction limit from the travel time; composition of the highest rays.
Not checked: 2.3e32 turns a second (spin cap), the supersolid argument, 9WC's 508 and 0.119/0.443, anything of a foam that really tunnels.

## What would decide it
One swap in its lowest state, with light's noise and the filled levels round it, at rest: its own amplitude and least cost, and its answer to a slow sliding AND to a bending. It gives N instead of choosing it, says which law for C holds, and shows whether the two answers agree to 1e-5 (hops) or 1e-9 (g = 50) at 3.5e-29 m. If not, no window at any size; if yes, there is no gravity cap from measurement, and the electron's end has to be asked as a share in one level.
