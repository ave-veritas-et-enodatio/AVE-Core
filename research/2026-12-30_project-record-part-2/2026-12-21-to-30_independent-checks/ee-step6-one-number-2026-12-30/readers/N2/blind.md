# B, blind (written before opening PAGE.md or step6/)
## Smallest rule set I can prove
Take a stretch of the medium, length d, matched line on both sides. T = part of the signal that gets through (a small matrix, one row per swing).
R1 LINEAR AND STEADY: small signal, magnet and medium don't change in time.
R2 PASSIVE: never more out than in, at any rate (also: the state in the magnet is the resting one, not pumped, spinning or freshly flipped).
R3 TOP PACE: nothing comes through before d/c_top, WITH THE MAGNET ON.
R4 ALREADY AT THE TOP: without the magnet, low-rate light goes at c_top.
Proof (3 lines). For any swing e, f(w) = e*T(w)e.exp(-iwd/c_top) is analytic for Im w>0 and |f|<=1 (R1-R3). At w=iy: |T|<=exp(-yd/c_top). For small y T=1-yD, so D>=d/c_top. So the low-rate delay is never under d/c_top; by R4 that's the no-magnet delay. QED. Holds for every swing, straight or circular, no need for "alike everywhere".
- "Causal" (no answer before the ask) isn't a separate rule: linear + passive gives it (Youla, Castriota, Carlin 1959; review arXiv 2008.05546).
- "No loss of its own" is R4 in other words: index at rate 0 minus index at endless rate = (2/pi) x area of (what doesn't get through)/rate. R4 + passive <=> that area is nought.
- General sum: change of index = change of 1/c_top + change of area. The most a magnet can ever gain = the gap between low-rate pace and top pace.
- R1, R2 are circuit rules. R3 (one top pace, magnet or not) and R4 are borrowed from relativity/known empty space.
## Hidden points
- "Loss" must count what is SENT BACK (stop bands), not only what's swallowed. net.py: perfect line pieces + small capacitors, no resistor anywhere: index-1 = 0.04881, area of the stop bands = 0.04881. Bias takes 10% off the capacitor: pace 0.95346 to 0.95783, swallowed = 0 before and after.
- Lumped ladder (coil+capacitor cells): no top pace at all, index goes to 0 at endless rate. R3 empty. Bias that cuts C by 10%: pace up 5.4%, no loss at any rate.
- Wavelength: sum must run along light's own line (rate = c x wave number). Off that line empty space DOES swallow without a magnet (a swinging uniform electric field above 2mc^2 makes pairs), and in a magnet the capacitor half alone goes "fast": eps across = 1-4x, coil half 1+12x, product 1+8x. So "each part only grows" is false in QED, the travelling wave holds. (x = al/pi b^2/90)
- low rates = below EVERY loss line. QED itself: pace goes ABOVE c at high rates (my run: chi above 16.8 across, 14.4 along, chi = photon energy/mc^2 x B/4.41e9 T).
- each circular sort: index(w)-1 = (1/pi) int [own loss/(w'-w) + other sort's loss/(w'+w)], both terms positive below the lines. So the rule holds sort by sort. With R4 and R2 the linear-in-magnet part of the loss must vanish (it would go negative for one sign), so no linear turning either.
- photon splitting: loss starts at rate 0 but as rate^5, area converges.
## Area under the loss, own program (tree-level pair-making rates, both swings)
3.99999 and 6.99999 (units al/pi b^2/90) = 5.299e-24 and 9.273e-24 per T^2, split 3.974e-24. Spin nought: 1.7500 and 0.2500. (First run was a factor 2 low, my split of the two swings; fixed against the textbook limit 3sqrt3/(16sqrt2) chi exp(-8/3chi), 0.99 at chi .05.)
In print: hep-th/0701185 (2007) eq 1.1, 4.26-4.27 = 4 and 7 from the same function; idea goes back to Toll 1952. General media: 2405.09614 (eps >= 1/mu), needs "medium does nothing at high rates".
## Counter-cases
- Curved space (Drummond-Hathrell; Hollowood-Shore 1006.1238): flat-space sum and loss>=0 both fail. Not alike everywhere + passive broken locally.
- Casimir plates (Scharnhorst, Barton 1993; quant-ph/0010055): either index at endless rate <1 or gain. Undecided. Breaks R3 or R2; plates aren't passed by a free-running wave.
- inverted atoms: R2 broken.
- positivity hep-th/0602178: needs Lorentz symmetry + growth bound. A net has neither exactly.
## Bench stuff that speeds up in a magnet below its lines
1. TGG glass-like crystal: Verdet 131 rad/T/m at 632 nm: one circular sort 1.3e-5 per tesla faster, the other slower. Breaks R4.
2. Saturated ferrite below its resonance: mu = 1+4pi Ms/H (2505.22188 eq 1): more magnet, smaller mu, faster. Breaks R4: the line moves UP in rate; needn't get weaker.
