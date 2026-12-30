"""Limit cards: for every box of the hardware map whose place is "bulk", what limit the claim is about and how it is shown.
A SUGGESTION by the thread "Review the gas-from-particles proof", 2026-12-30, corrected the same day after an independent check. The map itself
isn't touched: this only reads a copy of local-bulk.tsv as it stood at 16:42Z that day (local-bulk-as-of-1642Z.tsv, next to this file). The boxes are
being graded again by meter readings since 15:40Z, so run it again afterwards: python3 limit_cards.py <path of the new list>.
Marks for "how shown":
 PROVED     a theorem for the limit named
 FOR SOME   a theorem for some nets of this kind, plain sums for the others
 FIRST STEP worked out for the first small ripple, or order by order, no proof for the whole
 COMPUTED   by computer or by plain sums on nets, for finite size
 ARGUED     by a model that can be solved, or by reasoning
 FITTED     one number is picked so that it fits
 NOBODY     we found nobody who has it
 TOLD       it is put into the bulk by hand, so there is no limit to show
 UNSEEN     the map says that it grows, and this thread didn't open what stands behind it
"""
import csv, os, sys, collections
MAP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'local-bulk-as-of-1642Z.tsv')
F = ['line', 'kind', 'what_grows', 'what_gets_small', 'what_is_held', 'the_start', 'where_it_stops', 'how_shown', 'source', 'read_by_this_thread', 'still_missing']
R = [
 (2,'ours','light: two sideways waves, one pace, 377 ohm','a voxel against the wave','each wall as a capacitor, each seam as a coil, and the net stands still','a small wave','misses shrink with voxel over wave, or with its square on even nets','FOR SOME','Proved for standing nets with flat walls and values set by their shape: Nicolaides and Wang, Math. Comp. 67 (1998) 947, and Chung, Du and Zou, SIAM J. Numer. Anal. 41 (2003) 37, who ask for pyramids with sharp angles only. Kelvin\'s cells have some at exactly 90 degrees, cells at random some far above (scripts/foam_angles.py). Those are COMPUTED: the sweep\'s test T9, two foams, two waves each, the pace right','the abstract of 1998, a reader\'s report on 2003, the test','voxels that flow: NOBODY has a limit for them. The nearest real thing is liquid helium-3 (cond-mat/9902129), and its sideways wave was seen only in a narrow band of frequency'),
 (2,'rows','light as a free wave that does not shut charges in, as long as they stay at rest','a step against the wave','how strongly charges grip, and it has to be weak','the lowest state, no moving charges','above some strength charges are shut in. No number is given for where','PROVED','The free wave: Gross 1983 and Driver 1987, as told in 2107.04021, page 3. Charges not shut in: Guth 1980 and Froehlich-Spencer 1982, theorem 1.2 there. All of them treat time as one more direction of the net. In running time, for coils and capacitors: Nicolaides and Wang 1998, cubes, one order better than foams','the later paper, not the old ones, and the abstract of 1998','with charges that move it is COMPUTED (2011.10658). Out of plain counting parts it is ARGUED (cond-mat/0407140, cond-mat/0305401)'),
 (2,'links','light inside, out of a count kept at the edge','links against the size of space','a space unlike ours (it has an edge)','the lowest state','not said for our kind of space','ARGUED','1810.05337','the abstract','a space like ours'),
 (3,'ours','all directions alike','a voxel against the wave','one top speed, by hand','a small wave','the state of rest stays, hidden by size','COMPUTED','the sweep\'s test T9: two foams, alike in all directions to better than one part in 1,000','the test','one top speed for light and electrons that comes by itself'),
 (3,'rows','all directions alike, and one top speed for light and electrons','a step against the wave','how strongly charges grip','the lowest state','on a sheet the two paces draw together with a power of the length, in three directions only as slowly as a logarithm','FIRST STEP','1107.4741 (a sheet, finite at every order), 1205.2427 (three directions, first order)','both','a proof, and a pull that is fast enough where charges grip as weakly as 1/137'),
 (3,'flashes','no state of rest','nothing has to get small','a flat space that is already there, and flashes thrown into it by chance','a throw by chance','not said for a space that bends','PROVED','gr-qc/0605006','the paper','what makes them lie so (line 9). Nothing grows here: the law of chance has no state of rest to begin with. The price: no net with finitely many links for each flash can be drawn on it, by the same proof'),
 (4,'links','whole charge','as line 2 on links','a space unlike ours','the lowest state','as line 2','ARGUED','1810.05337','the abstract','a space like ours'),
 (5,'rows','never two alike','a step against the wave','one sign rule, picked out of two','the lowest state','not said','ARGUED','cond-mat/0407140, hep-th/0302201','both abstracts','a proof away from the models that can be solved'),
 (6,'ours','gravity\'s level','','','','','TOLD','test 17','the map\'s words only',''),
 (6,'flashes','the leftover level\'s size','nothing: the scatter of a finite count','its middle, put at zero by hand','','','ARGUED','0710.1675 ("heuristic", its author\'s own word)','the abstract','what holds the middle at zero'),
 (6,'readings','a level like dark energy\'s','a reading against the size of space','one number, picked to fit','','','FITTED','2101.07527','the abstract','what sets that number'),
 (6,'links','','','','','','FAILS','the map','the map\'s words only','it is the one version that was judged. Strings have the same trouble and say open (the check of the assumptions, 2026-12-30)'),
 (7,'ours','how an electron moves','a voxel against the wave','its weight, by hand','a slow, long wave, and the net stands still','misses fall as the voxel gets small against the wave','UNSEEN','tracker .60472, .83565','the map\'s words only','voxels that flow'),
 (7,'rows','how an electron moves','a step against the wave','its weight, by hand','one free electron','misses grow with (step over wave), or with its square if the extra copies stay in','PROVED','plain algebra, worked out here (scripts/one_free_electron.py)','worked out','with light\'s pull it is COMPUTED'),
 (8,'ours','hydrogen','as lines 2 and 7','as lines 2 and 7','','','UNSEEN','cells.tsv: "the first step comes out"','the map\'s words only','the rest of hydrogen, and the magnet'),
 (8,'rows','the electron\'s magnet','a step against the wave','charge and weight','the lowest state','to the third order in 1/137','COMPUTED','2103.10106','the abstract',''),
 (9,'links_on','Einstein\'s law','a ball against the bend of space','a balance: a small ball of empty space holds the most links it can','empty space','first small changes only, and for fields with a weight a guess is needed','FIRST STEP','1505.04753','the abstract','the whole law'),
 (9,'ours','gravity\'s law','','','','','TOLD','tracker .83877, .21748','the map\'s words only',''),
 (9,'readings','Einstein\'s law','a cell against the ripple','a helper number, and the law told to each cell','flat empty space','small ripples only','FIRST STEP','1812.02110','the abstract','the whole law, and matter'),
 (9,'links','Einstein\'s law','','how linked the edge is, with a dictionary taken as given','empty space of a kind unlike ours','small ripples only','FIRST STEP','1312.7856','the abstract','the whole law, and a space like ours'),
 (12,'ours','thirds, and two of the eight waves','','three alike pieces at a seam','','','UNSEEN','framing 32','the map\'s words only','the other six waves'),
 (12,'rows','a third is never loose, and the proton\'s weight','a step against the proton','color\'s eight waves, told to each link','the lowest state','','COMPUTED','the weight: 0906.3599. Neutron minus proton: 1406.4088','both abstracts','a proof. It is there only where color grips hard already at one step (Osterwalder-Seiler, as told in 2006.16229). Another thread works on it'),
 (14,'ours','three directions','','some 14 neighbors wanted by each voxel, and crooked walls cost something','','"holds for a while"','UNSEEN','the map, line 14','the map\'s words only','what it costs, and for how long it holds'),
 (14,'rows','three directions','','','','','TOLD','the map, line 14','the map\'s words only',''),
 (14,'readings','nearly three directions','a reading against the size of space','how many links each point has','','100 to 280 points','UNSEEN','the map, line 14','the map\'s words only','many more points'),
]
rows = [dict(zip(F, r)) for r in R]
want = {(int(r['line']), r['kind']): r['putin_or_comesout'] for r in csv.DictReader(open(MAP, encoding='utf-8'), delimiter='\t') if r['local_or_bulk'] == 'bulk'}
have = {(r['line'], r['kind']) for r in rows}
assert have == set(want), (have ^ set(want))
with open('limit-cards.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, F + ['map_says'], delimiter='\t', lineterminator='\n'); w.writeheader()
    for r in rows: w.writerow(dict(r, map_says=want[(r['line'], r['kind'])]))
c = collections.Counter(r['how_shown'] for r in rows)
print('%d boxes sit in the bulk:' % len(rows), dict(c))
print('by kind:', {k: dict(collections.Counter(r['how_shown'] for r in rows if r['kind'] == k)) for k in dict.fromkeys(r['kind'] for r in rows)})
claim = [r for r in rows if r['how_shown'] not in ('TOLD', 'FAILS')]; grow = [r for r in claim if r['how_shown'] != 'UNSEEN']
print('%d boxes claim that something grows, %d of them were never opened here, so %d were judged' % (len(claim), len(claim) - len(grow), len(grow)))
print('PROVED among them: %d' % sum(r['how_shown'] == 'PROVED' for r in grow), [(r['line'], r['kind']) for r in grow if r['how_shown'] == 'PROVED'],
      '| the first is growth, the free electron is algebra on a law that is told, and on flashes nothing grows')
print('proved for some nets:', [(r['line'], r['kind']) for r in grow if r['how_shown'] == 'FOR SOME'])
print('THE COUNT MEASURES HOW FAR MATHEMATICS IS, NOT HOW GOOD A KIND IS. Water would score nought for its flow, too.')
