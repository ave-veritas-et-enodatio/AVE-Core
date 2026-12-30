"""The regime of a kind: what's left of known physics once everything is taken out that is open or missed there (version 5), counted in the spec's meter readings since version 6,
and which of the kind's own new numbers have a reading inside it. Only there could the kind make a prediction."""
from materials.common import SPEC, MET, LIKE, DIGITS
# The readings that have to be met on a kind before one of its new numbers can be read there. In brackets: any one will do.
# None: nothing we know of reads it, nobody can name the reading, or its only reading is one of the 26 themselves and is used up
_width, _pair = [('electrons_ahead', 'light_ahead'), 'electron_weight'], ['one_pace_colors']
READ_AT = {
    'distance from one row to the next': _width, "a voxel's width": _width,                                                          # a fast electron that misses light's pace
    'what making a pair costs, over a step': _pair, 'what making a pair at a corner costs, over a step': _pair,                      # light's own pace for short waves
    "how stiff a voxel's walls are": None, 'what a footprint costs a corner': None, 'what a full turn costs a corner': None,
    'what a wave keeps at each of the stages that hold the halves apart': None,                                                      # heavier copies of a wave, far too heavy to see
    'smallest step of area': ['one_pace_colors'], 'how strongly matter feels the grain of space': None,                              # dark energy's level is matched by it, one for one
    'distance between flashes': None, 'how the dice fell': None,                                                                     # these two together are matched by dark energy's level
    'how far back a wave or a particle listens': ['lone_electron'],
    'how strongly the parts at the edge pull on each other': None,
    'how strongly gravity minds sharp bends': ['fall_alike', 'directions_near']}                                                     # very likely a number of its own on smooth space and on links laid on it: gravity at short distance
NATURE = ('T14', 'T15', 'T17', 'T18')
def nameless(names): return [n for n in names if n not in READ_AT]
def regime(k):
    """k: a kind as the build writes it down (meters, tests, own, own_hand)"""
    m = k['meters']; ok = [r for r in SPEC if m[r] in MET]; miss = [r for r in SPEC if m[r] == 'fails']; at = lambda i: [r for r in SPEC if SPEC[r]['line'] == i]
    run = lambda n: READ_AT.get(n) and all(any(r in ok for r in (g if isinstance(g, tuple) else (g,))) for g in READ_AT[n]); lines = range(1, 17)
    new = [o['name'] for o in k['own'] + k['own_hand'] if o['cls'] == 'new']; here = [n for n in new if run(n)]; clash = [t for t in NATURE if k['tests'][t][0] == 'fail']
    return dict(met=len(ok), of=len(SPEC), trims=sum(m[r] == 'trim' for r in SPEC), digits=DIGITS.get(LIKE.get(k['id'], k['id']), 'not worked out'), sets=sum(SPEC[r]['sets'] for r in ok), missed=miss, open=len(SPEC) - len(ok) - len(miss),
                full=[i for i in lines if all(r in ok for r in at(i))], part=[i for i in lines if any(r in ok for r in at(i)) and not all(r in ok for r in at(i)) and not any(r in miss for r in at(i))],
                bad=[i for i in lines if any(r in miss for r in at(i))], out=[i for i in lines if all(m[r] not in MET + ('fails',) for r in at(i))],
                new=len(new), here=here, blind=[n for n in new if READ_AT.get(n) is None], likely=[o['name'] for o in k['own_hand'] if o['cls'] == 'likely' and run(o['name'])],
                clash=clash, could=bool(here) and not clash and k['group'] != 'out')      # a kind that's out makes no prediction: a reading has already spoken
