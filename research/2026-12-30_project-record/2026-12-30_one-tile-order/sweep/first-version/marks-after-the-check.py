"""The 13 lines for the two orders without repeats, in the form of the hardware map (cells.tsv, local-bulk.tsv).
Proposed boxes, not on the map. 'shaped' = the order that one shape forces in space (Chair44). 'ico' = icosahedral order grown
from one kind of part (seen in simulations; no single shape is known that forces it).
Judged as the map judges: best in print, and where nobody has shown a line on such an order it is open."""
import csv, sys
A = 'one-tile-order/result.md'
CELLS = [
 # line, shaped (mark, reason, source), ico (mark, reason, source)
 (1, 'hand', "An order that stays loses nothing, and this one has no soft sliding: its layers step by whole doublings. As space grows no part can be squeezed in without a mistake. The one growth its own proof uses is that every part splits into eight at once", 'arXiv 2609.19214, Table 1; ' + A,
     'hand', "The order itself loses nothing, but it has three extra sliding freedoms. They have to stay frozen unless every gap holds one even stuff (then an even slide does nothing to long waves). In a lab crystal they are slow and turn motion into heat (1.5e-16 m2/s at 650 C). New parts as space grows are an open bill, and local growth leaves line faults", 'ESRF Highlights 2003; arXiv 1604.02479; ' + A),
 (2, 'in', "A capacitor on each wall and a coil on each edge give two sideways waves at one pace. The parts may be as lopsided as they like: over a block of 64 cubes the pace is even to 1 to 4 parts in 10,000, and what's left falls fourfold with each doubling. Rows can do that, too, if their parts are turned; here the shape turns them. With one even stuff in every gap long waves are even on any set of points, so evenness alone says nothing for an order", 'scripts/chair_even.py, chair_light.py, chair_rows.py, after_even_wall.py',
     'in', 'The same two rules, two sideways waves at one pace, on boxes of up to 2,440 parts', 'scripts/nets3d.py, ico_big.py'),
 (3, 'hand', "The state of rest stays. Every direction looks alike for long waves, but at the next step the skew is that of plain cubes (0.055 to 0.059 against 0.0555, for each small cube), and with unlike links light's two straight waves part, which they don't on plain cubes (0.005 with links inside a part twice as strong). Every filling is wholly left- or wholly right-handed. Links that tell a contact from its mirror contact hand that on to light, and light may have at most 1 to 4 parts in 10^19 of it at 1e-31 m. Links that feel only the outline, or that are equally strong at a contact and its mirror contact, hand on nothing. A solid body with these keys does (the audit's sum; how much at the real depth isn't known). Equal top speeds are set by hand", 'arXiv 2609.19214; arXiv 1301.5367; scripts/chair_skew.py, chair_hand.py, counter.py, keys_weak.py, limits.py, after_hand.py, after_split.py; independent-audit/one-tile-order-2026-12-30/CHECK.md',
     'hand', "The state of rest stays, and short light waves still fall behind (at most 5.3e-31 m by the Crab, 5.5e-31 m for Kelvin's cells). Directions stay hidden one step longer than on cubes, and light's two straight waves don't part at that step, as long as equal surroundings get equal links and nothing has slid. Kelvin's cells reach the same with their six-sided walls set twice as strong as the squares, and cubes with links to four sets of neighbors go one step further for a voltage wave. Equal top speeds are set by hand", 'scripts/symmetry.py, ico_big.py, kelvin_two_to_one.py, limits.py, after_split.py, after_slide.py'),
 (4, 'in', 'The same rule on each link', 'as for rows', 'in', 'The same rule on each link', 'as for rows'),
 (5, 'in', "The sign rule needs loops of links, and the cubes it lies on have the same loops as rows", 'arXiv cond-mat/0407140', 'in', "The sign rule needs loops of links. All loops of the two-brick order have four links, as on cubes", 'arXiv cond-mat/0407140'),
 (6, 'open', "For charge yes. Gravity isn't there", '', 'open', "For charge yes. Gravity isn't there", ''),
 (7, 'open', "If nothing feels the shape these are neat rows, and then the mark is theirs. With links that feel it nobody has tried a stack of stages", 'searched twice, nothing found', 'open', "Nobody has tried a stack of stages on such an order. The plain hop leaves hundreds of slow copies where cubes have eight", 'scripts/twin.py; electron-on-a-net-without-order'),
 (8, 'open', 'Waits for line 7', '', 'open', 'Waits for line 7', ''),
 (9, 'open', "As for rows. With links that carry alike both ways gravity is out, because the Earth's turning turns a gyroscope. An order that is forced can't flow, so leaning links are the one way left", 'arXiv 1105.3456; leaning-rows/result.md', 'open', "As for rows, and an order can't flow, so leaning links are the one way left", 'arXiv 1105.3456; leaning-rows/result.md'),
 (10, 'in', 'The same', '', 'in', 'The same', ''),
 (11, 'open', "The usual proof speaks of rows that repeat, but its twin comes back without them: on the cubes of this order there are eight copies, as on rows. The hand of the order is no help, since the weak force grips a label and not a hand", 'scripts/twin.py; what-grips-the-left-half', 'open', "On any net whose loops are all even, flipping the sign from part to part gives each left half a right one, repeats or not. Nobody has shown a way round it here", 'scripts/twin.py'),
 (12, 'open', 'Nobody has run color on links that feel the shape', 'searched twice, nothing found', 'open', 'Nobody has run color on such an order', 'searched twice, nothing found'),
 (13, 'in', 'Copies are put in', 'as for rows', 'in', 'Copies are put in', 'as for rows')]
NEW = [  # lines 14 to 16 of the spec by meter readings (Grant's tap, 2026-12-30 15:40 UTC). Not in the form of cells.tsv yet, so not written there
 (14, 'in', 'Three directions are put in with the shape, as on rows'), (15, 'open', 'The extra pull in galaxies: nothing here gives it, nobody has looked'), (16, 'open', 'More matter than antimatter: nothing here gives it, nobody has looked')]
LB = {1: ('part', 'put in', 'Each part and link loses nothing'), 2: ('bulk', 'comes out', 'From walls and seams, as for rows. On the one-shape order the evenness comes out, too, though no part has it'),
      3: ('bulk', 'half', "Directions are hidden by the order, which nobody told. The state of rest is hidden by size, and equal top speeds are set"), 4: ('part', 'put in', 'The rule of whole charge on each link'), 5: ('bulk', 'comes out', 'With a sign rule for loops, picked out of two'),
      6: ('open', 'open', 'As for rows'), 7: ('open', 'open', 'Nobody has shown it'), 8: ('open', 'open', 'Nobody has shown it'), 9: ('open', 'open', 'Nobody has shown it'), 10: ('whole', 'put in', 'The same'), 11: ('open', 'open', 'Nobody has shown it'), 12: ('open', 'open', 'Nobody has shown it'), 13: ('part', 'put in', 'Copies at each place')}
def write(folder):
    with open(folder + '/cells.tsv', 'a', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        for l, m1, r1, s1, m2, r2, s2 in CELLS: w.writerow([l, 'shaped', m1, r1, s1]); w.writerow([l, 'ico', m2, r2, s2])
    with open(folder + '/local-bulk.tsv', 'a', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        for l, (a, b, r) in LB.items():
            for k in ('shaped', 'ico'): w.writerow([l, k, a, b, r, A])
if __name__ == '__main__': write(sys.argv[1])
