exec(open('/home/user/audit63/sk/S6/breaks.py').read().split('# 1 color')[0])
def cure(d):
    sub(d,'tests.py',"t['T5'] = OK(not wrong and agree,","t['T5'] = OK(not wrong and agree and (real or b['sets_that_give_more'] == 0),")
    sub(d,'tests.py',"o.get('kind') == '26' and o['final'] == 'calculate']","o.get('kind') == '26' and o['final'] in ('calculate', 'follows')]")
    sub(d,'tests.py',"    else: t['T4'] = OK(not bad and not miss,","""    if real:
        def same(k, w):
            o = g['verdicts'][k]; return o['verdict'] == w if isinstance(w, str) else o['verdict'] == 'follows' and set(o['from_'][0]) == set(w)
        off = [k for k, w in m['expect'].items() if not same(k, w)] + [n.id for n in m['numbers'] if n.id not in m['expect']]
        if off: t['T4'] = ('fail', 'not as expected: ' + ', '.join(off))
    else: t['T4'] = OK(not bad and not miss,""")
for a in ('b1','b2','b3','b4'):
    c='c'+a[1]; 
    if os.path.exists(B+c): shutil.rmtree(B+c)
    shutil.copytree(B+a,B+c,ignore=shutil.ignore_patterns('__pycache__')); cure(c)
mk('c0'); cure('c0')
