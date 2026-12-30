import re
s=open('/home/user/audit63/sk/S6/probe.py').read().split('# T8: random')[0]
s=s.replace("def run(m,fresh=True): return","def run(m,fresh=True):\n    Jd._memo.clear(); return")
exec(s)
import golden
lw=by['smooth']['law']
def q(f): return dict(by['smooth'],law=f)
def a(d): r=dict(lw(d)); r['x_way']=1.3; return r
def b(d): r=dict(lw(d)); r['f_z0']*=2; return r
for nm,f in(('light 1.3 times faster one way',a),('377 ohm twice as large',b)):
    t=run(q(f)); print('smooth:',nm,'| T9',t['T9'][0],'| fails',show(t))
cop=by['copper']
def fud(d):
    r=dict(golden.copper(d)); r['ratio']*=0.9131; r['heat']*=0.9131; return r
t=run(dict(cop,law=fud,expect_hit=True)); print('copper, factor 0.9131 picked by hand:',t['T12'],show(t))
ss=[copy.copy(s) for s in by['t6']['settings']]
for s in ss:
    if s.id=='skew': s.value=0.5
t=run(dict(by['t6'],settings=ss)); print('hyperbolic, skew one half: T9',t['T9'][0],show(t))
# T4 first half: can bad be nonempty? verdict calibrate always has movers by construction
import build
print('fingerprint of the sources now',build.fingerprint(open('criterion.json').read()),' in out/',json.load(open('/home/user/audit63/src3/out/sweep.json'))['fingerprint'])
