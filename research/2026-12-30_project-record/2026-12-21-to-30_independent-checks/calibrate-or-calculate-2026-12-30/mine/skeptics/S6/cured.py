"""the cures of D20 worked out from a finished build: which kinds would they fail?"""
import json,sys
sys.path.insert(0,'/home/user/audit63/sk/S6/base')
import golden
exp={m['id']:m['expect'] for m in golden.GOLDEN}
for d in sys.argv[1:]:
    p='/home/user/audit63/src3/out' if d=='untouched' else '/home/user/audit63/sk/S6/out_'+d
    try: o=json.load(open(p+'/sweep.json'))
    except Exception as e: print(d,'not there'); continue
    ids=[n['id'] for n in o['numbers']]; V=[k for k in o['kinds'] if k['group']!='real']; R=[k for k in o['kinds'] if k['group']=='real']
    t5=[k['id'] for k in V if k['combos']['sets_that_give_more']>0]; t12=[k['id'] for k in V if any(k['boxes'][i]['f'] in 'kf' for i in ids)]; pk=[k['id'] for k in V if k['boxes']['f_proton']['f'] in 'kf']
    t4=[]
    for k in R:
        for n in k['numbers']:
            w=exp[k['id']].get(n['id']); 
            if w is None: t4.append((k['id'],n['id'],'no expect')); continue
            ok=n['verdict']==w if isinstance(w,str) else n['verdict']=='follows' and set(n['from_'][0])==set(w)
            if not ok: t4.append((k['id'],n['id'],n['verdict'],w))
    print(d,'| new T5 fails on',len(t5),t5,'| new T12 without picks fails on',len(t12),t12,'| with the proton\'s 2.78 on the list also on',len(pk),'| new T4 fails:',t4)
