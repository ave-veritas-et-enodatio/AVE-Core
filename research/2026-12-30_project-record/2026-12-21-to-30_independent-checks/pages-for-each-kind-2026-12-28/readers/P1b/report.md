# P1 (run b): how many numbers does each kind need?

## Answers in brief

**1 and 2. The counts.** "Matched" is my main count: like numbers bundled and undone sums counted, as the voxel list seems to do it.

| Kind (version taken) | characterize | owed | **matched total** | lowest | highest |
|---|---|---|---|---|---|
| Smooth (asymptotically safe standard model, 2022) | 26 + 1 | 1 | **28** | 26 | 31 |
| Strings (heterotic, Dec 2026) | 26 + 2 | 2 | **30** | 27 | 48 |
| Rows (Hamiltonian lattice, halves on two faces of a slab, 2026) | 26 + 2 | 5 | **33** | 28 | 79 |
| Readings (spin foams, EPRL type) | 26 + 1 | 3 | **30** | 28 | 34 |
| Flashes (causal sets with everpresent Λ) | 26 + 3 | 3 | **32** | 28 | 36 |
| Links first | – | – | **not countable** | (27, formal) | (no end) |
| Voxels (given to me, not checked) | 26 + 1 | 9 | **36** | 28 | 82 |

- For smooth without asymptotic safety, and for readings and flashes with every open rule counted apart, the honest highest is "an endless list".
- **Nobody's 26 shrinks today.** Rows replace nearly all of them one for one, strings replace all of them by field values, flashes replace dark energy's level one for one. None is calculated in a version I would defend.

**3. Strings.** "No number of their own" is fair. "All 26 are settings, so they don't count" is not fair: with that reading 174 GeV, itself the level of a field, would drop off everybody's list. If somebody found the shape with all its settings held fixed by whole numbers, the count would be **1** by the yardstick's own rule. That one entry could hide 500 digits or more, while the 26 as measured hold only about 79.

**4. Fairness.** No, not as a ranking. The matched totals differ by 8 (28 to 36). One bundling choice alone (one entry for "all speeds equal", or 47) moves rows by 46. **Counted only as deeply as rows, the voxels come to 31** (28 to 33 defensible), next to 33 for rows. So the voxels' 36 mostly measures how closely somebody looked.

## What the count rests on

- **"Extract"**: WebFetch answered my question from the page, usually from its first 100,000 characters. I read no paper as a whole.
- **"Memory"**: not looked up today.
- **"Own"**: `calc.py` in this folder, or an argument of mine.
- 10 pages were opened. The next four were refused because the fetch budget shared by all agents was used up. I did not try again.

**Three choices of mine**
1. A *setting* (question 1) is something that can differ from place to place or run to run within reach. A field level that is the same everywhere and that nobody can turn is a number to be read, so it counts. The 26 already treat 174 GeV that way.
2. An undone sum counts as owed, because the voxel list has two of them.
3. "Matched" gives one entry per type of knob. "Highest" gives one per number.

## 1. Entry by entry

### Smooth: 28 (26 to 31)

| Entry | Verdict | Why | Rests on |
|---|---|---|---|
| The 26 | characterize | All stay. "the matter part of the asymptotically safe Standard Model has the same number of relevant parameters as the Standard Model" | extract, [2207.09817](https://arxiv.org/abs/2207.09817) |
| Gravity's strength | unit | | yardstick |
| Strength of the curvature-squared term | **characterize** | "the dimension of the critical surface for pure gravity is three": gravity's strength, dark energy, and one more. It would show as a change of gravity at very short range. Today there is only a loose limit | extract, [2004.04126](https://ar5iv.labs.arxiv.org/html/2004.04126); the reading: memory |
| Does the fixed point survive with ordinary time and all terms kept? | **owed** (undone sum) | The results come from cut-down sets of terms | own judgement, memory |
| *Highest only:* second curvature-squared term; the Higgs' direct coupling to curvature; no runaway or negative-norm waves | 2 characterize, 1 owed | Other cut-downs leave them free | memory |

- **Lowest, 26:** the extra term isn't needed for known physics and the undone sum isn't counted.
- 25 would need the Higgs' weight to be calculated. A 2009 paper did that near 126 GeV (memory). The 2022 paper I opened keeps the full number, and says the Higgs' potential "has two relevant directions". So I don't defend 25.
- **Without asymptotic safety** gravity needs a new number at every order: endless on paper, though only the first two or three could ever show (memory, standard).

### Strings: 30 (27 to 48; 1 by the letter of question 1)

Version: Chervonyi and Ruehle, [2612.12480](https://arxiv.org/pdf/2612.12480) (extract).

| Entry | Verdict | Why |
|---|---|---|
| The strings' tension | unit | It takes the place of gravity's strength (memory) |
| The 26 | characterize | Each becomes a function of field values. Those values are the same everywhere we can look and are read off, not predicted. In this paper: "we fit 13 observables" |
| String length against gravity's length | **characterize** | Like a voxel's size: heavier copies of particles would show. In the simplest heterotic models it is calculated from the couplings (memory), so it drops out of the lowest count |
| Where the partner particles sit | **characterize** | The paper assumes 3 TeV. Today there are only limits |
| Which shape (with its bundles and fluxes) | **owed** | Open choice, one entry by the rule |
| What holds the field values still, with dark energy above zero | **owed** | The authors "selected scalar VEVs"; holding them is listed as a next step |

- **Lowest, 27:** the 26 plus "which shape".
- **Highest, 48,** this paper as printed. It varies about 29 real numbers to fit 13 measured ones. So 16 combinations stay unread: 26 + 16 = 42. Then add the overall size of the shape, a small singlet field value, the partner scale, prefactors stood in for by random numbers, which shape, and what holds it.
- So today's best-worked shape needs more numbers than it gives back.

### Rows: 33 (28 to 79)

Version: lattice with running time, an electron's halves on two faces of a slab. Main source: Grabowska, [2611.13886](https://arxiv.org/pdf/2611.13886) (extract).

| Entry | Verdict | Why |
|---|---|---|
| The 26 | characterize | Replaced one for one by bare values on the crystal, each tuned until the measured one comes out (memory, standard) |
| Spacing | **characterize** | Like a voxel's size: light's speed would depend on direction and color |
| Each field's own top speed | **characterize**, one entry matched, 47 at most | With running time, a crystal's rules don't tie the speeds of different fields together. For light alone the paper notes that the electric and magnetic terms are independent and that their ratio sets light's speed (paraphrase) |
| Which crystal, which action | **owed** | Open choice |
| Strength of the term that removes the extra copies (Wilson term, slab mass) | **owed** | No reading: at long range it drops out |
| Thickness of the slab | **owed** | Same entry as the voxels' "halves apart" |
| Does it still work with live fields and ever finer spacing? | **owed** (undone sum) | "requires dynamical gauge fields and a continuum extrapolation, which this Letter does not attempt" |
| How gravity lives on a fixed crystal | **owed** | I know of no worked version. I did not search for one |

- **Why 47.** Coleman and Glashow counted how many separate speed numbers the standard model allows once one rest frame is preferred: "4+45-3=46" (extract, [hep-ph/9812418](https://ar5iv.labs.arxiv.org/html/hep-ph/9812418)). Gravity's waves add one. Each is measured to equal light's, so each passes question 4. Highest = 26 + 1 + 47 + 5 = 79. Neutrinos with a right half add up to 9 more.
- **They don't heal by themselves (own, rough).** From the shortest length down to 1 GeV, running shrinks a speed difference to 66 to 90 percent for electric charge and to about 40 percent for color. The need is 1 part in 10¹⁹ for light and electrons. So each speed has to be put in to about that many digits.
- **Slab thickness (own).** If the spacing sits near gravity's shortest length and the leftover falls by e per layer, it drops below the electron's weight at 50 to 52 layers, and below 0.05 eV at 66 to 68. The voxels' "45 or more" is the same kind of number.
- **Lowest, 28:** the 26, spacing, and which crystal. That needs time to run in steps equal to the spacing, so that the crystal's own symmetry ties the speeds (memory), an endless slab taken as a rule, and gravity left out.
- Another 2026 construction by Thorngren, Preskill and Fidkowski ([2601.04304](https://www.arxiv.org/abs/2601.04304)) was found but **not opened**. It could move the owed entries by one or two.

### Readings: 30 (28 to 34)

My sources are weakest here. The review I opened ([2310.20147](https://ar5iv.labs.arxiv.org/html/2310.20147)) was cut off before the EPRL part. Apart from one quote, this table is **memory**.

| Entry | Verdict | Why |
|---|---|---|
| The 26 | characterize | Matter is put in by hand. Dark energy's level can become a whole number in the rules, one for one |
| The Immirzi number γ | **characterize** | Sets the size of the steps. In principle it shows in the bounce at the start of the universe. The usual 0.24 to 0.27 is fitted to the black hole formula, which nobody has measured |
| Which foam or which constraint | **owed** | The review says of the constraint: "More than one such proposal exists" (extract). Perez 2005 describes a whole family (found, not opened) |
| Weight of a face | **owed** | Open exponent in the sum; large-scale behavior depends on it (Bahr and Steinhaus, found, not opened) |
| Taking the grid away (refine or add up) | **owed** (undone sum) | |
| *Highest only:* an electron's extra coupling to twist; edge weights; halves apart; one speed for light and matter | 1 characterize, 3 owed | |

- **Lowest, 28:** the 26, γ and which foam.
- With every ambiguity counted apart the list has no end.

### Flashes: 32 (28 to 36)

| Entry | Verdict | Why | Rests on |
|---|---|---|---|
| 25 of the 26 | characterize | Put in by hand | memory |
| Dark energy's level | **replaced one for one** | Its rough size comes free: 1/√(number of events) gives 1.4 × 10⁻¹²² against a measured 2.8 × 10⁻¹²². The working model then needs a strength α = 0.0085 ± 0.0017 | own; extract, [2307.13743](https://arxiv.org/pdf/2307.13743) |
| Events per volume | **characterize** | "The most obvious choice for V_c is the Planck volume, but we will not require it at this stage" | extract, [1903.11544](https://ar5iv.arxiv.org/html/1903.11544) |
| How far the wave rule reaches around an event | **characterize** | Without it the action fluctuates too much. It would show at short range | memory |
| How strongly particles get jostled ("swerves") | **characterize** | Would show as heating; only limits so far | effect named in 1903.11544; the number: memory |
| Growth law | **owed** | "CST still lacks a satisfactory quantum dynamics built from first principles" | extract, same |
| How an electron lives on it | **owed** | Attempts exist (1305.0443, 2604.24812: found, not opened) | memory |
| How light, weak force and color live on it | **owed** | A random throw has no regular neighbors to hang them on | memory |

- **The dark energy swap isn't shown to work.** Only 16 of 90,000 random histories beat the standard model of cosmology on supernovae, and the fits to the oldest light give growth rates of 40 to 51, which the authors call "unrealistically small". Picking the history is a setting by question 1, but it carries about 12 bits.
- **Lowest, 28:** the 26, the density, the growth law.
- **Highest, 36:** two more jostling numbers for light, halves apart, and what makes the throw look like smooth space. The classical growth law has an endless list of its own (memory).

## 2. Links first

**It can't be counted today.**
- Questions 2 to 4 need a working model in which a number can be changed. For our world there is none that I know of. I made one search on this and read titles only (about 90 percent sure).
- **Where it can be counted, it is cheapest, but it isn't our world.** The best-worked case (N = 4 Yang–Mills against a five-dimensional space with five more directions) has two numbers and an angle (memory). It has the wrong sign of dark energy and none of our matter.
- **One of the 26 has a natural place.** Dark energy's level and the count of states behind our horizon are the same information: 10^122.5 (own, standard formula). That is a swap, not a calculation.
- **In the barest version** the data are "the spectrum of the Hamiltonian" plus "the components of some particular vector in Hilbert space" (extract, [1801.08132](https://arxiv.org/pdf/1801.08132)). Taken literally, that is a list with about e^(10^122) entries.
- The formal floor is 26 + "which rule for the links" = 27. It would be wrong to print that as a score. It is low because nothing has been worked out.

## 3. Strings

**Is "no number of their own" fair?** Yes, for the theory: one tension, which sets a unit (memory, textbook).

**Are all 26 settings?** They are field values, but not settings as the yardstick uses the word ("a field, a speed, where we run it"). We can't turn them, and they're the same as far as we can see. If strings may take them off, smooth may take off 174 GeV, and with it the electron's weight and most others. Use one rule for all: keep them on, or take them off for every kind that can call them field levels.

**If the shape were found:**

| Case | Count |
|---|---|
| Shape found, all field values held by whole numbers, 26 calculated | **1** (which shape), all owed |
| Shape found, k field values still loose | 1 + k; once k reaches 26 nothing is gained |
| Today | 30 |

**One entry or many?**
- **Whole-number choices** (topology, fluxes, bundles) are one open choice: **one entry**. This is the same treatment as "which net".
- **Field values that the fluxes hold** follow by formula: **none**.
- **Loose field values** are continuous numbers: **one entry each**. This is where today's models sit.
- **Always print the size of the choice next to the "1".** The 26 as measured hold about 79 digits (own, precisions from memory), or about 235 if the smallness of 174 GeV and of dark energy must be hit by chance. Picking one of 10⁵⁰⁰ shapes takes 500 digits. A single geometry alone is estimated to give 10^272,000 choices, with 1,819,942 places for flux (extract, [1511.03209](https://arxiv.org/pdf/1511.03209)).
- If the choices were spread evenly, very many would match all 26, and knowing the 26 would not fix the shape. It would be a gain only with a rule that picks the shape. The even spread is my assumption.

## 4. Is the comparison fair?

**No, not as a ranking.** What moves a number without having to do with the kind:

1. **Depth.** Owed entries are found by looking. The least worked-out kind scores best (links first: 27).
2. **Bundling.** "Which net" is one entry, "equal speeds" is 1 or 47. The voxel list has the electron's pace, but nothing for the muon, the quarks, the gluons or gravity's waves.
3. **Undone sums.** They aren't numbers. Leave them out and the totals are: smooth 27, strings 29, rows 32, readings 29, flashes 32, voxels 34. (For strings I count "what holds the values" as an undone sum.)
4. **Rules are free.** Smooth gets three families, the charges and one top speed as rules, at no cost. Strings try to derive the first two and pay for it in choices. One part of this *is* about the kind: smooth's symmetry really does save it about 47 numbers that any kind with a rest frame has to explain.
5. **Failing costs no more than a small gap.** "Nobody knows how an electron lives here" is one entry, and so is "how stiff is a wall".
6. **Settings.** See question 3: the same yardstick gives strings 1 or 30.
7. **Digits.** A number needed to one digit counts like one needed to 19.
8. **The 26 themselves leave something out.** Color's angle passes question 4 (a neutron's electric lopsidedness would move) and is missing. Two more angles come in if neutrinos are their own antiparticles. This hits all kinds alike, except that the slab version of rows says its boundary theory "has no vacuum angle".

**The voxels, only as deep as rows** (my reading of the one-line entries; I haven't seen the voxel sheet):

| Voxel entry | In a rows count | Keep? |
|---|---|---|
| Size | spacing | yes |
| Which net | which crystal, which action | yes |
| Electron's step next to making a pair | Wilson term | yes |
| Halves apart | slab thickness | yes |
| Moving voxel hands light on; electron's pace on moving voxels | one entry, "speeds" | merged into one |
| Stiffness of a wall | bare coupling, already inside 1/137 | no |
| Change at a corner; full turn at a corner | hidden in "which action" | no |
| W and Higgs in the charge limit | nobody lists it for rows | no |

That gives 26 + 5 = **31**.
- **Lowest, 28:** size and net only, like the lowest count for rows.
- **Highest, 33:** if the voxels also owe rows' two other entries (does it survive live fields, and how gravity lives on it). The voxel list has neither. Either both are solved there, or they were overlooked. I can't tell which.
- **The other way round:** the voxels with every field's speed counted apart would be 36 + 46 = **82**, next to 79 for rows.

**What would be fairer:** don't print one score. Print four things side by side: how many of the 26 are calculated (0 for every kind, as far as I can defend), new numbers with a reading, owed entries, and how many of the 13 demands have been shown at all. A low "owed" means something only next to a high "shown".

## What I did NOT do

- Did not open: Perez on ambiguities (gr-qc/0509118), the 2026 chiral lattice paper 2601.04304, and the causal set papers 2607.08488 and 2604.24812. The shared fetch budget ran out after my tenth page, and I did not try to get around it.
- Did not read any paper as a whole. Quotes come through the fetch tool's extract, which keeps them short. I did not check them against the PDFs.
- Did not search for gravity on a fixed crystal, or for the limits on swerves, on the curvature-squared term, or on the wave rule's reach.
- Did not check the voxels' 36, and did not open the voxel sheet.
- One search for an earlier count of this kind across approaches (titles only) showed none. That doesn't prove there is none.

**How sure**

| Claim | Sure |
|---|---|
| Comparison isn't fair as a ranking | 95% |
| Speeds: 46 for the standard model | 95% |
| Links first can't be counted for our world | 90% |
| Strings: keep the 26 on the list | 85% (a matter of using one rule for all) |
| Smooth and strings within 2 of my matched count | 75% |
| Voxels at 31 with rows' depth, within 2 | 70% |
| Rows, readings, flashes within 2 of my matched count | 60% |
