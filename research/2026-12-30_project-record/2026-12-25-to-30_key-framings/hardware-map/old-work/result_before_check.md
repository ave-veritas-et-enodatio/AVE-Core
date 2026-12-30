# The sort of the old work, looked at for the map (step 11)

2026-12-29, 05:58Z to 06:20Z, thread "Document the key vacuum framings" (Claude). Paper and two programs of a few seconds. No try of the stop rule, nothing changed in AVE-Core. CHECKED BY NOBODY.
Whose choice: Grant's question of 05:10Z ("should we apply it to the work already done on voxels? And within AVE core?"). The sort is by the thread "Sort existing work by hardware kind" (`/mnt/project-files/existing-work-by-hardware-kind/`, page https://claude.ai/artifact/CzAtcTwUtDPhndhuYMUVDg). This file says what the map took over from it, and two things that go farther than the sort.

## Taken over
- The five ways to build space out of parts that last, with what each verdict rests on: tab "Hardware map", section "What does the old work rule out?".
- Five new rows in the map's table of choices: what's behind the parts, what the vacuum does near a mass, phases locked in step, what an electron is on parts, how much one part has to hold.
- Where AVE-Core sits, after reading the books' pages again at branch head 2de842f39e, read only.
- No mark on the map and no count of lines moved. Neat rows, line 9 (gravity), stays "open".

## 1. The weight of gravity's waves reaches gravity that is put in on top, too (`noise_weight.py`)
Light's own noise on cubic rows is 2.3876 hbar c/a a cube, 755,000 J at 1e-31 m. A gravity wave changes how strongly the links carry light, or it would bend nothing. So the noise answers to a stretch of the same volume, and it resists: 0.7117 hbar c/a^4 along the rows, 0.7723 slantwise (one natural way to lay the slant on cubes). That acts on gravity's waves as a weight, hbar sqrt(16 pi G mu)/c:

| Parts as wide as | Weight | Over the limit of 1.9e-23 eV | Stiffness too large by |
|---|---|---|---|
| 3.5e-29 m (the size the sort quotes, too wide for rows at rest) | 1.6e16 eV | 8e38 | 7e77 |
| 3.7e-31 m (the widest that rows at rest may be) | 1.4e20 eV | 7e42 | 5e85 |
| 1e-31 m (the size we quote) | 1.9e21 eV | 1e44 | 1e88 |

It doesn't matter who made gravity. So the third way, neat rows with gravity put in on top, needs a stiffness trimmed by hand to more than 85 digits. Matter's waves count the other way, so a cancelling is thinkable, and nothing known does it. A liquid doesn't hold a stretch and escapes. Smooth space escapes because its law makes every such stretch cost nothing. This is the usual trouble of a fixed grid with Einstein's law, only with our numbers.

## 2. A lean alone is not enough (`lean_toy.py`)
A chain of up to 1,600 equal parts that stands still and loses nothing. Each link is a coil and a capacitor of size 1, plus a lean v that carries waves inward: energy = sum of pi^2/2 + d^2/2 + v d (pi_l + pi_l+1)/2. The edge is where v = 1, at part 200. A wave packet (width 60, 42 parts to a wave) starts at part 700 and runs in. Propagated by a Taylor series of the exact propagator (order 36, step 0.5), the whole energy holds to 6 digits.

| Lean | Goes in | Comes back out of the middle |
|---|---|---|
| gentle: 1.5 at most, falling to nothing in the middle | all by t = 400 | from t = 700, all of it: 1.0000 at t = 1000, nothing left inside |
| steep: sqrt(210/(x+10)), 4.6 in the middle | all by t = 400 | from t = 700, 10.0 times what went in at t = 900, 221 times at t = 1300 and growing, while the inside goes just as far below zero |

Why: a lean can't hold waves shorter than 4 parts, because on a net the lean acts as sin k and turns round for the shortest ones. So a wave that has turned in the middle climbs out as a short one. With nothing lost and a fixed number of parts inside, all of it has to come out in the end, or be scrambled among the parts. The growth is what's in print as black hole lasers (hep-th/9806203, there for a stream and not for a net).
In Einstein's law time ends in the middle, so nothing gets back.
What the program of 1996 does (gr-qc/9607034, read again): it damps the waves ("dissipative time derivatives") and cuts the inside off at the edge. So it shows a hole on a grid that stays put, but not on a net that loses nothing.
2206.04138 (read again): of two nets along one line H1D2 lets a packet through, H1D1 throws it back, and H1D2 has no counterpart in three directions for a single half.
NOT WORKED: three directions, parts that act on each other, what the hole does when its inside goes below zero. What falls in could be scrambled and leak out as slowly as heat. Nobody has shown that on rows.

## 3. Half the bending: only if gravity is slowing ALONE
One factor for the whole pace of a part gives half (0.88 of 1.75 arcseconds). If the links weaken twice as much as the parts' own beat, rows at rest bend light in full. AVE-Core's books do (n = 1 + 2GM/c^2 r), so that strike misses them.

## 4. AVE-Core
Read again: relative-offset-principle.md (the crystal's rest frame exists, "it is the CMB-isotropy frame"), statistics-under-ave.md:110 ("a nonlocal deterministic hidden-variable theory"), refractive-index-of-gravity.md, ave-compactness-limit.md, black-holes-impedance-mismatch.md, and the claims clm-2bkp7v, clm-ir8h78, clm-x19btt, clm-zuf7g1, clm-rd9cjm. The sort quotes them rightly. Their mirror stands at 7GM/c^2, 3.5 times the edge's radius. GW250114's search looked from a tenth of the hole's mass length down, so it says nothing about a mirror that far out. The pulsar's radius does: 11.36 km (+0.95, -0.63) at 1.418 suns, where 7GM/c^2 is 14.7 km (2407.06789). Their answer is a star torn inside under a crust, not checked against a real one.

## Two slips in the sort's tables (told to that thread)
- strikes.tsv 16: 10.5 J belongs to parts 3.5e-29 m wide. At 1e-31 m it's 3,700 J, 4.5e16 electron weights (0.0116 hbar c/a, section 9QC).
- strikes.tsv 17: 1e39 belongs to 3.5e-29 m, see the table above.

## Energy
Sorting moves none. Rows at rest without a lean: in the wave, stored nothing, out all of it, no gap. Gentle lean: the same, a little later. Steep lean: more comes out than went in, and the inside goes below zero by the same amount, so the chain's books close, and whoever holds the lean up pays. What a lean costs nobody has worked out. Measured: over 99.6 percent stays in, stored as the hole's mass.
