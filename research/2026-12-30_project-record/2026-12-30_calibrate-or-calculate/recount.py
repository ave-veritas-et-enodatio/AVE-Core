"""All boxes once more by another road (version 8, after the count.py of the reader who checked version 7).
It knows nothing of the sweep: it reads the map's marks from their file and asks each number at the readings in a list of its own, typed out a second time. Test 8 holds the sweep's boxes against it.
    python3 recount.py     prints its own count"""
import csv, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); FILE = os.path.join(os.environ.get('HARDWARE_MAP', os.path.join(HERE, 'laws', 'hardware-map')), 'marks-by-reading.tsv')
_q, _mix = [['proton_weight']], [['muon_life'], ['proton_weight']]
M = dict(alpha=[['ohms']], dark=[['dark_level']], me=[['electron_weight']], bias=[['muon_life']], weak=[['z_weight']], higgs=[['ripple_weight']], color=[['proton_weight', 'bursts_low', 'bursts_high']], mu=[['muon_electron']], tau=[['tau_electron']],
         up=_q, down=_q, strange=_q, charm=[['bursts_low'], ['bursts_high']], bottom=[['bursts_high']], top=[['proton_weight'], ['w_weight']], nu1=[['swap_long', 'swap_short']], nu2=[['swap_long']], nu3=[['swap_short']],
         q12=_mix, q23=_mix, q13=_mix, qd=_mix, n12=[['swap_long']], n23=[['swap_short']], n13=[['swap_short']], nd=[['swap_long'], ['swap_short']])      # inner brackets: any one will do
OWN = dict(rows=['alpha', 'color', 'me', 'mu', 'tau', 'up', 'down', 'strange', 'charm', 'bottom', 'top', 'nu1', 'nu2', 'nu3'], ours=['alpha', 'me'], readings=['dark'], flashes=['dark'])                                                 # what was put to a kind's own drawing
KINDS = ('smooth', 'links_on', 'rows', 'ours', 'readings', 'flashes', 'links', 'strings')
def boxes(kind, marks=None):
    """number -> (c calibrate, n not worked out, x no place; whose law answered). marks: reading -> mark, if they shouldn't come from the file"""
    if marks is None: marks = {r['reading']: r['mark'] for r in csv.DictReader(open(FILE, encoding='utf-8'), delimiter='\t') if r['kind'] == ('smooth' if kind == 'links_on' else kind)}
    out = {}
    for n, groups in M.items():
        st = ['r' if any(marks[r] in ('in', 'itself', 'trim') for r in g) else 'x' if all(marks[r] == 'fails' for r in g) else 'o' for g in groups]
        s = 'x' if 'x' in st else 'n' if 'o' in st else 'c'; out[n] = (s, '' if s != 'c' else 'k' if kind in ('smooth', 'links_on') else 'o' if n in OWN.get(kind, ()) else 'b')
    return out
def count(): c = Counter(x for k in KINDS for x in boxes(k).values()); return dict(calibrate=sum(v for (s, _), v in c.items() if s == 'c'), open=c[('n', '')], none=c[('x', '')], known=c[('c', 'k')], borrowed=c[('c', 'b')], own=c[('c', 'o')])
if __name__ == '__main__':
    print(count())
    for k in KINDS: b = boxes(k); print(k, dict(Counter(s for s, _ in b.values())), 'open:', ', '.join(n for n, v in b.items() if v[0] == 'n') or 'none')
