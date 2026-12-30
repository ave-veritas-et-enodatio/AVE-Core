# Never two alike at one corner: a rule or a price? Worked again (test 3b of the plan)

For the spin thread's result told on December 27 at 00:43 Pacific (branch commit e29bcda, section 9ME, questions 157p and 157l), framings 34 and 78 of the framings doc.
Own scripts of the thread "Document the key vacuum framings" (Claude), not copied from the authors. No person has read them. A second look at the simple numbers and no check of the whole.

**Put right on December 27 at 11:45 Pacific, by the independent check:** with any number of open pairs at once the price needed is 12 to 19 pairs, 21,000 to 34,000 J (not 9 to 21 pairs, 16,000 to 38,000 J). The formula 8x + 3C holds on nets without walls of three or four sides. On Kelvin's foam the four-sided walls make it 5x at C = 0. Worked again in `../how-little/`. The figures below are as they were first worked.

- `price_or_rule.py` lets ends sit at corners and step along seams, once with Grant's flip rule and once with a plain price on sharing, and adds up how deep the vacuum lies at a corner of an endless net with four seams at each. `price_or_rule_out.txt` is what it printed with pieces of up to three seams. Some 6 minutes: `python3 -I price_or_rule.py three` (3 seconds without `three`, then up to two seams).
- `relay.py` works the joules, the line of algebra and the turns at a corner. At once: `python3 -I relay.py`. `relay_out.txt` is what it printed.

Both need numpy, the first scipy as well.

**Put in:** Planck's constant, light's speed, 1/137. A voxel 3.5e-29 m wide is the widest that light allows, not a measurement, and there a pair on a seam is worth 1,769 J. Also the setting of the spin thread: a step 0.75 times as strong as a pair, an end that costs three pairs (a light electron), positrons that count as the thread has them. And Grant's working assumption that no voxel has a state of its own.

What held

- An electron that is dear to make (an end costs x pairs): sharing has to cost 8x + 3C before the flip rule lies lowest, with C the price of a closed pair. The program gives +1, -2, 0, -1, 0 at five settings, exactly as the formula.
- A light electron, C = O = 0.1, pieces of one, two and three seams: -1.4004, -1.2949, -1.3598 with the flip rule and -1.4004, -1.7392, -1.8389 with sharing, the same as the thread's to four digits. So with the electric push alone sharing lies lower, by 0.479 pairs or 850 J a corner.
- Up to three seams the two lie level at 22 pairs, 39,000 J. For this net the thread has 21 pairs with four seams, 15.5 if that run is carried on to the end, and 15.7 in a box. For Kelvin's foam it has 15, 9 and 15.
- Two like charges push each other with 161 to 170 J a tenth of a seam apart, and with 7 J a voxel apart. The price is 93 to 223 times that.
- The line of algebra goes through both ways: if up and down flip each other whichever way is up, putting the same one in twice gives nothing, and the other way round.
- With four ports alike all 24 orders of three ports count minus. That takes two states inside at the least, half a unit of turning.

Not worked here: pieces with four seams, the box with every twist, the two starts (which minus is enough for the vacuum to take up the rest).

**Energy, at the widest voxel.** The flip rule: nothing in, nothing stored, nothing out. A price in its place would sit in the corner, 16,000 to 38,000 J for as long as two alike stay there, and come back when one leaves. Their own push brings 170 J, and nothing known pays the rest. That is why it is a rule and not a price.
