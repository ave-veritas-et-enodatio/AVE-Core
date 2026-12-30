"""The law as a part that can be swapped. Here: the particle circuits of the electrical engineering thread, out of the copy that snapshot.py takes of its folder before each build.

Its file gives functions, settings in and observables out (tank, light_line_ohm, weak_strength, leak_rate, w_width_gev, beat_length_km ...).
This file only wires them: which setting goes into which function, and which measured value stands beside what comes out.
The settings carry the ids of thelist.py, so the same tester grades them, and a build with "law": "circuits" uses them wherever a kind had borrowed known physics' law.
Another law goes in the same way: a file with `settings()` and `law(d)` that gives observables, and a line in LAWS."""
import csv, hashlib, importlib.util, os
from math import pi, sqrt, log
import numpy as np
from engine import sweep as W, grade as Gr, software as S
from engine.sweep import Setting as Set, Number as Num
import thelist as L
COPY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'laws', 'ee-template')
def folder(): return os.environ.get('EE_TEMPLATE', COPY)
def files(): return [os.path.join(folder(), x) for x in ('circuit_law.py', 'particles.tsv', 'unit_tests.tsv')]
def version():
    """the draft's own number, out of its first line"""
    import re; m = re.search(r'version ([\d.]+)', open(files()[0], encoding='utf-8').read(400)); return m.group(1) if m else 'without a number'
def mark(): return hashlib.sha256(b''.join(open(f, 'rb').read() for f in files())).hexdigest()[:12]
_mod = None
def ee():
    global _mod
    if _mod is None:
        sp = importlib.util.spec_from_file_location('ee_circuit_law', files()[0]); _mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(_mod)
    return _mod
HBMEV = S.HB/(1e6*S.E)
def law(n):
    """the 26 in (weights in GeV), what the circuits read out. Only functions of the template are used"""
    e = ee(); r = {}; mw = lambda: n['bias']*sqrt(2)*sqrt(4*pi*n['alpha']*403.5/376.73/n['weak'])/2                 # the W's weight, from light's ohms at its corner: 403.5 there and 376.73 at rest (lines.tsv)
    r['ohms'] = e.light_line_ohm(n['alpha'])
    for k, w in (('me', 'electron'), ('mu', 'muon'), ('tau', 'tau')): r['beat_' + k] = e.tank(n[k]*1e3)['f0_Hz']
    r['step'] = e.tank(n['me']*1e3)['V0_over_I0_ohm']; r['tank'] = e.tank(n['mu']*1e3)['Zc_ohm']
    r['muonlife'] = 1/e.leak_rate(n['mu']*1e3, n['bias'], e.muon_shape(n['me'], n['mu'], n['alpha']))
    x = (n['mu']/n['tau'])**2; y = (n['me']/n['tau'])**2; F = lambda q: 1 - 8*q + 8*q**3 - q**4 - 12*q*q*log(q)
    r['tauleak'] = e.leak_rate(n['tau']*1e3, n['bias'], F(y)*(1 + n['alpha']/2/pi*(25/4 - pi**2)))
    r['alike'] = F(x)/F(y)                                                                                               # a tau's leak to a muon over its leak to an electron
    m = mw(); r['w'] = m; one, all9 = e.w_width_gev(n['bias'], m, n['color']); r['wwidth'] = all9; r['wshare'] = one/all9
    m1, m2, m3 = (n[k]*1e9 for k in ('nu1', 'nu2', 'nu3')); r['beatlong'] = e.beat_length_km(1.0, m2**2 - m1**2); r['beatshort'] = e.beat_length_km(1.0, m3**2 - m1**2)
    r['muonium'] = 1 - (1 + n['me']/0.93827208943)/(1 + n['me']/n['mu'])                                                  # how much muonium's beat falls short of hydrogen's, from the weights
    return r
OUT = [  # id, name, measured, error, unit, room of a short sum, source
    ('ohms', "light's line, its ohms", 376.730313412, 6e-8, 'ohm', 1e-6, 'CODATA 2022'),
    ('beat_me', "an electron's rest rate", 0.51099895069e6*S.E/S.H, 4e10, 'Hz', 1e-8, 'its weight over h, PDG 2026'), ('beat_mu', "a muon's rest rate", 105.6583755e6*S.E/S.H, 6e14, 'Hz', 1e-7, 'its weight over h, PDG 2026'),
    ('beat_tau', "a tau's rest rate", 1776.93e6*S.E/S.H, 2.2e19, 'Hz', 1e-4, 'its weight over h, PDG 2026'),
    ('step', 'volts over amperes of a tank with one charge', 25812.807459304513, 0, 'ohm', 1e-9, 'exact since 2019, a Hall bar reads it'), ('tank', 'square root of coil over capacitor of a tank with one charge', None, None, 'ohm', 0, 'not read, algebra'),
    ('muonlife', "a muon's life", 2.1969811e-6, 2.2e-12, 's', 1e-4, 'PDG 2026. This reading sets the bias'), ('tauleak', "a tau's leak to an electron", 0.1782/2.903e-13, 0.1782/2.903e-13*0.0028, '1/s', 0.003, 'PDG 2026'),
    ('alike', "a tau's leak to a muon over its leak to an electron", 0.1739/0.1782, 0.0032, '', 0.002, 'PDG 2026'),
    ('w', "the W's rest rate, said as a weight", 80.3625, 0.0077, 'GeV', 0.005, 'PDG 2026'), ('wwidth', "how fast the W's corner rings down", 2.14, 0.04, 'GeV', 0.03, 'PDG 2026'), ('wshare', 'share of one of nine equal loads on the W', 0.1086, 0.0009, '', 0.005, 'PDG 2026'),
    ('beatlong', 'the long swap distance of neutrinos, for each GeV', 2.479684/7.60e-5, 2.479684/7.60e-5*0.022, 'km', 1e-3, 'PDG 2026'), ('beatshort', 'the short swap distance of neutrinos, for each GeV', 2.479684/(2.445e-3 + 7.60e-5), 9.3, 'km', 1e-3, 'PDG 2026'),
    ('muonium', "how much muonium's beat falls short of hydrogen's", 1 - 2455528941.0/2466061413.187, 4e-9, '', 1e-4, '2455528941.0(9.8) and 2466061413.187 MHz, from the template'),
]
def card():
    """The circuits as a material of their own: the 26 as settings, what they read out as numbers, the same tester"""
    sets = [Set(k, L.BY[k]['name'], L.BY[k]['value'], L.BY[k]['unit'], L.BY[k]['why'], add=L.BY[k]['unit'] == 'rad') for k in S.IDS26]
    return dict(id='circuits', settings=sets, law=law, numbers=[Num(i, n, v, e or 0.0, u, good=g, source=s) for i, n, v, e, u, g, s in OUT], given=[])
_done = None
def graded(crit):
    """which of the 26 the circuits read, what follows, what nothing moves, and what misses"""
    global _done
    if _done is None:
        m = card(); g = Gr.grade(m, crit); J = g['J']; ids = [s.id for s in g['settings']]; eye = np.eye(len(ids)); rows = list(J)
        reads = [k for j, k in enumerate(ids) if W.in_span(rows, eye[j], 1e-6)]; part = [k for j, k in enumerate(ids) if k not in reads and np.abs(J[:, j]).max() > 0.01]
        slots = set()
        for r in csv.DictReader(open(files()[1], encoding='utf-8'), delimiter='\t'): slots |= {x for x in r['settings'].replace(',', ' ').replace('(', ' ').split() if x in L.BY}
        _done = dict(reads=reads, part=part, none=[k for k in ids if k not in reads and k not in part], slots=sorted(slots), rank=W.rank(J), outs=[dict(id=n.id, name=n.name, unit=n.unit, value=n.value, source=n.source, calc=g['verdicts'][n.id]['value'], verdict=g['verdicts'][n.id]['verdict'], hit=g['verdicts'][n.id]['hit'], off=g['verdicts'][n.id]['off'], frm=(g['verdicts'][n.id]['from_'] or [[]])[0]) for n in m['numbers']], mark=mark(), version=version())
    return _done
