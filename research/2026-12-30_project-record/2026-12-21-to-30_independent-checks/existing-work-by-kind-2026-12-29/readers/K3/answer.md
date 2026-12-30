# K3. Still rows at a black hole's edge

**Short verdict.** The merger does NOT rule out "still, no loss, neat rows, gravity as their own slowing". It rules out a mirror that a big wave can reach. That needs one more assumption: that the wave's own energy does not slow the clocks. This assumption goes against the measured law the rows are supposed to follow. With all energy counted, the merger's wave puts a new edge 0.2-2 km outside the old one. The mirror sits about 1 voxel from the old edge. So nothing comes back, and "nothing found" is what such rows predict too.
What does hurt these rows is not the echo. Holes turn and holes move, and rows that stand still with no favored direction on any link can carry neither.

Labels: [P] = paper or closed formula. [N] = my small standing-net programs (fixed frequency, nothing stepped in time). [M] = from memory. [R] = read in print through a summarizer.
Symbols: rs = 2GM/c^2; f = 1 - rs/r (pace of clocks squared); w = 2 pi x rate; s = voxel width; lP = 1.616e-35 m, used only as one of the given sizes.

## 1. Where the wave turns, how much comes back, when

**1.1 Place [P, sure].** The own rate is w/sqrt(f). It hits 2c/s where f_t = (w s/2c)^2. Own distance from the edge is 2 rs sqrt(f), so

N = rs w/c voxels from the edge. **s drops out.**

| wave | N (voxels) | own distance, s = 3.5e-29 / 1e-31 / lP |
|---|---|---|
| 250 Hz, 60 / 65 / 70 suns | 0.93 / 1.01 / 1.08 | 3.5e-29 / 1.0e-31 / 1.6e-35 m (65 suns) |
| same, hole turning at 0.68 (rate felt at the edge is w - 2 Omega) | 0.32 | under one voxel |
| picture of our galaxy's hole, 230 GHz, 4.3e6 suns | 6.1e13 | 2.1e-15 / 6.1e-18 / 9.9e-22 m |
| 2.2 micron light, same hole | 3.6e16 | 1.3e-12 / 3.6e-15 / 5.9e-19 m |
| gravity waves in general | a hole's own ringing has GMw/c^3 = 0.37-0.5, so N is about 0.75-1; slower waves less | the last voxel, always |

So for gravity waves "turns where the top rate is reached" is only a manner of speaking. The wave meets the LAST voxel, and how that one is wired decides. For light the turning place is deep in the net and the statement is solid.

**1.2 How much [N].** The ladder near the edge has no s in it at all: -W^2 psi_n/n = (n+1/2)(psi_{n+1}-psi_n) - (n-1/2)(psi_n-psi_{n-1}), with W = 2N.
- Rows that end at the edge: 100.0000 % returns, for W = 0.6 to 20 and any place of the last voxel. Only the phase changes.
- If the last link is not cut (rows go on inside with running clocks, link pace half a step): at W = 2 only 0.02 % slips in. At W = 0.6 (a real, turning remnant) 99 % slips in. For light: nothing.
- The hill at the light ring (r = 3GM/c^2) then lets only part out per round: 47 % of the energy at the ringing rate, 5 % at 0.8 of it, over 99 % at 1.6 of it. For a toy pulse started at the light ring, the first echo carries 0.8-1.0 of the direct wave's energy. So a true mirror would be loud.

**1.3 Delay [P].** T = (4 rs/c) ln(4c/(w s)) - 0.39 rs/c.

| | s = 3.5e-29 | 1e-31 | lP |
|---|---|---|---|
| 250 Hz, 65 suns, not turning | 0.202 s | 0.217 s | 0.240 s |
| 68 suns (as received), turning at 0.68 | 0.255 s | 0.274 s | 0.301 s |
| 230 GHz, our galaxy's hole | 2.7 h | 3.0 h | 3.4 h |

## 2. What "mirror" needs, and what if not

| # | needed | if not so | weight |
|---|---|---|---|
| a | **Small wave** (everything falling in during the delay, not only this wave) | new edge outside the mirror, nothing back (part 3) | decisive |
| b | **Parts at rest relative to THIS hole** | If the hole moves over the rows at v, parts at pace f < v/c would have to outrun light in the hole's frame, so they are overrun. The mirror needs v < f_t c, about 7e-74 c for 250 Hz at 1e-31 m. Real holes move at 1e-3 c or more. One net cannot be at rest for all holes, so at most one hole has a mirror | decisive, my own argument, fairly sure |
| c | **Rows laid in rings around the hole** | A plain square net cut by a round edge is NOT a mirror. The wave comes back with a sideways push and stays trapped near the edge. [N, 2D, light loss 1 % per radian, edge radius 16 / 32 / 65 / 113 voxels]: square net returns 34 / 18 / 9 / 7.5 %, neat rings 68 / 61 / 55 / 50 %. The square-to-ring ratio falls from 0.50 to 0.15, roughly as s/rs. In 3D I expect about (s/rs)^2 per pass: 1e-73 for 1e-31 m, each pass taking milliseconds. Dark for good, without any loss | strong; 2D shown, 3D by argument |
| d | No loss | Energy returned = exp(-w T/Q) with w T = 340. To fall under 0.4 % it is enough that Q < 62 all the way, or that only the last voxel ends in a matched resistor. Then who pays: the wave, as heat in the last voxels | sure |
| e | Same law both ways | If links carry the wave inward faster than it can climb (space running in), there is no turning place outside | sure |
| f | Rows end at the edge | see 1.2: for a turning hole's gravity waves up to 99 % passes on | wiring unknown |
| g | Clocks follow sqrt(f) down to f = 1e-68 to 1e-81 | Tested only down to f of about 1/3 (light ring). If the pace levels off, the wave runs through and comes back at another time | untested over 70 powers of ten |
| h | One kind of wave, no mixing | At the turn each quantum has 2 hbar c/s of own energy (1e22 eV at 3.5e-29 m, 4e24 eV at 1e-31 m, 2e28 eV at lP) and meets gas falling in. Light can turn into showers. Gravity waves need not be waves ON the rows at all; if they are changes of the clocks themselves, the top rate need not apply to them | open |
| i | Hole not turning | A mirror round a turning hole feeds on the spin (part 5) | sure in the small-wave law |
| j | Nothing in the way | outer hill passes only part per round | sure |

A wider point: ANY still, loss-free, one-law net of finite size gives everything back in the end, because there is nowhere to lose it. The mirror claim is really a claim about WHEN and in what SHAPE.

## 3. How much energy can sit there

**3.1 Limit [P, sure within Einstein's law].** The new edge is at rs(1 + E/Mc^2). The wave turns at rs(1 + f_t). So

E_max = M c^2 (w s/2c)^2 = (N/8)(s/lP)^2 quanta.

| 250 Hz | s = 3.5e-29 | 1e-31 | lP |
|---|---|---|---|
| 65 suns | 9.8e-20 J (0.61 eV, 6e11 quanta) | 8.0e-25 J (5e-6 eV, 5e6 quanta) | 2.1e-32 J (0.13 of ONE quantum) |
| 10 suns | 1.5e-20 J | 1.2e-25 J | 3.2e-33 J |
| 10 suns at its own ringing, 1625 Hz | 6.4e-19 J | 5.2e-24 J | 1.4e-31 J |
| within one voxel, any wave, 65 suns | 9.7e-20 J | 7.9e-25 J | 2.1e-32 J |
| within one voxel, any wave, 10 suns | 6.3e-19 J | 5.1e-24 J | 1.3e-31 J |

A steady stream has a power limit too: P_max = (c^5/4G) f_t. (My own rough form was twice this; the sharper one is in print, see 5.) At 250 Hz: 8e-17 / 6e-22 / 2e-29 W. At 230 GHz: 65 / 5e-4 / 1.4e-11 W.

**3.2 Compare.**

| what falls in | energy | over the limit by (3.5e-29 / 1e-31 / lP) |
|---|---|---|
| merger's last waves, 0.1-1 % of Mc^2 (print uses about 0.5 %) | 1e46-1e47 J | 1e65-1e66 / 1e70-1e71 / 6e77-6e78 |
| picture's light at our galaxy's hole (230 GHz glow 4.5e27 W, over 3 h) | about 5e31 J | 1e28 / 1e33 / 4e40 (limits 5.5e3 / 0.045 / 1.2e-9 J) |
| one 230 GHz photon there | 1.5e-22 J | under the limit by 4e25 / 3e20 / 8e12: truly small |
| one quantum at 250 Hz, 65 suns | 1.7e-31 J | under by 6e11 / 5e6; at lP it is already 8 times TOO BIG |

**3.3 What happens to the merger's wave.**

(i) *Einstein's law outside.* The wave is a few ms long. When it is still 190 m (0.1 %) to 1.9 km (1 %) outside the old edge in r (12-38 km by own rulers), it is inside its own new edge. The turning place is 1e-68 m outside the old edge (s = 1e-31 m) and about 0.1 s further on. The front of the wave might be small, but the rest overtakes it long before it could climb out.
Energy: in 1e46-1e47 J; stored: all, as added mass; out 0; nobody pays. No echo.

(ii) *Rows that stand still, lose nothing, clocks slowed by all energy inside.* The wave slows and freezes just outside the NEW edge. Only the outermost skin, holding E_max or less, is ever free to turn. More cannot leave than P_max.
Energy: in 1e47 J; stored about 1e47 J; out at most 6e-22 W for s = 1e-31 m. Emptying takes at least 5e55 / 6e60 / 2e68 years (3.5e-29 / 1e-31 / lP). That is not a mirror's echo. It is a frozen pile that leaks unmeasurably, and from afar it looks like a plain black hole. This rests on one rule: no place may hold more energy inside it than its own edge allows. How the rows obey that rule is not given by the picture. Also, still parts of fixed own width cannot fill the space that the added energy stretches. I flag that as an unsolved debt of the picture.

(iii) *Rows whose clocks heed M but not the wave.* Then a real mirror: in 1e47 J, held 0.2-0.3 s, out 1e47 J. This is the version the search kills. But there energy in a wave does not pull, against the measured law.

The mirror would be real for the merger's wave only if s were above about 12-38 km (turning place outside the new edge).

## 4. Which waves are small enough

The limit counts ALL that falls in while the wave is down there.
- **Gravity waves ever seen: none**, short by 65-78 powers of ten. Even GW150914 merely washing over another 65-sun hole at our distance would bring 2e8 J. A steady 250 Hz wave must stay below a strain of 7e-35 / 2e-37 / 3e-41 at the hole; detectors reach about 1e-24.
- **Sky glow alone** (2.7 K) pours 1e7 W into a 65-sun hole and 4e16 W into our galaxy's. So even one lone 250 Hz quantum is overrun today. To be turned back there, a quantum needs more than 0.4 eV / 130 eV / 0.8 MeV (65 suns), or 24 keV / 9 MeV / 50 GeV (our galaxy's hole, ignoring gas).
- With our galaxy's gas (about 5e-9 suns a year, [M]) the bar is 0.6 TeV / 200 TeV / 1e18 eV per quantum. The radio picture's light never qualifies.
- Could be: single hard quanta at a bare, lonely, resting hole. Nobody has seen such a return.

## 5. Print (8 fetches, all through a summarizer; I did not read the raw pages myself)

1. **Chen, Chen, Ma, Lo, Sun 2019** (arXiv 1902.08180): question 3 worked out, with Einstein's law and an incoming shell. A surface nearer than about 0.011 GM/c^2 to the edge (in r) for a GW150914-like merger, i.e. kilometers by own rulers, collapses, with no echoes. Ways out they name: a surface that swells BEFORE the wave arrives, or gravity not obeying Einstein there. Gravity of the returning wave and non-round shapes left out.
2. **Guo, Mathur 2022** (2205.10921): "no detectable signal of the echo will emerge to infinity". Trapping at about 600 m for 1 % of a sun-size hole's mass. They need only that nothing outruns light in gently curved space. Same exception as mine: a few quanta at a surface about one lP out.
3. **Accreting objects, 2026** (2607.18919): echoes crowd, fade and end when the growing edge passes the surface. It uses the rule f > 4 G P/c^5 from Carballo-Rubio, Kumar, Lu. The wave's own energy is not included.
4. Title seen, not read: Addazi, Marciano, Yunes (1905.08734), "Gravitational Instability of Exotic Compact Objects".
5. **Disputed?** I found nobody who shows a loud echo surviving with the wave's own energy counted. The nearest is a full-gravity calculation with a mirror wall (arXiv 2301.05778). It names the doubt, but my reader did not reach its results section, so I can't say what it found. The open door in print is new physics that swells ahead of the wave.
6. **Turning hole with a perfect mirror: unstable** (Maggio, Cardoso, Dolan, Pani, 1807.08840). Quenched by absorbing at least 0.3 % per bounce up to spin 0.7, 6 % up to 0.9, about 60 % for any spin. At spin 0.68, 0.3 % per 0.27 s round means about 180 e-folds, some 4-5 hours, from one quantum to 1e47 J [P, rough].
   My own addition: in case (i) the growing wave also hits E_max after about 15 e-folds and is swallowed. So the instability is choked at about 1e-24 J, and the hole keeps its spin. The same way out therefore saves the rows here too. I did not see this in print.

## 6. What the searches take for granted

- **GW250114 mirror test** (2610.12429): first echo of the "direct wave", shape from a small body plunging into a turning hole. One constant share and one free phase over the band, one delay between 12 and 300 ms, straight-line (small-wave) response. Result: share of height under 0.06, energy under about 0.4 % (90 %). The wave's own energy is not modeled.
- **Comb search** (2512.24730): evenly spaced long-lived tones, equal width and height, spacing 1.7-6.9 Hz (delay 0.15-0.58 s). Nothing found; the authors leave the translation to objects open.
- **Would a small wave from the rows fit? Yes, well.** Share 1, constant. Delay 0.255 / 0.274 / 0.301 s, inside the first search's range except lP, which sits at its rim. The delay shifts with rate by about 2 x 1.6 ms x ln(rate ratio), which costs little: overlap with a constant mirror 0.92-1.00 [N]. So IF the small-wave law held, share 1 against a limit of 0.06 would be a clear kill (energy 250 times over).
- **Would the real, big wave fit? No.** Nothing at 0.3 s, then at most 1e-16 W (s = 3.5e-29 m; less for smaller s) for 1e55 years or more. No search tests that. A crossed net (2c) gives no pulse either.

## 7. Verdict

**7.1** Not ruled out by the merger as stated. Ruled out only with the further assumption **"the wave's own energy does not slow the parts' clocks"** (small-wave law for 1e46-1e47 J), and besides that: rows ringed round the hole, at rest relative to it, ending at the edge, gravity waves being waves on those rows. Sureness: 95 % that the merger does not do it if Einstein's law holds outside; 85 % for still rows where clocks heed all energy (hangs on the rule in 3.3 ii).

**7.2 Do other measurements do better?**

| measurement | hits the mirror? | hits these rows? |
|---|---|---|
| Hole lit by gas for years | In the small-wave law and for NEAT ring rows: better than the echo. No wave shape is needed; the infalling power (about 1e28 W of light alone) must come back within hours. For a surface that sprays or warms the light, most of it stays trapped, and print only demands f below 1e-14 to 1e-16 (1e-7 if 1e-5 is absorbed per bounce; 2205.13555). Rows at f = 1e-45 to 1e-63 pass that easily. And with all energy counted, 1e28 W stands against a limit of 5e-4 W: the edge grows over the mirror | no |
| A hole that turns, as an instability | small-wave law: yes, within hours. All energy counted: choked | no |
| **A hole that turns, as a pitch** | not about the mirror | **Yes.** GW250114's remnant, 68 suns as received [M], rings at about 250 Hz. A non-turning hole of that mass rings at 177 Hz. Still rows with no favored direction give the non-turning answer. This is at the light ring, far from the edge, with no echo needed |
| **Dragging by the turning Earth** (Gravity Probe B: 37 +/- 7 against 39 thousandths of an arcsecond a year [M]) | no | **Yes.** Still, both-ways-alike links give exactly zero: about 5 sigma |
| **Holes that move** | mirror gone (2b) | **Yes, by argument.** On still rows energy crosses a link no faster than f x c. Where clocks stop, nothing can be carried along. A hole could not move, yet holes orbit at 0.3 c or more before merging. Cure: links that favor a direction while a mass moves, which Einstein's law has and this picture forbids |
| Light bending | no | Kills "ONLY clocks slow" (half the bending; the measured value agrees with the full one to about 2e-5 [M]). Harmless if the parts' widths change too |
| A star's size | no. Neutron stars reach only f of about 0.5-0.65 | no useful limit on the edge |

Ways out for the rows: let links favor a direction near moving and turning masses. Then "nothing favors one direction" is given up, and near a hole that is close to space running in, where the mirror goes away by itself.

**7.3 Cleanest true sentence.**
"Still, loss-free rows would be a perfect mirror about one voxel outside a resting hole's edge, but only for waves of less than about 1e-24 J (65 suns, 250 Hz, voxel 1e-31 m); the merger's wave carries some 1e70 times more, closes its own edge a fraction of a kilometer or more further out, and so the missing echo says nothing against such rows unless one also assumes that a wave's energy does not slow their clocks; what speaks against rows with no favored direction is that holes turn and move."

## 8. How sure, and what would change it

- N free of s, delay, E_max: 99 % (closed formulas, checked by program).
- Merger's wave swallowed under Einstein's law: 95 %; two printed works agree.
- Frozen pile and leak limit on the rows: 80-85 %; no field law for the rows is given.
- Square net is no mirror: 85 % (2D shown at up to 113 voxels radius, scattered by resonances; 3D argued).
- Moving hole breaks still rows: 85 %, my own, not checked in print. The weak spot is a rule by which "stopped" energy hops along with the hole.
- Pitch and dragging against "no favored direction": 95 %, if that phrase is meant for turning masses as well. If it was meant only for a resting hole, these two do not count against it.

I got no voxel size from anything here. Nothing calculates a measured number of known physics.

Programs and outputs, in /home/user/audit57/run/K3: a_tables.py, b_ladder.py, c_square.py, c3_avg.py, d_echo.py, e_match.py (outputs in the .txt files); before_print.txt holds my results fixed before reading.

Sources (summarizer-read): https://arxiv.org/pdf/1902.08180 ; https://arxiv.org/pdf/2610.12429 ; https://arxiv.org/pdf/2205.10921 ; https://arxiv.org/pdf/2607.18919 ; https://arxiv.org/pdf/1807.08840v2 ; https://ar5iv.labs.arxiv.org/html/2301.05778 (results section not reached) ; https://arxiv.org/pdf/2205.13555 ; https://arxiv.org/pdf/2512.24730 . Six web searches gave titles only.
