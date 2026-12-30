# WORK (blind part: foams)
Start Mon Dec 28 01:30:01 UTC 2026. Read only src/QUESTION.md. s = 1 everywhere, energies in beats.
foam.py (geometry, circuit, rotor), exact.py (exact foams). Checks passed: walls x way sum = 3.0000 per voxel in flat; rooms add up to the space (120,48: 1.00000); lowest light level x radius = 1.97 on 120 (smooth: 2).
Kelvin plain springs 11.82, not 11.65. By hand: the first cosine correction with e^2 = 4 pi/137 is 12*(0.985/8)*0.1138 = 0.168, giving 11.65. So the sheet's N looks like whole lines (1-cos at each seam).
wl.py: whole lines = 1-cos(flux) at each seam with e^2=4 pi/137, best soft (self-consistent) wave state, walls too small to hold a line cut loose, plus exact single-rotor correction. Kelvin gives 11.647 = the sheet's 11.65. So N in the sheet is whole-line noise; plain springs on Kelvin 11.82.
Production run prod.py started in background.
01:48 prod run done (4 rounds). Film slope on random foams -0.040 (0.003) of wall per Rs2 at every evening stage. rotor() cos table had NaN from the library's Mathieu function; replaced by own table.
01:55 fits (f_area.txt, f_plain.txt). Wall per voxel, slope per Rs2: thrown -0.042(1), evened 10: -0.0406(5), 60: -0.0401(6), 200: -0.040(2). Flat values 2.797, 2.7215, 2.689, 2.679.
Plain-spring noise slope: thrown -2.04(13), 10: -1.92(11), 60: -1.74(12), 200: -1.66..-2.04(16). Flat 21.1, 17.0, 14.5, 13.8 beats.
Now running whole lines (wlrun.py, same foams).
02:06 whole lines done. Slope: thrown -1.62(4) to -1.66(6); 10: -1.43..-1.49(3); 60: -1.32..-1.40(3); 200: -1.30..-1.47(6). Flat 16.60, 14.20, 12.83, 12.35 beats. Neighbours fall by 0.98 (thrown) to 0.92 per Rs2.
Spread of rooms (V-1)^2: 0.0205, 0.0043, 0.0023, 0.0019; slope +0.001..0.003 thrown, 0 +-0.0002 evened.
02:07 pure chance: whole -1.80..-1.85, plain -2.6..-2.9 (flat 20.9, 27.2). Flat facets instead of bent space: noise kappa smaller by 0.21-0.27; wall alone would look 0.018-0.027 smaller per Rs2 (then the room must be flat too, so not used).
Table kappa -> X = 7.09 sqrt(kappa): light alone, whole lines: thrown 1.64 -> 9.1; evened 1.46/1.36/1.38 -> 8.6/8.3/8.3; 120 against Kelvin 1.60 -> 9.0, A15 1.07 -> 7.3, C15 0.92 -> 6.8, FCC 0.28 -> 3.8; 48 against Kelvin -1.04 -> no size.
Film kappa/f: thrown .184, evened .177/.176/.175, chance .216, ball .149, 120 .19-.22, 48 .01-.03. Film alone X 2.5 (ball f .85) to 8.9 (120-Kelvin f 7).
Springy wall with a favourite way: |kappa| < 0.007 c, = 0.0000-0.0011 of its stiffness s2E''. Other springy walls -0.0018..-0.006 of the stiffness.
End Mon Dec 28 02:08:10 UTC 2026
