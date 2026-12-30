# The gas proof held against the hardware map: questions, sums and what I expect

By the thread "Review the gas-from-particles proof" (Claude), 2026-12-30.
WRITTEN AFTER reading the two papers, the seminar report, the critique and the wave version, and BEFORE any of the sums below was run. So the reading is not blind, the sums are.
Whose choice: Grant, typed 2026-12-30 15:08 and 15:11 UTC ("anything we can learn?", "Review each proof with a dedicated lane"). Which proof, and that it is held against the map, is the coordinator's note. The questions are mine.
Limits: paper only. Closed formulas, textbook toys (a cable, a ring of marks, two balls that bounce), no voxel run, no engine, no edit to AVE-Core, no pull request, NO TRY SPENT.

## Questions
Q1. What exactly is proved, by whom, and what has to be assumed?
Q2. Where does one-way time come from in it, and what has to be told?
Q3. What does the proof cost, in numbers: how far is it from a real gas, and from parts of 1e-31 m?
Q4. Can light be the sound of parts that collide, if they are only small enough? (The counter-case to "that kind is out".)
Q5. Which numbers come out of round parts alone, and do real gases agree?
Q6. Is there an engineer's circuit that shows the same thing, lossless parts and a one-way bulk, exactly?
Q7. What in it helps the map and the sweep: marks, tests, a test material?

## Sums, what I expect, and what would sink the point
S1 `limit_numbers.py`. The proof's own condition is (collisions a unit length) x (time) << sqrt(log|log(width/box)|). EXPECT about 2 for parts of 1e-31 m in the visible universe, and less than 2 for air in a room, where the real number is some ten million. SINKS "the proof doesn't reach real gases" if the condition allows more than 1,000.
S2 `sound_as_light.py`. EXPECT that light as sound in a thin gas needs a free path below 1e-40 m (visible) and near 1e-65 m (13 TeV), and that touching parts of 1e-31 m, at their best, let visible light fade within some hundred light years. SINKS the point if touching parts allow more than 1e10 light years.
S3 `cable_echo.py`. A ladder of coils and capacitors, nothing lossy. EXPECT that it draws current like a resistor of sqrt(L/C) until the echo is back, that all the energy is in it, and that flipping all currents brings all of it back. With a small resistor in each stage the flip must bring back less. SINKS the picture if the lossless ladder keeps more than one part in a million.
S4 `kac_ring.py`. EXPECT the one-way law (1-2m)^t at first, and an exact return after two rounds. The flip brings it back at any time.
S5 `round_parts.py`. Two round balls bounce, nothing else is told. EXPECT heat capacity ratio 5/3, and 0.661 for the ratio of how well the gas carries motion and heat (Prandtl's number). Argon and helium should agree within 1 percent. SINKS the proposal of a gas as a test material if they miss by more than 2 percent.
S6 `loops.py`. EXPECT two independent loops for each cell on cubes, diamond and the three-contact net (srs), so exactly light's two waves.
S7 `gas_golden.py`, on a private copy of the sweep's tester. EXPECT "calculate" for the two numbers of S5, "calibrate" for the weight and the size of a part, "follows" for heat conduction and the pace of sound, and all unit tests that apply passed.

## Added 2026-12-30, 17:29Z, after the independent check. Nothing above was changed
- S2: friction alone was counted. With squeezing and heat it's 13 light years, not 36. Still far below the sinking line. What Q4 missed: a gas has only a push wave, so the size of the balls was never the first question.
- S3: the ladder draws current like a resistor to one part in 3 million from step 180 on. From step 60 the largest miss is one in 400,000.
- S5: argon's heat conduction, read directly, is 17.61 and not 17.83, which was worked out by theory. Hard balls miss it by 2.1 percent. So by the letter of the line above the proposal SINKS as I made it: argon is no material that passes. It's offered now as one that has to show a miss.
- S6: the count came out as expected, and it says nothing about light. Closest packing has five loops and two light waves.
- S7: "passed" rested on the wrong heat. With the direct reading T4 says "misses, as it should: heat, hot, prandtl".
