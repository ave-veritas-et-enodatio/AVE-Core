
## Bill 2. What keeps in what falls into a black hole?
### Nothing is locked in
At every beat, rows have as many lanes in as out, whatever the lean and however far the links reach. The beat of a wave runs round a closed loop as the wave gets shorter, and a loop goes up as often as it comes down. In 4,000 random cases with links reaching up to four parts there was no exception (`s4_s6.py`). Credit: a blind reader of the earlier check had this already (`independent-audit/existing-work-by-kind-2026-12-29/readers/K4/answer.md`).

So the question isn't whether there's a way out. It's how long a wave needs to find it.

### How long it needs
On **rings** a wave keeps its turning number. A wave that ran straight in runs straight out again, after a tenth of a second or so at 68 suns.

On **straight rows** the grid looks different in different directions, and that throws a short wave off its line. By closed formulas the kick is of the order of the hole's width in parts (`kicks.py`). After a pass or two the wave is spread over all the lanes there are, and only a handful of them lead outside. For parts 1e-31 m wide and a proton:

| Largest lean inside | 68 suns | 4.3 million suns |
|---|---|---|
| exactly one | 1.1 x 10^9 years, too short | 7 x 10^13 years |
| 1.05 | 2 x 10^18 years | 1.5 x 10^23 years |
| 1.5 | 1.7 x 10^19 years | 1 x 10^24 years |

The universe is 1.4 x 10^10 years old. So the lean should go past one, and for this it doesn't matter by how much. No number has to be set finely.

The hold goes as one over the energy squared. An iron nucleus stays some 10^15 years at 68 suns, a proton at the energy of the largest collider's beams 5 x 10^10 to 3 x 10^11. A ray of the hardest kind ever seen (3 x 10^20 eV) would find its way out within an hour or so, if it kept its energy to itself in there. By head it doesn't, because waves that short meet others at once and share.

(The old way out was a lean that stops just at one. It would have to hit one to 9 parts in 10^12 even on straight rows, and a proton would still be out again after 10^9 years.)

### The runaway gets slower as the hole gets wider
A lean past one has a price: some waves then have less than no energy, and pairs of waves can grow out of nothing. The old work found 2.7 times more every 10 milliseconds at 68 suns. That was on a single row, which stands for rings.

**What one round gains.** Between the outer edge R and the inner edge r1 the lean is past one. A long wave falls in, turns short at the inner edge, runs out, turns long again at the outer edge and falls in once more. It gains at both turns. For each wave sent, 1 + 2N waves come back, and for a wave that runs perfectly straight in

> N = (R/r1)^2 x kap1 x kap2 / (pi x beat)^2 at slow beats (kap1, kap2 = slopes of the lean at the two edges; in the plane R/r1 instead of its square).

I solved one round by itself in two ways (`loopgain.py`, `loopcut.py`), for holes up to 32,000 and 300,000 parts wide. The two agree, the formula holds to 1 percent or better on five leans in space and five in the plane (`gain_checks.py`), and the exact levels of shells close the loop to 12 digits (`newcount.py`). Waves that don't run quite straight gain little, however slow their beat: N = 0.39 for turning number 1, 0.05 for 2, and at most about 0.5/l^2 for larger ones up to 400.

**The count, nothing fitted.** On straight rows the short part of the round throws the wave off its line. It gets lost among all rho levels near beat 0 (rho = levels of one sign for each unit of beat) and gets a turn in the straight lane once every 2 pi rho. So growth = N/(2 pi rho), with N taken at the growing wave's own beat. rho goes as the width in the plane and as its square in space. The sums find as many levels as this volume count says, within 15 percent from 14 parts on. For wide holes in space that gives

> growth^3 = (R/r1)^2 kap1 kap2 / (2 pi^3 x 0.0995 x W^2), here growth = 2.16 c/R / W^(2/3), W = R in parts.

**Exact levels of small grids against it.** Rate of the fastest growing level times R/c, largest lean 1.5, middle of the holes tried. Width always means the radius of the hole's edge, in parts. The count is worked out for the grids' own frame, as the middle over largest leans of 1.45 to 1.55 and widths within 8 percent:

@@TABLE@@

What to read in it:
- On rows the runaway falls with the width, on rings and shells it hardly does.
- @@SENT1@@
- @@SENT2@@
- The fastest growth sits near beat 0. Searches out to 3 c/R at 24, 34, 42 and 50 parts found nothing faster further out (`beatscan.py`).
- Where the lean stays at one or below, nothing grows at all (`checks.py`).

**For a real hole**, by the count, parts 1e-31 m wide (`wide.py`):

| Hole | Width in parts | 2.7 times more in | If it's perfectly round and centered on the rows |
|---|---|---|---|
| 1 sun | 3.0 x 10^34 | 1.4 x 10^10 years | 4 x 10^9 |
| 10 suns | 3.0 x 10^35 | 6 x 10^11 years | 2 x 10^11 |
| 68 suns | 2.0 x 10^36 | 1.6 x 10^13 years | 4 x 10^12 |
| 4.3 million suns | 1.3 x 10^41 | 1.6 x 10^21 years | 4 x 10^20 |

On shells it would be every 30 milliseconds or so at 68 suns (`shells_wide.py`, carried on from 300,000 parts).

2.7 times more isn't the end of a hole. From light's noise alone it takes some 120 such steps until the growing wave holds as much energy as the hole weighs (by hand, half of ln(hole's energy over one quantum at that beat)). That would be 10^15 years at 68 suns and 10^12 at one. What has fallen in could start the wave higher.

How much hangs on it:
- *The law.* To stay slower than the universe is old at 68 suns, the rate has to fall at least as width^(-0.58). The count's -2/3 leaves a factor of 1,100. That law isn't fitted. It's made of two exact pieces: the gain goes as one over the beat squared, and the levels go as the width squared. What it does need is that lost waves spread evenly. The closed formula for the first round says the same: the chance to be straight again is 0.65/W^2 (`kicks.py`), no more than an even spread gives.
- *The inner edge.* The time goes as r1/R. I put r1 at a fifth of R. If the lean kept climbing toward the middle and fell below one only at 2 x 10^-4 of R (36 m at 68 suns), the runaway would be as fast as the universe is old. So this place has to be set by hand, though not finely.
- *The size of a part.* 5 x 10^15 years at the Planck length, 3 x 10^11 at 3.5e-29 m, 10^7 at 1.1e-22 m.
- *The kind of wave.* The sums use the simplest one, a single number at each part. Light has no perfectly round wave, its lowest turning number is 1. There N stays at 0.39 however slow the beat (`light_l1.py`). So for light the rate should fall as one over the width squared and the runaway should be slower by dozens of powers of ten. By head, no grid solved.

### Holes that turn, and echoes
- Round a hole that turns, the lean goes past one a little outside the edge, too. A lean that stops at one can't do that. A lean that may go past one can.
- A first echo of a merger's wave would carry 10^-72 of its energy on straight rows. So the missing echo of GW250114 fits. On rings it would carry nearly all, if the wave's own weight didn't count.
- The wave's own weight doesn't help to keep anything in, because the way out is open at any lean.

**Verdict.** On straight rows bill 2 is paid, on paper, for holes of a few suns and up: what falls in stays for longer than the universe is old, nothing has to be set finely, and the runaway takes longer than that, too. Of the two the runaway is the quicker, so it sets the limit, and for real widths it rests on the count. On rings the bill isn't paid. **And all of this is for a hole that stands still on the rows.** In one that moves the lost waves give the hole a wrong inertia, some 10^15 proton weights each (`momentum/result.md`, M5). Real holes move, so for them the bill isn't paid.
