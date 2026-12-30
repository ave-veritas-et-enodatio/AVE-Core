# The spec's lines as a meter reads them

Written by the thread "Document the key vacuum framings", 2026-12-30, 7:20 to 7:45 Pacific.

**Status: in force since 2026-12-30, 15:40Z (7:40 Pacific).** Grant picked "Yes, and add three new lines" on the card
"Make meter readings the pass marks for every kind of vacuum?" The option read: "All 91 boxes get graded again. New: three
directions, the extra pull in galaxies, more matter than antimatter. The last two start open for every kind." So the spec
has 16 lines: 14 three directions, 15 the extra pull in galaxies, 16 more matter than antimatter. The rule for grading by
them and the new marks are in `../graded-by-readings/`. The 59 readings of 16:31Z were checked at 16:56Z by another Claude
(`/mnt/project-files/independent-audit/meter-readings-and-grades-2026-12-30/CHECK.md`), and no person has read them. The 70 of
17:19Z have its corrections in. It read those at 18:06Z (10:06 Pacific), and they stand (`readers/settle/SETTLED.md` beside its report).

**Changed at 17:19Z, from 59 readings to 70** (each looked up again here; the table before is in `before-the-check/`).
- Every reading may lie three errors from its target now, its own error and the sum's together. None lies more than two away.
- Eleven readings only set a number (column `only_sets`): known physics takes its value from them, so meeting them is no test of anything.
- A slow drain of each quantum of light is covered now.
- One reading is my own pick and was asked for by nobody: `push_by_square`, how the push between two charges falls off with distance.
- What all 70 are silent about: if light, rods, clocks and atoms all shift together, no meter here moves (Grant, 6:33 Pacific:
  "Universal speed of light vs local?"). The readings that compare two different things (light against electrons, against gravity's waves,
  a clock against another kind of clock) are the ones that would show a part of it.

**Changed at 16:12Z, no value touched:** the lines `new A` and `new B` are called 15 and 16 now, and `gravity_rest_1` is
`gravity_rest_2`, because 1.6e-9 is the limit on the second of the two usual measures and not on the first.

**Changed at 16:31Z, from 56 readings to 59,** on the first seven points of the independent check (16:28Z), each looked up
again here. The table as it was stands in `lines-as-measured-56.tsv`.
- *New, `top_speeds` (line 3):* light's pace against the top speed of electrons, the same to 1.1e-19 (the Crab's cloud, by hand).
  The old line had it, and without it a kind with two top speeds would pass.
- *New, `ripple_weight` and `ripple_rate` (line 11):* the ripple of the 174 GeV weighs 125.13 +- 0.11 GeV, and it's made as often
  as known physics says, 1.023 (+0.056, -0.053). The weight is one of the 26 numbers and had no reading. The rate counts everything heavy that
  gets its weight from the bias.
- *Swapped, `one_sided`:* now 1.00084 (+0.00168, -0.00069). The number before lay 2.6 errors above the most there can be, so nothing
  could have passed it.
- *Swapped, `sun_depth`:* now -2.4 +- 3.0 in 10^9, four times sharper.
- *Said more clearly:* line 1 asks that nothing is given back, either (a vacuum that takes light and gives it back at the light's own
  temperature stays black, and then the limit is some 6 percent by the check, from the washed-out spots). The lone electron tests
  handing out and not loss. Gravity's two waves are compared as pure kinds, so a mix isn't excluded. On line 10 a score above
  2.828 would miss, too, and light over 1,203 km needs a fair sample.

**Why.** Grant, 7:03 Pacific on December 30: "Those work, now review what we are doing, step back and apply your
new framing lens". The coordinator's review on that asked for the 13 lines restated as measurements, because the
lines carry the names of known physics' parts and the word "exactly", and no meter shows either.

Where it stands for reading: tab "Datasheet and plan", section "The same lines as readings: the pass marks", right below
the spec. https://claude.ai/artifact/ETwmhtFEDzUKDuuJcZnPZR#28bb08ba-e502

## Files

- `lines-as-measured.tsv`: 70 readings on 16 lines.
- `build.py`: writes the table and tests it (every source is a link, every reading within three errors of its target,
  and it says so if one lies beyond two).
- `by_hand.py`: the sums that no page has. They are worked by hand and checked by nobody.

## Columns

- `line`, `id`, `reading`, `value`, `err_minus`, `err_plus`, `unit`
- `compare`: `within` (the target has to lie within three errors), `below` or `above` (a limit)
- `target`: what a line asks for where it asks for a number by itself (1, 2, 720 degrees). Where it's empty the
  value itself is the target.
- `between`: what stands between the meter and the number. `read` = nothing (counts, or one beat against another),
  `formula` = one textbook formula, `fit` = a whole model of known physics fitted to many readings
- `form_or_value`: does the reading test a form, or does it give a value?
- `sets_or_follows`: does known physics put the number in, or does it follow there?
- `where_it_was_read`: the range the reading holds for
- `source`, `note`

Of the 70, 24 are `read`, 31 `formula` and 15 `fit`; 53 test a form and 17 give a value, and 11 only set a number (`only_sets`).

## What it leans on

- **Borrowed from known physics:** every `formula` and every `fit`. The right answers in line 9 are Einstein's law, in
  line 12 (bursts) color's own, in line 13 (the count) the whole of known physics.
- **Assumed:** labs see the same vacuum everywhere and at every time (nothing here tests that but line 6). In line 10
  each side picks its setting freely. In line 1 a loss takes all colors alike.
- **Not covered:** waves shorter than anybody has
  reached, strains past what's in the table that Grant confirmed on December 27, and how the readings hang together.
- No reading lies more than two errors from its target in the table. `pion_flashes` lies 2.4 from the sharper sum that its note gives.
- The exact ratios of nature are left to the sweep (`/mnt/project-files/calibrate-or-calculate/`), which makes them a
  unit test of its own.

## Energy

A list moves none. The oldest light holds 4.2e-14 J in each cubic meter today, and at most some 1.3e-17 J of that can
be missing (line 1). If the vacuum took it, it holds it as heat.
