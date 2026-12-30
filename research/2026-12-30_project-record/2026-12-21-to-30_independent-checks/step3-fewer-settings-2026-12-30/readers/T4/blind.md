# T4 blind notes (written before opening the page or the programs; readings from memory, to be checked)
Numbers from blind_calc.py in this folder.

## Quark angle, two-coil rule
- Exact two-coil matrix [[0,a],[a,b]]: tan(angle) = root(md/ms), so sin(angle) = root(md/(md+ms)).
- md 4.70(7), ms 93.5(8): root(md/ms) = 0.2242. If the table's range is 90 % (I think it is), +-0.0012; if one sigma, +-0.0019.
- Exact form: tangent 0.2242 against Vus/Vud 0.2311(5): 5.4 off (range = 90 %) or 3.5 off (range = one sigma). About 3 % short.
- Short form (root(md/ms) read as Vus = 0.2250(7)): 0.4 to 0.6 off, a hit. So the verdict hangs on which form is asked.
- ms/md from FLAG: ms/mud 27.23(8) and mu/md 0.465(24): 19.9(3); same center, WIDER than the table's quotient. The tan rule wants 18.72(8). So the weak leg is mu/md. Older eta-to-3-pion values (Leutwyler 18.9(8)) would let the exact rule live. Must check.
- Load: down and strange have the same charge and color, so light's load and the strong load cancel in the ratio at leading order. No load moves the ratio; it's the same at rest-like scales and at the Z. Only the Higgs load, tiny for both.
- 1968 (Gatto, Sartori, Tonin; also Cabibbo and Maiani): the angle from the pion and kaon weights, from asking that a leading divergence cancel; not a two-coil matrix. Two-coil form with quark weights: 1977 (Weinberg; Wilczek and Zee; Fritzsch).
- Modern: Vus = |sin d cos u - e^(i turn) cos d sin u|, with root(mu/mc) = 0.045. Range 0.175 to 0.262. A published special case, turn 90 degrees, gives 0.2228 against 0.2250(7): about 1.6 off. With a free turn it saves nothing; with a set turn it's alive.
- Next pair root(ms/mb) = 0.137 against 0.041: factor 3.3.

## Neutrino
- Alpha mode (2,-1,-1)/root 6 kept as the first column: sin2(12) = 1 - 2/(3 cos2(13)) = 0.3182(4). JUNO first 0.3092(87): 1.03 off. A joint fit of about 0.309(7): 1.4 off. If the page says 2.3 it needs a newer reading.
- The rule fixes a whole column: TWO relations among the four turns (first turn from third; the free phase from the second and third). So it would save two settings, and has a second test: second turn 45 degrees means phase 90 or 270 degrees.
- +-0.0015 is JUNO's projected 0.5 % after about six years (from Aug 2025: about 2031), not now. At today's middle value that would be 6 off. A pass at +-0.0015 is not proof.

## Three ports
- No-loss two-port: sizes both ways equal (unitary), phases needn't be: gyrator. So "can't be one-way" is right for size, false for phase as worded.
- Kobayashi and Maskawa count phases left after every kind's reference has been freely turned. A gyrator between two coils goes away by turning one reference (90 degrees); around a closed loop it doesn't. So their count is the gyrator type (twist per tie, minus free references), summed round a mesh. How it shows is the circulator type (size), when paths interfere.
- Exact match of the circulator sentence: flavor swapping of neutrinos. Two flavors no loss: P(a to b) = P(b to a) always. Three: one common difference round the ring (my random three-port: -0.3632 on all three pairs).
- Counter: a two-port WITH loss can be one-way in size (isolator). Nature does it: neutral kaons and antikaons, two states that decay.
- Count: independent one-way sizes of a no-loss N-port = 0, 1, 3, 6 for N = 2..5 (rank computed) = (N-1)(N-2)/2. Same as the meshes of N coils tied all to all, since the one-way flows must balance at every port (Kirchhoff).
- Coils: in the frame where up kinds are the reference, the down kinds' weight-squared matrix is N coils tied all to all, N(N-1)/2 ties each with a twist, N-1 references free: (N-1)(N-2)/2. So it's the same count, not a coincidence, for THAT net.
- Quark net (N up against N down): N*N ties, 2N nodes, (N-1)^2 loops = 1, 4, 9. Two families already have one loop, but no loss locks its twist to 180 degrees (checked). No loss fixes N(N-1)/2 of the loops, leaving (N-1)(N-2)/2.
- Neutrinos that are their own opposite: N(N-1)/2 phases, one already at N = 2, but it doesn't show in swapping.
- Also needed: all three weights different in each kind, no turn at 0 or 90 degrees, phase not 0 or 180.
- Fewer families can do it with: more Higgs fields (Lee 1973, Weinberg 1976), right-handed currents (Mohapatra and Pati 1975), extra non-paired quarks, the strong angle, loss.
- No fourth: measured (Z width 2.996(7) light neutrinos; Higgs rate through gluons would be about 9 times). The count gives 3 at N = 4, so it gives a floor and no ceiling.
