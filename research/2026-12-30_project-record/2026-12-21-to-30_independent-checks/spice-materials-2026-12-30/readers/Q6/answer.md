# Q6. The files, as the builder gets them

STANDS: rerun from a copy, all 630 readings came out identical and all seven drawings read back.

**1. M0 and M1 will misread in LTspice: FALLS** (95 % sure, not run there). `.meas` takes the first crossing of Im(1/V), and 1/V also flips where V is zero. The author's script skips those flips, the sheets do not. My .ac runs:
- material-smooth: 0.499, should be 1.
- M0 turned to 1 1 0 or 1 1 1: 0.705 and 0.576, should be 0.998 and 0.9986. M1 does the same if p stays 0 1 0.

True crossings fall, flips rise. Change `=0` to `=0 FALL=1` in beat, beat1, beat2, beat3. That is right in 56 of 57 cases (uneven along 1 1 0 finds one wave twice). Uneven also needs a finer sweep: the author ran 0.996 to 0.998.

**2. "In the uneven foam one voxel costs up to 1,066 J more than another": FALLS.** Only 8 of 64 voxels were read. Replace: "Among the eight voxels on the sheet one costs up to 1,066 J more than another, among all 64, by matrix, up to 1,539 J."

**3. "All 630 readings agree": STANDS ONLY IF the shapes are right.** For our voxels, uneven and four ports, one script shapes both net and mark (45 readings on M1; on M6 72 of 80, rows too). I swapped our voxel's two wall values in that script and remade the file: 0.99654 against 0.99654, 5,763 J against 5,763 J, all "yes". With only the file wrong, the marks caught it. By hand, the cube's and our voxel's C and L are right.
238 readings repeat the same block, 151 marks are 0, 1 or "none", and some 106 different numbers remain. On M2, 156 of 281 marks are smaller than the tolerance. Add after "they check the sums and no more": "About 106 of them are different numbers. For our voxels, the uneven foam and four ports the same script shapes net and mark, so a wrong shape would pass."

**4. "Sheet M4 has units of its own and says so": FALLS as the only one.** Replace: "Sheets M3 and M4 have units of their own. On M3 a second is one beat of the wave and energies are shares." M3 and the README need it too.

**5. "99.9 % through, the rest back": FALLS.** Smooth space also reads 0.06 % "back", where nothing can come back. By matrix, rows return 0.007 %. Replace: "99.99 % through by matrix; the sheet itself is off by 0.05 to 0.06 %."

**6. "Twenty materials swap in and out of the same five test sheets": STANDS ONLY IF this is added:** "M3 reads no net, only whether atoms stretch. On M2, swinging, stretch and four ports are plain rows. Uneven is an 8-voxel foam on M1, a hand-typed row on M2 and another foam on M6."

**7. "0.41 % late": STANDS for one wave.** M2 gives 1.0128, because a burst lags three times as much. Add that. Ours gives 1.0112, 0.8 % of it extra length.

**8. "The energy meters show real joules": STANDS as arithmetic.** Add: a burst holds 1.88e-41 J, one photon of that wave 99,000 J.

**Smaller**
- On M5, one frequency with `.step` makes LTspice's axis the stepped value ([Analog Devices](https://www.analog.com/en/resources/technical-articles/ltspice-ac-analysis-using-the-step-command.html)), so `AT 1u` may misread (unsure).
- `.meas` reads compressed data: add `.options plotwinsize=0 numdgt=15`.
- STANDS: symbol pins match the blocks. The 1e15 ohm, coil resistors and thousandfold do no harm in ngspice. No sheet calls a held charge an electron.

**Assumptions and borrowed laws.** Linear parts, 471 ohm, 1e-31 m; borrowed: Maxwell on a net. On M0 and M1 the lag is typed in as winding ratios, 2 sin(half a turn). Only M2 gets it from coils and capacitors alone.

**Every "no".** "No third wave": mechanism, no coil acts on push and pull. My swapped walls gave none either, so it does not test shape. "Not run in LTspice": item 1 shows the cost.

**Could any test strike a material?** No: each is held against its own formula, so t4 at 1.66 gets "yes". Smallest: a second mark, nature's, for all: two waves, no push wave, pace 1, redder 0.909. Saved readings then strike swinging, stretch, t4 and t6, at hand-set strengths. It cannot strike rows, ours or smooth.

**Eight lines for the builder**
1. Add FALL=1 first.
2. Run M0, then M2 with rows.
3. Expect 1.0128 on M2.
4. Below 0.1 % M2 shows only error.
5. Check C, L by hand.
6. M3 tests one switch, no net.
7. Trick strengths are hand-set.
8. Agreement checks sums, not the vacuum.

**Not checked:** LTspice itself, trap ringing there, braces in B sources, the drawings' looks, trim.py, outside sources.
