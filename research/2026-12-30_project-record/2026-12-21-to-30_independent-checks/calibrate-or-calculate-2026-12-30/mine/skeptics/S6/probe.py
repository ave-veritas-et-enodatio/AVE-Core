import sys, json, random, copy, os
sys.path.insert(0,'/home/user/audit63/sk/S6/base'); os.chdir('/home/user/audit63/sk/S6/base')
import numpy as np
import tests as Te, thelist as L
from kinds import GOLDEN, VACUUMS
from engine import judge as Jd, sweep as W, nets, vacuum as V, grade as Gr
crit=json.load(open('criterion.json')); by={m['id']:m for m in GOLDEN+VACUUMS}
fake=dict(sets=2**26,sets_that_give_more=0,by_size=[],follows_most=0,seconds=0)
def run(m,fresh=True): return Te.run(m,crit,brute=fake if m['group']!='real' else None,fresh=fresh)
def show(t): return {k:v[0] for k,v in t.items() if v[0]=='fail'}
rng=random.Random(1)
# T8: random marks, 13 lines, nonsense among them; judged straight, same condition as in tests.py
n=0; bad8=0; res={}
for i in range(3000):
    k=rng.choice(['smooth','rows','ours','readings','flashes','links','strings','waterlike']); m=dict(by[k]); m['marks']={j:(rng.choice(['in','open','fails','out','','failed','?']),'x') for j in range(1,14)}
    Jd._memo.setdefault((m['id'],str(sorted(crit.items()))),Jd.computed(by[k],crit)); b=Jd.judge(m,crit)['boxes']; n+=1
    bad8+=any(o['state']!='runs' and o['final'] in('calibrate','calculate','follows') for o in b.values())
print('T8: random mark sets',n,'that trip it',bad8)
import inspect
src=inspect.getsource(Jd.judge); src2=src.replace("elif v is None or st == 'open': o['final'] = 'not shown'","elif v is None: o['final'] = 'not shown'"); assert src!=src2
old=Jd.judge; exec(src2,Jd.__dict__); print('T8 with judge.py forgetting the open lines, on rows:',show(run(by['rows']))); Jd.judge=old
m=dict(by['rows'],marks={j:('failed','x') for j in range(1,14)}); print('rows with every mark misspelt "failed":',show(run(m)), Jd.judge(m,crit)['boxes']['color']['final'])
# T10
for v in ('',' ','The rows pay themselves twice',None):
    m=dict(by['rows'],energy=dict(by['rows']['energy'],payer=v)); t=run(m); print('T10 payer=%r'%v,show(t))
m=dict(by['rows'],energy=dict(put_in='a',stored='a',out='a',payer='a')); print('T10 every field "a"',show(run(m)))
m=dict(by['rows'],settings=[]);
# T13
print('T13 fresh False:',show(run(by['water'],False)),' True:',run(by['water'])['T13'][0],' None:',run(by['water'],None)['T13'][0])
print('T13 on rows, law and marks spoiled but fresh=True typed by build.py:',run(dict(by['rows'],marks={j:('in','') for j in range(1,14)}))['T13'][0])
# T12 real: calculated number typed in by hand to fit
import golden
def saltfit(d):
    r=golden.salt(d); r=dict(r); r['shape']=1.747564594633; return r
m=dict(by['salt'],law=saltfit); print('T12 salt, shape typed in:',run(m)['T12'],show(run(m)))
cop=by['copper']
m=dict(cop,law=lambda d: dict(golden.copper(d),ratio=golden.copper(d)['ratio']*0.9131),expect_hit=True); print('T12 copper with a hand factor 0.9131:',run(m)['T12'],show(run(m)))
m=dict(cop,law=lambda d: dict(golden.copper(d),ratio=2.23e-8*(d['kb']/golden.KB/(d['e']/1.602176634e-19))**2),expect_hit=True); t=run(m); print('T12 copper ratio typed in as measured:',t['T12'],show(t))
# expect not read
wrong=dict(by['water'],expect=dict(density='calculate',stiffness='calculate',skin='calculate',sound='calibrate',ripple='calibrate')); print('water with expect upside down:',show(run(wrong)))
# T3 nets
a=nets.cubes(); print('T3: cubes size a million times larger same fingerprint',nets.cubes(size=1e6).fingerprint()==a.fingerprint(),' size 1e-31',nets.cubes(size=1e-31).fingerprint()==a.fingerprint(),' stretched in one direction',nets.cubes(stretch=(1,1,1.5)).fingerprint()==a.fingerprint(),'capacitor',nets.cubes(cap=-5).fingerprint()==a.fingerprint())
k=nets.kelvin(); print('kelvin 1e6',nets.kelvin(size=1e6).fingerprint()==k.fingerprint(),nets.kelvin(size=0).fingerprint()==k.fingerprint())
o=nets.cubes
def cub(size=1.0,**q):
    n=o(size=size,**q)
    if size>1.05: n.shift=n.shift*2
    return n
nets.cubes=cub; print('T3 with a net whose size decides who touches whom:',show(run(by['rows']))); nets.cubes=o
# T3 material settings: does rows' settings go in?
m=dict(by['rows'],drawing=dict(by['rows']['drawing'],touch='Each part has nine neighbors when it is large and six when small.')); print('T3 rows whose words say size changes the neighbors:',show(run(m)))
# T9 smooth
lw=by['smooth']['law']
def heavy(d): r=dict(lw(d)); r['x_light']=0.0; r['x_way']=1.3; return r
m=dict(by['smooth'],law=heavy); t=run(m); print('T9 on smooth space whose light runs 1.3 times faster one way:',t['T9'],show(t))
def noise(d): r=dict(lw(d)); r['f_z0']=r['f_z0']*2; return r
t=run(dict(by['smooth'],law=noise)); print('T9 on smooth space with 2 x 377 ohm:',t['T9'][0],show(t))
# T3 on smooth: nothing of the material goes in
t=run(dict(by['smooth'],settings=by['smooth']['settings'][:],drawing={k:'x' for k in by['smooth']['drawing']})); print('T3 smooth with another drawing:',t['T3'][0])
# hyperbolic
t=run(by['t6']); print('hyperbolic T9:',t['T9'][0],t['T9'][1][:110],'| out because',by['t6']['out_reason'],'| lines failing',[i for i,v in by['t6']['marks'].items() if v[0]=='fails'])
m=dict(by['t6'],settings=[s for s in by['t6']['settings']]); 
import copy as C
ss=[C.copy(s) for s in by['t6']['settings']]
for s in ss:
    if s.id=='skew': s.value=0.5
m=dict(by['t6'],settings=ss,id='t6x'); t=run(m); print('hyperbolic with a real skew of one half:',show(t),t['T9'][0])
for nm in('t4','t3'): print(nm,by[nm]['out_reason'],run(by[nm])['T9'][0])
