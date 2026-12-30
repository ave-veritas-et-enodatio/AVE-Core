# Writes ../local-bulk.tsv for other work to read. Usage: python3 -I export.py cells-local-bulk.tsv ../local-bulk.tsv
# local_or_bulk: part, bulk, edge, whole, everywhere, open    putin_or_comesout: put in (fundamental), half, comes out (emergent), open, fails
import csv,sys
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'))
assert len(R)==112   # 91 until 2026-12-30, 16:43 UTC: lines 14 to 16 are new
word={'fundamental':'put in','half':'half','emergent':'comes out','open':'open','fails':'fails'}
out=[]
for r in R:
    reason=r['reason'] or 'Open on the map: nobody has shown it on this kind, so nobody can say where it sits'
    out.append([int(r['line']),r['kind'],r['where'],word[r['from']],reason,r['source']])
smooth={o[0]:o for o in out if o[1]=='smooth'}
# links laid on a space that's already there: smooth space with a reason for gravity (step 10, links-up-close/result.md)
own={1:('everywhere','comes out','As smooth space, by the same three conditions. Where new links come from as space grows is owed','links-up-close/result.md; independent-audit/local-bulk-2026-12-30/CHECK.md'),
     3:('everywhere','put in','As smooth space. That everybody counts as many links through each patch is told, too','links-up-close/result.md'),
     9:('bulk','half',"Einstein's law comes out of how linked space is, once the balance is told: a small ball of empty space holds the most links it can",'arXiv 1505.04753; links-up-close/result.md'),
     10:('whole','put in','The whole has one state, and the links are part of it','links-up-close/result.md')}
for l in range(1,17):
    w,f,why,src=own.get(l) or (smooth[l][2],smooth[l][3],'As smooth space: '+smooth[l][4],smooth[l][5])
    out.append([l,'links_on',w,f,why,src])
order=['smooth','links_on','ours','rows','flashes','readings','links','strings']
out.sort(key=lambda o:(o[0],order.index(o[1])))
assert len(out)==128 and len({(o[0],o[1]) for o in out})==128 and all(all(str(x).strip() for x in o) for o in out)
with open(sys.argv[2],'w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['line','kind','local_or_bulk','putin_or_comesout','reason','source']); w.writerows(out)
print(len(out),'rows written')
