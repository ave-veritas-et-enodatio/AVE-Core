"""T18. Is the size that a material was drawn with a place where it stays? For each one: a mark, why, and who says so. What can be worked out is worked out in check(), the rest is words.
pass: it sits where its energy is lowest, or a count fixes it. hand: something that the drawing doesn't name has to hold it. not run: nobody has asked, or nobody knows.
Since version 7 a pass or a hand needs somebody who says so: 'sum' (worked out below), a source, a reason of the drawing, or whatever holds it by name. A typed word alone fails."""
import numpy as np
_ROWS = "Every part of the energy goes as one over the size, as long as only Planck's constant and light's speed are in it. So the noise pushes the rows apart or pulls them together without end, and nothing in the drawing stops it"
REST = {
    # real ones
    'water': ('not run', "Its density went in as read. Nobody asked here what sets it."),
    'salt': ('pass', 'The law itself looks for the spacing where the energy is lowest.', 'sum'), 'mgo': ('pass', 'The law itself looks for the spacing where the energy is lowest.', 'sum'),
    'graphene': ('not run', 'The distance between its atoms went in as read.'),
    'froth': ('hand', 'The gas that was blown in holds a bubble open. Left alone, small bubbles lose theirs to large ones, so a froth never comes to rest.', 'held by the gas in it'),
    'ring': ('not run', 'It is as large as somebody made it.'), 'hall': ('not run', 'It is as large as somebody made it.'), 'copper': ('not run', 'How many free electrons it has went in as read.'),
    'sodium': ('pass', "The electrons' own energy is lowest at one spacing.", 'sum'),
    'argon': ('hand', 'The walls of its box hold it. Without them it spreads without end.', 'held by its box'),
    # kinds of vacuum
    'smooth': ('pass', "It has no parts, so no size of its own. The one size in it, the bias, rests at a low place that was put in: two numbers shape that trough, the bias and the Higgs' weight, so settling saves none. Whether known physics has a deeper place far up isn't settled, the top quark's weight and color's strength decide it (arXiv 2401.08811).", 'the drawing: no parts, so no size'),
    'links_on': ('pass', "Links are counted through a square meter, and that count is gravity's strength. The one size left, the bias, rests at a low place that was put in, as on smooth space.", 'the drawing: no parts, so no size'),
    'rows': ('hand', _ROWS + ". So something that isn't on the drawing has to hold them.", 'sum'),
    'ours': ('hand', "The same as for neat rows: every part of the energy goes as one over a voxel's width, so it has no lowest place. And where new voxels come at one price each, more and more would come. Both are held by hand (test 17).", 'sum'),
    'readings': ('not run', 'The setting that says how large a grain is leaves the energy flat, in the best-worked case (arXiv 0807.2652). So nothing pulls it, and nobody knows what set it.'),
    'flashes': ('not run', "Energy isn't kept on flashes, so there is no lowest energy to settle by. How dense they come was put in."),
    'links': ('pass', 'In the best-worked case the size of space in links follows from a count, how many kinds of parts sit at the edge. That case is a universe unlike ours.', 'arXiv hep-th/9711200'),
    'strings': ('not run', "Whole counts of flux hold every size of the shape at a low place. Whether that place lasts for a shape like ours is open."),
    'waterlike': ('not run', 'Nobody has asked, because this kind is out for another reason.'), 'swinging': ('not run', 'Nobody has asked, because this kind is out for another reason.'),
    'uneven': ('hand', "As for our voxels, held by hand.", 'sum'), 'stretch': ('hand', _ROWS + ". Here the parts stretch as space grows, and nobody names what sets their pace.", 'sum'),
}
def of(m):
    """a trick stands on neat rows, so it has their answer"""
    return REST['rows'] if m['group'] == 'trick' else REST.get(m['id'].split('+')[0])
def says(m):
    """who says that it rests, or that it's held? Empty for a typed word alone"""
    r = of(m); return '' if not r or r[0] == 'not run' else r[2] if len(r) > 2 else 'nobody'
def lowest(f, at, by=(0.98, 1.02)): return all(f(at*b) > f(at) for b in by)
_net = {}
def check(m):
    """what can be worked out: does the energy really rise on both sides of where it is said to rest? And on a net, is there a size at which its noise neither pushes nor pulls?"""
    from engine import settle as St, nets
    if m['id'] in ('salt', 'mgo'):
        import golden as Go
        d = {s.id: s.value for s in m['settings']}; a = m['law'](d)['spacing']; ok = lowest(lambda x: Go._salt_energy(np.eye(3), x, d), a); return ok, 'the energy rises on both sides of %.4g m' % a
    if m['id'] == 'sodium': r = St.metal_rest(); return lowest(St.metal_energy, r), "the energy rises on both sides of %.2f times hydrogen's size" % r
    if m.get('net'):
        k = m['net']
        if k not in _net:
            q = nets.noise(nets.cubes() if k == 'cubes' else nets.kelvin()); two = nets.noise(nets.cubes(size=2.0) if k == 'cubes' else nets.kelvin(size=2.0)); _net[k] = (two/2)/q                                                              # nets.noise is quoted over the width, so it's divided by it again
        x = _net[k]; return abs(x - 0.5) < 1e-6 and of(m)[0] != 'pass', "light's noise in a part twice as wide is %.4f of what it was, so it has no lowest place" % x
    return True, ''
