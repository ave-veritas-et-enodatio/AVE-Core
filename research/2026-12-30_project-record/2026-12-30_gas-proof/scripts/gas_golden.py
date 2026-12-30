"""S7. A ninth real material for the sweep's tester: argon, thinned out. Offered to the sweep, nothing of the sweep is changed.
CORRECTED 2026-12-30 after an independent check: it's offered as a material that HAS TO SHOW MISSES. Its heat conduction is now a direct reading
(17.61e-3 +- 0.10e-3 W/(m K)). The 17.83e-3 that stood here before is worked out from stickiness by theory, so it was no reading at all.
Its law is that of round hard balls (round_parts.py). For such balls the way to the gas law is proved while they get ever smaller (arXiv 2408.07818).
Argon's atoms are soft, pull on each other and have a size, so no proof covers argon in a room. Same form as in golden.py.
Run: SWEEP=<private copy of the sweep's folder> python gas_golden.py"""
import json, os, sys
from math import pi, sqrt
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SWEEP = os.environ.get('SWEEP', '/mnt/project-files/calibrate-or-calculate'); sys.path.insert(0, SWEEP)
from round_parts import solve
from engine.sweep import Setting as Set, Number as Num
KB, NA = 1.380649e-23, 6.02214076e23
HEAT = 17.61e-3
_B, _D = solve()[-1]                                    # stickiness and heat conduction of round hard parts, in the parts' own units
STORE = 3                                               # ways in which a part holds energy of motion: three directions, no spin, because it is round and smooth
def argon(d):
    m, s, T, n = d['weight'], d['size'], d['warmth'], d['count']; v = sqrt(d['kb']*T/m); a = pi*s*s
    sticky = _B*m*v/a; heat = _D*d['kb']*v/a; cp = (STORE + 2)/2*d['kb']/m; ratio = (STORE + 2)/STORE
    return dict(weight=m, warmth=T, sticky=sticky, push=n*d['kb']*T, heat=heat, sound=sqrt(ratio)*v, prandtl=cp*sticky/heat, ratio=ratio, hot=sticky*sqrt(500/300)*sqrt(300/T), free=1/(sqrt(2)*n*a))
GAS = dict(id='gas', name='Argon, thinned out, 300 K', group='real', picture='Round parts that fly freely and bounce when they meet.',
    ee='Carriers that take motion and heat along on the same way, so the two conductances keep one ratio, as in copper.',
    drawing=dict(touch='Two parts touch for a moment, and then they part. No neighbors that last.', alike='All directions, and all parts.', counts='Three directions to move in. No spin is taken up.', same='Which part is which.'),
    settings=[Set('weight', 'weight of a part', 39.948e-3/NA, 'kg', 'strength', 'Heavier parts bounce the same way.', (0,0,1,0)),
              Set('size', 'width of a part', 3.606e-10, 'm', 'size', 'A drawing has no size.', (1,0,0,0)),
              Set('warmth', 'how warm', 300.0, 'K', 'level', 'How fast the parts go is how the gas was started.', (0,0,0,0)),
              Set('count', 'parts in a cubic meter', 101325/(KB*300), '1/m3', 'strength', 'Thinner gas, same drawing.', (-3,0,0,0)),
              Set('kb', "Boltzmann's constant", KB, 'J/K', 'size', 'A unit.', (2,-2,1,0))],
    law=argon, numbers=[Num('weight', 'weight of a part', 39.948e-3/NA, 1e-29, 'kg', (0,0,1,0), source='weights of the elements'),
        Num('warmth', 'how warm', 300.0, 0.01, 'K', source='set by hand'), Num('push', 'its push on a wall', 101325., 100., 'Pa', (-1,-2,1,0), source='set by hand'),
        Num('sticky', 'stickiness', 22.83e-6, 0.07e-6, 'Pa s', (-1,-1,1,0), source='Kestin and others 1984, https://srd.nist.gov/jpcrdreprint/1.555703.pdf'),
        Num('heat', 'how well it carries heat', HEAT, 0.088e-3, 'W/(m K)', (1,-3,1,0), source='read directly with a hot wire, Roder, Perkins, Laesecke, Nieto de Castro 2000, https://pmc.ncbi.nlm.nih.gov/articles/PMC4872688. The authors give their better method 1 percent at 95 percent, so half of that is one standard deviation. Their fit itself is good to 0.00010 at two standard deviations'),
        Num('hot', 'stickiness at 500 K', 34.03e-6, 0.10e-6, 'Pa s', (-1,-1,1,0), source='best calculated value for soft atoms that attract, 2006.08687, table IV, run on to pure argon by hand. Readings agree with such sums within their errors (2304.14719, page 37)'),
        Num('sound', 'pace of sound', 322.616, 0.27, 'm/s', (1,-1,0,0), good=1e-3, source='measured in argon at 300 K and 30.5 kPa, 322.616 +- 0.541 at 95 percent, https://trc.nist.gov/ThermoML/10.1021/je900428g.html'),
        Num('prandtl', 'how well it carries motion against heat', 2.5*KB*NA/39.948e-3*22.83e-6/HEAT, 0.0039, source='from the two readings above and 5/2 k for each part'),
        Num('ratio', 'heat capacity at even push over even room', 5/3*8.314471/(1.3806497e-23*6.02214076e23), 5.3e-6, good=0, source='by hand from two papers. Sound in argon, NIST 1988: R = 8.314471(14) if the ratio is 5/3, https://pmc.ncbi.nlm.nih.gov/articles/PMC5179197. k from the noise of a resistor, 2017: 1.3806497(37)e-23 J/K, https://pmc.ncbi.nlm.nih.gov/articles/PMC5621608. The value of k that is fixed since 2019 leans on sound in gases with 5/3 put in, so it cannot be used here')],
    expect=dict(weight='calibrate', warmth='calibrate', push='calibrate', sticky='calibrate', heat=('sticky', 'weight'), hot=('warmth', 'sticky'), sound=('weight', 'warmth'), prandtl='calculate', ratio='calculate'), given=['kb'], expect_hit=False,
    lesson='Being round, having three directions and nothing inside gives two pure numbers. One, 5/3, holds. The other is 2 percent off, because the atoms of argon are soft and pull on each other. How sticky it is has to be measured once, and that measures the size of a part. How crowded the gas is drops out of the stickiness, which nobody expected in 1860.',
    energy=dict(put_in='the warmth it was filled with', stored='all of it as motion, a third for each direction', out='nothing, a bounce keeps it all. A flow fades into motion without order', payer='the flow pays for the heat'))
if __name__ == '__main__':
    import tests; from engine import grade as Gr
    crit = json.load(open(os.path.join(SWEEP, 'criterion.json'))); g = Gr.grade(GAS, crit)
    print('%-8s %-10s %-28s %14s %14s %9s  moved by' % ('number', 'verdict', 'follows from', 'worked out', 'measured', 'off'))
    ok = True
    for n in GAS['numbers']:
        v = g['verdicts'][n.id]; want = GAS['expect'][n.id]; fr = v['from_'][0] if v['from_'] else []
        right = (v['verdict'] == want) if isinstance(want, str) else (v['verdict'] == 'follows' and set(fr) == set(want)); ok &= right
        print('%-8s %-10s %-28s %14.6g %14.6g %8.3f%%  %s%s' % (n.id, v['verdict'], ', '.join(fr), v['value'], n.value, 100*(v['off'] or 0), ', '.join(v['movers']), '' if right else '   <-- NOT AS EXPECTED'))
    print('verdicts as expected:', ok)
    for k, (s, why) in tests.run(GAS, crit).items(): print('%-4s %-8s %s' % (k, s, why))
    d = {s.id: s.value for s in GAS['settings']}; a = argon(d); b = argon(dict(d, count=d['count']/10))
    print('hard balls against one direct reading of the heat conduction: %+.1f percent, +- 0.6' % (100*(a['heat']/HEAT - 1)))
    for T, best in ((500., 34.03), (1000., 55.59)):    # best calculated stickiness of argon: 2006.08687, table IV, a curve through a quarter, half and three quarters argon run on to pure argon
        x = argon(dict(d, warmth=T))['sticky']*1e6; print('size set at 300 K, then %4.0f K: stickiness %.2f worked out, %.2f best calculated (uPa s), off %+.0f percent; the size that would fit there: %.2fe-10 m' % (T, x, best, 100*(x/best - 1), 3.606*(x/best)**.5))
    print('ten times thinner: stickiness %.4g and %.4g Pa s, free path %.3g and %.3g m' % (a['sticky'], b['sticky'], a['free'], b['free']))
