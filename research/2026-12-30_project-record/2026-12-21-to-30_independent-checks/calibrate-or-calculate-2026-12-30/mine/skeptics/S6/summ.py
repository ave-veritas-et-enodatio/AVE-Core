import json,sys,collections
b=json.load(open('/home/user/audit63/src3/out/sweep.json')); 
for d in sys.argv[1:]:
    try: o=json.load(open('/home/user/audit63/sk/S6/out_'+d+'/sweep.json'))
    except Exception as e: print(d,e); continue
    D=json.load(open('/home/user/audit63/sk/S6/out_'+d+'/data.json'))
    c=collections.Counter(v[0] for k in o['kinds'] for v in k['tests'].values())
    f=collections.defaultdict(list)
    for k in o['kinds']:
        for t,v in k['tests'].items():
            if v[0]=='fail': f[t].append((k['id']))
    print('==',d,dict(c)); 
    for t in f: print('   ',t,'fails on',len(f[t]),f[t],'|',next(k['tests'][t][1] for k in o['kinds'] if k['id']==f[t][0])[:160])
    print('    moved boxes',collections.Counter((x[1],x[2],x[3]) for x in o['changed']).most_common(6))
    print('    more:',{k['id']:k['combos']['sets_that_give_more'] for k in o['kinds'] if k['group']=='kept' and k['combos']['sets_that_give_more']})
    print('    T5 note smooth:',next(k['tests']['T5'] for k in o['kinds'] if k['id']=='smooth'))
    print('    page warnings:',D['stale'])
