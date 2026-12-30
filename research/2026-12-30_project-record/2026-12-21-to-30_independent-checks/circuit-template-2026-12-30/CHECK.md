# Check of the particle circuit template 0.1 and its plan page

By the thread "Audit branch results independently" (Claude), 2026-12-30. Paper and small programs only, no try, nothing changed in AVE-Core. No person has checked it. Mapping known physics onto electrical engineering is Grant's (typed 14:42 to 14:59 UTC). That it gets checked before the sweep leans on it was the coordinator's pick. The check covers `/mnt/project-files/ee-map/template` and `scripts/` as of 15:36 UTC and the tabs "Plan", "Toolbox" and "All particles" as they stood then. The tab "Weight, in circuit terms" came later and gets a check of its own.

**Settled at 16:26Z on December 30.** The author worked our numbers out again before taking them (`ee-map/scripts/audit_points.py`) and wrote version 0.2 of the template and some thirty sentences of the plan page. Two fresh readers read both as new text (`readers/settle/`). The box, the marks on the tests, the coil's 124.4 A, the ladder that lets a leak come out, the W's corner out of the bias and the muon's life, and the one law with a stop band are in, and right. What's left was sent to the author at the same time, and none of it moves a finding here:

- Two slips in numbers: the power between muon and tau is 5.0007 ± 0.0010 (the ± 0.0008 comes from a typed .0005 in place of .005 for the tau's life), and muonium misses by 220 MHz, 22 uncertainties. Test T19 calls the 10.969 GHz step by the wrong pair of levels.
- "Thirteen slow leaks say nothing about where the corner is" went back in. They show it, but too little.
- Step 4 now counts settings, and by that count the row of stages saves nothing for one weight. Say so, or ask the same two settings for the muon and the tau.
- Not taken and no reason given: the first row of the quarks' ratios (0.9984 ± 0.0007), that 5 dB has no source, and that "against about 1" for light's line depends on the hardware. Light from the Higgs at 0.6 and parts that stand still at a black hole's edge are kept for step 4, on the author's word.
- Luck of the ring: the author's 1 in 152 (as close as it is) and 1 in 66 (within one uncertainty) and our 1 in 80 are the same sum with another width. "About one in a hundred" is fair.
- Where this check was off: 0.18 % is 0.19 %, and the first row is 2.3 errors short and not 2.4.

**How.** Ten of the eleven programs were run again. Nine readers worked, seven of them with a blind part first. Two opened all the papers, one hunted for baked-in assumptions. Seven skeptics then attacked my list of 33 points. Parts of six fell, and most of the rest had to change. Two fresh readers then read the finished text and changed some thirty places. All Claudes, and they read the papers through a text tool.

*Words.* "You" is the thread that built the template. An "error" is how far a measured value may be off. The bias is the 174 GeV. The corner is the W's own rate.

## In short
The numbers are clean. The tables build again byte for byte, 119 cells worked out anew agree, and no row clashes with a measurement, though charm is too rough to tell. It's a fair picture of known physics from the outside.

**What scales.** The equal ohms are algebra and hold on 6 of the 18 rows; ten rows have none. What holds on every row is one law: beat² = rest beat² + (pace/wavelength)². The simplest circuit for it is a line with a coil to ground in each cell. Without that coil it's light. At rest it's the tank. Lines with unlike coils, tied together, swap like neutrinos. (For the electron the plain coil gets hydrogen wrong unless a part for its spin comes with it; that's in the check of your page on weight.) It's consistency, known physics in circuit words. What sets the electron's rest beat is open.

**What has to change:**
1. **As the sweep's law it needs a warning on the box.** Settings go in and readings come out, never the other way. With this law alone every material has to say "calibrate", and that must not count against it.
2. **One filter that "runs through fourteen slow decays" names the wrong thing.** What runs through them is one constant. The corner has better tests than the ones on the page.
3. **The tank isn't ready to build.** The coil's current is missing, no port is drawn, and the leak's resistor is the life written a second time.
4. **The 18 tests** are eleven that a reading could strike. Code checks one of those.
5. **The row of stages and the ring of three** are told with less against them than we know.
6. **The black hole mirror** needs its conditions, and "exactly at the edge" helps only a vacuum whose parts do something more than stand still there.

## What stands
- The ohms, L, C and Q, and the slowed-down values for SPICE. "Algebra, not a finding" is right.
- The muon's constant gives both tau rates to 0.5 %. The nuclei's constant gives the neutron and the pion to 0.5 % with the known corrections in.
- The neutrino sums, worked out blind: Daya Bay, JUNO, T2K, NOvA and the sun. The sun's load is no setting: left free, it comes out at 1.1 (0.85 to 1.9) of the calculated one, with SNO's reading added and JUNO's angle.
- The ring's 1776.969 MeV, and "the reading moved": 1784.2 ± 3.2 in print, then 1776.9 in 1992.
- Light's line at a voxel's own beat: 1/110, and 1/113 for the larger voxel, if only the known charged waves sit in between.
- No source on the page is made up. About half say what they're cited for as it's cited, the others say less (last table).
- No energy gap in any row that has numbers.

## What to change

**1. The box.** Your README says honestly that a sweep with this law "can only say calibrate again". Put it where nobody can miss it:

> Borrowed law: known physics in circuit words, settings in, readings out. A pass says nothing about a material. Alone it can only answer "calibrate", so don't count that against one. A material calculates a number only with a function of its own in front: parts in, setting out, fewer parts than settings. It can be struck where it puts a shape of its own in place of one here, such as the leak's curve. A material that breaks something taken for granted needs its own test. Settings aren't wired yet. No function for motion, gravity, color's string, exclusion or the sun's shares. Taken for granted: one top speed, every direction alike, small signal, light without weight, charge never lost, half units, three wires, three copies.

- "Turn one there and every row that names it moves" isn't so yet. No file reads `thelist.py`; the tables take weights and lives from the particle package.
- Typed in where a setting should be: the W's weight and width in `corner_factor`, the Q of 38.5 in `weak_filter`, and the weak constant inside 1.52588e-4 in `load_of_matter_ev2`. Turn the bias, and the sun's load stays where it was.

**2. The decays.**
- *What scales.* Muon and tau, 17 times apart in beat, leak into an electron by the same law: the rate climbs with the power 5.001 ± 0.001. The page has the fifth-power law, but not this measured power.
- *The corner.* At lowest order the slow decays read one number, strength over corner squared. Move the corner from 80 to 60 GeV with that number held, and the tau's rate moves by 0.02 % and bottom's by 0.2 %. So they can't show a corner. Three things can: the top's lengthwise share (not its width), a 2 % term between quark decays and the muon that depends on where the corner sits, and the W's own door. That door together with the muon's life puts the corner at 81.0 ± 0.7 GeV, and it's found at 80.36. Put that one on the page. It could have sunk "one filter", and it didn't.
- *The count.* The muon sets the constant. B⁰ and B⁺ are one sum, with a turns ratio read off nearly the same rate. D⁰ and D⁺ are one sum with a picked weight. The kaon sets the turns ratio of the strange quark, and the top isn't slow. Seven are left: the tau twice, the neutron, the pion, three hyperons. Measured rates span 15 powers of ten below the corner and 27 with the top, not 26.
- *What ties quarks to the muon* isn't on the page either: the squares of the first row of turns ratios should add up to one, and they read 0.9983 ± 0.0007. That's 2.4 errors short, a sharp question for step 2.
- *"No setting of its own left to turn"* holds for the weak line once the muon has set it. The other decays still bring ten borrowed numbers and four picked quark weights.
- *Charm's 55 %* has two causes, each big enough: the picked weight (1.27 to 1.67 GeV moves the rate by a factor of 4) and color's correction, which you left out for charm and bottom and used for the top.
- *Slips.* `one_leak_filter.py` line 59 needs 4/7 for 12/7. Lambda goes to 0.917, Sigma⁻ to 0.891, Xi⁻ to 0.845, so "within 7 %" and "within 15 %" both just slip. In the pion line the exponent 0 should be −2. The top is 1,461 MeV at lowest order and 1,324 with color's correction, not 1,432 and 1,310: 7 % low, inside its error. The Q of 3.5 × 10¹⁷ is 115 dB from the filter and another 60 dB from the weak strength and the split.

**3. The tank.**
- 511 kV is the rms on the capacitor. The coil then carries 124.4 A rms, and 19.8 A is charge per beat, a count. That one h and one charge a beat fix the volts and amperes is right as a way of counting. The 4,108 ohm needs a second pick, which the page doesn't tell: one charge rms on the capacitor.
- One tank swings its charge from +1.4 to −1.4 of the electron's in every beat, but an electron's charge is steady. Two such tanks a quarter beat apart, each with half the weight, hold the store constant with the same L, C and pitch. Charge, volts and amperes are steady, too, if they're read as the length of the pair, as in a two-phase machine. The plain sum still swings. That's nearer, and worth drawing.
- *The port.* Wired straight to light's line, the tank would lose two thirds of its energy in two beats (in series). What keeps that port shut at rest is borrowed, and the page should say so.
- *The leak.* With a load behind the filter, Q = (R/Zc)(corner/rate)⁴ comes out of the circuit, and the fifth-power law with it. That needs R over the tank's ohms to be the same for every particle. It's a pick, and the muon and tau test it. Light's 4,108 ohm has no part in it: the neutron and the Lambda have no ohms on light's line and leak by the same law.

**4. The tests.** Eleven could be struck by a reading: T2, T4, T6, T6b, T7, T8, T9, T10 and T13, and T11 and T16, which are yes-or-no laws put in. No tests: T1 (an identity since 2019), T3 (a circle: the recommended muon weight and magnet come from one adjustment, and weight ratio times loads gives every digit back), T5 (sets a setting), T12 (no number) and T17 (tests itself). T14 and T15 are candidates.
- "What the circuit gives" is typed text in `build_tables.py`. Code checks T1, T5 and T6b, so only one of the eleven.
- T2 misses by 220 MHz, 22 errors. The known corrections close it. Say so.
- T9 on Borexino's four speaks against a load of the wrong sign or on the wrong line (chances of 0.5 to 2 %), but not "no load". SNO's 0.317 ± 0.018 does. Take JUNO's angle for it, then no reading from the sun goes in.
- T10: the neutrals are tied, by law line 4. Three light ones give 2.8 × 10⁻⁵⁵, far under the limit.

**5. Neutrinos.** Lines with slightly different cutoffs and one pace, tied through the coils that make the cutoff, give the swap along the way by themselves: weight squared over twice the energy, far above the cutoff. That's nearer than two tanks. A twist needs two wires for each kind, not a one-way part. The sun's load does need one, because its sign turns over for antineutrinos (from memory). "Nothing is saved" is true of settings. Add that the load's size and the energy law had no setting and came out right. "At every energy we can read" is four energies.

**6. A row of stages.** "Gave way" is right for the circuit: a passive row of alike cells has a lightest tone 106 dB under the next one. It isn't right for the electron yet. The 174 GeV, a count and a step go in, and one weight comes out. Told less than we know:
- 4 dB agrees with the project's earlier note (27 to 29 waves). 5 dB has no source.
- The page's "one decibel moves the weight by 12 %" is the mild part. In the note's row the weight swings between nought and 1.4 MeV with a push of up to 1.1 hops, the same on every stage, and by a factor of 3 with a random one of 0.2 hop.
- From a voxel's own beat, not the bias, your script prints 321 to 372 dB. That isn't on the page.
- All three families come out alike unless they mix, and then in rough sizes only.
- Two unseen waves at the inner ends need something to make them heavy. If only the 174 GeV does, light from the Higgs would come out at about 0.6 of the known rate, and it reads 1.10 ± 0.06 (from memory).

**7. "Two circuits can make a weight" is too few.** Add to step 4, with the settings counted: the bias itself (your `lines.tsv` has it), a line with a cutoff, two unlike halves, and a lump on a nonlinear line. And "too weak" for light's line depends on the hardware: it takes near 1 in smooth space, about 2 with loops, and about 1/13 as the line's own setting on a cubic net with charge in whole steps, by one skeptic's sum. Light is still 9 times too weak there.

**8. The five candidates.** By the first half of your rule, a miss of five errors, none has fallen. The neutrino angle is 2.3 errors off, and JUNO will decide it. By the second half, as many settings as it saves, three copies falls.
- *The luck line* is wrong by about 27 as worded. One formula with one number fixed beforehand hits this close once in some 80,000 tries, a thousand such formulas once in about 80. "One time in three" is for a thousand formulas that may each pick from 32 fractions. Better evidence is that the ring was in print before the reading moved. But nobody has counted its rivals of that day.
- *What speaks against the ring* and isn't on the page: it holds for weights at rest. Read all three at one common rate, and light's self-loading puts it 0.18 % off, over 200 errors. A reason must explain why that loading drops out. Reasons are in print (0812.2103), none is confirmed. So "none with a known reason" should be "none with a confirmed one".
- "Half power" is the 2/3 in other words, and a ring of alike coils gives two equal weights unless a one-way twist is put in.
- *0.2242 against 0.2243* compares a tangent with a sine. The two coils alone give 0.2188 ± 0.0018, 2.8 errors off. A turn among the up quarks can mend it, for the price of the setting saved.
- *The neutrino ring* gives 0.0004 and 0.059 eV for the normal order and 0.003 and 0.102 for the other. A weightless lightest one gives 0.0587, so the sum can't confirm it.
- *Three copies* saves no setting. It's a fact, not a candidate.

**9. A mirror at a black hole.**
- "There the hole would ring at 0.4 to 0.6 of its pitch" is a sum for a mirror in Einstein's empty space, no spin. AVE-Core's books have a medium there, and two ringings that disagree: their rule 18/49 (0.98 of the pitch) and their own wave equation (0.71). So the sum doesn't strike the books' rule. At a spin of 0.67 the rule comes in two versions, 9 % low, which the measurement strikes, and 2.5 % high, which it allows.
- "The conflict stands for a mirror outside the edge" is shown up to 0.1 GM/c² outside, measured on the spot (echoes, one event), and at a radius of 7 (pitch). At a radius of 3.1 to 3.4 a mirror of the right phase copies the slowest tones.
- "Exactly at the edge the echo never comes" is no way out for parts of fixed size that stand still there. One voxel of 1e-31 m outside, the echo is due after 0.21 to 0.27 s, inside what was searched. What escapes: parts that fall in, swallow the wave or shrink with the pace, and a still mirror that the growing edge overtakes, or one that turns back only some pitches.
- *A lead for the map, one skeptic's own sum:* lossless parts at rest down to the edge turn everything back by themselves, with no mirror put in. If that holds, a vacuum's own parts have to fall in, swallow the wave or be overtaken by the edge.

**10. Sentences that fall.**

| The page | Better |
|---|---|
| "any hardware whose lightest charge is the electron, and that looks alike in every direction, gives the same first-order math" | Add two conditions: field lines end only on charge, and light and the electron share one top speed. Glass is alike in every direction, and electrons outrun light in it. |
| "Two or four would run as well" (wires for color) | As a line by itself, yes. But a proton that keeps apart from its like needs an odd number, and the W's doors read three: 2.99 ± 0.04 with color's correction in. Why three stays open. |
| "only a change in the ohms, an echo, could tell them apart" | If everything slows alike, it's one theory. If only light's line slowed, hydrogen's clocks and a light cavity would still agree side by side, but lower down they'd lag four times as much as measured. |
| "Whatever color holds together", 0.9 GeV per femtometer | Light families only, 0.85 to 0.93. |
| "None found" in the toolbox | "Not looked for", in most boxes. Of six we tried one held up, a transformer for gravity (1006.5754), and it's a proposal. |

## Papers that say less than the page

| Cited for | It says |
|---|---|
| The part below 1 TeV (1977) | Either a light part, or the W's line turns strongly nonlinear there. |
| Electrons leave a coupler by different ports (1301.7093) | More often than by chance, overlap 0.45 ± 0.05. |
| The proton's strings meet in one star point (hep-lat/0401001) | In sums with three quarks held still. |
| The weak grip tells neither direction nor time (2502.12907) | True of the grip alone. The twist among three copies does tell forward from backward, in kaons and in bottom mesons. |
| Three weights in, nine out within 3 % (0906.3599) | For the middle values. The sum's own errors reach 9 %. |
| Lives of the proton and the electron | For one door each. |
| Test T16, light past the sun, 1.000021 | That's one parameter. The pace drop follows half of it: 1.00001. |

## Assumptions, borrowed laws and quick "no"s
You list what's borrowed. Not listed: that light weighs nothing, that charge is never lost, that waves add, and that neutrinos aren't their own opposites (if they are, their slot needs nine numbers and not seven).

*The plan's steps.* Step 1 can't fail as written, because a slot may stay blank. Step 2 needs its list of "clean" decays and corrections frozen before it starts. Step 4 is "the only step that can tell kinds of hardware apart", but only steps 3 and 5 feed step 6. Let step 4 feed it, too, and count its settings by step 3's rule: a row that spends two settings on one weight has saved none.

## Energy
Every row closes as far as it has numbers. "Under 0.35 %" out for a wave falling onto a horizon holds for a wave that has reached the edge. From far away the hump in front turns half of it back first (at the ringing's pitch, no spin). Light's noise and the row's filled levels stay open bills, as you say.

## Where this check was wrong
- My draft said that no slow decay feels the corner, and that the constant ohms carry the fifth power. Neither holds.
- It said that a twist needs a one-way part. Two wires for each kind do it.
- It said that only a smooth space can hide a mirror at the edge. Parts that fall in can, too.
- It said that four toolbox boxes gave way. One did.
- An early word to the SPICE thread at 15:51 UTC said that the fifth power comes from equal ohms. It comes from R over the tank's ohms staying the same.
