import csv,sys,collections
S='/home/user/audit63/src3'; sys.path.insert(0,S); sys.dont_write_bytecode=True
import thelist as L
ids={n['name']:n['id'] for n in L.N}; need={n['id']:n['needs'] for n in L.N}
K={"Smooth space":'smooth',"Links laid on a space that's there":'links_on',"Neat rows with depth":'rows',"Our voxels":'ours',"Only readings":'readings',"Flashes":'flashes',"Links with nothing under them":'links',"Strings on a rolled-up shape":'strings'}
M={}
for r in csv.DictReader(open('/home/user/audit62/src/cells.tsv'),delimiter='\t'): M[r['kind'],int(r['line'])]=r['mark']
for l in range(1,14): M['links_on',l]=M['smooth',l]
B={(K[r['kind']],ids[r['number']]):r['verdict'] for r in csv.DictReader(open(S+'/out/boxes.tsv'),delimiter='\t') if r['kind'] in K and r['number'] in ids}
print(len(B),collections.Counter(B.values()))
def look(k,i):
    ms=[M[k,l] for l in need[i]]
    return 'no place' if 'fails' in ms else 'not shown' if 'open' in ms else 'calibrate'
bad=[(k,i,v,look(k,i)) for (k,i),v in B.items() if v!=look(k,i)]
print('lookup from the marks alone differs in',len(bad),'boxes, kinds',collections.Counter(b[0] for b in bad), [b[1] for b in bad][:30])
t=collections.Counter()
for (k,i),v in B.items():
    if v=='calibrate': t[k,tuple(sorted(set(M[k,l] for l in need[i])))]+=1
for x in sorted(t.items()): print(x)
print('in only',sum(v for (k,m),v in t.items() if m==('in',)),'with a by-hand line',sum(v for (k,m),v in t.items() if 'hand' in m), 'itself', sum(v for (k,m),v in t.items() if 'itself' in m))
for n in ('rerun3','rerun','A1','A2'): pass
