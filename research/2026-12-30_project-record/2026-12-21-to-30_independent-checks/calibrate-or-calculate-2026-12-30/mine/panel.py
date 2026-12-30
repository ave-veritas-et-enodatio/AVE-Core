import json,collections,csv
d=json.load(open('/home/user/audit63/src3/out/data.json'))
ks=d['kinds']; print(type(ks), len(ks)); k=ks[0] if isinstance(ks,list) else list(ks.values())[0]; print(k.keys())
rows=list(csv.DictReader(open('/home/user/audit63/src3/out/boxes.tsv'),delimiter='\t'))
names=[n['name'] for n in d['numbers']]
per=collections.defaultdict(collections.Counter)
for r in rows:
    if r['number'] in names: per[r['kind']][r['verdict']]+=1
for a,b in per.items(): print(a,dict(b))
for kn in ['Smooth space','Neat rows with depth','Our voxels','Only readings','Flashes','Links with nothing under them']:
    print('==',kn)
    for r in rows:
        if r['kind']==kn and r['number'] in names and r['verdict']=='calibrate': print('  ',r['number'],'|',r['by which setting'],'|',r['why it is free'][:60])
