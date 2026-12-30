# Bullet Cluster review, 2026-12-30

Review: https://claude.ai/artifact/JsoDAcHfVJJUfgbKEsRwm8 (private). AVE-Core read at `f16a83ea`, nothing changed in it.

First round, pass lines fixed before the first run:
- `bullet_check.py [folder]`: the measured gas and stars in AVE-Core's halo rule, four ways, plus a control that passes. Pass lines are in its header. Writes `results.json` and `maps.npz`. About 4 seconds.
- `sensitivity.py [folder]`: how far the verdict leans on my choices, and the July script's own masses. About 45 seconds.
- `side_checks.py`: a gas-rich galaxy, energies, delays, the tabletop coil.

Second round, "a halo for every galaxy, simply added" (Volume 3, line 212). Added after the first round had failed, same pass lines:
- `per_galaxy.py`, `per_galaxy_window.py`, `per_galaxy_two_part.py`: every galaxy and each gas cloud has its own halo. The weight of one galaxy, the spread and the brightest galaxy are scanned. 16 to 35 seconds each.
- `galaxies_only.py`: the same, but the gas gets no halo. With made-up equal galaxies of 3 to 10e10 suns this passes, so it had to be tried on real ones:
- `real_galaxies.py`: the 72 members with measured brightness (`barrena2002_members.tsv`, from astro-ph/0202323), then completed to I = 20, then with the faint ones. No free number.
- `ceiling.py`: one halo against the hand formula, and the most the rule can add at one place (0.62 a0) against what the lens asks for.
- `draw_maps.py maps.npz listed_map.npz picture.png`: the picture in the review. `listed_map.npz` is `vis + build("listed", 2.0)` from `real_galaxies.py`.

Third round, the best case against each miss. Lines are in the header, written before the run (its "galaxies/gas" compares the two humps, not equal circles, so it isn't the fourth round's number):
- `counter_cases.py [folder]`: lighter or wider gas (18 settings), hot gas that cuts the halos (24 settings), how hard the gas was braked. About 2 minutes. Writes `counter_cases.json`.
- `counter_cases.py [folder] 1.163`: the same rule with a0 as large as 3.4 billion years ago, if it follows the expansion. Writes `counter_cases_a0.json`. Printed output of both: `out/counter_cases.txt`.

Fourth round, after the independent check (`/mnt/project-files/independent-audit/bullet-cluster-2026-12-30/CHECK.md`):
- `map_check.py FOLDER part`, part = `base`, `kept`, `stars`, `gal`, `dim`, `best` or `pulls`: every reading held against a published map (Bradac et al. 2006, astro-ph/0608408, Table 3: galaxies over gas 2.05 +- 0.22 in the small cluster, 1.51 +- 0.12 in the big one), a halo kept from before the collision, heavier stars, gas that dims the lens, and how hard the unseen part has to pull. 10 to 60 seconds a part. Writes `map_check_<part>.json`. Printed output of all: `out/map_check.txt`.
- `small_checks.py`: the largest ordinary pull by bullet core, the ceiling held everywhere, gravity's row in the energy books. Printed output: `out/small_checks.txt`.

Fifth round, after two fresh readers had gone over the changed review (`independent-audit/bullet-cluster-2026-12-30/readers/settle/`):
- `last_checks.py FOLDER part`, part = `kept`, `edge`, `stars`, `dim`, `cores`, `pull`, `energy`, `strain`, `loop`, `hotgas` or `bigsize`: their nine points run again. 5 to 60 seconds a part. Printed output of all: `out/last_checks.txt`.
- `round5/webb.py`: every reading against two lenses made from James Webb pictures, inside 80, 100, 150 and 250 kpc of the brightest galaxies. `round5/webb2_curves.py` reads the second one off its figure, `round5/webb_pull.py` gives the pull they need, `round5/gas_shares.py` a second galaxies-over-gas number from the second paper's gas shares.
- `round5/remnants.py`, `round5/stars_more.py`, `round5/heavy_share.py`, `round5/heavy_fit.py`: far heavier stars. `round5/strain_cross_check.py`: the price of a strain and who could pay, with plain formulas only. Printed output of all: `out/round5.txt`.
- Of this round the James Webb strengths, the heaviest stars and the payer of a strain have been read by nobody else yet.

Needs numpy, scipy and matplotlib (`round5/webb2_curves.py` needs Pillow). Nothing is imported from AVE-Core.

Result: no reading passes at the usual star weights, only the control does.
- NEAR THE GALAXIES THE JAMES WEBB LENSES ARE STRONGER THAN CLOWE'S: 0.50 +- 0.02 and 0.42 +- 0.03 (2503.21870, by Table I of 2606.19454), 0.59 and 0.51 (2601.22245, Fig. 8; its big-cluster curve is centered on the southern bright galaxy, everything else here on the northern one, as in Clowe's Table 2), where Clowe's weak-bending map has 0.36 +- 0.06 and 0.20 +- 0.05. Against them every reading is too weak at the small cluster: 0.35 at most, and then on the gas. The nearest miss has 40 to 60 % of what they show. Read as a law for one place, the rule can give at most 2.3 and 2.2e13 suns within 80 kpc of the two brightest galaxies, and they have 3.4 to 3.9 and 3.1 to 3.5.
- All visible matter: peaks on the gas, 0.19 and 0.12 where 0.36 +- 0.06 and 0.20 +- 0.05 are measured.
- Stars only: gas and galaxies come out level at the small cluster (0.104 against 0.103 after a 60 kpc blur; the first write-up said "on the galaxies", which was too strong), 0.10 and 0.07.
- A halo for every galaxy and each gas cloud: on the gas, 0.47 to 0.66 and 0.28 to 0.35.
- A halo for every real galaxy, none for the gas: the nearest miss. 0.35 to 0.53 and 0.19 to 0.26 (listed galaxies only to all faint ones counted), but at the small cluster the gas stands 5 to 12 % higher than the galaxies. (Until the fourth round this said 0.80 and 0.43. That count, "20" and "all" in `real_galaxies.py`, multiplies listed galaxies for ones that were missed, and the list already holds all the light the 2002 paper gives the small cluster. `map_check.py gal` has the count without that.)
- Galaxies over gas in equal circles, small cluster, measured 2.05 +- 0.22: plain gravity 0.48, all visible matter 0.60, stars only 0.90, July's way 0.66, every galaxy and gas cloud 0.74, every galaxy and none for the gas 0.85 to 0.91, my fitted lens 1.48, the same kind of lens fitted to the map 2.05.
- A halo kept from before the collision and PUT on the galaxies, as strong as AVE's rule makes it: 0.68 to 1.13, so level or just on the galaxies. It passes the three lines of the first round in 11 of 30 settings (21 of 30 in the check), but not the map. Three times as strong: 1.27. Every galaxy's own halo plus each gas cloud's kept one: 0.98 to 1.08. At the rule's ceiling all around: 1.26 at most in the shapes tried (an edge at 160 to 180 kpc).
- Passing with numbers set by hand. STARS 8 to 30 times heavier than Clowe's team counted get place and Clowe's strengths. At 46 (big) and 30 (small), the upper limits of 2606.19454, Bradac's two ratios are met too, just (1.6 and 1.4). James Webb's strengths take 60 (big) and 52 (small) times for the lighter lens and 74 and 64 for the heavier one (`heavy_fit.py`), and then the stars alone make four fifths of the lens. GAS THAT DIMS THE LENS: 17 of 56 settings get place and Clowe's strengths, one of them comes near Bradac's ratios, but the small cluster stays at 0.26 or less, too weak for James Webb. (Until the fifth round this said 8 to 20 times, and 19 of 84 settings with 2 on the map; that count held galaxies counted twice.)
- The pull a halo needs at 80 kpc from the small cluster's brightest galaxy: 1.0 a0 (Clowe), 3.6 (Bradac), 3.6 to 4.1 and 2.4 to 3.0 (the two James Webb lenses). AVE's rule gives 0.55.
- Who could pay for a strain that bends light by itself (James Webb's weight): 3.0e55 J within 250 kpc and 1.9e56 J within 800 kpc by Newton's formula. The small cluster's visible matter frees 1.6 to 4.1e55 J at most, falling together from 800 kpc. AVE-Core's own formula asks 7 times as much, or 88 times if its source law is taken as written, 4 pi included.
- The line "what is left at the gas after taking off the round humps" can't tell the cases apart: its errors are too large.
- Counter-cases: none moves the small cluster's lens onto the galaxies. Lighter or wider gas: galaxies to gas 0.84 to 1.01 (the fitted lens has 1.64). Hot gas as a shorted turn: 0.67 to 0.94, though the strength comes right in 10 of 24 settings. Larger a0: strengths up 4 to 8 %.
- Borrowed from known physics: that a halo bends light as weight does, that the lens's energy is its weight times c^2, that a loose strain runs at light's speed.
