"""Boxes after this check's list, once with the rule read kindly and once strictly. Paper only."""
import csv,collections
K=['smooth','rows','strings','links','ours','readings','flashes']
M={};L={}
for r in csv.DictReader(open('/home/user/audit71/src59/graded-by-readings/marks-by-reading.tsv'),delimiter='\t'):
    M[(r['reading'],r['kind'])]=r['mark'];L[r['reading']]=int(r['line'])
def box(m,l,k):
    s=[m.get((i,k),'open') for i in L if L[i]==l]; s=[x for x in s if not x.startswith('line')]
    if not s or all(x=='open' for x in s): return 'open'
    if 'fails' in s: return 'fails'
    if 'open' in s or 'hand' in s: return 'hand'
    return 'in' if 'in' in s else 'itself'
def put(m,k,mk,*ids):
    for i in ids: assert (i,k) in m,(i,k); m[(i,k)]=mk
def line(*n): return [i for i in L if L[i] in n]
base=dict(M)
put(base,'links','open','electron_weight','muon_electron','tau_electron','light_neutrinos','swap_short','swap_long','ohms_near_mass')
put(base,'links','fails',*line(14)); put(base,'links','in',*line(4)); put(base,'links','in',*line(9))
put(base,'rows','hand','magnet','hydrogen_line')
for k in('ours','rows'): put(base,k,'open','lone_electron')
put(base,'ours','open','no_twin')
kind=dict(base)                                                    # a size or an open point charged once, C2 stays, area rule counts
put(kind,'smooth','in','dark_level'); put(kind,'ours','in','dark_level')
strict=dict(base)
put(strict,'rows','hand','one_pace_colors','electron_weight','muon_electron','tau_electron'); put(strict,'ours','hand','one_pace_colors')
put(strict,'strings','open','ohms_near_mass','pulsar_loss'); put(strict,'links','open','pulsar_loss','ohms','atoms_neutral','neutron_neutral')
put(strict,'readings','open','atoms_neutral','neutron_neutral')
put(strict,'flashes','open',*line(3,14)); put(strict,'rows','open',*line(14))
R=('itself','in')
def runs(m,k): return [l for l in range(1,17) if box(m,l,k) in R]
assert {k:len(runs(M,k)) for k in K}=={'smooth':13,'ours':4,'rows':9,'flashes':2,'readings':3,'links':9,'strings':8}
for n,m in(('author',M),('kind',kind),('strict',strict)):
    print(n)
    for k in K:
        c=collections.Counter(box(m,l,k) for l in range(1,17)); print('  %-9s %2d %s  %s'%(k,len(runs(m,k)),runs(m,k),dict(c)))
ch=[(l,k,box(M,l,k),box(kind,l,k),box(strict,l,k)) for k in K for l in range(1,17) if len({box(M,l,k),box(kind,l,k),box(strict,l,k)})>1]
for t in ch: print(*t)
print(len(ch))
