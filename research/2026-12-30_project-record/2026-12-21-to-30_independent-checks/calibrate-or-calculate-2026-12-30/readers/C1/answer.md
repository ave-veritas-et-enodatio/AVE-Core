# C1: how many settings does known physics really have?

**Short answer.** Three copies: 78 real settings, 52 only rename copies, 26 are left. `raw.py` does this count and does it right. But "26" rests on three choices that no count makes for you: color's angle is left out, dark energy is put in, and neutrinos are forbidden to be their own twins.

My programs, written before I opened raw.py: `count.py`, `which.py`. After: `small.py`, `try_raw.py`.

## 1 and 2. Three copies, neutrino not its own twin

**Settings.** Four tables of 3 by 3 complex ties are 4 x 18 = 72. Three force strengths, the Higgs field's width and steepness, and dark energy's level make 6. Together 78.

**Renamings.** Six kinds of field may each be turned among their copies: left quarks, right up, right down, left leptons, right charged leptons, right neutrinos. Each has a group of 3 x 3 = 9 turns, so 54. Two of them do nothing to any table: a common phase on all quarks, and one on all leptons. So 54 - 2 = 52 settings only rename.

**Left: 26.** 6 quark weights, 4 quark mixing numbers (3 angles, 1 phase), 6 lepton weights, 4 lepton mixing numbers, and the 6 others.

I got 52 or 20 in four ways:
- groups on paper;
- rank on random tables (rank is the number of independent directions). The smallest kept direction is 0.02 of the largest, the next is 1e-16;
- the same rank exactly, in whole numbers modulo a prime, five random starts;
- from the other side: 20 independent quantities that no renaming changes.

The weights and mixings also stay put to 1e-14 under 200 large random renamings. Control: turning up and down quarks apart, which is not allowed, does move the mixings.

## 3 and 4. Any number of copies

All rows were checked by exact rank for n = 1 to 4, and the first three also by unchanged quantities. Totals include the 6 others, not color's angle.

| Neutrinos | Table settings | Renamings that act | Left in all | n=1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| Not own twin | 8n² | 6n² - 2 | 2n² + 8 | 10 | 16 | **26** | 40 |
| Own twin, usual weight operator | 7n² + n | 5n² - 1 | 2n² + n + 7 | 10 | 17 | **28** | 43 |
| Own twin, n heavy right-handed partners | 9n² + n | 6n² - 1 | 3n² + n + 7 | 11 | 21 | **37** | 59 |
| Weightless | 6n² | 5n² - n - 1 | n² + n + 7 | 9 | 13 | **19** | 27 |

- **Each quark or lepton pair of tables** gives 2n weights, n(n-1)/2 angles and (n-1)(n-2)/2 phases. That is n² + 1.
- **Own twins:** the common lepton phase is no longer idle, and n - 1 more phases become real.
- **Heavy partners:** for n = 3 the lepton side has 3 charged, 3 light and 3 heavy weights, 6 angles and 6 phases, which is 21. The number of partners need not be 3. With 1, 2, 3 or 4 partners the total is 23, 30, 37 or 44.

**A warning.** Once right-handed neutrinos exist, the rules of the forces allow them a weight of their own. The count of 26 needs an extra rule, "lepton number is kept", to forbid it. Without that rule the raw count is 37.

## 5. What the count leaves out

| Left out | Effect on 26 |
|---|---|
| Color's angle | One more setting, no more renamings: **27** (28 becomes 29, 37 becomes 38). |
| The weak force's angle | One more setting, but the common quark phase now removes it. Nothing added. |
| Hypercharge's angle (or light's) and a like one for gravity | One each on paper. No renaming removes them. No effect in empty flat space without magnetic charges. |
| Gravity terms that a change of scale brings in | Three: Higgs field to curvature, and two kinds of curvature squared. A fourth is inert. |
| Terms of dimension five | n(n+1) real numbers: 12 for three copies. This is the own-twin weight operator. |
| Terms of dimension six | 2,499 for three copies if quark number is kept, 3,045 if not, without right-handed neutrinos. |
| All higher terms | No end. |

The angle rows are from my rank runs, except the remark on flat space. The last four are from memory: sure of the kinds, fairly sure of 2,499 and 3,045.

In flat space, a change of scale brings in no new kind of term beyond the raw list, once the lepton rule is kept. It only moves the numbers. Color's angle is different from an exact zero: experiment says it is below about 1e-10, but the quark phase already breaks the mirror rule that would hold it at nought (memory, sure).

The count also uses gravity's strength as the ruler for the width and dark energy. Without gravity, dark energy has no effect and the width can be the ruler. Then 24 are left.

## 6. Is "26" the usual count?

It is a well-known count, but not the only one. From memory, fairly sure:
- The textbook number is 19: weightless neutrinos, color's angle in, dark energy out.
- Adding 7 for neutrinos gives 26: color's angle in, dark energy out.
- A popular list also says 26: dark energy in, color's angle out. This is the one here.

So two different lists share a total. With both in, it is 27.

## raw.py

**Same count? Yes. Right? Yes.** It gives 26 for three copies, 28 for own twins, and my numbers for n = 1 to 5. Its measured tables give back the weights and angles put in, to 4e-12 or better. Its 26 numbers are independent, and the 52 renamings move none of them. Since 52 + 26 = 78, nothing is missed.

I broke a copy on purpose:

| Break | Noticed? |
|---|---|
| Wrong sign on one renaming | Yes, by `names_move`. `count()` still says 26. |
| Up and down turned apart | Yes |
| A renaming forgotten | Yes |
| One of the 26 made to depend on others | Yes |
| Own-twin rule wrong | **No**, `check()` never tests own twins |
| "+6" changed to "+7" | **No** |
| Wrong factor in the formula for a weight | **No** |

**Checks that can't fail:**
1. "Renamings move none of the 26" is empty for 6 of the 26. The two electric and weak numbers, color, width, Higgs weight and dark energy never read the tables, so their rows are exactly 0. The real test covers 20.
2. The 6 others are typed in as "+6". Nothing tests that number.
3. `own` can never exceed 26, because only 26 rows exist. It can fall, so it is half a test. The other half is 52 + 26 = 78, which the file never states.

`check()` returns numbers, with no pass or fail. I did not look at what calls it.

**Smaller faults:**
- The fourth mixing number is blind to a sign. A phase d and 180 degrees minus d give the same 26 numbers but different mixing tables. At exactly 90 degrees `own` drops to 25, though physics still has 26. The values used (66 and 218 degrees) are safe.
- The "measured" point has dark energy set to 1.0, a stand-in, and the lightest neutrino at 0.001 eV, which nobody has measured.
- The note says color's angle "stands with the exact ones". It should say "small, not known to be exact, left out by choice".
- Heavy partners are not covered.

**How sure:** the counts, very sure. The verdict on raw.py, very sure for what I ran.
