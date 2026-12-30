# Blind sums, F4 (written before opening after_one_level.py, after_width.py, R3 or the papers; I had read SHEET.md, SHEET2.md and lines 55 to 115 of result.md)
Convention: a run holds N layers laid 0..N-1, the last twice at a distance g (one layer unless said). Layer thickness = link/1.414. Wall law for all three.
c is defined by pace - 1 = -(c/N)(wave number x link)^2. Programs: fold_light.py, run_pace.py, run_levels.py, run_long.py, split3.py, price.py.

1. LIGHT ITSELF (6 links in a layer, 6 between, 32 triangles a point, 6 squares at the fold; weight = dual area / area)
   edge 0.0253 (both waves), face's diagonal 0.0312 and 0.0305, body's diagonal 0.0327 (both). Same c/N from L=1 to 800, also when the wave is 100 times shorter than a run.
   So NOT the same as the plain wave (0.0417, 0.0469, 0.0486 here): light pays about two thirds. Its two waves differ by 2.4 percent of the miss off the edges and body's diagonals.
   Levels: a stretch's law is hermitian, eigenvalues >= 0 (to 5e-16) at 300 waves for each L; fades real. Two light levels + up to 3 that die within a layer.
   Unfolded, light's one-layer factor has negative ones for the heavy pair, two layers clean. Unfolded pace ahead 4.63e-4 K^4 on the body's diagonal.
   Electron: 0.236 edge, 0.256 face, 0.263 body for long runs (0.2145, 0.2353, 0.2422 at L=1).
   ALL these numbers hang on the gap g between twins: at g = 1/2 light 0.005 to 0.009, electron 0.146 to 0.160.
2. PRICE. Light less late than the electron, so light can fall into an electron pair, best with shares 0.82 and 0.18, twice as easily as with equal shares.
   3.05e15 eV: N > 7e8 at 1.6e-27 m (8e-19 m, 2.7e-27 s), 1.2e9 at 2.1e-27 m (1.8e-18 m, 6e-27 s), 3 at 1e-31 m.
   Crab: a late electron never sheds light. But late electrons can't glow up to 1e8 eV: N > 1.4e9 (0.6 mG) to 4e10 (0.11 mG) at 1.6e-27 m. Stricter than light's fall.
   Between 7e8 and 1e11 light is late in all, so it can't split in three: the link limit of 1.6e-27 m doesn't hold there as such.
   Hardest ray: at 1.6 and 2.1e-27 m nothing helps (the bulk's own fourth power fails already). At 1e-31 m: iron 2e7 (one nucleon) to 1.5e9, proton 2e14 (1.5e-17 m, 5e-26 s).
3. SPLITTING. Own rate from Euler and Heisenberg: weightless ends 1.332e-16 = 17 al^4/(2^7 3^6 5^3 pi^3) as for the dark carrier; square 4.42e-17; fourth power 8.49e-17
   (Gamma = C M^10/(m^8 k), M^2 = k^2 x miss of w^2). So 5e-14 is impossible, above the cap by 375. Link: 2.1e-27 (body), 2.4e-27 (mean) instead of 1.6 and 1.75.

Added after opening the author's program (not blind): his L is my N, twins one layer apart as here. Shares inside a proton moved to 0.0055 to 0.0072 (price_final.py). shape.py, table.py, tied.py written later.
