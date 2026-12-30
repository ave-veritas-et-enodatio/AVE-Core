import sys, json, random, copy, os
sys.path.insert(0,'/home/user/audit63/sk/S6/c0'); os.chdir('/home/user/audit63/sk/S6/c0')
import numpy as np
import tests as Te, thelist as L
from kinds import GOLDEN, VACUUMS
from engine import judge as Jd, sweep as W, nets, vacuum as V, grade as Gr
crit=json.load(open('criterion.json')); by={m['id']:m for m in GOLDEN+VACUUMS}
fake=dict(sets=2**26,sets_that_give_more=0,by_size=[],follows_most=0,seconds=0)
def run(m,fresh=True): return Te.run(m,crit,brute=fake if m['group']!='real' else None,fresh=fresh)
def show(t): return {k:v[0] for k,v in t.items() if v[0]=='fail'}
rng=random.Random(1)

wrong=dict(by['water'],expect=dict(density='calculate',stiffness='calibrate',skin='calibrate',sound='calibrate',ripple=('density','skin'))); print('new T4 on water with a wrong expect:',run(wrong)['T4'])
print('new T4 on all eight:',[(m['id'],run(m)['T4'][0]) for m in GOLDEN])
