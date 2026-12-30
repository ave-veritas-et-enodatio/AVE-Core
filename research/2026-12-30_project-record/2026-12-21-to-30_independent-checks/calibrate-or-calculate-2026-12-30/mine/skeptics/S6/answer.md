# S6: D19, D20, D21, D23

Run on copies of src3, with the map in audit62/src. My untouched build has the author's fingerprint (7e4711021ea3), the same test table and the same boxes. "Memory" marks what I didn't read in a file or work out.

| Claim | Verdict |
|---|---|
| D19 | HOLDS WITH A CHANGE. The counts are right. "Can't fail" is too strong for T10. "Go through all thirteen" holds on smooth space, not on every kind, and the draft leaves out that the page's own check caught all four |
| D20 | HOLDS WITH A CHANGE. The cures work, but they'd also fail a true find, and the list of picks turns the untouched sweep red |
| D21 | HOLDS WITH A CHANGE. All eight verdicts are right. Three things beside them aren't |
| D23 | HOLDS WITH A CHANGE. What's said is right, but it isn't complete |

## D19: the counts
376 passed, 66 not run. 26 + 34 + 34 + 8 + 18 + 2 = 122, right. 192 is right, too: that many passes on 16 kinds read word for word as rows' or our voxels'. 48 are in both groups. "Shown again" fits 12 of the 16 (same settings, same law). The other four (leaning, negative, hyperbolic, handed) were run with one setting more.

## D19: can they fail?
| Test | What trips it | Is "can't fail" fair? |
|---|---|---|
| T8 | No marks: 3,000 random sets, nonsense among them, 0 trips. A judge.py that forgets the open lines: fails | Yes for any material, law or map. It guards judge.py. A misspelt mark ("failed") counts as "runs" |
| T13 | Only build.py handing it "false". It always hands "true" | Yes |
| T12, real | Nothing. "Pass" is typed in. Copper with a factor 0.9131 picked by hand (and its file now expecting a hit) turns from a miss into a hit, and T12 says "from counts or angles" | Yes, and this one hurts |
| T3, nets | No setting: a size a million times larger or a capacitor below nought passes. A net program whose size decides who touches whom: fails | Yes for a material. It guards nets.py |
| T9, smooth | Nothing in a material. With light 1.3 times faster one way T9 passes, T4 fails | Yes |
| T10 | An empty payer trips it, and T1 as well. A blank space or "The rows pay themselves twice" passes | NO. It can fail, but only together with T1 |

So 88 can't fail for any material, law or map, and T10's 34 only repeat T1. T10 also passes a wrong line: graphene's energy is "electrons lifted over the gap", while its own file says there's no gap.
Hyperbolic rows: right. T9 puts plain cubes on the bench. With a skew of one half T9 still passes, T7 fails.

## D19: the four breaks
| Break | Old tests that notice | Page's own check |
|---|---|---|
| Color tied to the weak force, every kind | none on smooth space, links laid on it, readings, links alone. T5 on the 18 kinds with parts, by luck | notices |
| Electron's tie typed in, every kind | none (376 passed) | notices |
| Steepness typed in, smooth space | none (376 passed) | notices |
| Higgs from the top by a factor | none on rows, smooth space and the rest. T5 on our voxels and the uneven foam, by luck | notices |

"By luck": the tie holds only to some 10 digits there, and the two methods cut off at different places. With color tied they differ on rows in 206 of 1,004 sets.
The page's check is "No set of the 26 gives another one of them". UNFAIR: the draft leaves this out.
A second reason besides T5: T12 asks only for "calculate" and not for "follows".
True sentence: "88 of the 376 can't fail whatever the material, and T10's 34 only repeat T1. Four breaks pass all thirteen tests on smooth space. The page's own sentence check catches all four and puts a red box on top, but it isn't a test and doesn't stop the build."

## D20: the cures, tried
| | New T5 fails on | New T12 fails on |
|---|---|---|
| Untouched | 0 (real build, 376 passed) | 0 |
| Color tied | 22 (real build) | 20 (real build) |
| Electron's tie | 22 | 2 |
| Steepness | 4 | 2 |
| Higgs from top | 22 (2 of them by luck) | 21 |

("Real build": built with the cures in. The rest is read off the broken build's own tables.)
- T5 is the cure that counts. T12 misses the electron's tie on rows and voxels, because those boxes are hidden behind an open line.
- New T4 passes all eight real materials and fails water when I spoil its `expect`.
- With 2.78 on the list of picks, T12 fails on 20 kinds, because the proton "follows" there. That's right, but do D13 first and say so.
- THE CATCH: new T5 and T12 make the finding a demand. A kind that truly ties two numbers would fail. Today's T12 has that fault already. Let a file name the count or likeness that forces a tie (R2), and fail only ties without a name.
- They don't see a changed 2.78, a misspelt mark or T10's empty words.

## D21: the real materials (from memory)
Right: water's 1,497 m/s and 0.23 m/s, rock salt's and magnesium oxide's three stiffnesses, graphene's 2.29 percent, 120 and 109.47 degrees, 5.12 sides, h/2e, 25,812.8 ohm, copper's 2.23 against 2.44.
- The froth's 200 Pa is no known answer. Its source is "by hand", the same formula. And 0.05 N/m is about what a soap film pulls with BOTH faces. Then it's 100 Pa (quite sure). Relabel it as one face, or halve it. No mark moves.
- Copper's miss wasn't written down beforehand. X1 names only magnesium oxide, but result.md says both came "as expected".
- Graphene's gap, as above.
- Nothing reads `expect`, so "came out as expected" was checked by eye.

## D23: energy
Right: nothing moves on paper. 755,000 J is 2.388 times ħc over 1e-31 m (redone), and 3.7 million J fits 11.8 times. The clamp stores next to nothing at rest. Missing:
1. DARK ENERGY ITSELF, the only stored amount that's been measured: 5.25e-10 J in each cubic meter. If its level is steady, growing space adds 3.4e-27 W for each cubic meter. On paper its own pull pays (memory). Only the row for readings says so.
2. "An open bill on every kind" (result.md and page) goes against the page's own rows. Links with nothing under them: "books closed". Flashes: "nothing that lasts".
3. result.md gives light's share only. The page adds matter's waves, minus 39 to plus 8 million J a cube on rows. So even the sign is open.
4. The size of the bill: light's noise on rows is some 10^108 times dark energy's level, if gravity reads it.
5. Without the clamp the trough has no floor, so a part could give out energy without end. That belongs beside D9a.
Who pays: nobody for new parts, nobody for flashes' jolts. Both are named rightly.

## How sure
Counts, trips and breaks: certain, I ran them. The film's two faces, and who pays for dark energy: quite sure, from memory.
