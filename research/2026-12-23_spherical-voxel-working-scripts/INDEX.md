# Working scripts and saved outputs of the spherical-voxel program: index

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Kind: a record, not a result.
No claim about the medium is made in this folder. Hypothesis level throughout, as in the
notes these files belong to.

**What this is.** The scripts that produced the figures in this branch's notes, and the
outputs they saved, copied as they stood on 2026-12-23 from the working store into this
folder: 240 files, 2.5 MB. Added on Grant's word (typed, 2026-12-23 01:23Z: "Go", in answer
to an offer to add the toy scripts and outputs to the branch as new files). Until now only
the notes were on the branch.

## 1. How to read these files

1. **As-run records.** Nothing was run again in adding them and no script was changed.
   What was renamed or left out is in section 3.
2. **Paths are those of the machine the scripts ran on.** Three kinds appear: a working
   folder under /tmp/calc that no longer exists; the repository's checkout at
   /home/user/ave-core; and the working store at /mnt/project-files/contact-pattern, which
   is the folder `research/2026-12-23_spherical-voxel-working-scripts/contact-pattern/`
   here. Section 2 lists the scripts each kind affects.
3. **What the scripts need.** numpy in most; scipy and mpmath in some. Four folders
   hold a small loader (corpus_loader.py) that imports the corpus's own net builder from
   `src/ave/topological/srs_dec.py` and `src/ave/core/chiral_lattice.py` to build the srs
   net and its whole-number tables. It steps nothing in time and runs no engine.
4. **What was stepped in time.** On this branch's medium, one folder only:
   `research/2026-12-23_spherical-voxel-working-scripts/derivation-04/run/`, a standalone
   calculation that is not the engine, run once on Grant's choice by card (2026-12-21
   22:41Z, "Run it once, off the engine"). That go-ahead is used. The toy folder holds
   time-stepped toys too (section 6). Everything else is linear algebra on fixed tables,
   sums, quadrature and exact arithmetic.
5. **Repeated helpers.** Some helper scripts sit byte for byte in several folders, so
   that each folder could be run alone: br_dress.py (five folders), corpus_loader.py and
   cp_bloch.py (four), sg_algebra.py (three), lk_field.py (two). Checked by checksum
   today.
6. **Generators.** Three scripts (mknote.py, mknote_ring.py, mknote_holder.py) fill a
   result note from a stored output and a template, and copy the frozen lines from the
   frozen note. The first two write the result note in place, at the checkout path of
   item 2.

## 2. Known gaps

An independent check of this branch's records (2026-12-23) found the first four; each
was confirmed here by search before being listed.

- **Seven scripts do not run as saved**, because they point at the working folder of
  item 2: cl_hub.py (cluster); ring_tests.py, ring_extra.py, ring_extra2.py (ring-alone);
  d4r_static.py, d4r_tip.py, d4r_valid.py (derivation-04/run). The three ring scripts
  import br_dress from that folder; the file of the same name in the big-ratio folder is
  the same file, byte for byte.
- **Three saved outputs have no saved script**: sp_b_extra3.json and sp_b_extra4.json
  (spin-sphere), rs_table.json (rings). The independent check reports that it recomputed
  their figures and that they agree; that has not been repeated here.
- **Two folders hold scripts and no outputs**: derivation-01 and derivation-02. Their
  figures were printed and copied into the notes, not saved.
- **One test's counts do not reproduce exactly.** In ring_tests.py the test by
  whole-number minors picks its minors at random; the independent check's rerun reached
  the same verdicts with different counts.
- **Nine more scripts name the checkout or the working store** and so run only with those
  paths in place: the copies of corpus_loader.py (one in each folder that has it), mknote.py, mknote_ring.py,
  cl_cell.py, ee_numbers.py, sv_checks.py.
- **One script saves nothing.** level_identities_check.py (holder) prints its figures;
  they are in the note it belongs to.
- **The outputs at the top of the contact-pattern folder** were saved by redirecting what
  each script prints, so no script names them. They are matched to scripts in section 4
  by name.

## 3. Renamed and left out

- Renamed: the two files run.log (holder, ring-alone) are stored as run_log.txt, because
  the repository ignores files ending in .log. The level check was given its present
  name when it was stored.
- Left out: 46 empty error files of the derivation-4 run (zero bytes each); compiled
  caches; two superseded drafts of notes whose final forms are on the branch; the
  interactive pictures and the search of the repository's history, which are not scripts
  behind any note here and stay in the working store.

## 4. The contact-pattern medium

Folder `research/2026-12-23_spherical-voxel-working-scripts/contact-pattern/`. Scripts and
outputs for the medium with one number on each contact of the srs net.

### 4.1 Top of the folder: waves and charge count

Belongs to `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`.

| File | What it is |
|---|---|
| corpus_loader.py | Loads the corpus's net builder and whole-number tables as they stand |
| cp_struct.py | Structure of the srs net with its ten-rings: counts, cells, the net of cells |
| struct_L3.json, struct_L4.json | Its output for blocks of side 3 and 4 |
| cp_bloch.py | The medium in wave-vector form; a helper for the scripts below and in later folders |
| cp_waves.py, waves.json | Wave count: the six frequencies at each wave vector, and its output |
| cp_waves2.py, waves2.json | Extra read-outs for the wave count, and its output |
| cp_charge.py, charge.json | Charge count, static part, and its output |
| cp_angle.py, angle.json | With the number read as an angle: a row of rings each holding one whole turn, and its output |
| cp_angle_whole.py, angle_whole.json | Extra: whether two rows of rings joining the same two cells differ by whole turns, and its output |

### 4.2 Later steps, one folder each

| Folder | Belongs to | Files |
|---|---|---|
| lock | `research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md` | lk_block.py with block.json (one unit of count on the corpus's block of 512 spheres); lk_field.py with field.json (one unit on the unbounded net); lk_extra.py with extra.json (extra read-out) |
| whole-turns | `research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md` | wh_sums.py with sums.json (the sums behind its tests H2 to H6); helpers corpus_loader.py, cp_bloch.py, lk_field.py |
| sphere-angle | `research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md` | sa_sums.py with sums.json (the sums behind S2 to S6); helpers corpus_loader.py, cp_bloch.py |
| spin | `research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md` | sp_sums.py with sums.json; helpers corpus_loader.py, cp_bloch.py |
| cluster | `research/2026-12-22_contact-pattern-medium-small-cluster-exact-levels_result.md` | cl_ring.py with ring.json (exact levels on a ring of ten); cl_lock.py with lock.json (how well a lone ring holds its spheres' angles in step); cl_cell.py with cell.json (star of four, and one cell); cl_hub.py (a read-out that reuses the cell script; does not run as saved) |
| ee | `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md` | ee_numbers.py with ee_numbers.json (element values; static arithmetic and one geometric sum) |
| survey | `research/2026-12-22_published-results-for-media-of-this-kind_result.md` | sv_checks.py with sv_checks.json (arithmetic and the eigenvalues of one fixed 4 by 4 matrix) |
| ten | `research/2026-12-22_ten-spheres-trapped-sphere-tetrahedron-and-23_note.md` | ten_geom.py with ten_geom.json (static geometry of ten spheres round one); ten_group.py with ten_group.json (group checks on small fixed matrices); ten_numbers.py with ten_numbers.json (arithmetic); ten_hand2.py (a handedness check that prints only) |
| backreact | `research/2026-12-22_contact-pattern-medium-back-reaction-of-light-on-the-moving-unit_result.md` | br_dress.py with br_L6_8_10.json (the frozen sums, blocks of side 6, 8, 10); br_extra.py with br_extra.json, br_extra2.py with br_extra2.json, br_gauge.py with br_gauge.json (extras off the frozen list) |
| ratios | `research/2026-12-22_impedance-ratios-geometry-identification-or-coincidence_note.md` | ratios.py with ratios.json (arithmetic, including how cheaply plain expressions reach one per cent) |
| sign | `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md` | sg_algebra.py with sg_algebra.json (exact sign algebra on closed blocks); sg_levels.py with sg_levels.json (tests X7, X8, Y1 to Y3); sg_extra.py with sg_extra.json (extras); helper br_dress.py |
| rings | `research/2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_result.md` | rs_list.py with rs_list.json (the list of patterns, exact arithmetic modulo 2); rs_levels.py with rs_levels.json (one unit's levels for each pattern); rs_sea.py with rs_sea.json (the half-filled sea); rs_extra.py with rs_extra.json (extra); rs_table.json (no saved script; the independent check names it as the only saved source of one row of the table in the note's section 3.1); helpers br_dress.py, sg_algebra.py |
| spin-sphere | `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md` | sp_a.py with sp_a.json (reading A); sp_b.py with sp_b_levels.json (reading B, stage 1); sp_b_sea.py with sp_b_sea.json (reading B, stage 2, the frozen sea search); sp_b_extra.py with sp_b_extra.json and sp_b_extra2.py with sp_b_extra2.json (extras off the frozen list); sp_b_extra3.json, sp_b_extra4.json (no saved script); helpers br_dress.py, sg_algebra.py |
| big-ratio | `research/2026-12-22_what-law-gives-the-big-ratio_result.md` | br_tests.py with br_tests.json (the frozen tests); br_extra.py with br_extra.json (extras); mknote.py and note_tpl.md (generator and template of the result note); helper br_dress.py |
| flywheel | `research/2026-12-23_flywheel-saturation-network-equations-and-mapping-to-known-physics_note.md` | fly.py with fly.json (identities and scalings; no model) |
| eom | `research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md` | eom_check.py with eom_check.json (cross-checks on fixed tables) |
| ring-alone | `research/2026-12-23_a-ring-that-can-slip-alone_result.md` | ring_tests.py with ring_tests.json (the frozen tests); ring_extra.py with ring_extra.json and ring_extra2.py (cross-checks beside the frozen list); run_log.txt (what the tests printed); mknote_ring.py and ring_note_tpl.md (generator and template). The three ring scripts do not run as saved |
| holder | `research/2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_result.md` | holder_tests.py with holder_tests.json (the frozen tests, on paper: identities at random field values, quadratures, roots, one exact rank); run_log.txt; mknote_holder.py, holder_note_tpl.md and holder_tests_filled.json (generator, template, and the derived figures the generator wrote). level_identities_check.py belongs to `research/2026-12-23_where-the-43-kv-level-comes-from-and-what-the-vacuum-data-sheet-gives_note.md` (the identities for the 43.65 kV level and the one-cell arithmetic) |
| three-questions | `research/2026-12-23_coupling-between-rings-toroids-and-the-short-circuit_note.md` | toroid_check.py with toroid_L3.json and toroid_L4.json (a static count of the closed loops of flux on the net, and of two forms of coupling between rings); tq_arith.py with tq_arith.json (ratios of figures already on the branch); mknote_threeq.py, threeq_note_tpl.md and tq_arith_filled.json (generator, template and the figures it wrote); helper corpus_loader.py. Added after the first copy, with its note |
| electron-object | `research/2026-12-23_the-electrons-object-defined-from-first-principles_result.md` | eobj_tests.py with eobj_tests.json (the tests fixed beforehand: products of frames round a loop, the shortest closed chain on the net, first and second differences of two neighbour laws on rings of 7 to 14, and counts and searches on cages of four, seven, eight and twelve round one sphere); eobj_extra.py with eobj_extra.json (three checks added after the tests were run); eobj_mknote.py, eobj_note_tpl.md and eobj_tests_filled.json (generator, template and the figures it wrote); helper corpus_loader.py. This step is not on the contact-pattern medium: it puts a full frame on each sphere. Added after the first copy, with its note |
| cage-of-seven | `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md` | cage_tests.py with cage_tests.json and run_log.txt (the tests fixed beforehand: sums over fixed frames, and static searches for the resting states of seven, eight and twelve round one under three neighbour laws); cage_extra.py with cage_extra.json (two checks added after the tests were run: the axis of the turns in the one state found with a sign built in, and the chain of seven with no trapped sphere); cage_mknote.py, cage_note_tpl.md and cage_tests_filled.json (generator, template and the figures it wrote). Not on the contact-pattern medium and not on the net: a full frame on each sphere of one cage. Added after the first copy, with its note |
| rolling-cage | `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md` | roll_tests.py with roll_tests.json and run_log.txt (the tests fixed beforehand: ranks of the tables of rolling conditions for 201 arrangements of seven round one and 201 of eight, centres held and centres free, twist free and gripped, with the bare chains, four, flat six and twelve round one, and the vibration rates of the locked cage); roll_extra.py with roll_extra.json and run_log_extra.txt (additions made after the tests were run: conditions against freedoms, three to six and nine and ten round one, one contact opened, six round one in two triangles, and a two-colouring of the srs net, which loads the net builder through the electron-object folder's corpus_loader.py); roll_mknote.py, roll_note_tpl.md and roll_tests_filled.json (generator, template and the figures it wrote). roll_tests.py reads the stored arrangement of seven from the electron-object folder. Not on the net, apart from the two-colouring. Added after the first copy, with its note |
| cage-store | `research/2026-12-23_what-a-locked-cage-can-store-a-contact-that-re-seats-and-what-is-kept_result.md` | store_tests.py with store_tests.json and run_log.txt (the tests fixed beforehand: for the same 201 arrangements of seven round one and 201 of eight as the rolling-cage folder, rebuilt by its code and seed, the number of strain patterns kept alone and with centres held, the kept fraction of a unit re-seat, the forces on the hold, the one state eight keeps alone, cages with one more touch, the shell of twelve, and twist gripped); store_extra.py with store_extra.json and run_log_extra.txt (additions made after the tests were run: the smallest clusters, the kept fraction in a cage with one more touch, a sideways step on eight, the spread inside one cage); store_mknote.py, store_note_tpl.md and store_tests_filled.json (the result note is filled from the stored output by these). Runs as saved from its own folder; needs the rolling-cage and electron-object folders beside it. Static: ranks and null vectors of fixed tables, and static searches for arrangements. |
| trapped-wave | `research/2026-12-23_a-trapped-wave-on-the-inner-voxels-surface-what-the-cage-picks-and-what-it-does-not_result.md` | wave_tests.py with wave_tests.json and run_log.txt (the tests fixed beforehand: counts of untouched patterns of each kind of wave on the trapped sphere for the same 201 arrangements of seven round one and 201 of eight as the cage-store folder, the antiprism and the prism; the lowest untouched patterns and their shares by waves round an axis; what a swelling of the trapped sphere does to each cage alone; the balance and the moving box as exact rational algebra; the rates of a thin skin by quadrature); run_log_first_attempt.txt (a first attempt that stopped on its own frame check before any figure); wave_extra.py with wave_extra.json and run_log_extra.txt (added after: the one arrangement with nearly opposite contacts, the spread of the swelling response); published_table_check.json (the rates against a published table); wave_mknote.py (writes the result note from these). Runs as saved; needs the cage-store and rolling-cage folders beside it. |
| roll-and-agree | `research/2026-12-23_roll-and-agree-together-on-the-cage-kept-by-rolling-weighed-by-agreement-and-nothing-picked_result.md` | both_tests.py with both_tests.json, both_T5_list.json and run_log.txt (the tests fixed beforehand: the frame law of the cage-of-seven folder and the rolling tables of the cage-store folder on the same 201 arrangements of seven and of eight, 20 settings in space; wound patterns, the grip at which rolling keeps them, the forces that hold the (2,3) of the earlier notes, a static search for no-load patterns from 3000 starts, eight round one, and small turns at the all-agree state); both_mknote.py (writes the result note from these). Runs as saved; needs the cage-store, rolling-cage and cage-of-seven folders beside it. As run, the long list of the search was written inside both_tests.json and moved to its own file afterwards; the script as saved writes it apart. |
| pick-one | `research/2026-12-23_what-picks-one-pattern-on-the-cage-the-sign-and-least-weight-pick-one-on-an-incomplete-list_result.md` | pick_tests.py with pick_tests.json, pick_list.json and run_log.txt (the tests fixed beforehand: the signs of the seven triangles along random paths and their count; the least energy with the chain's sign reversed; the best motion of space that steps the chain one place, for the 201 arrangements of seven and the regular zigzag of eight; a static search inside the even patterns and the eight patterns built by formula; four static searches of 3000 starts for no-load patterns of the whole cage on four processes; what each rule leaves); pick_mknote.py (writes the result note from these). pick_list.json keeps every single pattern found with its frames and at most three members of the families at each level. Runs as saved; needs the cage-store, cage-of-seven and roll-and-agree folders beside it. |

## 5. Derivations 1 to 4 on the first medium

| Folder | Belongs to | Files |
|---|---|---|
| `research/2026-12-23_spherical-voxel-working-scripts/derivation-01/` | `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md` | d1.py (small-signal waves of a sphere packing with a four-stiffness contact law); d1_chk.py, d1_extra.py, d1_free.py, d1_more.py, d1_rot.py, d1_srsR.py (its checks and read-outs). No saved outputs |
| same folder | `research/2026-12-21_derivation-01-attempt-2-non-handed-nets_result.md` | d1b.py (rotation-only gear model on three nets); d1b_cnt.py, d1b_t5.py (frozen read-outs to more digits); d1b_g.py, d1b_geom.py, d1b_hel.py, d1b_planes.py (checks outside the frozen tests). No saved outputs |
| `research/2026-12-23_spherical-voxel-working-scripts/derivation-02/` | `research/2026-12-21_derivation-02-first-nonlinearity_result.md` | d2.py (first nonlinearity from contact geometry); d2f.py (where the 7 and the 4 come from). No saved outputs |
| `research/2026-12-23_spherical-voxel-working-scripts/derivation-03/` | `research/2026-12-21_derivation-03-far-field-of-a-winding_result.md` | d3.py with d3_out.txt (states of self-stress of the rolling conditions); d3b.py with d3b_out.txt (extra read-outs, not in the frozen method) |
| `research/2026-12-23_spherical-voxel-working-scripts/derivation-04/` | `research/2026-12-21_derivation-04-turning-lock_result.md` | d4.py with d4_out.txt (paper part: the 24 frequency branches); d4b.py with d4b_out.txt (the flat branches) |
| `research/2026-12-23_spherical-voxel-working-scripts/derivation-04/run/` | `research/2026-12-21_derivation-04-turning-lock-run_result.md` | d4r.py (the standalone time-stepped script as it stood at the end); d4r_asfirstbatch.py (as it stood for the first batch) and d4r_print_only_changes.diff (the difference between the two); batch1.txt to batch4.txt (the runs asked for in each batch); the folder runs (46 run records: b1_1 to b1_12, b2_1 to b2_8, b3_1 to b3_12, b4_1 to b4_14, all .json); v1.json, v2.json (the two validations); d4r_out.txt (the printed read-outs); d4r_show.py, d4r_tip.py, d4r_valid.py (read-outs of the run records); d4r_static.py (static checks of the run script, nothing stepped). Three of these do not run as saved |
| `research/2026-12-23_spherical-voxel-working-scripts/bulk-to-shear/` | `research/2026-12-23_which-packing-gives-bulk-twice-shear-not-by-packing-fraction-and-on-none-of-five-nets-while-direction-free_result.md` | kg_tests.py with kg_tests.json and run_log.txt (the tests fixed beforehand: the elastic constants of equal touching spheres on the face-centred, body-centred, simple cubic, diamond and srs nets from sums over contacts and one linear solve, and static root searches for stiffnesses that make the bulk twice the shear; it loads the contact rows of d1.py and takes that file's path as its first argument); kg_extra.py with kg_extra.json and extra_log.txt (added after the tests were worked: closed forms checked at random stiffnesses, the bound on the direction-free set, direction-averaged figures); kg_mknote.py (writes the result note from the stored output). Runs as saved |
| `research/2026-12-23_spherical-voxel-working-scripts/push-pull-hand/` | `research/2026-12-23_the-push-pull-wave-carries-a-turn-of-one-sense-on-the-loose-net-and-it-fades-once-gripped_result.md` | hand_tests.py with hand_tests.json and run_log.txt (the tests fixed beforehand: wave vectors of touching spheres with centres free on srs, its mirror image and four nets with no hand, and the turn the push-pull wave carries about its line of travel; it loads d1.py and takes that file's path as its first argument); hand_extra.py with hand_extra.json and extra_log.txt (added after the tests were worked: closed forms against the turning inertia, the rest frequency a grip gives the loose motions, the screw number across it); hand_mknote.py (writes the result note from the stored output). Runs as saved |
| `research/2026-12-23_spherical-voxel-working-scripts/coupling/` | `research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-light-sees-a-delay-and-an-impedance-and-spacing-alone-gives-half_result.md` | couple_tests.py with couple_tests.json and run_log.txt (the tests fixed beforehand: frequencies of light on a closed row of layers of the srs contact pattern with a step in its two constants, against the two-line formula; it loads cp_bloch.py from the contact-pattern folder, given as its first argument, which reads the corpus's net builder); couple_mknote.py (writes the result note from the stored output). Runs as saved |
| `research/2026-12-23_spherical-voxel-working-scripts/contact-delay/` | `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md` | delay_table.py with delay_table.json and run_log.txt (arithmetic only: for eight readings of the number on a contact, the powers of the spacing with which its stiffness and inertia go, and from them the shift of the fine-structure constant, the slowing of clocks and the slowing of light; the sizes reported for the one reading that passes); delay_mknote.py (writes the result note from the stored output). Runs as saved |
| `research/2026-12-23_spherical-voxel-working-scripts/spacing-near-mass/` | `research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md` | closing_tests.py with closing_tests.json and run_log.txt (static linear algebra on the regular net: balance at each sphere; the 12 by 12 second-order energy of a net of fixed pulls over the zone; the shifts round an extra pull on one contact by a sum over wave-vectors; the one-over-distance law for a variable on each sphere; needs the folder holding cp_bloch.py as its first argument); closing_extra.py with closing_extra.json and extra_log.txt (added after the tests: where the free motions lie and what they are, the lowest motion along lines, the two sideways long waves and their split); closing_mknote.py (writes the result note from the stored outputs). Runs as saved |
| `research/2026-12-23_spherical-voxel-working-scripts/level/` | `research/2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md` | level_tests.py with level_tests.json and run_log.txt (least values of three written link laws in boxes of three sizes; the 12 by 12 matrix of small motions on srs and the 3 by 3 one on the face-centred net, for links with a pull and a lengthwise stiffness; long-wave moduli; a 12 by 12 by 12 grid count of wave-vectors that fail to hold; arithmetic on the published rates entered in the script). level_extra.py with level_extra.json and extra_log.txt (added after the tests: how soft srs is at small slopes). level_mknote.py and level_note_template.txt fill the result note from the stored outputs. Usage: level_tests.py <folder holding cp_bloch.py> <out json>. Runs in a few seconds. Static only. |
| `research/2026-12-23_spherical-voxel-working-scripts/outside-report/` | `research/2026-12-23_an-outside-report-on-equations-of-motion-compared-with-the-branch-where-it-agrees-what-it-adds-and-what-measurement-already-decides_note.md` | report_figures.py with report_figures.json and run_log.txt (the outside report's two field ceilings recomputed, a published energy scale turned into a field, and the split of the two sideways waves for five laws by a static linear solve); report_mknote.py with report_note_template.txt (fills the note). Runs as saved. Static arithmetic only. |
| `research/2026-12-23_spherical-voxel-working-scripts/core/` | `research/2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md` | core_tests.py with core_tests.json and run_log.txt (the nine tests: arithmetic on what a core keeps, a static response of srs with a preferred size by a sum over wave vectors, and frequencies of touching spheres with a contact whose squeeze is tied to its twist, on five nets); core_extra.py with core_extra.json and extra_log.txt (the reported sizes from two published figures); core_mknote.py with core_note_template.txt (fills the note). core_tests.py needs the path of derivation-01/d1.py. Runs as saved, in about 15 seconds. Static only. |
| `research/2026-12-23_spherical-voxel-working-scripts/sizes/` | `research/2026-12-23_which-nets-let-the-spheres-sizes-vary-six-contacts-or-fewer-can-follow-one-over-distance-every-net-carries-an-even-gradient-and-light-still-bends-by-half_result.md` | sizes_tests.py with sizes_tests.json and run_log.txt (the six tests: counts by rank at fixed wave vectors on five nets, two colours, turning a piece inside out, slow waves by direction, a one-over-distance change of sizes on finite pieces by a static least-squares solve, and sums along two lines of spheres; and the reported sizes); sizes_mknote.py with sizes_note_template.txt (fills the note). sizes_tests.py needs the path of derivation-01/d1.py. Runs as saved, in about 40 seconds. Static only. |
| `research/2026-12-23_spherical-voxel-working-scripts/wide/` | `research/2026-12-23_what-holds-a-wide-pattern-open-nothing-in-the-medium-as-it-stands-the-pattern-is-a-small-signal-only-a-kept-action-braces-it-and-the-weight-fixes-one-number_result.md` | wide_tests.py with wide_tests.json and run_log.txt (the seven fixed lines; usage: wide_tests.py, then the path of the contact-pattern script folder, the published-figures file and the output file; about one second); wide_published.json (three published figures looked up after the test note was committed, with their sources); wide_extra.py with wide_extra.json and extra_log.txt (items added after the tests: a closed form for the lattice's correction, the hollow's numbers, the next rung against a published search); wide_mknote.py and wide_note_template.txt (fill the note from the stored outputs). Static only. |
| `research/2026-12-23_spherical-voxel-working-scripts/ring/` | `research/2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic-flux-too-large-and-too-magnetic-electric-flux-at-the-electrons-length-a-pierced-voxel-only-the-seat-pair-making-a-gap_result.md` | ring_tests.py with ring_tests.json and run_log.txt (the nine fixed lines; usage: ring_tests.py, then the output file; about a second; identities, arithmetic, roots of fixed functions and the ranks of two small boundary matrices). ring_extra.py with ring_extra.json and extra_log.txt (figures added after the lines were worked, not tests; usage: ring_extra.py, then the first output file, then a second output file). ring_mknote.py with ring_note_template.txt (fills the result note from the two stored outputs; usage: the test note, the template, the output note, the test note's commit, the repository root, and the two output files). All run as saved. No time stepping and no relaxation. |
| `research/2026-12-23_spherical-voxel-working-scripts/rest/` | `research/2026-12-23_the-patterns-own-wave-and-its-rest-rate-a-spring-to-ground-or-a-link-between-two-partners-the-medium-lacks-the-partner-and-the-rate-is-put-in_result.md` | rest_tests.py with rest_tests.json and run_log.txt (the six fixed lines; usage: rest_tests.py, then the contact-pattern script folder, then the output file; about a second; identities, the net's static geometry, eigenvalues of four-by-four matrices, arithmetic). rest_mknote.py with rest_note_template.txt (fills the result note; usage: the test note, the template, the output note, the test note's commit, the repository root, the output file, and the ring step's second output file, from which one carried figure is read). Run as saved. No time stepping and no relaxation. |
| `research/2026-12-23_spherical-voxel-working-scripts/hands/` | `research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md` | hands_tests.py with hands_tests.json and run_log.txt (the fourteen fixed lines; usage: hands_tests.py, then the contact-pattern script folder, then the output file; about eight minutes on four cores; static geometry of eight arrangements of touching spheres, eigenvalues of fixed matrices of up to 32 rows over grids of wave vectors, least gaps by a static search, turning numbers by a fixed product of overlaps); run_log_first_pass_stopped.txt (the log of the first pass, stopped after about 40 seconds before any case had passed, because its least-gap check only sampled directions; the script as saved is the corrected one); hands_extra.py with hands_extra.json and extra_log.txt (the figures added after the tests, X1 to X7; usage: the contact-pattern script folder, then hands_tests.py, whose definitions it reads, then the output file; about a minute). hands_mknote.py with hands_note_template.txt (fills the result note; usage: the test note, the template, the output note, the test note's commit, the repository root, the two output files, and the log of the stopped first pass). hands_mkprereg.py with hands_prereg_template.txt (wrote the test note; usage: the output note, the template, the repository root; as first used it had the template's path written in, which is now its second argument, and it reproduces the committed test note exactly). Run as saved. No time stepping and no relaxation. |

## 6. The sphere-lock toys

Folder `research/2026-12-23_spherical-voxel-working-scripts/sphere-lock-toy/`. Five
standalone toys from a separate piece of work beside this branch. Each says in its own
header that it uses nothing from the corpus's engines. They belong to no result note on
this branch; their write-ups are not on it. Two notes here mention them: the definitions
note (`research/2026-12-22_electron-bulk-and-local-definitions-problem-and-solution-space_note.md`)
says that classical toys stepped in time exist beside the branch, and the flywheel note
discusses the wave toy and corrects one thing said about it. They were
not written in the work that produced the notes above; they were read before being added
and were not run again. The go-ahead for each run was given in that separate work and is
not recorded in these files, except toy 5's, which its expectations file quotes.

| Toy | Files |
|---|---|
| 1. How many nodes a (2,3) winding needs, and whether it survives relaxation | toy1_winding_23.py; toy1_output.txt, toy1_results.json |
| 2. Whether a hedgehog on four touching nodes survives being pushed from cell to cell | toy2_hedgehog_push.py; toy2_output.txt, toy2_results.json |
| 3. The same two tests with a coupling that falls with the local strain | toy3_backreaction.py; parts ring and lattice: toy3_ring_output.txt, toy3_ring_results.json, toy3_lattice_output.txt, toy3_lattice_results.json |
| 4. The same toy with inertia, stepped in time | toy4_inertia.py; parts waves, ring, leak, tops, field, knot: toy4_waves_output.txt, toy4_waves_results.json, toy4_ring_output.txt, toy4_ring_results.json, toy4_leak_output.txt, toy4_leak_results.json, toy4_tops_output.txt, toy4_tops_results.json, toy4_field_output.txt, toy4_field_results.json, toy4_knot_output.txt, toy4_knot_results.json |
| 5. A classical wave with a rest frequency on a line of sites, stepped in time | toy5_expectations.txt (written before the script); toy5_wave.py; parts relation, push, moving: toy5_relation_output.txt, toy5_relation_results.json, toy5_push_output.txt, toy5_push_results.json, toy5_moving_output.txt, toy5_moving_results.json; toy5_moving_output_first_pass.txt (the first output of the moving part, kept; the script's own text says a sign error in the torque was the only change); toy5_followup.py with toy5_followup_output.txt and toy5_followup_results.json (checks made after the results were seen, marked as such) |

## 7. What this folder does not change

No file that exists on main is edited by adding it. No new calculation was made. The
verdicts in the notes rest on the notes' own tables; these files are the means to check
them. A script that does not run as saved is listed as such above and is left as it was.
