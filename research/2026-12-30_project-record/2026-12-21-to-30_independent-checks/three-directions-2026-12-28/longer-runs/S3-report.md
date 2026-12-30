# S3: the new passage on b = 0.4

Checked December 28, 15:32 to 15:55Z. Work folder `run3/S3_work/`: `finger.py`, `parts.py`, `rest.py`, `dirs.py` (necks, buds and the rest), `noise.py` (noise of a look, the logs), `base*` (healthy foams, my throws), `again_*` (saved nets thrown on with fresh dice).

**Verdict.** Every number agrees with the logs. The effect is real: no noise, no passing bump. Five wordings must change: "began ... after", "still stood after four", "and no longer", "it goes, too" and "a finger".

## What must change, ranked

**1. "one of each size still stood after four"; framing 94: "two other nets still stood after four million."** Right by the mark, but it reads as if nothing had happened to them. Their last looks were 3.58 (432 voxels) and 4.71 (1,024). A healthy foam gives 3.37 and 4.39, with a scatter of 0.03 to 0.04 a look (400,000 looks drawn from my own healthy nets: none came that high). The 1,024 net that did go had an average of 4.72 at its mark, so its twin looks just like it. The 432 net that went had 3.55 to 3.60 from 1.24 to 1.6 million rounds, 1.1 million before its mark. *Not shown:* that they have buds. A stretched box would do it as well, at least for the smaller one. Only one look each is on file. Sure: 95 percent that they'd moved, 75 percent that the larger one has a bud. A rerun of `w3 8 0.3 0.4` with seed 2 would settle it (some 50 minutes; I didn't).
- Framing 94, new (97 characters, was 101): "At the firmest two were letting go by 2.4 and 3.6 million rounds, two others not clearly by four."

**2. "and no longer".** It contradicts "or more", and it says too much: 4 of the 9 hadn't passed the mark, two of those were only watched for one million, and two went 2.4 and 3.6 million. Sure: 95 percent.
- New (87, was 88): "So on nets this small one setting does both for a million rounds or more, not for good."

**3. "began to let go, after 1.1 to 3.6 million" (table, In short).** The mark isn't the beginning. The 20,000-round averages leave the early level for good (2 percent over it) after about 0.94 and 0.90 (432, g = 0.1), 0.88 (432, g = 0.3), 0.72 (1,024, g = 0.1) and 2.86 million rounds (1,024, g = 0.3), and at the mark they're 8 to 20 percent over it. So "by", not "after". And "more than a million" is wrong for two nets that got exactly one million. One of the nine (1,024, g = 0.1, seed 2) was already on its way at one million: average 4.58 against 4.27, last look 5.18. Sure: 95 percent.
- Table, new (169, was 175): "At two firmer ones nine nets of 432 and 1,024 voxels held for at least a million rounds, with neighbors swapping. But by 1.1 to 3.6 million five of them were letting go."
- In short, new (149, was 164): "At b = 0.4 nine larger nets all stood for at least a million rounds, and such nets flow. But five of them were letting go by 1.1 to 3.6 million (D2)."

**4. "and then it begins to let go, too" (how sure, must pass).** "It" is the setting, and it sounds as if all of them did. It's five of nine. Sure: 85 percent.
- How sure, new (144, was 156): "With a price on crooked walls one setting does both on small nets for a million rounds or more, then most begin to go. For a universe it's open."
- Must pass, new (126, was 130): "With a price on crooked walls one setting does both on small nets for a million rounds or more, but then most begin to let go."

**5. The passage in D2.** "It goes, too" is too strong, since none ended in threads. The mark isn't named, so nobody can repeat it. "Finger" is the wrong picture: most are round, as wide as they're long. "Never came back" needs its span, and the end is open. New (628 characters, was 630):
> *At b = 0.4* it holds longer still, and then most nets start to go, too. At g = 0.3 a look was a third over the foam's way after 2.4 million rounds on 432 voxels and 3.6 on 1,024. One more of each wasn't after four, but ended high. At g = 0.1 it took 1.2 and 1.4 million on 432, 1.1 on 1,024, and two others stood for the million we gave. *Going* means there: one or two buds of 70 to 180 voxels hang on by a neck, and the rest stays laid out for the 300,000 to 400,000 rounds we watched on. The mean way creeps up well before (432 voxels: 3.3 or 3.4, then 4.0 to 5.0, threads 5.2 to 6.4). None came back. Where it ends is open.

**6. Optional.** D2 says "With crooked walls it's open." By D2's own sum b = 0.4 itself isn't: five nets in 1.5 x 10^10 voxel-rounds is some e^-22 a voxel and round, and it takes less than e^-531. That holds if a bud counts as letting go. New (25, was 29): "Beyond b = 0.4 it's open." Sure: 80 percent.

## The test of the "finger"

Two methods agree broadly: the least number of voxels that part a tip from the core, and a cut along the net's slowest mode. The table has the second. Neck = voxels in the cut.

| net | at the mark: voxels behind a neck of | share | at the end | share | rest at the end: way (healthy foam of that size), voxels within 2 and 3 walls |
|---|---|---|---|---|---|
| 432, g 0.1, seed 1 | 68 behind 7 | 16% | 77 behind 5 | 18% | 3.39 (3.13), 76 and 197 |
| 432, g 0.1, seed 2 | 91 behind 9 | 21% | 99 behind 6 | 23% | 3.05 (3.07), 79 and 225 |
| 432, g 0.3, seed 1 | 120 behind 20 | 28% | 158 behind 5 | 37% | 3.09 (2.93), 72 and 176 |
| 1,024, g 0.1, seed 2 | 81 behind 6, 107 behind 18 | 18% | 180 behind 6, 86 behind 7 | 26% | 3.88 (3.93), 78 and 245 |
| 1,024, g 0.3, seed 1 | 78 behind 7 | 8% | 84 behind 4 | 8% | 4.39 (4.28), 73 and 217 |
| *weaker:* 432, g 0.1, b 0.3 | 80 behind 12 | 19% | 55, 149, 82, 52 behind 4 to 11 | 78% | nothing laid out is left |
| *weaker:* 432, g 0.3, b 0.2 | 36 behind 4 | 8% | 164, 116 behind 4 and 8 | 65% | 152 voxels in one ball |

Healthy foam has no such neck at all (the best cut takes 24 or more voxels to part 25), and 73 to 79 and 196 to 237 voxels within 2 and 3 walls. Healthy foams of 250 to 1,024 voxels count 3.3 directions by the mean way. *Length:* a bud of 68 to 120 voxels is 4 to 5 walls across and its tip sits 3 or 4 walls behind the neck, so it's a ball. The two largest (158 and 180) are 8 and 9 across, the start of a thread. *So the claim holds* for the rest in all five nets. In two of the five the rest is a bit long (first and third row). In the third the box itself had stretched to 2.7 to 1 at the mark, so part of its creep is the box and not the bud.

## Is it a bump, the box or noise?

- *Noise:* no. A healthy foam never gives a look over the mark. At the mark a look had a chance of 0.02 to 3 percent, so the round of the mark is luck within some 100,000 rounds, but the state isn't.
- *Bump:* no. After the mark no 20,000-round average fell below 3.81, 3.87, 4.03, 4.80 and 4.71 (early 3.30, 3.32, 3.38, 4.27, 4.39).
- *Walls sum:* 4.43 to 4.93, 4.41 to 4.91, 3.98 to 4.57, 4.12 to 4.70, 3.63 to 3.86 a voxel (first 300,000 rounds, then after the mark). It rises in all five. Threads at 432 have 5.4 to 6.6.
- *Slowest mode:* 0.13 (432) and 0.08 (1,024) in the healthy foam, 0.008 to 0.017 at the mark, 0.004 to 0.009 at the end.
- *Box:* 1.1 to 1.3 long to short in four of five at the mark, healthy 1.0 to 1.15.

## Would it come back?

No bud shrank away. I threw four of the saved nets on from the mark with fresh dice (220,000 rounds for the three of 432 voxels, 100,000 for 1,024 at g = 0.3). Buds at the end: 114, 94, 124 and 77 voxels, mean way 4.13, 4.05, 4.61 and 4.81 at the last look. *Before the mark* there are small dips (3.72 to 3.65 at 1.72 to 1.88 million on 432, g = 0.3; 4.40 to 4.34 at 0.6 to 0.7 million on 1,024, g = 0.1). They're a fifth to two fifths of the rise so far, and no net from those rounds was saved, so nobody can say if a bud shrank.

*What the evidence carries:* it starts, and it isn't undone within some 400,000 rounds. *What it doesn't:* that these nets end in threads. The two nets of 432 at g = 0.1 sit at 3.8 to 4.1 and hardly rise (one fresh throw went to 4.4 and back to 4.3), and the bud on 1,024 at g = 0.3 didn't grow (78, 84 and 77 voxels). Starts from threads stayed threads, but for 260,000 rounds only. So neither end is shown to win, and D1's estimate (the foam may win from b = 0.3 to 2 on) isn't refuted.

## What holds

- All rounds: 2,369,000, 3,648,700, 1,186,800, 1,418,200, 1,104,900. Nine nets, five over the mark, two at four million, two at one million. `w3` gives the same rounds as the first runs with the same seeds.
- 300,000 to 400,000 rounds watched on. 3.3 or 3.4 at the start, 4.0 to 5.0 at the end (3.97, 4.04, 5.03), threads 5.2 to 6.4 (5.16 to 6.39).
- "The rest stays laid out", and the difference to the weaker prices: there buds took 65 and 78 percent of the net in 300,000 to 400,000 rounds, here 8 to 37.
- "A finger grows": in four of the five it grew after the mark. On 1,024 at g = 0.3 it hardly did.
- "With neighbors swapping" and "for a universe it's open" as sentences about crooked walls in general.

## Not done
No rerun of the two nets that reached four million, no look at nets from before the mark (none saved), and I took the 5 and 14 of 100 first walls as checked.
