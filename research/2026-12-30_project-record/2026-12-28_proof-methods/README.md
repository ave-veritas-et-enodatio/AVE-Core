# Proof methods, adapted for physics

Kept by the thread "Apply AI proof methods to physics" (first made December 27, 2026, Pacific).

- The text: https://claude.ai/artifact/BsamH9E8efwyerK2xTNNsc (ten methods, what rests on what, leads for the third try and why none can win yet, the scored search as a design, energy). Its second tab says why each line of the rules list was kept, moved or added.
- The map as a page: https://claude.ai/artifact/P2ubwfHtn1CB39oEsJ1386

## dependency-map/

What each of the 157 rules of the rules tracker leans on. It follows the tracker as it stands since 20:31 Pacific on December 27, 2026, with the cleaned-up list. `--tracker` finds no difference, line by line, in status or in "needs voxels".

What it says now:

- 82 of the 110 results lean on one of the 40 rules that are put in by hand.
- Without the 23 hardware rules (only voxels need them) 64 results fall, and 8 of the 13 rows of the scorecard. Five rows stand on software alone: charge (passes), links and one top speed (set by hand), the weak force (conflict), the families (missing).
- Eight of those 64 are marked in the tracker as needing no voxels: `.4406` `.4482` `.41064` `.68908` (turning, trading places, not sharing), `.4668` (light's two waves), `.4925` (an electron's weight), `.20416` (black hole), `.5302` (empty space keeps its level). That's no clash. They're known physics, our foam is one way to them, and another kind of hardware needs a way of its own.
- Without the 7 rules that aren't in use yet 9 results fall, and no row.

Claude read the supports out of the tracker and the 92 framings as they stood at 17:53 that evening, with the check of test 17 taken in. They were mended twice: at 19:15 (three wrong links, twelve missing), and at 20:15 after the independent check (twelve more). That check, by another Claude, held 24 of what were then 106 results against the tracker's words: 20 fit, no support was wrong, four left something out. No person has checked the reading.

| File | What it holds |
| --- | --- |
| `leans_on.tsv` | One line for each rule, with the tracker's own id, and for each row of the scorecard. `leans_on` lists what it needs, with blanks between. `A\|B` means one of the two is enough. `needs_voxels` is the tracker's column |
| `would_bring.tsv` | What might take a put-in rule off the list |
| `clashes.tsv` | Pairs that can't both hold as they stand |
| `what_falls.py` | Follows the chains. `python3 -I what_falls.py` prints the whole report, `--fall` and `--rests` take ids, `--tracker` checks against a saved read of the tracker tab |
| `page/` | The page and its data, `map.json` |

Kinds in `leans_on.tsv`: in (put in by hand; software if `needs_voxels` is No, hardware if it's Yes), out (comes out), half (form out, number in), shelf (not in use yet), unlisted (stands only in the small print of a result, ten with ids `u:`; the note says where), number (`n:`), case (`c:`), dropped (`d:`), measured (`m:`), row (scorecard, `r01` to `r13`).

After a change in the tracker:

1. Change the tables, then run `python3 -I what_falls.py`. It stops if a line names something that isn't there.
2. Run it with `--tracker` on a fresh read of the tracker tab (the JSON as the docs tool returns it).
3. Run `python3 -I what_falls.py --json page/map.json` and publish that one file to the page.

Two things to know when reading it. A result that falls has lost a reason and may still be true for another one. And "Three voxels at a seam, four at a corner" stands for "at most four seams at a corner" in one place (never sharing), so its count is a little generous.

## rules-cleanup/

The record of how 45 rules put in by hand became 40. It's in the tracker since 20:31 on December 27, 2026, and the tracker has the final words. Grant put the third try on hold so that the list gets cleaned up first (18:41 that day).

The old 45 left nine things unsaid that rows of the scorecard rest on, four of our own and five of known physics. With those it was 54, and 14 left the list: three are numbers whose form comes out, one comes out, two were said twice, seven aren't in use yet, one went to the text. Of the 40, any vacuum needs 17 (software) and only voxels need 23 (hardware).

The independent check agrees with the sort and not with the first headline, which was 35 and left out the five lines of known physics (20:02 on December 27, `/mnt/project-files/independent-audit/rules-cleanup-2026-12-28/CHECK.md`). All its points are taken in. In words: second tab of the text above.

| File | What it holds |
| --- | --- |
| `sort.tsv` | Each of the old 45, what became of it, why, and where that's said |
| `new_lines.tsv` | The nine lines that were added, in the tracker's columns, with their ids in the tracker |
| `assumptions.tsv` | The other 13 things that were in use without a line, and what became of each |
| `old-tracker/` | The map's three tables from before 20:31 |
| `check_cleanup.py` | Makes the changes on the old map and asks if the 13 rows and the ledger still stand on lines alone, and if each of the 40 is needed. `python3 -I check_cleanup.py` |
| `check_out.txt` | What it printed |

What it can't see: whether a rule is true, and whether the lines go together. Six of the 14 pairs that can't both hold stand between two lines that are both put in, and part 6 names them.

## third-try/

Rough sums behind the table of leads. They're for judging the literature and don't count as a try. Each script prints what the file beside it holds.

| Script | What it works out |
| --- | --- |
| `rough_numbers.py` | A voxel's size from the neutrinos' weight, where the forces meet, the Crab, dark energy by counting, the stiffness of the 174 GeV |
| `corner_patterns.py` | How neutrinos would mix from the four voxels at a corner (0.318 against 0.303), and why five-sided walls swap two families' names |
| `tau_rule.py` | Koide's rule for the tau, as a match at a joint of three lines, at rest and as seen at the Z particle's scale |

## Energy

A map, a count, a sort and a literature search move none: nothing in, nothing stored, nothing out.
