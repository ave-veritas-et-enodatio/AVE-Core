#!/usr/bin/env python3
"""The same sweep with the hardware map's marks read otherwise. Another Claude checked the marks on 2026-12-30, 16:57 UTC, and would change 21 of the 112 boxes, some of them only if
the map's grading rule is read one way (/mnt/project-files/independent-audit/meter-readings-and-grades-2026-12-30/, its list is in marks-otherwise.tsv). This builds the whole sweep twice more, once with the rule read
kindly and once strictly, keeps neither, and writes otherwise.json. A box that the map has changed since then is left as the map has it. Once the map moves, page and tests drop the comparison by themselves."""
import csv, hashlib, json, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); MAP = os.path.join(HERE, 'laws', 'hardware-map')
def mark(): return hashlib.sha256(open(os.path.join(MAP, 'cells.tsv'), 'rb').read()).hexdigest()[:12]
def load():
    """the comparison, or nothing if the map has moved since it was made"""
    p = os.path.join(HERE, 'otherwise.json'); d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None
    return d if d and d['map'] == mark() else None
def short(s):
    import regime as Re
    ks = {k['id']: k for k in s['kinds'] if k['group'] == 'kept'}; word = {'c': 'calibrate', 'k': 'calculate', 'f': 'follows', 't': 'tied', 'n': 'open', 'x': 'none'}; ids = [n['id'] for n in s['numbers']]
    return dict(fails=s['fails'], against=s['against'], boxes={i: {n: k['boxes'][n]['f'] for n in ids} for i, k in ks.items()}, regimes={i: {a: b for a, b in Re.regime(k).items() if a in ('left', 'lines', 'hand', 'here', 'new', 'could', 'likely')} for i, k in ks.items()})
def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, 'marks-otherwise.tsv'), encoding='utf-8'), delimiter='\t')); out = dict(map=mark(), rows=rows, runs={})
    runs = {'map': None, 'kindly': 'kindly', 'strictly': 'strictly'}; sys.path.insert(0, HERE); out['runs']['map'] = short(json.load(open(os.path.join(HERE, 'out', 'sweep.json'), encoding='utf-8')))
    for name in ('kindly', 'strictly'):
        tmp = tempfile.mkdtemp(); m = os.path.join(tmp, 'map'); shutil.copytree(MAP, m); p = os.path.join(m, 'cells.tsv'); r = csv.DictReader(open(p, encoding='utf-8', newline=''), delimiter='\t'); cells = list(r); done = 0
        for x in rows:
            for c in cells:
                if c['kind'] == x['kind'] and c['line'] == x['line'] and c['mark'] == x['was'] and c['mark'] != x[name]: c['mark'] = x[name]; done += 1
        with open(p, 'w', encoding='utf-8', newline='') as f: w = csv.DictWriter(f, r.fieldnames, delimiter='\t'); w.writeheader(); w.writerows(cells)
        res = subprocess.run([sys.executable, os.path.join(HERE, 'build.py'), '--as-is', '--force', '--out', os.path.join(tmp, 'out')], env=dict(os.environ, HARDWARE_MAP=m), capture_output=True, text=True); print(name, done, 'boxes changed;', res.stdout.strip().splitlines()[3:6], res.stderr[-600:])
        out['runs'][name] = short(json.load(open(os.path.join(tmp, 'out', 'sweep.json'), encoding='utf-8'))); out['runs'][name]['changed'] = done; shutil.rmtree(tmp)
    json.dump(out, open(os.path.join(HERE, 'otherwise.json'), 'w', encoding='utf-8'), ensure_ascii=False); show(out)
def show(d):
    from collections import Counter
    base = d['runs']['map']['boxes']
    for name, r in d['runs'].items():
        c = Counter(v for k in r['boxes'].values() for v in k.values()); moved = [(k, n, base[k][n], v) for k in r['boxes'] for n, v in r['boxes'][k].items() if v != base[k][n]]
        print(name, dict(c), 'tests of the sweep failed:', r['fails'], 'against nature:', r['against'], '\n   boxes moved:', moved)
        for k, g in r['regimes'].items(): print('   %-9s %2d lines, %d by hand, leaves out %s, reads %d of %d, %s' % (k, len(g['lines']), len(g['hand']), g['left'], len(g['here']), g['new'], 'could make a prediction' if g['could'] else 'no'))
if __name__ == '__main__': (lambda d: show(d) if d and '--show' in sys.argv else main())(load())
