# Could energy crossing a boundary pay for new voxels? Two checks for framing 90

Grant's idea of December 26, 2026, 21:48 Pacific ("some boundary energy flow we can or haven't detected (black holes, horizon of universe, ect)"), with a yes to the test at 21:54. It's test 16 of the plan.

1. **The first pass** (22:21 on December 26, before the test). `boundary_numbers.py`, `boundary_numbers_out.txt`. One number in it is wrong, see below.
2. **The check of the test's result** (03:20 on December 27). `who_pays_numbers.py`, `who_pays_numbers_out.txt`. This is the one to use.

Nobody else has read either of them.

## 2. The check of the test's result

**What for.** The strain ahead thread ended test 16 at 03:12 on December 27: no far-off boundary can pay for new voxels. Its note is `/mnt/project-files/boundary-pays/can-a-boundary-pay-for-new-voxels.md`, on the branch `analysis/voxel-pitch-kill-tests` section 9QF, commit `09c0852f7`. This works its simple numbers again and makes the main fit once more, with a script that shares nothing with the thread's.

**How to run it.** `python3 -I who_pays_numbers.py <folder>`, 4 seconds, with numpy and scipy. The folder holds three public files: `desi_gaussian_bao_ALL_GCcomb_mean.txt` and `desi_gaussian_bao_ALL_GCcomb_cov.txt` (DESI's 13 distances, second release, from github.com/CobayaSampler/bao_data) and `u31_main.fits` (the Union3.1 supernovae in 22 bins, from github.com/rubind/union3_release). They aren't copied here.

**Put in.** Light's speed, gravity's strength, Planck's constant (only for what a black hole glows by itself), the level of 5.25e-10 J/m3 (measured), a flat universe with three light neutrinos, three numbers of the oldest light as DESI prints them (arXiv 2503.14738), 5e7 suns of black holes in each cubic megaparsec (arXiv 2110.15607), the two holes' weights as the thread's note has them, 10,200 J of light's noise a voxel at 3.5e-29 m (taken over from the wall law thread). By hand: that new voxels come in alike, and that nothing carries energy faster than light.

**What held.**
- The bill for room out to 14.5 billion light-years is 3.73e52 W, 1.028 c^5/G, 0.157 W for each square meter of that edge. The pull's work there is the same.
- What sets out today from beyond 16.7 billion light-years never gets here. What sets out where space recedes at light's speed gets here in 35.5 billion years, with 1 part in 8.1 of its energy. What gets here today set out at redshift 1.59, 9.7 billion years ago.
- A flow that is to go on has to hold 3,184 times its share of the level (the note: 3,200 to 3,900 for other shares of matter).
- The fit. The most that a flow like light may pay of the bill, in percent, at two sigma, if it ran dry just today:

| set in at redshift | no supernovae, here | the note | Union3.1, here | the note |
|---|---|---|---|---|
| 0.5 | 10.4 | 10.1 | 8.3 | 8.3 |
| 1 | 2.9 | 3.0 | 3.0 | 3.1 |
| 1.6, so over the horizon | 0.91 | 0.92 | 1.08 | 1.11 |
| 2 | 0.63 | 0.6 | 0.74 | 0.8 |
| over the horizon, and it goes on | 0.0047 | 0.0045 | 0.0010 | 0.0010 |

- Black holes left by stars hold 3.97e-4 of all energy. If they paid, they'd be empty in 2.80 million years. All they hold is 0.082 percent of the bill since redshift 0.5. A hole of ten suns would give off 2.0e34 W. The rounds of A0620-00 and XTE J1118+480 would get longer by 18.8 and 10.2 ms a year. They're seen to get shorter by 0.60 +- 0.08 and 1.90 +- 0.57 (arXiv 1311.5412, read on its own page).
- Voxels out of one hole in each 100 cubic megaparsecs would have to outrun light within 239,000 light-years.
- Light's noise costs 4.5e98 times as much, 1.7e151 W out to the same edge. A flow of 2 c^5/G at most feeds a ball of 0.22 micrometers, or 0.51 nanometers with voxels of 3.65e-31 m. A supply that doesn't answer to the pull has to match the room to 1 part in 1.8e99 to 4.5e100.

**Not worked here.** The other two sets of supernovae, flows made of matter and the three counts of matter, holes whose inside pulls, a level tied to the horizon, and the drift of test 13 read as a flow. For three of these other people's papers say the same: arXiv 2411.08639 (a level tied to the event horizon does well without the oldest light and clearly worse with it), arXiv astro-ph/0702615 (gravity only sees the sum of what's dark) and arXiv 2507.03408 (holes as dark energy fit worse than a steady level).

**Energy.** For each cubic meter of today's room since redshift 0.5, 5.2 billion years ago. In: 3.69e-10 J, the work of the vacuum's own pull at each voxel's walls. Stored: 5.25e-10 J, 1.56 of it from before. Out: nothing. No gap. One new voxel of 3.5e-29 m takes 2.25e-95 J from the pull. Its light's noise, 10,200 J, is paid by nobody yet, and no far-off boundary can pay it.

## 1. The first pass

`boundary_numbers.py` uses standard constants and the standard picture of the expansion only. It runs in a second.

- Out to 14.5 billion light-years the room of new voxels needs 3.75e52 W, 0.16 W for each square meter of that edge.
- c^5/G is 3.63e52 W. The ratio of 1.03 is just 1.5 times dark energy's share of all energy, so it's no clue.
- Black holes left by stars hold some 4 parts in 10,000 of all energy. Emptied, they'd pay for some 3 million years of growth.
- **Wrong:** "something that travels in from the edge at light's speed would hold 0.75 to 3.6 times the dark energy inside while under way". That took space as standing still. Space grows eightfold on the way, so it's some 3,200 times for a flow that goes on. The answer stays the same and gets firmer. The test's note found it.
- The pull of the vacuum's tension does exactly the same 3.75e52 W of work at that edge (textbook). So the room has a payer already.
- Light's own noise in the new voxels needs 1.7e151 W, 98 to 99 powers of ten more, and nobody pays for that.

Left open on purpose: this script also prints a much older count of black holes (7e-5 of the critical density). That one is from memory and isn't used anywhere.
