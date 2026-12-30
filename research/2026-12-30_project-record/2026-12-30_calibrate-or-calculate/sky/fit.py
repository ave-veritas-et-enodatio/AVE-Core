"""Fits every form to DESI's 13 distances with three numbers of the early sky, and with each of three supernova sets on top. Writes sky/fits.json.
Needs the four public clones named in dr_sky.py under DRIFT_DATA (default /home/user). About three minutes.   python3 sky/fit.py"""
import json, math, os, sys, time, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import forms as F, dr_sky as D, lumps as Lu
from multiprocessing import Pool
SETS = [None, 'Pantheon+', 'Union3.1', 'DES-Dovekie']
FORMS = [  # id, make, start of the free numbers, low, high, other starts
    ('battery', 'steady', (), None, None, ()), ('resistor', 'late', (1.0,), None, None, ('fixed',)), ('power', 'late', (0.0,), None, None, ()), ('square', 'square', (), None, None, ()),
    ('coil_leaky', 'coil_leaky', (0.49,), [0.3], [0.8], ()), ('coil_leaky_clumps', 'coil_leaky', (0.45,), [0.02], [0.9], ((0.3,), (0.1,))), ('future', 'future', (0.8,), [0.2], [6], ((0.6,), (1.2,))),
    ('past', 'past', (30.0,), [0.3], [1000], ()), ('age', 'age', (), None, None, ()), ('transformer', 'fed', (0.0,), None, None, ()), ('friction', 'friction', (), None, None, ()),
    ('switched', 'switched', (2.3,), [0.3], [40], ((1.5,), (3.5,))), ('shared', 'shared', (0.0,), [-0.4], [0.4], ()), ('w', 'w', (-1.0,), None, None, ()), ('two', 'two', (-0.9, -0.3), None, None, ())]
# a second coil: make, how it starts, and when (a redshift), unless the start is fitted, too. Its own time over the usual unit of time is 1/s
LOW, HIGH = [0.005, 1.2], [8, 1e4]
COILS = [  # id, make, starts of the free numbers
    ('remembers', ('remembers', 'rest'), ((0.4, 3.5), (0.25, 6.0))), ('remembers_picked', ('remembers', 'rest', 3.5), ((0.4,),)), ('remembers_early', ('remembers', 'rest', 1100.0), ((0.1,), (0.02,))), ('remembers_flux', ('remembers', 'flux', 6.5e7), ((0.3,),)),
    ('remembers_square', ('remembers_square', 'rest'), ((0.25, 5.0), (0.12, 8.0))), ('remembers_square_picked', ('remembers_square', 'rest', 5.0), ((0.2,),)),
    ('two_coils', ('two_coils', 'rest', 1100.0), ((0.1,), (1.0,))), ('two_coils_flux', ('two_coils', 'flux', 1100.0), ((0.8,),)), ('two_coils_late', ('two_coils', 'rest', 2.0), ((0.1,), (0.8,)))]
UNIT_GYR = 9.777922                                                               # one over 100 km/s/Mpc, in billions of years
def _curve(lv): n = np.asarray(lv[0], float); u = np.asarray(lv[1], float)/float(lv[1][-1]); return np.expm1(-n)[::-1], u[::-1]                     # a second coil's level over today's, by redshift
def _above(lv):
    z, u = _curve(lv); hi = z[(u > 1.0005) & (z > 0.01)]; return float(hi.max()) if len(hi) else None                                  # how far back it was still above today's
def _at(lv, z0): z, u = _curve(lv); return float(np.interp(z0, z, u))
def sums(sets): return hashlib.sha256(json.dumps(sets, sort_keys=True).encode()).hexdigest()[:12]                                       # so that a number changed by hand shows (test 17)
def job(sn):
    s = F.Sky(sn); b = s.best('steady'); out = {}
    for id, make, start, low, high, more in FORMS:
        F.READ = 'clumps' if id.endswith('clumps') else 'growth'; best = None; fixed = more == ('fixed',)
        for st in (start,) + (() if fixed else more):
            for p0 in ((b['p'],) if make not in ('square', 'past') else ([0.6, 0.142, 0.0222], [0.9, 0.16, 0.02], [1.4, 0.19, 0.016])):
                try: f = s.best(make, st, fixed=fixed, p0=p0, low=low, high=high)
                except Exception as e: continue
                if best is None or f['chi2'] < best['chi2']: best = f
        d = [float(x) for x in best['dials']]; q, turn = F.pace(make, best['dials'], best['p']); n = 0 if fixed else len(start)
        r = dict(chi2=best['chi2'], worse=best['chi2'] - b['chi2'], dials=d, err=[float(math.sqrt(best['cov'][3 + i, 3 + i])) for i in range(n)], p=[float(x) for x in best['p']], q0=q, turned=turn, matter=float(D.matter(best['p'])))
        if id == 'age': r['n'] = F.age(float(best['p'][0]), float(best['p'][1]))[1]
        if id == 'friction': r['z'] = F.friction(*[float(x) for x in best['p']])[1]
        if id == 'transformer': z = np.expm1(np.linspace(0, math.log(1101), 4001)); u = F.space(make, best['dials'], 1/(1 + z), *best['p'])[1]; r['under_from'] = float(z[u < 0][0]) if (u < 0).any() else None      # the redshift before which its level is under nought
        if id.startswith('coil_leaky'): r['more_matter'] = F.early_share('coil_leaky', d, *best['p'][:2])[0]; r['s'] = 2/d[0] - 4
        out[id] = r
    F.READ = 'growth'; k = {}
    for id, make, starts in COILS:
        best = None
        for st in starts:
            for p0 in (b['p'], [0.6, 0.142, 0.0222]):
                try: f = s.best(make, st, p0=p0, low=LOW, high=HIGH, most=60)
                except Exception as e: continue
                if best is None or f['chi2'] < best['chi2']: best = f
        d = [float(x) for x in best['dials']]; q, turn = F.pace(make, best['dials'], best['p']); n = len(d); zs = d[1] if n > 1 else make[2]
        lv = F.Se.solve(make[0], d[0], float(zs), float(best['p'][0]), float(best['p'][1]), make[1])
        out[id] = dict(chi2=best['chi2'], worse=best['chi2'] - b['chi2'], dials=d, err=[float(math.sqrt(best['cov'][3 + i, 3 + i])) for i in range(n)], p=[float(x) for x in best['p']], q0=q, turned=turn, matter=float(D.matter(best['p'])),
                       start=float(zs), above_from=_above(lv), at_2_5=_at(lv, 2.5), own_time_Gyr=float(UNIT_GYR/d[0]), least=float(np.min(lv[1])/lv[1][-1]), most=float(np.max(lv[1])/lv[1][-1]))
    for bao in (True, False):
        if not bao and not sn: continue
        a, l = Lu.fit(Lu.steady, sn, bao=bao), Lu.fit(Lu.timescape, sn, start=(0.76, 30.0), bao=bao); k['with galaxies' if bao else 'supernovae alone'] = dict(steady=a, lumps=l, worse=l['chi2'] - a['chi2'])
    return sn or 'no supernovae', dict(count=s.count, forms=out, lumps=k)
if __name__ == '__main__':
    t = time.time()
    with Pool(4) as p: res = dict(p.map(job, SETS, 1))
    res = dict(made=time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), seconds=round(time.time() - t, 1), data={k: D.digest(k) for k in ('bao', 'baocov', 'ppnew', 'ppcov', 'u31', 'dov', 'dovinv')},
               program={f: hashlib.sha256(open(os.path.join(HERE, f), 'rb').read()).hexdigest()[:12] for f in ('dr_sky.py', 'forms.py', 'second.py', 'second.c', 'lumps.py', 'fit.py')}, sets=res)
    res = json.loads(json.dumps(res)); res['sum'] = sums(res['sets']); json.dump(res, open(os.path.join(HERE, 'fits.json'), 'w'), indent=1)
    for sn, r in res['sets'].items():
        print(sn, r['count'])
        for id, f in r['forms'].items(): print('   %-18s worse by %9.2f  %s +- %s  h %.4f matter %.4f q0 %.3f turned %s %s' % (id, f['worse'], [round(x, 4) for x in f['dials']], [round(x, 4) for x in f['err']], f['p'][0], f['matter'], f['q0'], None if f['turned'] is None else round(f['turned'], 2), {k: round(f[k], 3) for k in ('n', 'z', 'more_matter', 's', 'start', 'own_time_Gyr', 'least', 'most') if k in f}))
        for w, l in r['lumps'].items(): print('   lumps, %-18s worse by %7.2f  share of empty %.3f' % (w, l['worse'], l['lumps']['dial']))
    print(res['seconds'], 's')
