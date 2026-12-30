#!/usr/bin/env python3
"""One command that rebuilds everything:  python3 build.py
It reads the criterion, the sources, the hardware map, the particle circuits and the sky fits, grades every material, turns the eleven assumptions off, runs the twenty-one tests, compares with the last build
and writes out/ (sweep.json, boxes.tsv, own-values.tsv, tests.tsv, index.html) and builds/<fingerprint>/.
  --criterion FILE  another criterion    --out DIR  somewhere else (then nothing is kept in builds/)    --force  rebuild even if nothing changed
  --as-is  don't take fresh copies of the hardware map and the particle circuits first"""
import argparse, glob, hashlib, json, os, re, shutil, sys, time, datetime, multiprocessing as mp
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')                                          # four workers with four threads each on four cores get in each other's way
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import snapshot; TAKEN = snapshot.take() if __name__ == '__main__' and '--as-is' not in sys.argv else []        # before anything reads them
import numpy as np
from engine import sweep as W, judge as Jd, grade as Gr
from engine import software as S, assume as As, circuits as Ci, settle as St, ladder as Ld
import tests as Te, thelist as L, flow as Fl
from kinds import GOLDEN, VACUUMS, KINDS, OUTS, TRICKS
from materials.common import MAP, SPEC
import claims as Cl
ALL = GOLDEN + VACUUMS
MAPS = [os.path.join(MAP, x) for x in ('cells.tsv', 'local-bulk.tsv', 'marks-by-reading.tsv', 'counts.tsv', 'lines-as-measured.tsv')]
def parts(crit_text):
    """a fingerprint for each thing a build is made from, so that the log can say which one changed"""
    f = lambda names: hashlib.sha256(b''.join(open(n, 'rb').read() for n in sorted(names))).hexdigest()[:12]; g = lambda *p: glob.glob(os.path.join(HERE, *p))
    mats = g('materials', '*.py') + [os.path.join(HERE, x) for x in ('thelist.py', 'golden.py', 'claims.py', 'kinds.py', 'atrest.py', 'flow.py', 'typed.tsv', 'typed-changes.tsv')]
    return {'the criterion': hashlib.sha256(json.dumps(json.loads(crit_text), sort_keys=True).encode()).hexdigest()[:12], 'the hardware map': f(MAPS),
            'the particle circuits': Ci.mark(), 'the sky fits': f([os.path.join(HERE, 'sky', 'fits.json')]), 'a material or a measured value': f(mats), 'the program': f(g('engine', '*.py') + g('engine', '*.c') + [os.path.join(HERE, x) for x in ('tests.py', 'regime.py', 'recount.py', 'typed.py', 'build.py', 'answer.py')]), 'the page': f(g('page', '*') + [os.path.join(HERE, 'page_data.py'), os.path.join(HERE, 'switches.py')])}
def fingerprint(crit_text):
    h = hashlib.sha256(crit_text.encode()); src = sorted([f for f in glob.glob(os.path.join(HERE, '**', '*.py'), recursive=True) if os.path.relpath(f, HERE).split(os.sep)[0] not in ('history', 'builds', 'out')] + glob.glob(os.path.join(HERE, 'engine', '*.c')) + glob.glob(os.path.join(HERE, 'page', '*')))          # what's kept of older versions doesn't make a new build
    for f in src + MAPS + [os.path.join(HERE, x) for x in ('sky/fits.json', 'typed.tsv', 'typed-changes.tsv')] + Ci.files(): h.update(os.path.basename(f).encode()); h.update(open(f, 'rb').read())
    return h.hexdigest()[:12]
_crit = None
def _init(c): global _crit; _crit = c; S.LOOPS = c.get('loops', 2)
def _grade(i):
    m = ALL[i]
    if m['group'] == 'real': g = Gr.grade(m, _crit); return i, dict(ids=g['ids'], J=Gr.clean(g).tolist(), n=len(g['ids']))
    g, _ = Jd.computed(m, _crit); rows = [k for k, x in enumerate(g['ids']) if x in L.BY]; J = Jd.sheet(m, g)
    return i, dict(ids=[g['ids'][k] for k in rows], J=J.tolist(), n=len(rows))
def _test(a):
    i, brute = a; m = ALL[i]; d = _pack(m, _crit); d['tests'] = Te.run(m, _crit, brute=brute, fresh=True); d['combos'] = brute or W.all_sets(np.zeros((0, 1))); d['guards'] = [t for t in Te.NAMES if Te.guard(m, t)]; return i, d
def _switch(i):
    """the assumptions turned off on one kind, as far as that is a sum"""
    m = ALL[i]; p = As.place(m); return i, dict(place={k: p[k] for k in ('law', 'slip', 'units', 'unseen', 'new')} | dict(alone=p.get('alone')), sizes=As.sizes(m, _crit) if m['group'] == 'kept' else None, laws=As.slots(m, _crit), one=As.one_sort(m, _crit))
def _pack(m, crit):
    """one kind for the page: every box, own values, tests come later"""
    d = dict(id=m['id'], name=m['name'], group=m['group'], picture=m['picture'], ee=m['ee'], drawing=m['drawing'], lesson=m['lesson'], energy=m['energy'], sources=m.get('sources', []))
    if m['group'] == 'real':
        g = Gr.grade(m, crit); d['numbers'] = [dict(id=n.id, name=n.name, unit=n.unit, value=n.value, source=n.source, **{k: v for k, v in g['verdicts'][n.id].items() if k in ('verdict', 'from_', 'hit', 'off')}) for n in m['numbers']]; return d
    r = Jd.judge(m, crit); boxes = {}
    for k, o in r['boxes'].items():
        b = {'f': {'calibrate': 'c', 'calculate': 'k', 'follows': 'f', 'not shown': 'n', 'no place': 'x', 'tied': 't'}[o['final']]}
        for a, t in (('by', 'by'), ('trim', 't'), ('if_ran', 'if'), ('lot', 'lot'), ('forbid', 'fb'), ('class', 'cl')):
            if o.get(a): b[t] = o[a]
        if o['kind'] == '26' and o['final'] == 'calibrate': b['w'] = o['whose'][0]; b['rs'] = o['reason'] if o.get('reason') != L.BY[k]['reason'] else ''
        if k == 'x_strong' and o['final'] == 'calibrate': b['w'] = 'k' if m['whose'] == 'known' else 'b'
        if o.get('how') and o['kind'] == '26': b['how'] = list(o['how'])
        if o['final'] in ('follows', 'tied'): b['from'] = o['from_'][0] if o['from_'] else []
        if o['final'] == 'calibrate' and o.get('by') and o['by'][0].startswith(('share_', 'left_')) and o['whose'] == 'own': b['p'] = 1                    # one setting for each particle: we put it there
        if o.get('hit') is not None and o['final'] in ('calculate', 'follows', 'tied'): b['h'] = int(o['hit']); b['off'] = float('%.3g' % o['off']) if o.get('off') is not None else None
        boxes[k] = b
    d.update(boxes=boxes, out_reason=m['out_reason'], picks=m['picks'], own_hand=m['own'], own=[{k: v for k, v in o.items() if k in ('state', 'id', 'name', 'value', 'unit', 'why', 'cls', 'limit', 'reading', 'source', 'trim')} for o in Jd.own_values(m, crit)],
             settings={s.id: dict(name=s.name, why=s.why, reason=s.reason, value=s.value, unit=s.unit) for s in m['settings']}, exact_note=m['exact_note'], marks={str(i): v[0] for i, v in m['marks'].items()}, meters={r: v[0] for r, v in m['meters'].items()}, whose=m['whose'], places=m['places'], dark=m['dark'])
    lk = {'uneven': 'ours', 'stretch': 'rows'}.get(m['id'], m.get('kind')); lb = Te.localbulk(); d['place'] = {str(i): lb[(lk, i)][:2] for i in range(1, 17) if (lk, i) in lb}
    return d
def compare(a, b):
    """which boxes moved between two builds"""
    out = []; A = {k['id']: k for k in a['kinds']}
    for k in b['kinds']:
        if k['id'] not in A: out.append((k['name'], 'new kind', '', '')); continue
        o = A[k['id']].get('boxes', {})
        for i, x in k.get('boxes', {}).items():
            y = o.get(i)
            if y is None: out.append((k['name'], i, '', x['f']))
            elif y['f'] != x['f']: out.append((k['name'], i, y['f'], x['f']))
            elif sorted(y.get('from', [])) != sorted(x.get('from', [])): out.append((k['name'], i, 'from ' + ', '.join(y.get('from', [])), 'from ' + ', '.join(x.get('from', []))))
        if A[k['id']].get('tests') != k.get('tests'):
            for t, v in k['tests'].items():
                was = A[k['id']].get('tests', {}).get(t)                                                    # a test that is new has nothing to move from
                if was and was[0] != v[0]: out.append((k['name'], t, was[0], v[0]))
    return out
def moved(changed):
    """how much moved, in words"""
    new = sum(c[1] == 'new kind' for c in changed); test = sum(c[1] in Te.NAMES for c in changed); box = len(changed) - new - test; say = lambda n, a, b: '%d %s' % (n, a if n == 1 else b)
    return ', '.join([say(box, 'box', 'boxes'), say(test, 'test result', 'test results')] + ([say(new, 'new material', 'new materials')] if new else [])) if changed else '0'
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--criterion', default=os.path.join(HERE, 'criterion.json')); ap.add_argument('--out', default=os.path.join(HERE, 'out')); ap.add_argument('--force', action='store_true'); ap.add_argument('--as-is', action='store_true'); a = ap.parse_args()
    t0 = time.time(); text = open(a.criterion).read(); crit = json.loads(text); fp = fingerprint(text); keep = os.path.abspath(a.out) == os.path.join(HERE, 'out')
    old = os.path.join(HERE, 'out', 'sweep.json'); last = json.load(open(old)) if os.path.exists(old) else None
    if keep and last and last['fingerprint'] == fp and not a.force: print('nothing changed since build', fp); return 0
    now = parts(text); was = (last or {}).get('parts', {})
    if last and not a.force and [k for k in now if was.get(k) != now[k]] == ['the page']:                # only the page changed: every mark stays, so nothing is graded again
        last.update(fingerprint=fp, previous=last['fingerprint'], built=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'), changed=[], moved='0', why='the page', parts=now); return write(last, a.out, keep, fp)
    _init(crit); say = lambda w: print('  %5.1f s  %s' % (time.time() - t0, w), flush=True); Te.bench('cubes'); Te.bench('foam'); Te.raw_count()
    with mp.Pool(4, initializer=_init, initargs=(crit,)) as p: tables = dict(p.imap_unordered(_grade, range(len(ALL)), 1))
    say('graded'); combos = {}                                                              # all combinations, once for each distinct table
    for i in sorted(tables):
        M = np.array(tables[i]['J']).reshape(tables[i]['n'], -1) if tables[i]['n'] else np.zeros((0, 1)); combos[i] = W.all_sets(M); combos[i]['independent'] = W.rank(M)
    with mp.Pool(4, initializer=_init, initargs=(crit,)) as p: res = dict(p.imap_unordered(_test, [(i, combos[i] if ALL[i]['group'] != 'real' else None) for i in range(len(ALL))], 1))
    say('combined, tested')
    with mp.Pool(4, initializer=_init, initargs=(crit,)) as p: sw = dict(p.imap_unordered(_switch, [i for i, m in enumerate(ALL) if m['group'] != 'real'], 1))
    say('assumptions turned off'); kinds = []
    for i in range(len(ALL)): res[i]['combos'] = combos[i]; res[i]['switch'] = sw.get(i); kinds.append(res[i])
    if fingerprint(text) != fp:                                                             # T13: a source changed while this ran
        for k in kinds: k['tests']['T13'] = ('fail', 'a source changed while the build ran')
    base = {k['id']: k for k in kinds}; copies = 0
    for k in kinds:                                                                         # how many runs only repeat the one on neat rows or on our voxels
        b = 'ours' if k['id'] == 'uneven' else 'rows' if k['id'] == 'stretch' or k['group'] == 'trick' else None; k['copies'] = [t for t, v in k['tests'].items() if b and v[0] != 'not run' and tuple(base[b]['tests'][t]) == tuple(v)]; copies += len(k['copies'])
    fails = [(k['name'], t) for k in kinds for t, v in k['tests'].items() if v[0] == 'fail' and t not in Te.NATURE]; against = [(k['name'], t) for k in kinds for t, v in k['tests'].items() if v[0] == 'fail' and t in Te.NATURE]
    cnt = lambda w, f=lambda k, t: True: sum(v[0] == w and f(k, t) for k in kinds for t, v in k['tests'].items())
    tally = dict(passed=cnt('pass'), hand=cnt('hand'), idle=cnt('not run'), failed=cnt('fail'), program=len(fails), nature=len(against), copies=copies, guards=cnt('pass', lambda k, t: t in k['guards']))
    out = dict(fingerprint=fp, built=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'), criterion=crit, seconds=round(time.time() - t0, 1), fails=fails, against=against, tally=tally, directions=As.directions(), settle=St.run(), ladder={str(f): Ld.table(f) for f in (61, 62, 63)}, circuits=Ci.graded(crit), sky=json.load(open(os.path.join(HERE, 'sky', 'fits.json'))),
               numbers=[dict(n, needs=Jd.NEED[n['id']], meter=Jd.GROUPS[n['id']], own_meter=n['id'] in L.OWN_METER, leans=L.LEANS.get(n['id'], '')) for n in L.N], units=[dict(id=i, name=n, value=v, unit=u, why=w) for i, n, v, u, w in L.UNITS],
               exact=[{k: x[k] for k in ('id', 'name', 'value', 'limit', 'form', 'source')} | dict(needs=Jd.NEED[x['id']], meter=Jd.GROUPS[x['id']]) for x in L.EXACT], follows=[dict(id='f_' + f[0], name=f[1], unit=f[2], value=f[3], err=f[4], good=f[5], needs=Jd.NEED['f_' + f[0]], meter=Jd.GROUPS['f_' + f[0]], source=f[6], cls=L.FCLASS[f[0]][0], forbid=L.FCLASS[f[0]][1]) for f in L.FOLLOWS], readings=_readings(), spec=SPEC,
               claims=Cl.CLAIMS, ave_core=Cl.AVE_CORE, test_names=Te.NAMES, bench=Te._bench, flow=Fl.page(), raw=Te.raw_count(), parts=now, kinds=kinds)
    out['changed'] = compare(last, out) if last else []; out['moved'] = moved(out['changed']); out['previous'] = last['fingerprint'] if last else None
    out['why'] = 'first build' if not last else ', '.join(k for k, v in now.items() if was.get(k) != v) or 'nothing, rebuilt by hand'
    return write(out, a.out, keep, fp)
def _readings():
    """the 26 said as measurements, and whether they give the 26 back"""
    from engine import readings as Rd
    c = Rd.complete(); return dict(rank=c['rank'], miss=c['miss'], rows=[dict(id=i, name=n, kind=k, value=v, err=e, unit=u, room=r, source=s, sum=c['values'][i], off=c['off'][i], leans=c['leans'][i]) for i, n, k, v, e, u, r, s in Rd.R])
def write(out, to, keep, fp):
    """everything that a build leaves behind"""
    a = argparse.Namespace(out=to); fails = out['fails']
    os.makedirs(a.out, exist_ok=True); json.dump(out, open(os.path.join(a.out, 'sweep.json'), 'w'), default=lambda x: x.item() if hasattr(x, 'item') else str(x), ensure_ascii=False, separators=(',', ':'))
    out = json.load(open(os.path.join(a.out, 'sweep.json')))
    word = {'c': 'calibrate', 'k': 'calculate', 'f': 'follows', 'n': 'not worked out', 'x': 'no place', 't': 'tied'}
    with open(os.path.join(a.out, 'boxes.tsv'), 'w') as f:
        f.write('kind\tnumber\tverdict on this drawing\twhose law answered\tits own setting\twhy it is free\tdigits to trim\tfollows from\tif the meter ran\twhat forbids anything else, or ties it\tread through\tlines of the spec\tits own meter on this kind\n')
        for k in out['kinds']:
            if k['group'] == 'real':
                for n in k['numbers']: f.write('\t'.join([k['name'], n['name'], n['verdict'], '', '', '', '', ', '.join(n['from_'][0]) if n['from_'] else '', '', '', '', '', '']) + '\n')
                continue
            for i, b in k['boxes'].items():
                s = [k['settings'][j] for j in b.get('by', [])]; q = next(x for x in out['numbers'] + out['exact'] + out['follows'] if x['id'] == i); ln = q['needs']; mt = '; '.join(' or '.join('%s: %s' % (r, k['meters'][r]) for r in g) for g in q['meter'])
                f.write('\t'.join([k['name'], q['name'], word[b['f']], {'k': 'known physics itself', 'b': 'borrowed', 'o': "the kind's own drawing"}.get(b.get('w'), ''), ' against '.join(x['name'] for x in s), s[0]['why'] if s else '', str(b.get('t', '')), ', '.join(b.get('from', [])), b.get('if', ''), b.get('fb', ''), {'scale': 'a scale', 'nearly': 'nearly a scale', 'law': 'a law', 'none': 'not read yet'}.get((q.get('through') or [''])[0], ''), ', '.join(map(str, ln)), mt]) + '\n')
    with open(os.path.join(a.out, 'own-values.tsv'), 'w') as f:
        f.write('kind\town value\tvalue\tunit\tclass\tits meter on this kind\tdigits to trim\tlimit\treading that could tell it\tsource\n')
        for k in out['kinds']:
            for o in k.get('own', []): f.write('\t'.join(map(str, [k['name'], o['name'], '%.6g' % o['value'], o['unit'], o['cls'], o['state'], o.get('trim') or '', o['limit'], o['reading'], o['source']])) + '\n')
            for o in k.get('own_hand', []): f.write('\t'.join(map(str, [k['name'], o['name'], o['value'], '', o['cls'] + ' (by hand)', '', '', o['limit'], o['reading'], o['source']])) + '\n')
    with open(os.path.join(a.out, 'tests.tsv'), 'w') as f:
        f.write('material\t' + '\t'.join('%s %s' % (t, n) for t, n in Te.NAMES.items()) + '\n')
        for k in out['kinds']: f.write(k['name'] + '\t' + '\t'.join('%s: %s' % tuple(k['tests'][t]) for t in Te.NAMES) + '\n')
    import page_data as Pd
    text = json.dumps(Pd.data(out, VACUUMS), ensure_ascii=False, separators=(',', ':')); hole = sorted(set(re.findall(r'\{[a-z_]+\}', text))); assert not hole, 'a sentence for the page with a hole in it: %s' % hole
    open(os.path.join(a.out, 'data.json'), 'w', encoding='utf-8').write(text)
    page = os.path.join(HERE, 'page', 'index.html')
    if os.path.exists(page): shutil.copy(page, os.path.join(a.out, 'index.html'))
    if keep:
        b = os.path.join(HERE, 'builds', fp); os.makedirs(b, exist_ok=True)
        for f in ('sweep.json', 'boxes.tsv', 'own-values.tsv', 'tests.tsv'): shutil.copy(os.path.join(a.out, f), b)
        with open(os.path.join(HERE, 'builds', 'log.tsv'), 'a') as f: f.write('%s\t%s\t%s moved\t%d tests failed\t%s\n' % (out['built'], fp, moved(out['changed']), len(fails), out['why']))
    print('build', fp, 'in', out['seconds'], 's;', len(fails), 'tests of the sweep failed', fails[:10]); print('  ', out['tally']); print('   against nature:', out['against'])
    for c in out['changed'][:40]: print('  moved:', *c)
    for w in Pd.words(out, out['raw']): print('  THE PAGE SAYS SOMETHING THIS BUILD DOES NOT BEAR OUT:', w)
    return 0
if __name__ == '__main__': sys.exit(main())
