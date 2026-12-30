# M2: the bench and the tester

The build repeats. The tester noticed 25 of my 61 wrong values.

1. **BY LABEL: neat rows need no trim** (`result.md`, point 5). `rows.py` types the ratio as 1.0 and took the setting "hop" away. With hop back, no test fails. The bench still runs rows whose clock simply runs, with a lag of 1/12, 1/24, 1/36. With time in steps like steps along the rows I get 1/6, 1/8, 1/9. So T9 and T10 test the old drawing.
   Replace by: "ONE TRIM GAVE WAY TO A RULE THAT IS PUT IN. The law treats a time step like a step along the rows, for light and electron alike. Nothing in the rows makes that rule, and no test has run it yet."

2. **FALLS: trims count as checked.** On our voxels I typed top speed, gravity's pace and equal fall as 1.01. No test changed, and T14 still says "set by hand to 19 digits". In T6, add to `far`:
   `+ [k for k, o in boxes.items() if o['kind'] == 'exact' and k != 'x_strong' and o['final'] in ('calculate', 'calibrate') and abs(o['value'] - L.XBY[k]['value']) > max(L.XBY[k]['num'], 4e-16)]`

3. **FALLS: "Four have a miss, as they should".** Not mended: eleven of my twelve wrong values there pass, even magnesium oxide's shear times 100. Name each miss (magnesium oxide c44 -0.3886; copper heat 0.075, ratio 0.0955; sodium stiff -0.7643; argon heat 0.0212, hot -0.1337, prandtl -0.0206), allow 0.005, let the rest hit. That caught all twelve.

4. **STANDS ONLY IF it says "on the foams": "holds every wall and seam against its own shape".** For cubes `bench()` types `shape=0.0`. One direction's capacitor 0.1 percent off passes, and so do all coils times 100 with capacitors over 100, though T16 says 1/137 was asked "on the bench". Replace `0.0` by `float(max(np.abs(n.C - 1).max(), np.abs(n.L - 1).max()))`.
   Mends 2 to 4 leave real materials and the eight kinds clean.

5. **FALLS: `regime()` is still untouched.** No test calls it. Of my four breaks the page's own sentences saw three.

6. **FALLS: "calculated" still can't appear in a clean build.** T12 fails any untied one, and a named tie prints "tied". Write beside the count: "A clean build would say 'tied', and none is."

7. **Unguarded: the map and METER.** Two neutrino readings marked as met on neat rows turn seven boxes to "calibrate". All fifteen leaning numbers asked at the electron's weight turn ten. Nothing objects, a build only lists the moves.

**Noticed, of my wrong values:** foams 10 of 11 (3e-7 is under the limit), cubes' strengths 2 of 8, third wave, four waves, other lag and open loop 4 of 4 (one by a crash), top speed and trims 1 of 5, a setting said to be fixed 3 of 4, map, METER and `regime()` 0 of 8, tau 10 percent heavy 0 of 1, rest, noise and dark part 2 of 4, real materials 3 of 16.

**STANDS: light's lag** on cubes and Kelvin's foam. The random foam has none. **STANDS ONLY IF other readings help: the count of waves.** With coils on two of three sorts of square it still says two. Pace and lag catch it.

**STANDS: the build repeats.** Boxes, own values, tests, breaks and `index.html` are the same byte for byte. The fingerprint differs (5b1f4e744c25), I infer because it hashes `history/`, which I lacked. Leave that out.

**What 398 passes are worth.** 199 are copies, 82 only guard the program (48 are both), 18 more pass by a constant or by words. Of the 147 left, by my judgment, nine meet an outside value. They show a program that agrees with itself, nothing about the vacuum.

## Standing section
Assumed: small signal, no loss, free waves. Borrowed: known physics' law, the grid's stepped time, another thread's exact lag and home voltage. By label: "forbids two top speeds". Opposite tried: the electron's step alone one percent off puts its top speed one percent off; both off alike keeps one speed. One shared rule does it, not four like directions.

## Not checked
Kelvin's fractions, the wave count's proof, sky fits, mends on tricks, fresh map copies (I ran `--as-is`).
