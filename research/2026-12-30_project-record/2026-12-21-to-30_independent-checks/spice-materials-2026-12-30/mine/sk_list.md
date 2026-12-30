# Draft list on "LTspice circuits for each kind of material" (page rev 22 and its package)
Break it from both sides: too hard on the author, or too soft. Page: /home/user/audit76/page/PAGE.md. Package: /home/user/audit76/src/ltspice-materials/ and notes in /home/user/audit76/src/notes/. Readers' reports with their programs: /home/user/audit76/run/Q1..Q6/. The author draws known physics and each kind of vacuum material as circuits for a person who builds circuits, runs LTspice, and treats the vacuum as a physical material.

## The rule (Q1)
R1. "Three things come out of the rule without being put in" is wrong as worded: ideal windings that make each coil feel the volts round its seam ARE Maxwell's curl. Two sideways waves and no push-pull wave then follow in any closed net in three dimensions; "alike in every direction" does not (nets with values off their shape run up to 7 % off pace, two swings split by 0.1 to 4.5 %).
R2. "In a net the lumps are real, because a voxel is the smallest part there is. So the delay in the table is physics" is by label: a 10 % mutual between a seam's coil and its four nearest parallel ones takes the delay along a row from 0.411 to 0.002 %, and the sign can turn. Say it's an assumption.
R3. "Light's own noise" 3.7 million J a voxel: only 0.80 million is light's; four fast levels that long light never touches hold 2.93 million.
R4. "Swap the shape and these values change, nothing else": wiring, levels, delay, noise change too. The four-port net isn't by shape: 16 walls, 12 small ones dropped, 2.00 of a cube's farads where shape gives 1.50.
R5. "Area over distance as a rule for nets of any shape" (Gillette and Bajaj): only where walls stand square to the links.
## How perfect one voxel has to be (Q2)
P1. "Limit for one voxel" is the share per voxel when 1e57 of them err alike, in step. One bad voxel in the row could leak through 4.7 megohms.
P2. Leak and resistance: an equal loss dims all colors alike; the spectrum limits it to 1e-4 (not 3e-4), and only if the resistors are cold: a warm one gives noise back. New: over 6.2e63 ohm, under 3.6e-59 ohm, and both share the budget.
P3. "Light has a weight" for a coil across a wall: it's a plasma's floor, with a third swing at one beat for all wavelengths; a resting charge's field would swing.
P4. The hand: 0.277 degrees is a turn equal at every wavelength, a real hand turns with the square of the beat; no passive 3D net gives an equal turn. Better limit: gamma-ray bursts, some 1e-19 of a full hand (2503.18277).
P5. Bend at high voltage: the experiment used a magnet, so it limits seams and not walls. For walls: light off light at the LHC, some 2e5 per volt squared beyond what pairs do. And trick 5's part (0.1 per volt squared) is weaker than known physics' own bend at low beats (6e21), so "far stronger than any real vacuum could have it" is false there: its light is absurd, not its part.
P6. Chance differences: overtaken, 2.3e-8 from Cygnus X-3 at 3.7 PeV (2512.16638).
P7. No row for: one top speed by direction, two paces for two swings, the noise of a balanced supply, a lean.
## The tricks (Q4)
T1. Pumped with steady ohms: "no wave grows" only if the pump beats in step everywhere; running along with light it gives 3.7 bursts out for one in.
T2. "Handed" is one ideal turn of the axes after every ten voxels, the same at every beat. Not sugar water. Spread through a 3D net it made a third wave.
T3. "Leaning, as in a biased ferrite": the part acts like a moving medium; an even lean shared by everything is a choice of clocks. The sheet has one clock at both ends.
T4. Powered: right only for long waves and without the supply's noise (at least 0.4 quantum per mode; one quantum of this wave is 99,000 J, the burst 1.9e-41 J).
T5. Hyperbolic and resonant: a third wave, push and pull (0.482 and 1.333 of light's beat in the package's own readings), which the page strikes for beads but doesn't mention here.
T6. "Any net without loss: 99.9 % through" is wrong for tricks 4 and 6, where it comes back. By matrix 99.99 % through, the sheet itself is off by 0.05 to 0.06 % even for smooth space.
T7. "Whoever stretches space gets it": typed in on sheet M3, which holds no net. For real space nobody is named.
T8. Long links: "no delay left, grain out of sight" for waves over 4 voxels only; at 2 voxels the wave stands still.
## The verdicts (Q5)
V1. "Links with nothing under them have no honest circuit" falls: one farad a link and one henry a short ring make a circuit, and with enough short rings it carries light's two waves (a cube net's neighbor list alone gives all 648 levels; a 1,000-voxel random foam known by neighbors only is alike in all directions within 6 %). A tree has no rings, so no light.
V2. "That room pulls together where our space grows, so the board is not our vacuum": the board's parts are equal, so its clocks run alike and nothing pulls together. Better reason: one voltage per node carries one wave and not light's two; links as long as the curvature.
V3. Flashes 6.4e-28 W: a trapped electron's; if electrons in matter are jolted alike cold metal allows 4e-38 W.
V4. "Far light would not look redder": material-stretch differs from rows by one flag, atoms_follow=1. So the verdict is put in. If atoms keep their size light reddens, but the parts need retuning in step.
V5. "Light as the parts' own swinging, out" is right for push-pull springs with these strengths, not for the kind: beads that resist only turning (MacCullagh 1839) give neat rows' own circuit.
V6. "Reach 2.000": a theorem's ceiling, typed in, not a reading of a sheet. Condition: every voltage has one definite value, no word passes in time, settings free.
V7. "Only readings": "a drawing would show one term": with positive weights one circuit can give the weighted mean (five nets through transformers), with phases it can't.
V8. "No sheet tells it from smooth space": links and string aren't drawn at all.
V9. Kinds missing: quantum liquid, superconductor, flowing net, beads that only resist turning, qubits.
## The files (Q6)
F1. M0 and M1 will print a wrong pace in LTspice (first sign change of Im(1/V)); FALL=1 mends it. Told to the author at 18:37 UTC.
F2. "Up to 1,066 J more than another": among the eight voxels on the sheet; among all 64, 1,539 J.
F3. 630 readings agree: some 106 are different numbers; for our voxels, uneven and four ports one script shapes net and mark, so a wrong shape passes; on M2 156 of 281 marks are smaller than the tolerance.
F4. M3 also has units of its own. M3 reads no net. On M2 several materials are plain rows.
F5. No test can strike a material: each is held against its own formula. Add nature's mark for all: two waves, no push wave, pace 1, redder 0.909.
F6. M2 gives 1.28 % late, because a burst lags three times a wave's lag; the page's 0.41 % is a wave's.
## Held charge, electron, still foam (Q3)
C1. "Six random foams out of six could be trimmed ... and light still runs alike in every direction": for long waves only. Trimmed walls no longer go by their shape, and unevenness that cancels by shape comes back: light of 1 PeV would scatter within some 1e8 m, against 4e19 m on the page.
C2. 4,604 and 5,126 J are for small boxes plus one capacitor. In an endless net 4,581 and 5,154 J.
C3. "What puts a still foam out" holds for unevenness that's pure chance from voxel to voxel. A still foam evened out over long distances isn't ruled out: the electron's wave spans billions of voxels, and if the push faded as width over wavelength it would pass.
C4. "Nobody has tried to trim that away": the reader did, with capacitors only: on every voxel none of six foams got there; for the 27 longest patterns six of six, with walls changed by 50 to 90 %. "There may be room" counts walls for the held charge.
C5. "An electron is not held" needs three things: like keeps apart from like, halves apart, and no voxel with a state of its own.
C6. "No SPICE part does this" is by label: a single-electron box or a Cooper-pair box at half a step costs the same with n or n+1 charges (quantum capacitance, cond-mat/0503531). "One more charge stores nothing extra" is wrong for a whole charge on one voxel; it's a small shift of its odds that stores nothing extra. Three things are missing: exclusion between nodes, mirrored halves, an exact half step everywhere.
C7. The Crab length: 1 to 8 cm with the page's own 471 ohms (12 cm with 1/137).

## Jobs
S1. R1 to R5, T1 to T8. Rework R1 in the fairest way: is Maxwell's curl "put in" by the windings, or is it simply what a coil round a seam does, and is there any net of two-terminal parts only (no ideal transformers) that carries light's two waves in three dimensions (Kron; planar nets with a dual; Whinnery; the page's own words "a coil round each seam where walls meet")? For R2 test the mutual yourself. For T1 to T4 rework with matrices of your own. Which of these are petty?
S2. P1 to P7, C1 to C7. Rework P1, P2 (is "cold" the right condition, and what would FIRAS see of a lossy net that's at 2.7 K today and warmer before?), P4, P5 (does a magnet test walls at all: a wave has both, and known physics' bend mixes them), P6 (Cygnus X-3: open the papers), C1 (matrices of your own), C3 (the counter-case: is it fair to say "not ruled out" with no mechanism?). Then write the table "How perfect one voxel has to be" in its best form: flaw, what may stray and how (in step or by chance), limit, reading, borrowed law.
S3. V1 to V9, F1 to F6. Rework V1 (one farad a link, one henry a ring: is that an honest circuit for links with nothing under them, or did the reader put a net under them? which ring counts?), V2, V4, V5, V6, V7 with sums of your own. F5: write the table of nature's own marks and say which of the twenty materials each would strike, at which strength. Then judge the page as a whole for the person it's for: what is the single most useful thing these sheets show about a physical vacuum, what is the most misleading sentence, and what three sheets or runs would teach them most next? Does the energy table say who pays in every row?
Each point: HOLDS / HOLDS IF / FALLS, with one exact sentence for the page. Limits, style and paper rules as at the top of /home/user/audit76/sheets/SHEET.md (write only in run/skeptics/<letter>/, no AVE engine, no try at one of the 26 numbers). At most 40 minutes, answer.md at most 850 words, most important first; return it whole.
