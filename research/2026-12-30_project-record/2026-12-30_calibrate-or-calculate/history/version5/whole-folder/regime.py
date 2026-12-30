"""The regime of a kind (version 5 of the rule): what's left of known physics once every line is taken out that is open or fails there,
and which of the kind's own new numbers have a reading inside it. Only there could the kind make a prediction."""
UNDER = {'x_light': 4, 'x_charge': 4, 'x_pace': 3, 'x_way': 3, 'x_hands': 3, 'x_gravity': 9, 'x_fall': 9, 'T15': 9, 'T17': 6}      # an exact ratio or a test takes its line out with it. T18, does it stay at its size, stands under no line
# which lines a new number's reading needs. None: nothing we know of reads it, or nobody can name the reading
READ_AT = {
    'distance from one row to the next': (3, 7), "a voxel's width": (3, 7),                                                          # a fast electron that misses light's pace
    'what making a pair costs, over a step': (2,), 'what making a pair at a corner costs, over a step': (2,),                        # light's own pace for short waves
    "how stiff a voxel's walls are": None, 'what a footprint costs a corner': None, 'what a full turn costs a corner': None,
    'what a wave keeps at each of the stages that hold the halves apart': None,                                                      # heavier copies of a wave, far too heavy to see
    'smallest step of area': (2,), 'how strongly matter feels the grain of space': (6,),
    'distance between flashes': (6,), 'how the dice fell': (6,), 'how far back a wave or a particle listens': (7,),
    'how strongly the parts at the edge pull on each other': None,
    'how strongly gravity minds sharp bends': (9,)}                                                                                  # very likely a number of its own on smooth space and on links laid on it: gravity at short distance
def nameless(names): return [n for n in names if n not in READ_AT]
def regime(k):
    """k: a kind as the build writes it down (marks, boxes, tests, own, own_hand)"""
    left = {i: 'the line itself' for i in range(1, 17) if k['marks'][str(i)] in ('open', 'fails')}
    for x, i in UNDER.items():
        bad = k['boxes'][x]['f'] in 'nx' if x[0] == 'x' else k['tests'][x][0] in ('not run', 'fail')
        if bad: left.setdefault(i, x)
    ins = [i for i in range(1, 17) if i not in left]; hand = [i for i in ins if k['marks'][str(i)] == 'hand']
    new = [o['name'] for o in k['own'] + k['own_hand'] if o['cls'] == 'new']; here = [n for n in new if READ_AT.get(n) and all(i in ins for i in READ_AT[n])]
    likely = [o['name'] for o in k['own_hand'] if o['cls'] == 'likely' and READ_AT.get(o['name']) and all(i in ins for i in READ_AT[o['name']])]
    return dict(left=sorted(left), why={str(i): v for i, v in left.items()}, lines=ins, hand=hand, trims=[x for x, i in UNDER.items() if x[0] == 'x' and i in ins and k['boxes'][x]['f'] == 'c'], size=k['tests']['T18'][0],
                new=len(new), here=here, blind=[n for n in new if READ_AT.get(n) is None], likely=likely, could=bool(here) and k['group'] != 'out')      # a kind that's out makes no prediction: a reading has already spoken
