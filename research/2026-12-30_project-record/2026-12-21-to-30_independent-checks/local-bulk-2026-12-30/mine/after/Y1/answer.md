# Y1: the owed sub-rule, and the razor's numbers

**Short.** The sub-rule doesn't hit only one entry. On the same yardstick it hits at least four. The two groups (43 to 46, 49 to 55) stand either way. The programs reproduce the table. One sentence on the page is wrong.

## 1. Every owed entry
There are 59: 20 in the first count, 16 in R1, 23 in R2. One by one: `owed-table.tsv`. 49 are on lines marked open or fails, so they stay. Ten are on lines that run:

| Count, kind, line | Owed | Mark | One of the 17? | Verdict |
|---|---|---|---|---|
| first, links, 1 | where new links come from | in | no | on |
| all three, rows, 1 | where new rows come from | hand | no | on |
| R2, ours, 3 | what keeps top speeds equal | hand | one top speed | off |
| R2, readings, 9 | gravity's law back at long waves | hand | gravity's own law | **off, missed** |
| R1 and R2, flashes, 1 | what keeps flashes from jolting | hand | in is stored plus out | **off, missed** |
| R1 and R2, ours, 1 | who pays for new voxels' noise | hand | in is stored plus out, perhaps | close call |

The 17 say top speeds are equal, not what keeps them equal. If that's still "that very job", so are the other two. The first count and R1 already let gravity's law pay on readings. Read strictly, the sub-rule hits none, not even ours, line 3.

`rule.md` lists new rows, new links and voxel noise as staying. It doesn't mention readings 9 or flashes 1.

Sure: readings 75 percent, flashes 70, voxel noise 50.

Counts (first, R1, R2), other kinds unchanged:

| | Now | Four off | Six off | No sub-rule |
|---|---|---|---|---|
| Readings | 52, 49, 52 | 52, 49, 51 | 52, 49, 51 | 52, 49, 52 |
| Flashes | 52, 50, 53 | 52, 49, 52 | 52, 49, 52 | 52, 50, 53 |
| Ours | 55, 50, 51 | 55, 50, 51 | 55, 49, 50 | 55, 50, 52 |

With four off, readings owe 3 to 5 and flashes 5 to 8.

**Advice:** drop the sub-rule. Ours stays at 50 to 55. Only its owed column (1 to 3), its share (8 to 33 percent) and point 1's "51" (52) change.

**Second flaw.** `rule.md` says an open line is charged beside the 17 "for every kind alike". It isn't. Eleven open boxes say "none": rows 6 and flashes 13 in all three counts, and in R1 also readings 2 and 12, flashes 4, 7 and 12. Charge them all, and rows are at 53, flashes 53 to 54, readings 51 to 52. The groups still stand.

## 2. The other reason
The author is right (90 percent sure). The 43 are smooth space's whole list, and it runs with nothing owed. So every owed line would be covered, and a kind nobody looked at gets 43. The strictest reading gives 45: `razor.py` ties no rule to line 2, and line 7's weights are numbers. `rule.md` gives the reason but not the 43.

## 3. The numbers
Both programs give the saved outputs exactly.
- **Table:** all agrees. "None calculated" and "36 numbers and 40 rules" are typed into `razor.py`, not worked out.
- **Points 1 to 6:** all agree.
- **Page, wrong:** "one or two off neat rows" (`map.txt` line 117). It's two, none and one. Say "up to two".
- **Page, perhaps stale:** "two earlier counts of the numbers alone by up to four" (line 194). `razor.py` now gives three at most. It was four before rows got their stack number (70 percent sure).
- **Page, rest, and first tab:** agree.
