# The project's record, December 21 to 30, 2026: index

Date: 2026-12-30. Branch `analysis/voxel-pitch-kill-tests`. Kind: a record, not a result. Written by Claude. No claim about the medium is made in this file that isn't in the notes it points to.

**What this is.** The project's working record that wasn't on this branch yet: result notes, sheets of questions fixed beforehand, scripts, their printouts, pictures, the independent checks, and the project's own memory notes. It's here so that it lasts. What was on the branch before stops at about 04:48Z on December 28 and has its own index, [`../2026-12-23_spherical-voxel-working-scripts/INDEX.md`](../2026-12-23_spherical-voxel-working-scripts/INDEX.md). What was missed there from December 21 to 27 is here as well.

**On whose word.** Grant, typed 2026-12-30 21:20Z: "For your project context, anything you should use the hit branch for? I’m ok with you keeping notes there" ("hit" read as "git"). What goes in and how it's sorted is Claude's choice.

**What it leaves alone.** These are new files only. No file that was here has been changed. Nothing was run again for this copy, no engine, no simulation. No pull request, no merge, nothing on `main`.

**As of.** The files as they stood at 22:24Z on December 30, the memory notes at 22:26Z. Work went on after that, so the project may hold something newer.

Contents: [1 How to read it](#1-how-to-read-it) · [2 Where the project stood](#2-where-the-project-stood) · [3 The items at a glance](#3-the-items-at-a-glance) · [4 Item by item](#4-item-by-item) · [5 The independent checks](#5-the-independent-checks) · [6 The memory notes](#6-the-memory-notes) · [7 Changed in copying](#7-changed-in-copying) · [8 Left out](#8-left-out-and-where-it-is) · [9 What would need a change to an existing file](#9-what-would-need-a-change-to-an-existing-file) · [10 The repository's own checks](#10-the-repositorys-own-checks) · [11 Pages](#11-pages)

## 1. How to read it

- **"Checked" always means: worked again by another Claude,** often by several, mostly before they saw the answer. **No person has checked anything in this folder.** *Settled* means that the author took the check's points over and that they were read once more. *Shared* means that the check is written and the changes made since haven't been read again.
- **Rungs.** *Consistency*: the unit tests pass and nothing clashes with what is measured. *Compression*: a measured number comes out by itself (still consistency, but it could have failed). *Prediction*: a digit or an effect that nobody has measured, in a declared regime in which every unit test passes. The three are never mixed. **Everything in this folder is consistency at most. Nothing has reached compression or prediction.**
- **Tries.** The project gives itself five tries at turning one of the 27 open numbers of its voxel model into a calculated one. Two are spent, both on December 28, and both failed: when a foam of voxels settles, and a voxel's size from gravity's strength. Their notes were on the branch already (`research/2026-12-28_...`), their checks are in section 5. Nothing listed in section 4 spent a try.
- **Energy.** Each result states what goes in, what is stored, what comes out, and who pays for a gap. "Light's noise" is the half quantum that every wave of light keeps at rest. Nobody has shown who pays for it in a universe like ours, on any kind of vacuum. It's the project's oldest open bill.
- **Later overrules earlier.** A check overrules the text it checked. The short note in [`2026-12-30_memory-notes/`](2026-12-30_memory-notes/) is the newest word on each item. Older versions were kept beside the newer ones on purpose (`before-check/`, `older/`, `history/`).
- **Times** that end in Z are UTC. "Pacific" is eight hours behind.
- **Paths inside the files** are those of the project's shared folder and of its memory. They mean:

| In the files | Here |
|---|---|
| `/mnt/project-files/<name>/...` | the folder `<date>_<name>/` beside this file (`confinement-lean-build` is `2026-12-30_confinement-lean/build-notes/`) |
| `/mnt/project-files/independent-audit/...` | [`2026-12-21-to-30_independent-checks/`](2026-12-21-to-30_independent-checks/) |
| `/mnt/project-files/proof-reviews/geometric-langlands/` | [`2026-12-30_geometric-langlands/`](2026-12-30_geometric-langlands/) |
| `/mnt/project-files/<name>/...` with a name from before December 28, such as `corners` or `contact-pattern` | `../2026-12-23_spherical-voxel-working-scripts/<name>/` (a few names there are shorter). What was missed there is in [`2026-12-22-to-27_left-over-items/`](2026-12-22-to-27_left-over-items/) |
| `/some-name.md` with nothing in front | [`2026-12-30_memory-notes/`](2026-12-30_memory-notes/)`some-name.md`, if it's newer than the branch. The older ones stay in the project's memory |
| Q1868, section 9CW, framing 93 | lines, sections of the living document and of the framings page. The living document is `../2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md` |

## 2. Where the project stood

From the notes, as of December 30. The notes named beside the lines have the details.

- **The goal since December 28** (Grant, card tap 04:00Z): map which kinds of hardware could run the physics we know, before defending one kind. It replaces "show that voxels do it" as the lead. [`hardware-design-space.md`](2026-12-30_memory-notes/hardware-design-space.md)
- **Seven kinds are left, and they aren't ranked:** smooth space, space made of links, strings, neat rows, parts that last and flow (our voxels are one design of it), readings alone, and flashes. Out are parts just like water molecules, and light as the parts' own shifting, each under conditions that the same note names.
- **The pass marks are meter readings since December 30** (Grant, card tap 15:40Z): 16 lines, 70 readings. Met so far: smooth space 68, our voxels 46, rows 41, strings 31, bare links 19, readings alone 7, flashes 4. An open reading is no miss, and the counts are no order. [`lines-as-measured.md`](2026-12-30_memory-notes/lines-as-measured.md)
- **Nobody has shown one of known physics' 26 numbers to come out,** on any kind. That isn't "it can't be": most boxes are gaps in the project's own work. [`calibrate-or-calculate-sweep.md`](2026-12-30_memory-notes/calibrate-or-calculate-sweep.md)
- **Open bills in the energy books:** light's noise on every kind, what new parts cost as space grows, the jolts on flashes, and what holds the 174 GeV level. [`pages-for-each-kind.md`](2026-12-30_memory-notes/pages-for-each-kind.md)
- **Not checked, or not settled, when this was copied:** step 6 of the electrical map (its check was under way), the electron and light's noise with time as a fourth like direction (one point is open again), the reviews of the geometric Langlands and the sphere packing proofs, and the counts on 16 lines in the razor table and in "local or bulk".

## 3. The items at a glance

The last column says when another Claude's check was settled or shared, in the sense of [section 1](#1-how-to-read-it). The rung is consistency in every row, so it isn't repeated. Links lead to the file to read first.

| Item | Date | Asked by | Checked, by Claudes only |
|---|---|---|---|
| **Hardware map, steps 1 to 9** ([guide](2026-12-25-to-30_key-framings/hardware-map/README.md)): seven kinds of vacuum against the lines of the spec | Dec 28 | Grant, card tap Dec 28 04:00Z. Steps 6 to 8 are Claudes' picks | Yes, each step settled the same day |
| [Meter readings as pass marks](2026-12-25-to-30_key-framings/hardware-map/graded-by-readings/result.md): 16 lines, 70 readings, 490 marks | Dec 30 | Grant, card tap 15:40Z | Settled Dec 30 18:07Z |
| [Local or bulk, told or grown](2026-12-25-to-30_key-framings/hardware-map/local-bulk/result.md) (step 15) | Dec 30 | Grant, typed 01:45Z and 13:10Z | Settled 15:45Z on 13 lines. The places on 16 lines: read by nobody |
| [Occam's razor as one table](2026-12-25-to-30_key-framings/hardware-map/razor/result.md) | Dec 29, 30 | Grant, typed Dec 29 17:34Z | Settled Dec 29 18:00Z on 13 lines. The count on 16 lines: read by nobody |
| [Second workings behind the framings page](#small-second-workings) (65 folders, 61 loose files) | Dec 25 to 30 | Claude's own | No, they are second workings themselves |
| [The walk of December 30](2026-12-25-to-30_key-framings/walks/2026-12-30/WALK_page-only.md), page only | Dec 30 | Grant, typed 15:46Z | In part, the page says where |
| [Proof methods, and what rests on what](2026-12-28_proof-methods/README.md) | Dec 28 | Grant, typed 01:30Z | The clean-up of the rules settled Dec 28 04:21Z, with 24 of the map's results. Leads and the rest: no |
| [Space made of links, up close](2026-12-29_links-up-close/result.md) (step 10) | Dec 29 | Grant, typed 00:12Z | Settled Dec 29 01:52Z |
| [What the old work says about each kind](2026-12-29_existing-work-by-hardware-kind/result.md) (step 11) | Dec 29 | Grant, typed 05:10Z | Settled Dec 29 08:05Z |
| [Neat rows with leaning links](2026-12-29_leaning-rows/result.md) (step 12) | Dec 29 | Grant, card tap 14:49Z | Settled Dec 29 19:24Z |
| [Can rows keep momentum exactly?](2026-12-29_leaning-rows/momentum/result.md) (step 13) | Dec 29 | Grant, typed 17:33Z | Settled Dec 29 19:24Z |
| [Metamaterials against the 13 lines](2026-12-29_metamaterials/result.md) (step 14) | Dec 29 | Grant, typed 17:33Z | Settled Dec 29 20:16Z |
| [Calibrate or calculate, every kind of vacuum](2026-12-30_calibrate-or-calculate/result.md), version 8 | Dec 30 | Grant, typed 13:13Z and 13:15Z | Versions 5 to 7 settled 20:05Z. Version 8's new part, strain or flow, settled 22:12Z: it holds with conditions |
| **Electrical map of known physics** ([template](2026-12-30_ee-map/template/README.md)), step 1: the stable particles | Dec 30 | Grant, typed 14:42Z to 15:44Z, plan by card tap 15:38Z | Settled 18:26Z, the page on weight 17:00Z. Template 0.2 settled 16:26Z, 0.3 not read by anybody else |
| Step 2: [what the unstable ones fall into](2026-12-30_ee-map/step2/frozen-list.md) | Dec 30 | Grant, typed 14:55Z | Settled 18:57Z |
| Step 3: [fewer settings](2026-12-30_ee-map/step3/frozen-list.md) | Dec 30 | Grant, card tap 18:03Z | Settled 19:27Z |
| Step 4: [what makes a weight](2026-12-30_ee-map/step4/frozen-list.md) | Dec 30 | Grant, card tap 19:31Z | Settled 20:54Z |
| Step 5: [the leptons as one board](2026-12-30_ee-map/step5/frozen-list.md) | Dec 30 | Grant's plan, 15:38Z | Settled 22:01Z |
| Step 6: [one number nobody has measured](2026-12-30_ee-map/step6/page-as-drafted.md) | Dec 30 | Grant's plan, 15:38Z | **Not yet,** the check was under way. Aimed at a prediction, not reached |
| [SPICE circuits for particles](2026-12-30_spice/ltspice-particles/README.txt), version 6 | Dec 30 | Grant, typed 14:48Z and 14:51Z | Settled 20:33Z (as version 5) |
| [SPICE circuits for each kind of material](2026-12-30_spice/ltspice-materials/README.txt), version 6 | Dec 30 | Grant, typed 14:48Z, the sink 19:33Z | Settled 20:33Z (as version 3), the sink's sheets M9 and M9b 22:10Z. Version 6 only corrects words |
| [Color confinement, one box decides](2026-12-30_confinement-lean/README.md), Lean 4 | Dec 30 | Grant, typed 15:11Z and 15:12Z | Settled 18:53Z, later files read by 20:17Z. Three late theorems: read by nobody |
| [One shape that never repeats](2026-12-30_one-tile-order/result.md), and time as a fourth like direction | Dec 30 | Grant, typed 15:08Z and 15:11Z | Settled 18:12Z, new parts read 19:44Z. The electron, the fold and light's noise: shared 21:53Z, one point open again since 22:20Z. The author's sum on folds in space: read by nobody |
| [Gas from particles](2026-12-30_gas-proof/result.md) | Dec 30 | Grant, typed 15:11Z | Settled 17:55Z. `two_waves.md`: read by nobody |
| [Sphere packing proofs](2026-12-30_sphere-packing/result.md) | Dec 30 | Grant, typed 15:08Z and 15:11Z | No. Only the 2 to 1 on Kelvin's foam was confirmed, by another Claude's own program |
| [Geometric Langlands proof](2026-12-30_geometric-langlands/README.md) | Dec 30 | Grant, typed 15:11Z | **No** |
| [Bullet Cluster, AVE-Core's simulation and LaTeX](2026-12-30_bullet-cluster-review/README.md) | Dec 30 | Grant, typed 14:33Z and 14:35Z | Settled 16:35Z. The James Webb strengths, the heaviest stars and who pays for a strain: read by nobody |
| [Left-over items of December 22 to 27](#left-over-items-of-december-22-to-27) (28 small folders) | Dec 22 to 27 | see there | Mostly no |
| [The independent checks](#5-the-independent-checks) (101 folders) | Dec 21 to 30 | Grant, "ok start it", Dec 23 | They are the checks. Nobody checked the checkers but other Claudes |
| [Memory notes](#6-the-memory-notes) (88) and the [memory index's full text](2026-12-30_memory-index-full-text_history.md) | up to Dec 30 | the coordinator (Claude), for this record | Each note says for itself |

## 4. Item by item

Each item: what it is, what came out, its energy line, and what it rests on (borrowed from known physics, or put in by hand). The full lists are in the files. "Memory note" is the short and newest statement.

### The hardware map (December 28 to 30)

Folder [`2026-12-25-to-30_key-framings/`](2026-12-25-to-30_key-framings/), 666 files. The map itself is in [`hardware-map/`](2026-12-25-to-30_key-framings/hardware-map/). Today's marks: [`cells.tsv`](2026-12-25-to-30_key-framings/hardware-map/cells.tsv). Memory note: [`hardware-design-space.md`](2026-12-30_memory-notes/hardware-design-space.md).

| Step | Question and folder | Came out | Energy |
|---|---|---|---|
| 1 | Seven kinds of hardware against the 13 lines: [`first-pass.md`](2026-12-25-to-30_key-framings/hardware-map/first-pass.md) (history since the marks go by readings) | Smooth space, known physics itself, runs 12 of 13 and explains almost nothing: 11 are put in, one comes out. Of the kinds with parts neat rows ran 7, our voxels 4. No kind explains line 6, the vacuum's level. Parts just like water molecules are out | a map moves none |
| 2 | Can hardware made of parts hold left halves alone? [`left-halves/`](2026-12-25-to-30_key-framings/left-halves/) | Perhaps. No proof forbids it, and nobody has shown it for a vacuum like ours | nothing in or out at rest. Nobody names what sets the filled levels so evenly |
| 3 | Can an electron live on hardware that only flashes? [`electron-on-flashes/`](2026-12-25-to-30_key-framings/electron-on-flashes/) | Not on single flashes, perhaps on the steps between them | random jolts put energy in, and nobody pays |
| 4 | The check of the first steps | see [section 5](#5-the-independent-checks) | none |
| 5 | Which sign is closest to being measured? [`closest-sign/`](2026-12-25-to-30_key-framings/closest-sign/) | Whether dark energy's level drifts. The next reading (DESI, due in 2027) won't settle it alone | in a cubic meter of today's room since redshift 0.5: 1.6e-10 J there, 3.7e-10 J in from the pull, 5.25e-10 J now, no gap |
| 6 | Can gravity nearly come out of parts? [`gravity-from-parts/`](2026-12-25-to-30_key-framings/gravity-from-parts/) | Not forbidden, and nobody was found who has it | no gap. Springs would flicker, and nobody pays |
| 7 | How far does a real quantum liquid get? [`quantum-liquid/`](2026-12-25-to-30_key-framings/quantum-liquid/) | Helium-3 is no vacuum of ours, but a real case of parts whose waves behave a little like known physics | in 0, out 0. The pull of the atoms outweighs their motion by 5.6e5 J a cubic meter |
| 8 | What keeps space laid out in three directions? [`three-directions/`](2026-12-25-to-30_key-framings/three-directions/) | Nobody gets three directions for free. Our voxels hold for a while in small nets, not for good | light's noise goes by corners, some 600,000 J each at 1e-31 m. Nobody has shown what outweighs it |
| 9 | A page for each of the other six kinds: [`pages-for-each-kind/`](2026-12-25-to-30_key-framings/pages-for-each-kind/) | No kind was found that turned one of the 26 numbers into a calculated one. No ranking | the books close only in universes unlike ours |
| 10 to 14 | Links, the old work, leaning rows, momentum, metamaterials | own items below. What the map took over: `hardware-map/old-work/`, `moving-hole/`, `metamaterials/` | see there |
| 15 | Local or bulk, told or grown: [`hardware-map/local-bulk/`](2026-12-25-to-30_key-framings/hardware-map/local-bulk/) | Four lines don't come exactly out of plain parts that last, however many: no preferred frame, gravity, linked electrons, left halves. Six can grow in bulk, but the parts are told something for each | a sort moves none. A leak in the parts may be 5e-58 a part at most (1e-31 m wide) |
| beside | Meter readings as pass marks: [`measured/`](2026-12-25-to-30_key-framings/hardware-map/measured/), [`graded-by-readings/`](2026-12-25-to-30_key-framings/hardware-map/graded-by-readings/) | 36 of 98 marks moved, 32 of them down. Three misses, each of one version of a kind. Our voxels need 196 digits of trimming by hand, smooth space 55 | a mark moves none |
| beside | Occam's razor: [`razor/`](2026-12-25-to-30_key-framings/hardware-map/razor/) | Kinds without parts take 46 to 49 entries, kinds with parts 52 to 58. No ranking inside either group | a count moves none |

*Rests on:* the 26 numbers, the 16 lines and the readings are known physics' own, so known physics has a head start. Each miss, trim and "no" names what it leans on in [`RULE.md`](2026-12-25-to-30_key-framings/hardware-map/graded-by-readings/RULE.md) and `cells.tsv`. A blind reader agreed on 290 of 340 marks, so about one in seven would differ in other hands. The size 1e-31 m for a part is a limit the project quotes, not a measurement.

#### Small second workings

In the same folder: 65 folders and 61 loose files, most of them of December 25 to 28. Each works a number again that a note or the framings page quotes. They have no rung of their own, that belongs to the sentence they stand behind. Nobody else checked them unless section 5 names them. [`first-tab/before-the-cut-2026-12-28.md`](2026-12-25-to-30_key-framings/first-tab/before-the-cut-2026-12-28.md) is the first tab of the framings page before it was shortened, and is history.

| Folder | Date | What it works again |
|---|---|---|
| [`after-the-checks/`](2026-12-25-to-30_key-framings/after-the-checks/) | Dec 27 | After the checks of December 27 (sections 9MC, 9MB, 9MH) and the small part at a corner (9MI) |
| [`black-hole-edge/`](2026-12-25-to-30_key-framings/black-hole-edge/) | Dec 25 | Echoes at a black hole's edge from smooth lines and from rows, two sums |
| [`boundary-flow/`](2026-12-25-to-30_key-framings/boundary-flow/) | Dec 27 | Could energy crossing a boundary pay for new voxels? Two checks for framing 90 |
| [`charge-limit/`](2026-12-25-to-30_key-framings/charge-limit/) | Dec 27 | How much charge a voxel or a patch can take (test 8 of the plan) |
| [`checks-1300/`](2026-12-25-to-30_key-framings/checks-1300/) | Dec 27 | The two checks of 13:00 on December 27 |
| [`corner-dials/`](2026-12-25-to-30_key-framings/corner-dials/) | Dec 27 | Two dials on one shaft: the corner's half unit |
| [`corners/`](2026-12-25-to-30_key-framings/corners/) | Dec 26 | The simple numbers of an electron at the corners of a foam (question 155, section 9CW) |
| [`could-be-measured/`](2026-12-25-to-30_key-framings/could-be-measured/) | Dec 28 to 30 | What could still be measured: the sums and the sources |
| [`crab-limit/`](2026-12-25-to-30_key-framings/crab-limit/) | Dec 27 | How wide a voxel may be, by the Crab's fastest electrons (test 11 of the plan) |
| [`crooked-corners/`](2026-12-25-to-30_key-framings/crooked-corners/) | Dec 27 | Grant's flip rule at a crooked corner |
| [`dark-energy-drift/`](2026-12-25-to-30_key-framings/dark-energy-drift/) | Dec 27 | Own check of test 13: does dark energy's level drift? |
| [`double-end/`](2026-12-25-to-30_key-framings/double-end/) | Dec 26 | Two line ends side by side: can they be light? Worked again |
| [`end-of-a-row/`](2026-12-25-to-30_key-framings/end-of-a-row/) | Dec 26 | The end of a row on neat foam: which contact leaves one light electron? |
| [`even-voxel/`](2026-12-25-to-30_key-framings/even-voxel/) | Dec 26 | A voxel, or a corner of the foam, that only counts half units in twos (question 259g, section 9PP) |
| [`evening-walk/`](2026-12-25-to-30_key-framings/evening-walk/) | Dec 27 | The evening walk of December 26, 2026: its simple numbers worked again |
| [`every-step-swaps/`](2026-12-25-to-30_key-framings/every-step-swaps/) | Dec 26 | A line whose every step swaps its two wires: what the first look hangs on |
| [`footprints/`](2026-12-25-to-30_key-framings/footprints/) | Dec 26 | The simple numbers of the footprint |
| [`four-switches/`](2026-12-25-to-30_key-framings/four-switches/) | Dec 28 | How little a corner has to hold (157w and its check of 2026-12-28 00:51Z) |
| [`frozen-or-liquid/`](2026-12-25-to-30_key-framings/frozen-or-liquid/) | Dec 26 | "A foam is frozen or a liquid", and "the electron with two wires" |
| [`gravity-waves-pace/`](2026-12-25-to-30_key-framings/gravity-waves-pace/) | Dec 25 | Section 9UD's bottom line from its two numbers alone |
| [`half-turn/`](2026-12-25-to-30_key-framings/half-turn/) | Dec 25 | Do filled levels choose half a turn by themselves? With the foam's light waves and the turns on a foam without a pattern |
| [`how-little/`](2026-12-25-to-30_key-framings/how-little/) | Dec 27 | Two alike at one corner, after its check, and how little a corner has to hold |
| [`ladder-and-drain/`](2026-12-25-to-30_key-framings/ladder-and-drain/) | Dec 26 | A black hole as a terminated bus, the rule for handing voxels along, the electron's row as a ladder of tanks |
| [`least-reflection/`](2026-12-25-to-30_key-framings/least-reflection/) | Dec 26 | Least reflection (December 26, 2026) |
| [`liquid-in-step/`](2026-12-25-to-30_key-framings/liquid-in-step/) | Dec 25 | What a wave does at a melt whose bonds keep swapping partners, and how far plus and minus voxels stay in step |
| [`matched-handoff/`](2026-12-25-to-30_key-framings/matched-handoff/) | Dec 27 | A clean handoff at an uneven corner (test 7 of the plan) |
| [`minus-voxel-winding/`](2026-12-25-to-30_key-framings/minus-voxel-winding/) | Dec 27 | What winds the minus voxels as mirror images (test 2b of the plan) |
| [`neutron-stars/`](2026-12-25-to-30_key-framings/neutron-stars/) | Dec 27 | Neutron stars: 1/137 near a mass, and light in a strong magnet (test 12 of the plan) |
| [`new-corner/`](2026-12-25-to-30_key-framings/new-corner/) | Dec 28 | Check of the new corner that learns the flip rule from its neighbors (question 157y) |
| [`new-corner-ground/`](2026-12-25-to-30_key-framings/new-corner-ground/) | Dec 27 | New corners, their ground and the signs of their seams |
| [`new-reference-size/`](2026-12-25-to-30_key-framings/new-reference-size/) | Dec 27 | Sizes and joules for a voxel 1e-31 m wide |
| [`new-voxels-and-flips/`](2026-12-25-to-30_key-framings/new-voxels-and-flips/) | Dec 27 | New voxels, swaps and Grant's flip rule |
| [`next-beat/`](2026-12-25-to-30_key-framings/next-beat/) | Dec 26 | The question of the next beat, and a voxel that holds on to its last beat |
| [`one-input-or-two/`](2026-12-25-to-30_key-framings/one-input-or-two/) | Dec 27 | Half a unit of turning and "never two alike", one thing to put in or two |
| [`one-size/`](2026-12-25-to-30_key-framings/one-size/) | Dec 27 | One voxel size for gravity and the hardest cosmic ray? Worked again (test 10 of the plan) |
| [`out-of-date/`](2026-12-25-to-30_key-framings/out-of-date/) | Dec 26 | Two lists of what was out of date on the circuit page and the gravity page, closed since |
| [`own-field/`](2026-12-25-to-30_key-framings/own-field/) | Dec 27 | What an electron owes for the field on its own voxel (test 9 of the plan) |
| [`parameter-list/`](2026-12-25-to-30_key-framings/parameter-list/) | Dec 27 | The datasheet's parameter list, put to the test by numbers |
| [`ring-of-three/`](2026-12-25-to-30_key-framings/ring-of-three/) | Dec 26 | Does a row of whole units close round three voxels? |
| [`rings/`](2026-12-25-to-30_key-framings/rings/) | Dec 26 | The simple numbers of the vacuum full of rings |
| [`row-and-wires/`](2026-12-25-to-30_key-framings/row-and-wires/) | Dec 26 | How well the electron's row has to be tuned, whether it builds itself, short sums on three results |
| [`row-snaps/`](2026-12-25-to-30_key-framings/row-snaps/) | Dec 26 | Can the electron's row snap into strong and weak steps? |
| [`rule-or-price/`](2026-12-25-to-30_key-framings/rule-or-price/) | Dec 27 | Never two alike at one corner: a rule or a price? Worked again (test 3b of the plan) |
| [`running-in/`](2026-12-25-to-30_key-framings/running-in/) | Dec 26 | Simple numbers behind the check of voxels handed along, and of nets in good order |
| [`second-try/`](2026-12-25-to-30_key-framings/second-try/) | Dec 28 | Second try: a voxel's size from gravity's strength (test 18) |
| [`settling/`](2026-12-25-to-30_key-framings/settling/) | Dec 28 | Checks of the settling test (test 17) and of line 3 under strain |
| [`size-from-both-ends/`](2026-12-25-to-30_key-framings/size-from-both-ends/) | Dec 26 | How wide a voxel may be if its walls carry light alone |
| [`soliton/`](2026-12-25-to-30_key-framings/soliton/) | Dec 26 | What a soliton would cost if it were an electron, three ways |
| [`speed/`](2026-12-25-to-30_key-framings/speed/) | Dec 25 | Top speed in the four-port mix, and a trade round a closed loop ("time is a rate of exchange") |
| [`strain-ahead/`](2026-12-25-to-30_key-framings/strain-ahead/) | Dec 27 | The strain ahead of an electron |
| [`supersolid/`](2026-12-25-to-30_key-framings/supersolid/) | Dec 25 | Can a lossless solid that creeps carry the turning Earth? And does the row outlive its swaps? |
| [`tension-and-gravity/`](2026-12-25-to-30_key-framings/tension-and-gravity/) | Dec 27 | If the pull of the walls set gravity's strength, how large would a voxel be? (by hand) |
| [`terminal-spec/`](2026-12-25-to-30_key-framings/terminal-spec/) | Dec 27 to 28 | What the vacuum must do at its ports, and the smallest circuit for it |
| [`third-harmonic/`](2026-12-25-to-30_key-framings/third-harmonic/) | Dec 26 | Does a three-phase pattern give an electron at rest a weight? |
| [`trail/`](2026-12-25-to-30_key-framings/trail/) | Dec 26 | Does an end that walks leave a trail, if every wall swaps a line's two wires? Second working of point W6 |
| [`trefoil/`](2026-12-25-to-30_key-framings/trefoil/) | Dec 27 | Grant's trefoil at a corner, and the flip rule in print: simple points worked again |
| [`twelve-walls/`](2026-12-25-to-30_key-framings/twelve-walls/) | Dec 26 | Kelvin's foam against the foam with twelve walls |
| [`two-wires/`](2026-12-25-to-30_key-framings/two-wires/) | Dec 26 | Section 9CP counted again |
| [`uneven-ports/`](2026-12-25-to-30_key-framings/uneven-ports/) | Dec 27 | Uneven ports |
| [`view/`](2026-12-25-to-30_key-framings/view/) | Dec 25 | How pure the halves stay in the four-port sponge, what the weak force sees of them, numbers in the motor and transformer view |
| [`voxel-hold/`](2026-12-25-to-30_key-framings/voxel-hold/) | Dec 26 | What holds a voxel? Simple numbers of the table of December 25 |
| [`wall-held-open/`](2026-12-25-to-30_key-framings/wall-held-open/) | Dec 25 | When do filled waves push two unlike voxels apart? The angles |
| [`wall-thickness/`](2026-12-25-to-30_key-framings/wall-thickness/) | Dec 25 | Kelvin's foam: one thickness for all walls against one share of each wall's distance |
| [`window-check/`](2026-12-25-to-30_key-framings/window-check/) | Dec 26 | Arithmetic behind the sixth check's list |
| [`wire-change/`](2026-12-25-to-30_key-framings/wire-change/) | Dec 26 | Does an end that changes wires at a wall get exactly half a turn? |

<details><summary>The 54 loose scripts of December 25 to 27, each in its own first words (the other 7 files are printouts of seven of them)</summary>

| Script | In its own first words |
|---|---|
| [`bias_near_a_charge.py`](2026-12-25-to-30_key-framings/bias_near_a_charge.py) | Does the bias rise or dip next to an electron? Own check of the trapped waves lane's figure (note of 10:18 Pacific, 2026-12-25). |
| [`biquaternion_map.py`](2026-12-25-to-30_key-framings/biquaternion_map.py) | Which slot of a biquaternion is which half of the electron and which spin direction. |
| [`bottom_and_tau.py`](2026-12-25-to-30_key-framings/bottom_and_tau.py) | Bottom quark against tau, traced inward in the plain standard theory. |
| [`boundary.py`](2026-12-25-to-30_key-framings/boundary.py) | Boundary view (Grant, 10:34 Pacific, Dec 25): what a closed surface shows of an electron, and how far an electron is from a black hole of its own weight. Paper arithmetic only. hbar, c, G, e and the mass are inputs. |
| [`channels_light_color.py`](2026-12-25-to-30_key-framings/channels_light_color.py) | Channels = 1/(2 alpha) for light and for color, one-loop, known particles only.  Checks the 11:45 to 11:47 numbers. |
| [`check_numbers.py`](2026-12-25-to-30_key-framings/check_numbers.py) | Recomputes the simple numbers quoted in the walk of 2026-12-25 (project chat, 15:18Z to 16:37Z). |
| [`checkerboard_sponge.py`](2026-12-25-to-30_key-framings/checkerboard_sponge.py) | An electron wave (two halves, one speed v) in a foam of four-port voxels that are plus and minus in turn. |
| [`control_loop.py`](2026-12-25-to-30_key-framings/control_loop.py) | Grant's 12:30 ask, by hand: a control loop that holds plus and minus voxels in balance. |
| [`count_rules.py`](2026-12-25-to-30_key-framings/count_rules.py) | Count the rules in the doc's "Rules tracker" tab. |
| [`damping_and_wall.py`](2026-12-25-to-30_key-framings/damping_and_wall.py) | Is gravity the damping (12:12)? How does a wall store energy (12:14)? Quick checks. |
| [`datasheet_numbers.py`](2026-12-25-to-30_key-framings/datasheet_numbers.py) | Numbers for the datasheet: the same dial read at different scales, and what follows from what. |
| [`dip_and_shield.py`](2026-12-25-to-30_key-framings/dip_and_shield.py) | Own checks for the 10:21 Pacific message (skin effect, shape of the bias). |
| [`displaced_bond_wall.py`](2026-12-25-to-30_key-framings/displaced_bond_wall.py) | Does a wall between two displacement patterns on a four-port net hold the two halves? |
| [`displaced_wall_hand.py`](2026-12-25-to-30_key-framings/displaced_wall_hand.py) | Waves kept by a wall between "one contact stronger" and "one contact weaker" on the four-port net |
| [`electron_tank.py`](2026-12-25-to-30_key-framings/electron_tank.py) | Rechecks the 'electron tank' of 10:16 Pacific on 2026-12-25: a lossless L-C line with an inductor from each section to ground. |
| [`foam_light_waves.py`](2026-12-25-to-30_key-framings/foam_light_waves.py) | Own check of the foam parts map: capacitor on each wall (area over gap), coil around each seam (length over area). |
| [`four_ports_three_electrons.py`](2026-12-25-to-30_key-framings/four_ports_three_electrons.py) | Published model of Fu, Kane and Mele (2007) on the four-port (diamond) net: one place per voxel, two spin states, hop t_p through port p, spin-steered hop s to second neighbors, half full.  Question: with four alike ports, ... |
| [`gear_net_waves.py`](2026-12-25-to-30_key-framings/gear_net_waves.py) | Which part is the rotor? Count the slow waves of three gear nets on the Kelvin foam (14 walls a cell, 3 walls a seam). |
| [`gravity_quick_check.py`](2026-12-25-to-30_key-framings/gravity_quick_check.py) | Quick recheck of the gravity lane's simple figures (note of 10:07 Pacific, 2026-12-25). |
| [`gravity_wave_speed.py`](2026-12-25-to-30_key-framings/gravity_wave_speed.py) | If light's noise adds inertia to sliding voxels and no stiffness, how far would gravity's waves lag light? |
| [`halves_mixed.py`](2026-12-25-to-30_key-framings/halves_mixed.py) | In the checkerboard sponge the four waves at zero: how much of each is truly left or right? |
| [`isolation_and_probes.py`](2026-12-25-to-30_key-framings/isolation_and_probes.py) | Rechecks the walk's figures of 10:04 to 10:11 Pacific on 2026-12-25. |
| [`lean.py`](2026-12-25-to-30_key-framings/lean.py) | Two ways an antiferromagnet leaves a remainder, tried on the four-port balanced mix (level M(r) = swing x pattern): |
| [`level_numbers.py`](2026-12-25-to-30_key-framings/level_numbers.py) | Numbers for the growth front, the cavitation picture and the bulk circuit. |
| [`lossless_and_seam.py`](2026-12-25-to-30_key-framings/lossless_and_seam.py) | Checks for framings 47 to 49: rest currents, cutoff, switching, stages, energy that is let go. |
| [`magnetic_bearing.py`](2026-12-25-to-30_key-framings/magnetic_bearing.py) | A gap held open by trapped flux and pulled shut by charge (12:16): which gap, which ohms, which store? |
| [`magnetic_gear.py`](2026-12-25-to-30_key-framings/magnetic_gear.py) | Is a magnetic gear between flywheels the mechanical twin of a wall between voxels? |
| [`meetings.py`](2026-12-25-to-30_key-framings/meetings.py) | Where the three strengths meet two at a time, one and two loops, known particles only. |
| [`mobius_seam.py`](2026-12-25-to-30_key-framings/mobius_seam.py) | Grant's Moebius seam (12:01 on December 25): every wall asks for a half turn between its two voxels. |
| [`motor_biquaternion.py`](2026-12-25-to-30_key-framings/motor_biquaternion.py) | Grant, 12:49: "I feel like we need to combine biquarternions and our motor view". Which rows of the dictionary hold, by numbers. |
| [`motor_gear.py`](2026-12-25-to-30_key-framings/motor_gear.py) | Grant's motor-drive picture (11:51 on December 25) against a wall and a seam. Plain checks. |
| [`new_contact_sync.py`](2026-12-25-to-30_key-framings/new_contact_sync.py) | Does a contact that opens in foam come up in phase by itself? (Dec 25, 10:44 Pacific; one contact, everything round it held still; an estimate on paper, not a result.) |
| [`nucleus_in_still_foam.py`](2026-12-25-to-30_key-framings/nucleus_in_still_foam.py) | How long would a nucleus keep its spin's direction in an uneven foam that stands still? Rough, by hand. |
| [`offset_weight.py`](2026-12-25-to-30_key-framings/offset_weight.py) | Grant's 12:21 question: the bulk's bias adds the same small offset to plus and minus voxels. How much weight does that give? |
| [`power_tools.py`](2026-12-25-to-30_key-framings/power_tools.py) | Three-phase tools against a seam's three sides. |
| [`power_triangle.py`](2026-12-25-to-30_key-framings/power_triangle.py) | Power triangle against the electron's energy equation, and whether anything sloshes. |
| [`random_sponge.py`](2026-12-25-to-30_key-framings/random_sponge.py) | How far would an electron run through a FROZEN random plus/minus pattern? Lowest order, white noise. |
| [`relative_level.py`](2026-12-25-to-30_key-framings/relative_level.py) | Grant's 12:48 question: is minus geared or locked to plus? What does each lock give, by numbers. |
| [`shield_check.py`](2026-12-25-to-30_key-framings/shield_check.py) | Recheck of the closed-shield note's simple figures (Dec 25, 10:45 Pacific). |
| [`spin_in_the_fields.py`](2026-12-25-to-30_key-framings/spin_in_the_fields.py) | How much of the electron's spin is in the energy going round in its own electric and magnetic field? |
| [`sponge_and_wall.py`](2026-12-25-to-30_key-framings/sponge_and_wall.py) | 1) A foam (Kelvin cells, 14 neighbors) whose voxels are plus or minus at random: |
| [`strings_and_turns.py`](2026-12-25-to-30_key-framings/strings_and_turns.py) | How many strings does a ball need before the strings can remember one full turn and forget two? |
| [`strong_field_LC.py`](2026-12-25-to-30_key-framings/strong_field_LC.py) | Grant's 12:36 question: does the vacuum's L and C rise or fall in a strong steady electric field? |
| [`strong_running.py`](2026-12-25-to-30_key-framings/strong_running.py) | the strong force's coupling against scale: four-loop running (standard beta function), with matching at the charm and bottom thresholds kept simple (continuous). Anchored at 0.118 at 91.19 GeV. |
| [`swap_in_foam.py`](2026-12-25-to-30_key-framings/swap_in_foam.py) | One rearrangement in foam that fills space (Dec 25, 10:42 Pacific). Counting only. |
| [`thirds_and_quarks.py`](2026-12-25-to-30_key-framings/thirds_and_quarks.py) | 1. A whole unit on a seam that three voxels share. 2. The family of charges from two ends and three sides. |
| [`threshold_wall.py`](2026-12-25-to-30_key-framings/threshold_wall.py) | Does a wall with a threshold keep field lines bundled?  Energy per volume, D = field through the walls: |
| [`two_line_tank.py`](2026-12-25-to-30_key-framings/two_line_tank.py) | Own check of the two versions of the electron tank (ideal circuit lane, 10:29 Pacific). |
| [`two_scalars.py`](2026-12-25-to-30_key-framings/two_scalars.py) | Grant's 12:34 question: which scalar parts are there, and which keep the sign of the charge? |
| [`walk_to_1025.py`](2026-12-25-to-30_key-framings/walk_to_1025.py) | Own recomputation of the simple figures said between 10:21 and 10:25 Pacific and in the two newest lane notes, 2026-12-25. |
| [`walk_to_ten.py`](2026-12-25-to-30_key-framings/walk_to_ten.py) | Recheck of the figures in the walk from 9:24 to 10:00 on December 25, and of the two lane results. |
| [`water_and_ledger.py`](2026-12-25-to-30_key-framings/water_and_ledger.py) | Numbers for three framings of the walk of 2026-12-25 (9:13 to 9:23 Pacific): |
| [`where_the_flow_tears.py`](2026-12-25-to-30_key-framings/where_the_flow_tears.py) | If the vacuum runs into a black hole, where would the walls between voxels let go? |
| [`why_three.py`](2026-12-25-to-30_key-framings/why_three.py) | Own checks for the 10:32 Pacific message (foam seams, three-phase power). |

</details>

#### The walk of December 30

[`walks/2026-12-30/`](2026-12-25-to-30_key-framings/walks/2026-12-30/) and [`worked-again-2026-12-30/`](2026-12-25-to-30_key-framings/worked-again-2026-12-30/). The page of a morning's questions by Grant and Claude's answers. Claude's answers came from memory, so each is a lead unless the page says "checked". *Energy:* a walk moves none. *Rung:* none of its own. Memory note: [`walk-of-2026-12-30.md`](2026-12-30_memory-notes/walk-of-2026-12-30.md), with a list of sentences that were put right that day.

### Proof methods, and what rests on what (December 28)

Folder [`2026-12-28_proof-methods/`](2026-12-28_proof-methods/), 21 files. Memory notes: [`proof-methods-for-physics.md`](2026-12-30_memory-notes/proof-methods-for-physics.md), [`rules-cleanup-proposal.md`](2026-12-30_memory-notes/rules-cleanup-proposal.md).

- *What:* ten ways of working taken from how proofs are made, a map of what each of 157 rules leans on, the record of how 45 rules put in by hand became 40, and rough sums on leads for a third try.
- *Came out:* 82 of 110 results lean on a rule put in by hand. Without the 23 rules that only voxels need, 64 results and 8 of the 13 rows of the scorecard fall. None of the leads can win a try today.
- *Energy:* reading, counting and a map move none.
- *Rests on:* the words of the project's own rules list, read by a Claude.

### Space made of links, up close (December 29)

Folder [`2026-12-29_links-up-close/`](2026-12-29_links-up-close/), 18 files. Memory note: [`links-up-close.md`](2026-12-30_memory-notes/links-up-close.md).

- *What:* one kind of vacuum on paper, a space held together by linked pairs.
- *Came out:* it's two kinds in one. Links laid on a space that's there meet 12 of the 13 lines, like smooth space. Links with nothing under them meet 8, in a universe unlike ours. There's no second way to size a voxel.
- *Energy:* a link stores 0 J. One more across a cut than empty space has needs at least kT ln 2 of positive energy on each side. Open in our universe: light's noise, and new links as space grows.
- *Put in:* a horizon's entropy is all links, and a small ball of empty space holds the most links its volume allows. Gravity comes out only once that balance is put in.

### What the old work says about each kind of hardware (December 29)

Folder [`2026-12-29_existing-work-by-hardware-kind/`](2026-12-29_existing-work-by-hardware-kind/), 27 files. Memory note: [`existing-work-by-hardware-kind.md`](2026-12-30_memory-notes/existing-work-by-hardware-kind.md).

- *What:* the branch's results and AVE-Core's, sorted by the property each one needs.
- *Came out:* no kind falls off. There are five ways to build space out of parts that last. Neat rows with links alike both ways are closed by measurement (Gravity Probe B), if light and matter follow one law. Our own foam fails, its kind stays open.
- *Energy:* sorting moves none. Open: light's noise in each part, and who holds a lean.
- *Rests on:* the sort is a judgment. Two stricter Claudes counted fewer strikes on whole kinds.

### Neat rows with leaning links, and momentum on rows (December 29)

Folder [`2026-12-29_leaning-rows/`](2026-12-29_leaning-rows/), 179 files with [`momentum/`](2026-12-29_leaning-rows/momentum/). Memory notes: [`leaning-rows-up-close.md`](2026-12-30_memory-notes/leaning-rows-up-close.md), [`rows-and-momentum.md`](2026-12-30_memory-notes/rows-and-momentum.md).

- *What:* what a vacuum of neat rows would owe near masses, at black holes and to gravity's waves.
- *Came out:* it works only with rules put in by hand that nobody has a reason for. Whatever simply gives way leans the links against a mass's motion, and measured is with it. A plain yes on momentum pays none of the three bills.
- *Energy:* no gap in the sum. Whoever holds the lean pays when it falls, and nobody has a name for that. Two short waves that meet leave 0.0066 kg m/s unpaid at parts 1e-31 m wide. Open: the stiffness of light's noise, 71 to 103 powers of ten too large on nearest neighbors.
- *Borrowed or by hand:* the lean's law and sign from Einstein and the satellites, half a quantum of noise in every wave, one law for light and matter, cubic rows of equal parts.

### Metamaterials against the 13 lines (December 29)

Folder [`2026-12-29_metamaterials/`](2026-12-29_metamaterials/), 15 files. Memory note: [`metamaterials-on-the-map.md`](2026-12-30_memory-notes/metamaterials-on-the-map.md).

- *What:* thirteen classes of metamaterial held against the spec.
- *Came out:* no eighth kind. All of them are neat rows with a trick, and none calculates one of the 26 numbers. A stack of stages behind each place lets rows count line 7, an electron's motion and light weight, as "put in" where it was "by hand". Our voxels' mark doesn't move.
- *Energy:* standing structures take nothing in and give nothing out. An electron held by depth: 8.2e-14 J in and out. Pumps that make light pay without end. Open: light's noise in the parts.
- *Put in:* parts 1e-31 m wide, one trick at a time, the number of stages. For three copies of an electron, which net and which settings.

### Calibrate or calculate, for every kind of vacuum (December 30)

Folder [`2026-12-30_calibrate-or-calculate/`](2026-12-30_calibrate-or-calculate/), 275 files. First [`result.md`](2026-12-30_calibrate-or-calculate/result.md), then [`criterion.md`](2026-12-30_calibrate-or-calculate/criterion.md) (the rule in eight versions) and [`assumptions.md`](2026-12-30_calibrate-or-calculate/assumptions.md). Memory notes: [`calibrate-or-calculate-sweep.md`](2026-12-30_memory-notes/calibrate-or-calculate-sweep.md), [`strain-or-flow.md`](2026-12-30_memory-notes/strain-or-flow.md).

- *What:* for each of the 26 numbers and each kind of vacuum, does the material's drawing give it, or does it have to be measured? One command rebuilds everything when the rule changes. This is the build `4293abd22d5d` of 22:22Z.
- *Came out:* nobody has shown one of the 26 to come out. Of 208 boxes 74 say calibrate, 133 are not worked out, 1 has no place. Geometry fixes counts, shares and what a symmetry forbids. So far nobody has shown it to fix a size, a strength, a mixing angle or a level.
- *Strain or flow* (new in version 8, on Grant's question of 19:33Z): yes, if the vacuum is a medium that lives in time, something in it has to move or turn. Nothing measured says that its parts travel. The rule behind it is Claude's own argument, and it holds under conditions that the note lists.
- *Energy,* in 1e-10 J a cubic meter: dark energy 1.56 at redshift 0.5, 3.69 put in by the pull since, 5.25 stored now, nothing out. Nobody pays for light's noise.
- *Rests on:* eleven assumptions that the sweep can switch off one by one, among them one light speed everywhere, known physics' law down to one part, the quantum rules, three directions, and no loss. The rule is Claude's. Grant hasn't ruled on it.

### Known physics on the electrical engineer's bench (December 30)

Folder [`2026-12-30_ee-map/`](2026-12-30_ee-map/), 179 files: [`template/`](2026-12-30_ee-map/template/) and `step1/` to `step6/`. From step 2 on each step has a list that was frozen before its sums (`frozen-list.md`), most have a list of what changed after (`after-the-freeze.md`). Memory note: [`ee-map-of-known-physics.md`](2026-12-30_memory-notes/ee-map-of-known-physics.md). The steps' pages themselves aren't here, but their texts as they were checked are in section 5's folders (`mine/PAGE.md` and the like), and step 6's draft is in its folder.

| Step | Came out | Energy | Memory note |
|---|---|---|---|
| 1 The stable particles | What scales on every row is the power triangle, and it couldn't have failed. 15 of the 26 numbers are told, none is given back. Weight fits on one wire, charge needs a second phase | in when a particle is made, stored while it lasts, out when it goes | [`weight-charge-...`](2026-12-30_memory-notes/weight-charge-and-light-in-circuit-terms.md) |
| 2 What the unstable ones fall into | **Fails by its own frozen rule** on one of 14 kinds, the kaons, by 0.9 percent in one setting that is read two ways | muon: 105.66 MeV in, 36.98 + 36.98 + 31.70 out | [`decays-...`](2026-12-30_memory-notes/decays-in-circuit-terms.md) |
| 3 Fewer settings | **No setting saved.** Koide's ring fits the tau, without a reason. Whether a fit without a reason counts is Grant's open call | one of each: 1,883.1 MeV in. Open: what holds the ring's twist | [`fewer-settings.md`](2026-12-30_memory-notes/fewer-settings.md) |
| 4 What makes a weight | **No setting saved.** For the electron three of six circuits stand, and they are one circuit at rates in reach | electron: 0.511 MeV in, stored, nothing out | [`what-makes-a-weight-...`](2026-12-30_memory-notes/what-makes-a-weight-six-ways.md) |
| 5 The leptons as one board | **Fails by the agreed line:** 111 of 120 readings fit with 14 settings, nine miss, all nine known beforehand. No vacuum medium was tested. 15 readings catch all 22 parts that anything watches | every decay is paid by the weight of what decays | [`leptons-as-one-board.md`](2026-12-30_memory-notes/leptons-as-one-board.md) |
| 6 One number nobody has measured | **Check under way. Fails by its own line,** because step 5 isn't clean. Two of 15 candidates pass the other lines, both known physics' own: no muon turns straight into an electron at a nucleus, and a magnet splits light's pace by 4.03e-24 per tesla squared. No number is ours | 24 magnets hold 5.6 MJ, the bend takes 4e-16 J off | [`one-number-...`](2026-12-30_memory-notes/one-number-nobody-has-measured.md) |

*Rests on:* the template is borrowed law, known physics in circuit words. It can only ever answer "calibrate", and a pass says nothing about a material.

### SPICE circuits for particles and for materials (December 30)

Folder [`2026-12-30_spice/`](2026-12-30_spice/), 255 files: [`ltspice-particles/`](2026-12-30_spice/ltspice-particles/) (version 6), [`ltspice-materials/`](2026-12-30_spice/ltspice-materials/) (version 6), both unpacked, and `older/` with the earlier packages as they were checked. Memory notes: [`spice-circuits.md`](2026-12-30_memory-notes/spice-circuits.md), [`spice-materials.md`](2026-12-30_memory-notes/spice-materials.md), [`spice-color-weak-one-wire.md`](2026-12-30_memory-notes/spice-color-weak-one-wire.md), [`spice-flow-or-strain-sink.md`](2026-12-30_memory-notes/spice-flow-or-strain-sink.md), [`spice-kelvins-net-1889.md`](2026-12-30_memory-notes/spice-kelvins-net-1889.md).

- *What:* drawings (`.asc`) and the same circuits as text (`.cir`), with the scripts that read them back and run them. **Run in ngspice 42 only. Nobody has opened them in LTspice yet.**
- *Came out, particles:* a one-direction electron as two lines tied through windings. 82 of 83 readings land on marks written beforehand, 108 of 108 on the later sheets. Linked electrons don't come out.
- *Came out, materials:* long light can't tell rows, our foam and random foam apart. A held charge can. As drawn, nine of 22 kinds fall against nature, six of them tricks turned up on purpose.
- *Energy:* in equals out plus stored on every sheet. Unpaid: light's noise, the flashes, and who gets light's joules when space grows.
- *Borrowed:* Dirac's equation in one direction, Maxwell's law on a net. *Put in:* the weight, whole charge, the half turn, exclusion, 1/137, 471 ohm at one part, 1e-31 m.

### Color confinement, one box decides (December 30, Lean 4)

Folder [`2026-12-30_confinement-lean/`](2026-12-30_confinement-lean/), 50 files, 32 of them Lean, with [`build-notes/`](2026-12-30_confinement-lean/build-notes/). Memory note: [`color-confinement-one-box.md`](2026-12-30_memory-notes/color-confinement-one-box.md).

- *What:* theorems without a gap in the text (no `sorry`) and without axioms beyond Lean's three standard ones.
- *Came out:* a finite box that passes a leak test implies that color is held at every distance in boxes as large as one likes. **That a passing box exists on fine grids is not proved, so confinement is not proved.** A passing box is shown only for a stiffness up to 1/250000, where nature needs about 6 at 0.1 fm.
- *Energy:* Lean bounds the price of two lone phases from below, at least a constant pull times their distance. Whoever pulls them apart pays it.
- *Borrowed:* SU(3), Wilson's energy, quantum weights, time as a fourth direction, the textbook's grid step. A model without quarks.

### One shape that never repeats, and time as a fourth like direction (December 30)

Folder [`2026-12-30_one-tile-order/`](2026-12-30_one-tile-order/), 113 files. Memory note: [`one-tile-aperiodic-order.md`](2026-12-30_memory-notes/one-tile-aperiodic-order.md).

- *What:* an order forced by one shape, held against the map and the sweep as a vacuum.
- *Came out:* it hides directions as well as neat rows do, not better. It isn't an eighth kind. It meets 26 of the 70 readings. A shape calculates counts and shares, no strength. As a lead: if a step in time counts like a step in space, free waves of light and of an electron get one top speed, with one ruler for time put in for both. Light's noise parts the two again, unless folds or mirrors in time lie some 1e17 layers apart.
- *Energy:* nothing in or out while it stands. Light's noise is 5.3 million J a part at 1e-31 m, paid by nobody. Growth by doubling misses 5.7 million J for each old cube.
- *Borrowed:* Maxwell's law cut into links, an electron as two light halves with a stack of stages, a law taken off a grid of four like directions, a fade read as a beat. *Assumed:* a contact and its mirror contact are equally strong, a clock that simply runs.

### Gas from particles, what the proof teaches (December 30)

Folder [`2026-12-30_gas-proof/`](2026-12-30_gas-proof/), 46 files. Memory note: [`gas-from-particles-proof.md`](2026-12-30_memory-notes/gas-from-particles-proof.md).

- *What:* the proof of Deng, Hani and Ma, read for what it says about a vacuum made of parts.
- *Came out:* one-way time can come out of lossless parts. It's no road to light: a gas has one push wave, light has two sideways waves. No limit is known for voxels that flow and hand on light's lines uncut.
- *Energy:* the balls' motion goes in, all of it is stored, nothing comes out. The order of the start is used up, and nobody knows what paid for it.
- *Borrowed:* the plain laws of dense gases, carried down to 1e-31 m. *Picked:* the pace of sound put equal to light's.

### Sphere packing proofs (December 30)

Folder [`2026-12-30_sphere-packing/`](2026-12-30_sphere-packing/), 54 files. Memory note: [`sphere-packing-proofs.md`](2026-12-30_memory-notes/sphere-packing-proofs.md).

- *What:* what the proofs in 8, 24 and other directions teach about a derived lattice.
- *Came out:* none of the packing numbers that were used for light's strength in this project was calculated in the sense of these proofs. They were picked, read off a mesh, solved back from 1/137, or matched afterwards. Links through Kelvin's six-sided walls twice as strong as through its squares hide directions one step longer. Nothing forces that 2 to 1 yet.
- *Energy:* a share is room, not energy. Who pays for holding a net that isn't its law's winner is open.
- *Borrowed:* the wave law of coils and capacitors, the unit of charge, Planck's constant, Coulomb's law in the pushing sums.

### Geometric Langlands proof (December 30, not checked)

Folder [`2026-12-30_geometric-langlands/`](2026-12-30_geometric-langlands/), 29 files. Memory note: [`geometric-langlands-review.md`](2026-12-30_memory-notes/geometric-langlands-review.md).

- *What:* what the 2024 proof can lend to circuit dualities.
- *Came out:* nothing of the theorem reaches a number of ours. Its method gives a there-and-back test in five checks for calling one circuit the dual of another.
- *Energy:* the swap moves none.
- *Borrowed:* Planck's constant, exclusion, 1/137, the loads' law down to 1e-31 m, the electron's own bend. *Picked:* the net, one angle per contact, the hopping pattern.

### The Bullet Cluster, AVE-Core's simulation and LaTeX (December 30)

Folder [`2026-12-30_bullet-cluster-review/`](2026-12-30_bullet-cluster-review/), 61 files. AVE-Core was read at `f16a83ea` and not changed. Memory note: [`bullet-cluster-review.md`](2026-12-30_memory-notes/bullet-cluster-review.md).

- *What:* AVE-Core's galaxy rule and its account of the cluster, held against the published lens maps (two of 2006, two with the James Webb telescope).
- *Came out:* with the usual star weights no reading of the rule passes. The nearest miss gives every galaxy its own halo and the gas none. Volumes 1 and 3 say that AVE explains the offset, and nothing in the repository computes it.
- *Energy,* in 1e57 J: falling together frees 2 to 3. Stored: motion 0.9, climbing apart 0.4 to 0.8, fresh heat 0.1 to 0.5. Out: X-rays 0.002. The lens as a strain is an open bill.
- *Borrowed:* a halo bends light as weight does, a lens's energy is its weight times c squared, a loose strain runs at light's speed.

### Left-over items of December 22 to 27

Folder [`2026-12-22-to-27_left-over-items/`](2026-12-22-to-27_left-over-items/), 140 files in 28 small folders. They were in the project's shared folder and had never reached the branch.

| Folder | Date | What it is | Checked |
|---|---|---|---|
| [`alpha-packing-history/`](2026-12-22-to-27_left-over-items/alpha-packing-history/) | Dec 22 | A search through the older archive for where a packing share was tied to 1/137, with every number worked again | No |
| [`second-state/`](2026-12-22-to-27_left-over-items/second-state/) | Dec 23, 24 | Three lists of proposals for a heavier second state (circuits, lattices, literature). Set aside when the muon was dropped as a goal | No |
| [`ave-quarks/`](2026-12-22-to-27_left-over-items/ave-quarks/) | Dec 25 | What AVE's books say about quarks, and what of it fits a foam seam. Asked by Grant | No |
| [`foam-vol9/`](2026-12-22-to-27_left-over-items/foam-vol9/) | Dec 25 | Volume 9's nodes and bonds read as foam, with scripts and pictures. Asked by Grant | By another Claude, within `foam-light-2026-12-25` |
| [`mark-on-one-half/`](2026-12-22-to-27_left-over-items/mark-on-one-half/) | Dec 26 | Can a mark on one half hold the price of a line's end? (question 151) It comes down to a setting, or depth | No |
| [`row-end/`](2026-12-22-to-27_left-over-items/row-end/) | Dec 26 | A sheet for a second reader and the second reading: does a row of whole units make the electron? | It is a second reading |
| [`double-end-second-reading/`](2026-12-22-to-27_left-over-items/double-end-second-reading/), [`halfties-second-reading/`](2026-12-22-to-27_left-over-items/halfties-second-reading/) | Dec 26 | Scripts and printouts of two other second readings | They are second readings |
| [`voxels-that-swap/`](2026-12-22-to-27_left-over-items/voxels-that-swap/), [`one-part-at-a-corner/`](2026-12-22-to-27_left-over-items/one-part-at-a-corner/), [`new-corner-among-finished-ones/`](2026-12-22-to-27_left-over-items/new-corner-among-finished-ones/) | Dec 27 | The question sheets given to blind readers (questions 157r, 157v, 157y) | The first two were read, the third wasn't asked for |
| [`swapped-wires/`](2026-12-22-to-27_left-over-items/swapped-wires/), [`time/`](2026-12-22-to-27_left-over-items/time/), [`fieldlines/`](2026-12-22-to-27_left-over-items/fieldlines/), [`sponge/`](2026-12-22-to-27_left-over-items/sponge/), [`voxel-wave-map/`](2026-12-22-to-27_left-over-items/voxel-wave-map/) | Dec 25, 26 | Single scripts and one table that belong to results already on the branch | No |
| [`circuit/`](2026-12-22-to-27_left-over-items/circuit/), [`turns/`](2026-12-22-to-27_left-over-items/turns/), [`flip-rule/`](2026-12-22-to-27_left-over-items/flip-rule/), [`five-sided-walls/`](2026-12-22-to-27_left-over-items/five-sided-walls/), [`how-little-a-corner-must-hold/`](2026-12-22-to-27_left-over-items/how-little-a-corner-must-hold/) | Dec 24 to 27 | Pictures that went with answers to Grant | Illustration, not a result |
| [`voxel-cage-visual/`](2026-12-22-to-27_left-over-items/voxel-cage-visual/), [`voxel-lock-visual/`](2026-12-22-to-27_left-over-items/voxel-lock-visual/), [`voxel-model-visual/`](2026-12-22-to-27_left-over-items/voxel-model-visual/), [`voxel-tetra-visual/`](2026-12-22-to-27_left-over-items/voxel-tetra-visual/), [`gear-net/`](2026-12-22-to-27_left-over-items/gear-net/), [`unrolled/`](2026-12-22-to-27_left-over-items/unrolled/), [`voxel-run/`](2026-12-22-to-27_left-over-items/voxel-run/) | Dec 22 to 26 | Interactive pages of the voxel pictures and of one saved run | Illustration, not a result |

*Rung:* consistency where a result stands behind them, none for the pictures. *Energy:* the notes that move any say so themselves, the pictures move none.

## 5. The independent checks

Folder [`2026-12-21-to-30_independent-checks/`](2026-12-21-to-30_independent-checks/), 101 folders and one write-up. All by the thread "Audit branch results independently", another Claude, with readers that are Claudes too. The checking is Grant's ask ("ok start it", December 23). **No person has checked any of it, and all the readers share one schooling, so what no Claude doubts stays unseen.** How a check is done: [`how-independent-checks-are-done.md`](2026-12-30_memory-notes/how-independent-checks-are-done.md).

**How to read a folder.** `CHECK.md` (or `AUDIT.md`) first. `readers/` holds what each reader wrote, `readers/skeptics/` the attempts to break the check itself, `readers/settle/` the last reading, `mine/` the lead checker's own sums. `SETTLED.md` has the last wordings. Several folders also hold the text of a page as it was when it was checked (`PAGE.md`, `PAGE-TEXTS.md`). The readers' own programs and printouts stayed in the shared folder, see [section 8](#8-left-out-and-where-it-is).

**Rung:** a check has none of its own, and it lifts nothing. **Energy:** a check moves none. Each one asks what goes in, what is stored, what comes out, and who pays.

The last column counts reports and files of the lead checker's own sums.

#### December 23: the audit of the branch at commit `2c228c7`

| Folder | What was checked | Outcome | Reports, own sums |
|---|---|---|---|
| | **All 24 folders together:** [`WRITE-UP_copy_2026-12-23.md`](2026-12-21-to-30_independent-checks/WRITE-UP_copy_2026-12-23.md) | Every frozen verdict that was audited reproduces. Most passes could not have failed, about twenty statements are wrong in a detail, nearly thirty say more than the work supports | |
| [`d1`](2026-12-21-to-30_independent-checks/d1/AUDIT.md) | Derivation 1, the small-signal wave equation | Its FAIL is right, some supporting sentences are too broad | 3, 0 |
| [`d3`](2026-12-21-to-30_independent-checks/d3/AUDIT.md) | Derivation 3, the far field of a winding | Its FAIL holds | 2, 0 |
| [`d4-run`](2026-12-21-to-30_independent-checks/d4-run/AUDIT.md) | Derivation 4, the run on a turning lock | Verdict and its own reservation reproduced | 3, 0 |
| [`cp-waves`](2026-12-21-to-30_independent-checks/cp-waves/AUDIT.md) | One number per contact, the waves | Holds | 3, 0 |
| [`cp-charge`](2026-12-21-to-30_independent-checks/cp-charge/AUDIT.md) | One number per contact, the charge count | Holds | 3, 0 |
| [`lock-mass`](2026-12-21-to-30_independent-checks/lock-mass/AUDIT.md) | The lock and its mass | Holds: a lock, not yet a particle | 2, 0 |
| [`whole-turns`](2026-12-21-to-30_independent-checks/whole-turns/AUDIT.md) | Whole turns and h | Every frozen test comes out the same | 3, 0 |
| [`sphere-angle`](2026-12-21-to-30_independent-checks/sphere-angle/AUDIT.md) | One angle on each sphere | Verdicts follow, two phrases are too strong | 3, 0 |
| [`spin-half`](2026-12-21-to-30_independent-checks/spin-half/AUDIT.md) | Spin one-half in two places | Numbers right. The sign is a shift, not a turn | 3, 0 |
| [`sign-exclusion`](2026-12-21-to-30_independent-checks/sign-exclusion/AUDIT.md) | The sign that gives exclusion | Holds, eleven tests pass and two fail, as reported | 3, 0 |
| [`ring-alone`](2026-12-21-to-30_independent-checks/ring-alone/AUDIT.md) | A ring that can slip alone | All tests hold | 3, 0 |
| [`spin-on-sphere`](2026-12-21-to-30_independent-checks/spin-on-sphere/AUDIT.md) | A spin on each sphere, in two readings | Both headlines hold | 3, 0 |
| [`cluster`](2026-12-21-to-30_independent-checks/cluster/AUDIT.md) | Exact levels of three small clusters | Numbers right. By the letter two tests fail, not one, and the headline overrides that | 3, 0 |
| [`backreact`](2026-12-21-to-30_independent-checks/backreact/AUDIT.md) | Back reaction of light on the moving unit | Every number reproduces, four statements are wrong or too strong | 3, 0 |
| [`wave-toy`](2026-12-21-to-30_independent-checks/wave-toy/AUDIT.md) | The wave toy and its push test | Numbers reproduce. The push test does not show inertia emerging | 3, 0 |
| [`eom`](2026-12-21-to-30_independent-checks/eom/AUDIT.md) | Equations of motion and the map to known physics | Every statement that could be tested holds | 3, 0 |
| [`lit-survey`](2026-12-21-to-30_independent-checks/lit-survey/AUDIT.md) | Survey of published results | One finding of weight: "to 3 per cent" does not hold | 2, 0 |
| [`lit-bounds`](2026-12-21-to-30_independent-checks/lit-bounds/AUDIT.md) | Cited papers and measured bounds | No invented paper found among those checked | 2, 0 |
| [`num-dec21a`](2026-12-21-to-30_independent-checks/num-dec21a/AUDIT.md) | Numbers in the notes of December 21, first part | A few bounds too loose | 2, 0 |
| [`num-dec21b`](2026-12-21-to-30_independent-checks/num-dec21b/AUDIT.md) | Numbers in the notes of December 21, second part | Listed one by one | 2, 0 |
| [`num-dec22`](2026-12-21-to-30_independent-checks/num-dec22/AUDIT.md) | Numbers in the notes of December 22 | Listed one by one | 2, 0 |
| [`num-scripts`](2026-12-21-to-30_independent-checks/num-scripts/AUDIT.md) | Numbers in the electrical, impedance and ten-sphere notes | Listed one by one | 2, 0 |
| [`corpus-quotes`](2026-12-21-to-30_independent-checks/corpus-quotes/AUDIT.md) | File-and-line quotes from AVE-Core | All that could be tested are there at the commit cited | 2, 0 |
| [`provenance`](2026-12-21-to-30_independent-checks/provenance/AUDIT.md) | Was each test frozen before its result? | Table of commits and times | 2, 0 |

#### December 25

| Folder | What was checked | Outcome | Reports, own sums |
|---|---|---|---|
| [`electron-2026-12-25`](2026-12-21-to-30_independent-checks/electron-2026-12-25/) | What is an electron: halves, twins, grip, links and their sources (Q800 to Q842) | Four audits, a check of the sources and two attempts to refute them | 11, 0 |
| [`quark-thirds-2026-12-25`](2026-12-21-to-30_independent-checks/quark-thirds-2026-12-25/) | Thirds of a charge: four strands, half on the point, own coat (Q727 to Q771) | Three audits and one attempt to refute them | 7, 0 |
| [`exclusion-higgs-2026-12-25`](2026-12-21-to-30_independent-checks/exclusion-higgs-2026-12-25/) | Exclusion by itself, a pointer on each voxel, the Higgs weights, the coat, light's noise, the bias (Q453 to Q487, Q843 to Q869, Q1100 to Q1113) | Ten audits and five attempts to refute them | 22, 0 |
| [`birefringence-2026-12-25`](2026-12-21-to-30_independent-checks/birefringence-2026-12-25/CHECK.md) | Does the x-ray laser result rule out AVE-Core's birefringence letter? | The comparison is sound: the letter's curve gives 700,000 times more flipped photons than allowed. By its own wording not yet a formal kill | 1, 0 |
| [`field-lines-2026-12-25`](2026-12-21-to-30_independent-checks/field-lines-2026-12-25/CHECK.md) | Field lines as the pointer (section 9CL) | All eight fixed lines hold. "Settles on the minus by itself" does not, and was taken back | 4, 0 |
| [`foam-light-2026-12-25`](2026-12-21-to-30_independent-checks/foam-light-2026-12-25/CHECK.md) | Light in the walls and seams of a foam (section 9YB, Volume 9 through foam) | The proof is right, but not "on any foam" | 5, 1 |
| [`foam-walls-2026-12-25`](2026-12-21-to-30_independent-checks/foam-walls-2026-12-25/CHECK.md) | The closed wall with one wave on each face (section 9XA) | The numbers come back. What they were said to be about doesn't hold | 5, 1 |
| [`motor-biquaternion-2026-12-25`](2026-12-21-to-30_independent-checks/motor-biquaternion-2026-12-25/CHECK.md) | The motor view, biquaternions and the power factor (section 9ZA) | The one equation is right with all its signs | 10, 40 |
| [`noise-gravity-2026-12-25`](2026-12-21-to-30_independent-checks/noise-gravity-2026-12-25/CHECK.md) | Does the noise of light in very fine voxels weaken gravity? | No, the sentence doesn't follow | 3, 0 |
| [`sponge-2026-12-25`](2026-12-21-to-30_independent-checks/sponge-2026-12-25/CHECK.md) | The sponge of plus and minus voxels | Exactly four waves at rest, in balance | 5, 0 |
| [`sponge-blending-2026-12-25`](2026-12-21-to-30_independent-checks/sponge-blending-2026-12-25/CHECK.md) | Can a sponge keep left and right pure and still be useful? | No, for a bias that joins the two halves | 3, 3 |
| [`time-2026-12-25`](2026-12-21-to-30_independent-checks/time-2026-12-25/CHECK.md) | Time as a rate of exchange (section 9PD) | One top speed is put in, not derived | 12, 3 |
| [`bending-2026-12-25`](2026-12-21-to-30_independent-checks/bending-2026-12-25/CHECK.md) | Does light's noise let gravity's waves keep pace with light? (section 9UD) | The no stands. Taken over | 12, 0 |
| [`row-and-hold-2026-12-25`](2026-12-21-to-30_independent-checks/row-and-hold-2026-12-25/CHECK.md) | The row of waves, its push, the hold-time window (section 9UC) | The row holds on every net tried | 14, 0 |

#### December 26

| Folder | What was checked | Outcome | Reports, own sums |
|---|---|---|---|
| [`running-in-and-nets-2026-12-26`](2026-12-21-to-30_independent-checks/running-in-and-nets-2026-12-26/CHECK.md) | Voxels handed along by one rule, nets in good order (sections 9WE, 9WD, 9DT) | All the sums stand. Taken over | 12, 0 |
| [`block-runs-2026-12-26`](2026-12-21-to-30_independent-checks/block-runs-2026-12-26/CHECK.md) | One electron and light stepped on a small block (sections 9ZB, 9ZC) | Every saved number comes back | 9, 0 |
| [`trapped-2026-12-26`](2026-12-21-to-30_independent-checks/trapped-2026-12-26/CHECK.md) | The electron trapped in a junction (section 9ZD) | Fails between voxels. Inside a port the row holds two true halves | 9, 0 |
| [`what-holds-a-voxel-2026-12-26`](2026-12-21-to-30_independent-checks/what-holds-a-voxel-2026-12-26/CHECK.md) | What holds a voxel? (section 9DU) | The fall has no floor under one rule put in by hand. Taken over | 12, 2 |
| [`two-wires-2026-12-26`](2026-12-21-to-30_independent-checks/two-wires-2026-12-26/CHECK.md) | Is it right to drop the electron with two wires? (sections 9PI, 9PH) | A fair judgment, not a proof. Taken over | 12, 0 |
| [`row-of-voxels-2026-12-26`](2026-12-21-to-30_independent-checks/row-of-voxels-2026-12-26/CHECK.md) | Does the electron get its spin from a row of voxels? (sections 9PJ, 9CU) | Three results stand, each with a condition | 12, 0 |
| [`full-of-rings-2026-12-26`](2026-12-21-to-30_independent-checks/full-of-rings-2026-12-26/CHECK.md) | Does the electron run free in a vacuum full of rings? (section 9PL) | Yes, and firmer than written | 13, 0 |
| [`footprints-2026-12-26`](2026-12-21-to-30_independent-checks/footprints-2026-12-26/CHECK.md) | Is the tied pair an electron's footprint? (section 9PM) | Stands, on two inputs and not on one | 27, 19 |
| [`ties-in-a-voxel-2026-12-26`](2026-12-21-to-30_independent-checks/ties-in-a-voxel-2026-12-26/CHECK.md) | Can ties inside a voxel keep two electrons apart? (section 9CV) | The no stands, mostly for other reasons. Taken over | 13, 0 |
| [`corners-2026-12-26`](2026-12-21-to-30_independent-checks/corners-2026-12-26/CHECK.md) | Can one small part at each corner keep electrons apart? (section 9CW) | Yes, exactly | 12, 16 |
| [`even-voxel-2026-12-26`](2026-12-21-to-30_independent-checks/even-voxel-2026-12-26/CHECK.md) | Does a voxel have to turn as one piece? (section 9PP) | It need not | 8, 18 |
| [`flip-rule-2026-12-26`](2026-12-21-to-30_independent-checks/flip-rule-2026-12-26/CHECK.md) | "If it flips one they all flip" (section 9CX) | Holds on foams whose walls have an even number of sides | 11, 28 |

#### December 27

| Folder | What was checked | Outcome | Reports, own sums |
|---|---|---|---|
| [`half-unit-2026-12-27`](2026-12-21-to-30_independent-checks/half-unit-2026-12-27/CHECK.md) | Half a unit of turning at each corner (section 9CY) | The main result holds: two electrons trade places without meeting, and the trade counts minus one. "Never two alike at one corner" can't simply be dropped. Settled 03:28Z | 10, 26 |
| [`new-corners-2026-12-27`](2026-12-21-to-30_independent-checks/new-corners-2026-12-27/CHECK.md) | Do a new voxel's corners take on the flip rule by themselves? (section 9CZ) | The main result holds: a cost, if it isn't too large, lets a corner change over to the sort that keeps electrons apart. "99 in 100" leans on the piece and on the law. Settled 07:42Z | 10, 35 |
| [`corner-ground-2026-12-27`](2026-12-21-to-30_independent-checks/corner-ground-2026-12-27/CHECK.md) | Can a new corner come in without a trace? (section 9MA) | The exact part holds. "Without a trace if a ground holds it" doesn't at a corner with four seams. Settled 10:04Z | 10, 15 |
| [`rule-in-print-2026-12-27`](2026-12-21-to-30_independent-checks/rule-in-print-2026-12-27/CHECK.md) | The flip rule beside rules in print, and a (2,3) at a corner (section 9MD) | For two electrons the flip rule is Levin and Wen's rule of 2003, exactly. The trefoil stands as a place, not as a path. Settled 12:15Z | 11, 11 |
| [`voxels-that-swap-2026-12-27`](2026-12-21-to-30_independent-checks/voxels-that-swap-2026-12-27/CHECK.md) | Does the flip rule let voxels swap? (section 9MG) | The main thing holds. Settled 15:22Z | 9, 15 |
| [`five-sided-walls-2026-12-27`](2026-12-21-to-30_independent-checks/five-sided-walls-2026-12-27/CHECK.md) | Does the flip rule win where walls have five sides? (section 9MC) | Holds. Settled 17:07Z | 9, 33 |
| [`half-unit-and-apart-2026-12-27`](2026-12-21-to-30_independent-checks/half-unit-and-apart-2026-12-27/CHECK.md) | Half a unit and keeping apart, one thing to put in or two? (section 9MH) | Holds, the way back is weaker. Settled 17:07Z | 9, 23 |
| [`what-turns-a-corner-2026-12-27`](2026-12-21-to-30_independent-checks/what-turns-a-corner-2026-12-27/CHECK.md) | Does the vacuum's flicker wind a corner up by itself? (section 9MB) | Holds. Settled 17:07Z | 11, 60 |
| [`never-two-alike-2026-12-27`](2026-12-21-to-30_independent-checks/never-two-alike-2026-12-27/CHECK.md) | "Never two alike at one corner", a rule or a price? (section 9ME) | A price can't take the rule's place. Settled 20:15Z | 9, 15 |
| [`crooked-corners-2026-12-27`](2026-12-21-to-30_independent-checks/crooked-corners-2026-12-27/CHECK.md) | The flip rule at crooked corners (section 9MF) | The main result holds. Settled 23:25Z | 12, 27 |
| [`one-part-at-a-corner-2026-12-27`](2026-12-21-to-30_independent-checks/one-part-at-a-corner-2026-12-27/CHECK.md) | Can one plain part at a corner meet every limit? (section 9MI) | Holds for one kind of particle. Settled 23:25Z | 9, 41 |
| [`how-little-a-corner-must-hold-2026-12-27`](2026-12-21-to-30_independent-checks/how-little-a-corner-must-hold-2026-12-27/CHECK.md) | How little must a corner hold? (section 9MJ) | Most holds, one half of the title doesn't. Settled Dec 28 01:25Z | 11, 51 |

#### December 28

| Folder | What was checked | Outcome | Reports, own sums |
|---|---|---|---|
| [`count-of-27-and-the-spec-2026-12-28`](2026-12-21-to-30_independent-checks/count-of-27-and-the-spec-2026-12-28/CHECK.md) | The parameter list, the spec and the stop rule | The counts are right, 27 numbers against 26 for known physics. Three places needed work. Settled 01:48Z | 9, 3 |
| [`settling-test-2026-12-28`](2026-12-21-to-30_independent-checks/settling-test-2026-12-28/CHECK.md) | **First try:** when does a vacuum that adds voxels settle? (section 9LF) | The sums hold, the try failed. Settled 02:20Z | 10, 7 |
| [`rules-cleanup-2026-12-28`](2026-12-21-to-30_independent-checks/rules-cleanup-2026-12-28/CHECK.md) | Do 45 rules put in by hand become 35? | They become 40. Settled 04:21Z | 5, 16 |
| [`voxel-size-from-gravity-2026-12-28`](2026-12-21-to-30_independent-checks/voxel-size-from-gravity-2026-12-28/CHECK.md) | **Second try:** a voxel's size from gravity's strength (section 9LG) | It holds: a fair fail. Settled 04:49Z | 11, 4 |
| [`hardware-map-2026-12-28`](2026-12-21-to-30_independent-checks/hardware-map-2026-12-28/CHECK.md) | Hardware map, first pass and step 2 | Settled 06:26Z | 5, 8 |
| [`flashes-and-closest-sign-2026-12-28`](2026-12-21-to-30_independent-checks/flashes-and-closest-sign-2026-12-28/CHECK.md) | Hardware map, steps 3 and 5 | Settled 07:39Z | 3, 2 |
| [`gravity-from-parts-2026-12-28`](2026-12-21-to-30_independent-checks/gravity-from-parts-2026-12-28/CHECK.md) | Hardware map, step 6 | Settled 10:57Z | 25, 10 |
| [`falling-shell-2026-12-28`](2026-12-21-to-30_independent-checks/falling-shell-2026-12-28/CHECK.md) | A falling shell of dust against the law with one "now" | The author was right, the check's point was too hard | 9, 1 |
| [`quantum-liquid-2026-12-28`](2026-12-21-to-30_independent-checks/quantum-liquid-2026-12-28/CHECK.md) | Hardware map, step 7 | Settled 11:02Z | 20, 1 |
| [`pages-for-each-kind-2026-12-28`](2026-12-21-to-30_independent-checks/pages-for-each-kind-2026-12-28/CHECK.md) | Hardware map, step 9 | Settled 12:50Z | 31, 3 |
| [`three-directions-2026-12-28`](2026-12-21-to-30_independent-checks/three-directions-2026-12-28/CHECK.md) | Hardware map, step 8 | Settled 15:53Z | 26, 7 |

#### December 29

| Folder | What was checked | Outcome | Reports, own sums |
|---|---|---|---|
| [`links-up-close-2026-12-28`](2026-12-21-to-30_independent-checks/links-up-close-2026-12-28/CHECK.md) | Space made of links, up close | Settled 01:52Z | 18, 3 |
| [`existing-work-by-kind-2026-12-29`](2026-12-21-to-30_independent-checks/existing-work-by-kind-2026-12-29/CHECK.md) | The old work sorted by kind of hardware | Settled 08:05Z | 20, 5 |
| [`razor-2026-12-29`](2026-12-21-to-30_independent-checks/razor-2026-12-29/CHECK.md) | The razor table, on 13 lines | Settled 18:00Z | 7, 4 |
| [`leaning-rows-2026-12-29`](2026-12-21-to-30_independent-checks/leaning-rows-2026-12-29/CHECK.md) | Neat rows with leaning links, and momentum on rows | Settled 19:24Z | 63, 3 |
| [`metamaterials-2026-12-29`](2026-12-21-to-30_independent-checks/metamaterials-2026-12-29/CHECK.md) | Metamaterials against the 13 lines | Settled 20:16Z | 49, 96 |

#### December 30

| Folder | What was checked | Outcome | Reports, own sums |
|---|---|---|---|
| [`assumptions-2026-12-30`](2026-12-21-to-30_independent-checks/assumptions-2026-12-30/CHECK.md) | **Baked-in assumptions and borrowed laws, first round,** after Grant's question of 15:13Z | Shared 15:43Z. Three "no"s went too far, none became a yes | 17, 2 |
| [`local-bulk-2026-12-30`](2026-12-21-to-30_independent-checks/local-bulk-2026-12-30/CHECK.md) | Local or bulk, on 13 lines | Settled 15:45Z | 38, 33 |
| [`circuit-template-2026-12-30`](2026-12-21-to-30_independent-checks/circuit-template-2026-12-30/CHECK.md) | The particle circuit template 0.1 and the electrical map's plan | Settled 16:26Z as version 0.2 | 42, 0 |
| [`bullet-cluster-2026-12-30`](2026-12-21-to-30_independent-checks/bullet-cluster-2026-12-30/CHECK.md) | The Bullet Cluster review | The verdict stands. Settled 16:35Z | 24, 0 |
| [`weight-in-circuit-terms-2026-12-30`](2026-12-21-to-30_independent-checks/weight-in-circuit-terms-2026-12-30/CHECK.md) | Weight, in circuit terms | Settled 17:00Z | 35, 1 |
| [`gas-from-particles-2026-12-30`](2026-12-21-to-30_independent-checks/gas-from-particles-2026-12-30/CHECK.md) | Gas from particles | Settled 17:55Z, wording aside | 21, 0 |
| [`meter-readings-and-grades-2026-12-30`](2026-12-21-to-30_independent-checks/meter-readings-and-grades-2026-12-30/CHECK.md) | The 70 readings and the boxes graded by them | Settled 18:07Z | 57, 4 |
| [`one-tile-order-2026-12-30`](2026-12-21-to-30_independent-checks/one-tile-order-2026-12-30/CHECK.md) | One shape that never repeats | Settled 18:12Z | 28, 0 |
| [`four-particle-pages-2026-12-30`](2026-12-21-to-30_independent-checks/four-particle-pages-2026-12-30/CHECK.md) | Electron, light, neutrinos, proton as circuits | Settled 18:26Z | 36, 0 |
| [`calibrate-or-calculate-2026-12-30`](2026-12-21-to-30_independent-checks/calibrate-or-calculate-2026-12-30/CHECK.md) | The sweep's core part, as of 14:51Z | Carried on in the next three | 31, 47 |
| [`sweep-v5-2026-12-30`](2026-12-21-to-30_independent-checks/sweep-v5-2026-12-30/CHECK.md) | The sweep, version 5 | Settled with version 7, 20:05Z | 25, 0 |
| [`sweep-v6-meter-leans-2026-12-30`](2026-12-21-to-30_independent-checks/sweep-v6-meter-leans-2026-12-30/CHECK.md) | The sweep, version 6: which reading each number leans on | Settled with version 7, 20:05Z | 6, 0 |
| [`sweep-v7-2026-12-30`](2026-12-21-to-30_independent-checks/sweep-v7-2026-12-30/CHECK.md) | The sweep, version 7 | The boxes hold. Settled 20:05Z | 7, 0 |
| [`confinement-lean-2026-12-30`](2026-12-21-to-30_independent-checks/confinement-lean-2026-12-30/CHECK.md) | Color confinement in Lean, one box decides | Settled 18:53Z, later files read by 20:17Z | 47, 32 |
| [`step2-decays-2026-12-30`](2026-12-21-to-30_independent-checks/step2-decays-2026-12-30/CHECK.md) | Electrical map, step 2 | Settled 18:57Z | 27, 0 |
| [`step3-fewer-settings-2026-12-30`](2026-12-21-to-30_independent-checks/step3-fewer-settings-2026-12-30/CHECK.md) | Electrical map, step 3 | Settled 19:27Z | 28, 6 |
| [`one-tile-new-parts-2026-12-30`](2026-12-21-to-30_independent-checks/one-tile-new-parts-2026-12-30/CHECK.md) | Time as a fourth like direction, an electron on such an order | Shared 19:44Z, taken over | 14, 0 |
| [`spice-materials-2026-12-30`](2026-12-21-to-30_independent-checks/spice-materials-2026-12-30/CHECK.md) | The SPICE circuits for materials and for particles | Settled 20:33Z | 41, 0 |
| [`ee-step4-what-makes-a-weight-2026-12-30`](2026-12-21-to-30_independent-checks/ee-step4-what-makes-a-weight-2026-12-30/CHECK.md) | Electrical map, step 4 | Settled 20:54Z | 31, 0 |
| [`strain-or-flow-2026-12-30`](2026-12-21-to-30_independent-checks/strain-or-flow-2026-12-30/CHECK.md) | Strain or flow: Grant's sink, the wheels, the pair rule | Holds with conditions. Settled 22:12Z | 26, 0 |
| [`one-tile-electron-fold-noise-2026-12-30`](2026-12-21-to-30_independent-checks/one-tile-electron-fold-noise-2026-12-30/CHECK.md) | The electron, the fold and light's noise with time as a fourth like direction | Shared 21:53Z, **not settled:** one point is open again since 22:20Z | 23, 0 |
| [`ee-step5-blind-sums-2026-12-30`](2026-12-21-to-30_independent-checks/ee-step5-blind-sums-2026-12-30/README.md) | Four readers' own sums for step 5, before its page existed | Used in the next one | 10, 0 |
| [`ee-step5-leptons-as-one-board-2026-12-30`](2026-12-21-to-30_independent-checks/ee-step5-leptons-as-one-board-2026-12-30/CHECK.md) | Electrical map, step 5 | Settled 22:01Z | 17, 0 |

## 6. The memory notes

Folder [`2026-12-30_memory-notes/`](2026-12-30_memory-notes/), 88 notes, as they stood at 22:26Z. These are the short notes that every Claude in the project works from, and the newest word on each subject. Each says for itself who wrote it, whether it was checked, whose choice it was, and what it says about energy. Only notes newer than this branch are here. Some 300 older ones sum up result notes that are on the branch already, and stay in the project's memory.

The memory's own index is kept whole in [`2026-12-30_memory-index-full-text_history.md`](2026-12-30_memory-index-full-text_history.md), as it stood at 21:20Z, so that the live one can be shortened later. It's history: later lines overrule earlier ones, and many early lines were withdrawn or corrected since.

#### Goal, rules and maps (13)

| Note | What it holds | When to read it |
|---|---|---|
| [`hardware-design-space.md`](2026-12-30_memory-notes/hardware-design-space.md) | Hardware and software, the project's goal since 2026-12-28 04:00Z | Read before picking work, judging a kind of vacuum, or citing the goal |
| [`investigatory-mindset.md`](2026-12-30_memory-notes/investigatory-mindset.md) | Investigatory mindset (Grant, 2026-12-30) | Read before answering Grant on physics, judging an idea, or briefing a thread |
| [`how-independent-checks-are-done.md`](2026-12-30_memory-notes/how-independent-checks-are-done.md) | How an independent check is done here, and what every check must hold | Read before checking a result, or asking for a check |
| [`framings-doc-map.md`](2026-12-30_memory-notes/framings-doc-map.md) | The framings doc, what is where and how to keep it | Read before editing or citing the framings doc, datasheet, test plan or numbers |
| [`framings-figures-and-clashes.md`](2026-12-30_memory-notes/framings-figures-and-clashes.md) | Which figures of the picture still hold, and where it clashes with itself | Read before quoting a figure or combining results |
| [`lines-as-measured.md`](2026-12-30_memory-notes/lines-as-measured.md) | Meter readings are the pass marks for every kind of vacuum | Read before grading a kind, quoting a mark, or changing the spec's lines |
| [`spec-and-smallest-circuit.md`](2026-12-30_memory-notes/spec-and-smallest-circuit.md) | What the vacuum must do at its ports, the smallest circuit, the stop rule | Read before adding a part or rule, picking a test, or calling a pass evidence |
| [`rules-cleanup-proposal.md`](2026-12-30_memory-notes/rules-cleanup-proposal.md) | The 40 rules put in by hand, 17 software and 23 hardware, and how 45 became 40 | Read before counting rules, editing the rules tracker or mapping hardware |
| [`proof-methods-for-physics.md`](2026-12-30_memory-notes/proof-methods-for-physics.md) | Proof methods for physics, what rests on what, leads for the third try | Read before picking a try, changing a rule or writing a test note |
| [`spin-work-at-rest.md`](2026-12-30_memory-notes/spin-work-at-rest.md) | The spin and exclusion work is at rest, where it stands and how to pick it up | Read before any step on question 154, corners, the flip rule or 157z |
| [`electron-on-one-page.md`](2026-12-30_memory-notes/electron-on-one-page.md) | The electron on one page (summary for Grant), what it says and how to keep it | Read before telling Grant where the electron stands, or changing that page |
| [`walk-of-2026-12-30.md`](2026-12-30_memory-notes/walk-of-2026-12-30.md) | The walk of 2026-12-30, and where it is kept | Read to follow what Grant asked on Dec 30, 5:10 to 13:20, and what came of it |
| [`ee-map-of-known-physics.md`](2026-12-30_memory-notes/ee-map-of-known-physics.md) | The EE map of known physics (plan, template, where each step stands) | Read before work on circuits for particles, decays, or fewer settings |

#### Results (42)

| Note | What it holds | When to read it |
|---|---|---|
| [`boundary-pays-for-new-voxels.md`](2026-12-30_memory-notes/boundary-pays-for-new-voxels.md) | Can energy crossing a boundary pay for new voxels (test 16, result) | Read before work on who pays for new voxels, horizon flows, light's noise |
| [`bullet-cluster-review.md`](2026-12-30_memory-notes/bullet-cluster-review.md) | Bullet Cluster, AVE-Core's simulation and LaTeX reviewed | Read before work on dark matter, halos, back EMF or AVE's galaxy rule |
| [`calibrate-or-calculate-sweep.md`](2026-12-30_memory-notes/calibrate-or-calculate-sweep.md) | The calibrate-or-calculate sweep of every material | Read before saying a number can be calculated, or changing the sweep's rule |
| [`closest-sign.md`](2026-12-30_memory-notes/closest-sign.md) | The sign closest to being measured (step 5 of the map, result) | Read before work on dark energy, light's polarization, DESI, which test splits |
| [`color-confinement-one-box.md`](2026-12-30_memory-notes/color-confinement-one-box.md) | Color confinement in Lean, one box decides (result, 2026-12-30) | Read before work on confinement, the mass gap, or color as three-phase |
| [`contact-pattern-medium.md`](2026-12-30_memory-notes/contact-pattern-medium.md) | Contact-pattern medium (one number per contact): wave and charge count result | Read before any work on the one-number-per-contact medium, its cells, charge as whole turns, or mass |
| [`decays-in-circuit-terms.md`](2026-12-30_memory-notes/decays-in-circuit-terms.md) | Decays in circuit terms (step 2 of the EE plan) | Read before work on the muon, lifetimes, the W's barrier, kaons or Q |
| [`electron-on-flashes.md`](2026-12-30_memory-notes/electron-on-flashes.md) | Can an electron live on hardware that only flashes? (step 3 of the map, result) | Read before work on causal sets, flashes, spinors on parts, jolts on electrons |
| [`existing-work-by-hardware-kind.md`](2026-12-30_memory-notes/existing-work-by-hardware-kind.md) | Old work sorted by the kind of hardware it rules out | Read before judging lasting parts, AVE-Core's crystal or an old result |
| [`fewer-settings.md`](2026-12-30_memory-notes/fewer-settings.md) | Fewer settings (step 3 of the EE plan) | Read before work on Koide's ring, mixing angles, or saving a setting |
| [`four-switches-at-a-corner.md`](2026-12-30_memory-notes/four-switches-at-a-corner.md) | How little a voxel's corner must hold to keep two electrons apart, four switches or two seats a kind (157w, paper) | Read before work on seats, switches or room at a corner, or the flip rule's lead |
| [`gas-from-particles-proof.md`](2026-12-30_memory-notes/gas-from-particles-proof.md) | What the gas-from-particles proof teaches (Deng, Hani, Ma 2024 and 2025) | Read before work on one-way time, bulk limits, gases, friction or fade |
| [`geometric-langlands-review.md`](2026-12-30_memory-notes/geometric-langlands-review.md) | Geometric Langlands proof, dualities and the there-and-back test | Read before calling a circuit a dual, or work on the swap or light's hands |
| [`gravity-from-parts.md`](2026-12-30_memory-notes/gravity-from-parts.md) | Can gravity nearly come out of parts? (step 6 of the map, result) | Read before work on emergent gravity, Marolf's proof, a law with its own now |
| [`leaning-rows-up-close.md`](2026-12-30_memory-notes/leaning-rows-up-close.md) | Neat rows with leaning links, up close (one kind of hardware on paper) | Read before work on leaning links, still rows, black holes or light's noise |
| [`left-halves-on-parts.md`](2026-12-30_memory-notes/left-halves-on-parts.md) | Can hardware made of parts hold left halves alone? (step 2 of the map, result) | Read before work on the weak force on any hardware, twins, proton decay |
| [`leptons-as-one-board.md`](2026-12-30_memory-notes/leptons-as-one-board.md) | Step 5 of the EE plan, the leptons as one closed board | Read before work on leptons as one regime, which readings watch what, or a test list |
| [`light-noise-bending-vs-sliding.md`](2026-12-30_memory-notes/light-noise-bending-vs-sliding.md) | Does light's noise let gravity's waves keep pace with light (result) | Read before work on gravity's waves, bending, sliding, noise, state of rest |
| [`links-up-close.md`](2026-12-30_memory-notes/links-up-close.md) | Space made of links, up close (one kind of hardware examined on paper) | Read before work on links, gravity out of links, bridges, or a voxel's count |
| [`local-or-bulk-by-kind.md`](2026-12-30_memory-notes/local-or-bulk-by-kind.md) | Local or bulk, fundamental or emergent, for each line on each kind | Read before looking for a line of the spec in one voxel, or saying "emergent |
| [`lorentz-invariance-by-strain.md`](2026-12-30_memory-notes/lorentz-invariance-by-strain.md) | Lorentz invariance and strain, what the AVE books say (line 3 of the spec) | Read before work on line 3, strain regimes, a state of rest, moving lumps |
| [`metamaterials-on-the-map.md`](2026-12-30_memory-notes/metamaterials-on-the-map.md) | Metamaterials against the 13 lines (thirteen classes, on paper) | Read before work on metamaterials, pumped lines, depth, three families |
| [`new-corner-learns-from-neighbors.md`](2026-12-30_memory-notes/new-corner-learns-from-neighbors.md) | A new corner learns the flip rule from its old neighbors, and the count of inputs (157y, paper) | Read before work on new voxels and the flip rule, who pays for a corner's part, or line 5 of the spec |
| [`occams-razor-table.md`](2026-12-30_memory-notes/occams-razor-table.md) | Occam's razor for the seven kinds of hardware, one table | Read before comparing kinds by how much they take, or citing a count |
| [`one-number-nobody-has-measured.md`](2026-12-30_memory-notes/one-number-nobody-has-measured.md) | Step 6 of the EE plan, one number nobody has measured | Read before calling anything a prediction, or work on light slowed in a magnet |
| [`one-size-for-gravity-and-cosmic-rays.md`](2026-12-30_memory-notes/one-size-for-gravity-and-cosmic-rays.md) | One voxel size for gravity and the hardest cosmic ray (test 10, result) | Read before work on voxel size limits, cosmic rays, light's slowing |
| [`one-tile-aperiodic-order.md`](2026-12-30_memory-notes/one-tile-aperiodic-order.md) | One shape that never repeats, and time as a fourth like direction | Read before work on quasicrystals, random points, shape ratios or 4 like directions |
| [`pages-for-each-kind.md`](2026-12-30_memory-notes/pages-for-each-kind.md) | A page for each of the other six kinds of hardware (step 9 of the map) | Read before comparing kinds of vacuum, their scores, or what to engineer |
| [`quantum-liquid-helium-3.md`](2026-12-30_memory-notes/quantum-liquid-helium-3.md) | Superfluid helium-3 against the 13 lines (step 7 of the map, result) | Read before work on quantum liquids, Volovik, halves of one hand, the noise bill |
| [`rows-and-momentum.md`](2026-12-30_memory-notes/rows-and-momentum.md) | Can rows keep momentum exactly? And black holes that move over rows | Read before work on still rows, solids, recoil or a black hole that moves |
| [`settling-of-the-foam.md`](2026-12-30_memory-notes/settling-of-the-foam.md) | Does the vacuum settle to no pull by itself, what is left over (test 17) | Read before work on gravity's zero, light's noise, new voxels, soft walls |
| [`sphere-packing-proofs.md`](2026-12-30_memory-notes/sphere-packing-proofs.md) | Sphere packing proofs, what they teach, and 2 to 1 on Kelvin's foam | Read before citing a packing share, a derived lattice or hidden directions |
| [`spice-circuits.md`](2026-12-30_memory-notes/spice-circuits.md) | LTspice circuits for particles | Read before work on SPICE, an electron as a circuit, or gyrators |
| [`spice-color-weak-one-wire.md`](2026-12-30_memory-notes/spice-color-weak-one-wire.md) | Color, light on two lines, weight on one wire (SPICE sheets 14 to 16d) | Read before circuits for color, the W and Z, a neutral, or neutrinos' wires |
| [`spice-flow-or-strain-sink.md`](2026-12-30_memory-notes/spice-flow-or-strain-sink.md) | Flow or strain, Grant's sink as a circuit (sheets M9 and M9b) | Read before flow or strain, drains, or what a wall's capacitor is made of |
| [`spice-kelvins-net-1889.md`](2026-12-30_memory-notes/spice-kelvins-net-1889.md) | Kelvin's nets of 1888 and 1889 as circuits (springs that pull, flywheels) | Read before flywheel, gyrostat, spring or four-neighbor nets for the vacuum |
| [`spice-materials.md`](2026-12-30_memory-notes/spice-materials.md) | LTspice circuits for each kind of vacuum material | Read before work on a material's circuit, a voxel's C and L, or a held charge |
| [`strain-or-flow.md`](2026-12-30_memory-notes/strain-or-flow.md) | Strain or flow, for every still field and every wave | Read before calling a field a flow, or saying that the vacuum has to move |
| [`three-directions.md`](2026-12-30_memory-notes/three-directions.md) | What keeps space laid out in three directions (step 8 of the map, result) | Read before work on voxels with nothing behind them, framing 42, foam nets |
| [`voxel-size-from-gravity.md`](2026-12-30_memory-notes/voxel-size-from-gravity.md) | Voxel size from gravity's strength, second of five tries (test 18, checked) | Read before work on voxel size, gravity's strength, a wall's pull |
| [`weight-charge-and-light-in-circuit-terms.md`](2026-12-30_memory-notes/weight-charge-and-light-in-circuit-terms.md) | Weight, charge and light in circuit terms (step 1 of the EE plan) | Read before saying what weight, charge, light or color is on a circuit |
| [`what-makes-a-weight-six-ways.md`](2026-12-30_memory-notes/what-makes-a-weight-six-ways.md) | What makes a weight, six ways side by side (step 4 of the EE plan) | Read before work on what gives a weight, or the four hard spots in EE terms |

#### Checks, one note each (33)

| Note | What it holds | When to read it |
|---|---|---|
| [`check-baked-in-assumptions.md`](2026-12-30_memory-notes/check-baked-in-assumptions.md) | The hunt for baked-in assumptions, first round (2026-12-30) | Read before repeating a "can't", or saying the sweep found nothing calculated |
| [`check-bullet-cluster.md`](2026-12-30_memory-notes/check-bullet-cluster.md) | Independent check of the Bullet Cluster review (2026-12-30) | Read before citing AVE's halo rule, back EMF or the cluster's lens |
| [`check-calibrate-or-calculate.md`](2026-12-30_memory-notes/check-calibrate-or-calculate.md) | Independent check of the sweep "Calibrate or calculate", version 5 (2026-12-30) | Read before saying what a material gives, or a coil as dark energy |
| [`check-circuit-template.md`](2026-12-30_memory-notes/check-circuit-template.md) | Independent check of the particle circuit template 0.1 (2026-12-30) | Read before using the template as a law, or citing its tests or filter |
| [`check-confinement-lean.md`](2026-12-30_memory-notes/check-confinement-lean.md) | Independent check of "one box decides", color in Lean 4 (2026-12-30) | Read before citing the confinement proof, its box size or its credits |
| [`check-count-of-27.md`](2026-12-30_memory-notes/check-count-of-27.md) | Independent check of the parameter list, the spec and the stop rule | Read before citing 27 against 26, 36, the smallest circuit, or judging a try |
| [`check-electron-fold-noise.md`](2026-12-30_memory-notes/check-electron-fold-noise.md) | Independent check, electron and light with time as a fourth like direction | Read before "one top speed for all", folds, or a limit on 24 or 8 links |
| [`check-flashes-and-closest-sign.md`](2026-12-30_memory-notes/check-flashes-and-closest-sign.md) | Independent check of map steps 3 and 5 (electron on flashes, the closest sign) | Read before citing jolts, "three of four", DESI's odds, or a law that nearly holds |
| [`check-four-particle-pages.md`](2026-12-30_memory-notes/check-four-particle-pages.md) | Independent check of the four particle pages, step 1 of the EE map (2026-12-30) | Read before quoting the electron, light, neutrino or proton circuit, or Kelvin's net |
| [`check-gas-from-particles.md`](2026-12-30_memory-notes/check-gas-from-particles.md) | Independent check of the gas-from-particles review (2026-12-30) | Read before citing the 2025 gas proof, one-way time or "no road to light |
| [`check-gravity-from-parts.md`](2026-12-30_memory-notes/check-gravity-from-parts.md) | Independent check of map step 6 (can gravity nearly come out of parts) and the falling shell | Read before citing the least miss, the law with its own now, or 2508.03106 |
| [`check-hardware-map.md`](2026-12-30_memory-notes/check-hardware-map.md) | Independent check of the hardware map (first pass and left halves) | Read before citing which line splits the kinds, strikes on gravity, or the count |
| [`check-how-little-a-corner-holds.md`](2026-12-30_memory-notes/check-how-little-a-corner-holds.md) | Independent check of 9MJ, how little a voxel's corner must hold (157w) | Read before citing seats, switches or room at a corner |
| [`check-leaning-rows.md`](2026-12-30_memory-notes/check-leaning-rows.md) | Independent check of leaning rows and of momentum on rows | Read before citing the three bills, 71 digits, the way out, moving holes |
| [`check-links-up-close.md`](2026-12-30_memory-notes/check-links-up-close.md) | Independent check of space made of links, up close | Read before citing links, 1 in 10^23, kT ln 2, the bridge, the foam count |
| [`check-local-or-bulk.md`](2026-12-30_memory-notes/check-local-or-bulk.md) | Check of step 15, local or bulk, told or grown (settled 2026-12-30) | Read before citing the four lines, the razor's counts for ours, or step 15 |
| [`check-metamaterials.md`](2026-12-30_memory-notes/check-metamaterials.md) | Independent check of metamaterials against the 13 lines | Read before citing line 7 by depth, three copies, a shared hand, pumping |
| [`check-meter-readings-and-grades.md`](2026-12-30_memory-notes/check-meter-readings-and-grades.md) | Independent check of the 70 meter readings and the regraded boxes (2026-12-30) | Read before quoting met/open counts, trims in digits, or grading a kind |
| [`check-old-work-by-kind.md`](2026-12-30_memory-notes/check-old-work-by-kind.md) | Independent check of the old work sorted by hardware kind | Read before citing five ways, Gravity Probe B, mirrors, leaning links |
| [`check-one-shape-order.md`](2026-12-30_memory-notes/check-one-shape-order.md) | Independent check of "One shape that never repeats" (2026-12-30) | Read before citing the one-tile order, events in space and time, or a limit on Kelvin's cells |
| [`check-pages-for-each-kind.md`](2026-12-30_memory-notes/check-pages-for-each-kind.md) | Independent check of the pages for the other six kinds of hardware | Read before citing 26 as best, "about 30", payers of dark energy, claims |
| [`check-quantum-liquid.md`](2026-12-30_memory-notes/check-quantum-liquid.md) | Independent check of map step 7 (superfluid helium-3 against the 13 lines) | Read before citing helium-3, halves of one hand, who pays for the noise |
| [`check-rules-cleanup.md`](2026-12-30_memory-notes/check-rules-cleanup.md) | Independent check of the rules cleanup (45 become 40) | Read before citing 35, 40, 17 or 23 rules, or the score as 37 or 38 |
| [`check-settling-test.md`](2026-12-30_memory-notes/check-settling-test.md) | Independent check of the settling test (test 17, first of five tries) | Read before citing settling, new voxels' price, soft walls and 377 ohms |
| [`check-spice-materials.md`](2026-12-30_memory-notes/check-spice-materials.md) | Independent check of the LTspice circuits for each material (2026-12-30) | Read before quoting the material circuits or saying what they show |
| [`check-step2-decays.md`](2026-12-30_memory-notes/check-step2-decays.md) | Independent check of step 2 of the EE map, decays (2026-12-30) | Read before quoting "13 of 14", the kaon gap, the barrier or the latch |
| [`check-step3-fewer-settings.md`](2026-12-30_memory-notes/check-step3-fewer-settings.md) | Independent check of step 3 of the EE map, fewer settings (2026-12-30) | Read before quoting Koide's ring, its luck, or "26 becomes 25 |
| [`check-step4-what-makes-a-weight.md`](2026-12-30_memory-notes/check-step4-what-makes-a-weight.md) | Independent check of step 4, "What makes a weight" (2026-12-30) | Read before saying what makes a weight, or answering "polyphase mismatch |
| [`check-step5-leptons-one-board.md`](2026-12-30_memory-notes/check-step5-leptons-one-board.md) | Independent check of step 5, the leptons as one board (2026-12-30) | Read before quoting step 5's nine misses, "78 of 120", or the ten unwatched parts |
| [`check-strain-or-flow.md`](2026-12-30_memory-notes/check-strain-or-flow.md) | Independent check of "strain or flow" (Grant's sink, wheels, the pair rule) | Read before saying that the vacuum has to move, or which field is a flow |
| [`check-three-directions.md`](2026-12-30_memory-notes/check-three-directions.md) | Independent check of map step 8 (what keeps space laid out in three directions) | Read before citing 14 neighbors, crooked walls, b = 0.4, threads, line 14 |
| [`check-voxel-size-from-gravity.md`](2026-12-30_memory-notes/check-voxel-size-from-gravity.md) | Independent check of the second try (test 18, voxel size from gravity) | Read before citing 7 to 12 Planck lengths, light's share, or a third try |
| [`check-weight-in-circuit-terms.md`](2026-12-30_memory-notes/check-weight-in-circuit-terms.md) | Independent check of "Weight, in circuit terms" (2026-12-30) | Read before saying what part weight is, or that a scalar can't be gravity |

## 7. Changed in copying

Everything else is byte for byte as it stood. These were changed, and none of the changes touches a result:

- **The walk of December 30** ([`WALK_page-only.md`](2026-12-25-to-30_key-framings/walks/2026-12-30/WALK_page-only.md)): only the page part. The word-for-word chat log that follows it in the original is left out, and four links to project threads were taken off their words.
- **[`before-the-cut-2026-12-28.md`](2026-12-25-to-30_key-framings/first-tab/before-the-cut-2026-12-28.md):** 21 links to project threads were taken off their words.
- **Six memory notes:** internal ids of messages, cards and pages are marked "[id left out]" (17 places), and three side remarks that aren't about physics are marked as left out. The notes are `contact-pattern-medium`, `lorentz-invariance-by-strain`, `framings-doc-map`, `electron-on-one-page`, `investigatory-mindset` and `how-independent-checks-are-done`.
- **The memory index:** two remarks and one line on how the work is run, one line on how to write to Grant, and the name of a private repository are marked as left out.
- **Three words elsewhere:** where an old archive lies (`alpha-packing-history/README.md`), a byline (`WRITE-UP_copy_2026-12-23.md`), and why one checker stopped (`exclusion-higgs-2026-12-25/one-kind-of-voxel/AUDIT.md`).
- **Two packages were unpacked:** the newest SPICE packages lie here as folders.

## 8. Left out, and where it is

All of it is still in the project's shared folder, under the paths in section 1.

| What | How many | Why |
|---|---|---|
| Programs, printouts and reruns of the checks' readers (`independent-audit/`) | 12,190 files | Working files. The reports that quote them are here |
| Copies of the texts under check | 52 | The texts themselves are here or on the branch |
| Empty files, second copies, texts that are here already | 425 | Nothing in them |
| Raw logs of two checkers and four helper scripts that read a machine's own logs | 6 | Not physics |
| 28 builds of the sweep and the pages of its older versions | 133 files | Each can be built again. `builds/log.tsv` says what changed in each |
| The packed forms of the newest SPICE and Lean packages | 3 | Their files are here, unpacked |
| The word-for-word chat log of the walk of December 30 | 1 | A chat log |
| A copy of the project's instructions of December 30 | 1 | Not a result |
| Files that Grant uploaded | not counted | Grant's own |
| Drafts and templates that a finished note replaced, and the patch of pull request 1086, which is merged | a few | Replaced |
| Older memory notes | about 300 | They sum up notes that are on the branch |
| Two memory notes that are chat logs, one on access and working rules | 3 | Not results |
| The texts of the project's pages | see [section 11](#11-pages) | They're private pages. What was checked is in section 5, page by page |

## 9. What would need a change to an existing file

Listed and left alone. Each needs a word from Grant.

1. **The older index,** [`../2026-12-23_spherical-voxel-working-scripts/INDEX.md`](../2026-12-23_spherical-voxel-working-scripts/INDEX.md), has no line that points here.
2. **The living document,** [`../2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`](../2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md), stops early on December 28. It lacks the new goal, the hardware map, the 16 lines and everything in section 4.
3. **Result notes on this branch that later findings touch.** The findings stand in the memory notes and in section 5, not in the notes themselves. An example: why the medium with one number per contact has two equal waves, marked unchecked there, was worked out on December 30 ([`contact-pattern-medium.md`](2026-12-30_memory-notes/contact-pattern-medium.md), at its end).
4. **AVE-Core's own books.** The Bullet Cluster review asks for some 50 changed lines in volumes 1 and 3, the knowledge base and three scripts. They're listed in [the check of that review](2026-12-21-to-30_independent-checks/bullet-cluster-2026-12-30/readers/skeptics/S5/answer.md), and none has been changed. The follow-up to pull request 1086 (`claim-quality.md` line 12, `index.md` lines 20 and 21) was offered on December 22 and not chosen.
5. **The repository's check of frozen lines** stops at a note of December 25 with a very long name. With such names skipped it reports 44 lines in seven notes of that day (section 10).

## 10. The repository's own checks

Run with these files in place, before the commit:

| Check | What it said |
|---|---|
| Links in notes (`make verify-md-links`) | No gating error. This folder adds two warnings, both a quoted "..." in one checker's report |
| Provenance stamps (`make verify-provenance-stamps`) | No gating failure. The 45 old ones are on its list of exceptions, and none is here |
| Frozen lines (`make verify-frozen-provenance`) | **It doesn't run to its end, with these files or without them.** It stops at a note of December 25, because the name of the sheet it looks for is too long for the disk. With such names counted as "no such file" it reports 44 lines in seven notes of that day, the same ones with and without this folder, and none in this folder |

Pushing this branch starts no automatic check.

## 11. Pages

Private pages of the project (claude.ai). They open only for somebody they're shared with, and they may be newer than what is here.

| Page | Belongs to |
|---|---|
| [The framings, the hardware map, the datasheet and the plan](https://claude.ai/artifact/ETwmhtFEDzUKDuuJcZnPZR) | the hardware map |
| [Calibrate or calculate](https://claude.ai/artifact/2fTBHyjsxH6ZHxdnRfmZD8) | the sweep |
| [Known physics on the electrical engineer's bench](https://claude.ai/artifact/6YpBG8nmSi1ZCDkzXVbReC) | the electrical map |
| [SPICE circuits, guide](https://claude.ai/artifact/BwaokKwNMejLimCkPaYKdL) | SPICE |
| [Color confinement: one box decides](https://claude.ai/artifact/FWiNjU4FqdPGb7t2zc5yn9) | Lean |
| [One shape that never repeats, tested as a vacuum](https://claude.ai/artifact/DKnFSojtYxe6A2C3spS42S) | one-tile order |
| [Gas from particles](https://claude.ai/artifact/TNLx1nuvFauGMpR1cvFjfs) | gas proof |
| [Sphere packing proofs](https://claude.ai/artifact/PTADpJRwMudgWzihVnL24j) | sphere packing |
| [Geometric Langlands proof: what this project can use](https://claude.ai/artifact/61L9QNP1vs4oDrhuRyds3B) | geometric Langlands |
| [Bullet Cluster review](https://claude.ai/artifact/JsoDAcHfVJJUfgbKEsRwm8) | Bullet Cluster |
| [Space made of links, up close](https://claude.ai/artifact/WXfZ5vb8M796SUp5N4gZug) | links |
| [What the old work says about each kind of hardware](https://claude.ai/artifact/CzAtcTwUtDPhndhuYMUVDg) | the old work |
| [Neat rows with leaning links, up close](https://claude.ai/artifact/Un1BtaexfhK4PhtcF1yqGW) | leaning rows |
| [Metamaterials against the 13 lines](https://claude.ai/artifact/3endvYMrXQkZtXev2Bf5gm) | metamaterials |
| [Proof methods, adapted for physics](https://claude.ai/artifact/BsamH9E8efwyerK2xTNNsc), [what rests on what](https://claude.ai/artifact/P2ubwfHtn1CB39oEsJ1386) | proof methods |
| [The electron on one page](https://claude.ai/artifact/EHTdShJCSUbCYMAm5qHAVM) | memory note `electron-on-one-page.md` |
| [Lorentz invariance and strain](https://claude.ai/artifact/CKeSsVxms3FwqK3H7Vd27w) | memory note `lorentz-invariance-by-strain.md` |
| [The audit of December 23](https://claude.ai/artifact/V9mApHUdb6r54qF6u58Wrx), [the checks since](https://claude.ai/artifact/YaaTyedq7eYzTii1PHda4a) | the independent checks |
