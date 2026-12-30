"""Puts the seven parts together, holds each reading against its mark and writes results-materials.tsv"""
import json, sys
TMP=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'tmp',''); KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*1),'')
R=[r for p in(1,2,3,4,5,6,7) for r in json.load(open(TMP+'mfinal_%d.json'%p))]
def ok(v,k,t): return (v is None and k is None) or (v is not None and k is not None and abs(v-k)<=t)
g=lambda x:'none' if x is None else '%.7g'%x
order={s:i for i,s in enumerate(('M0','M1','M2','M2b','M3','M4','M5','M6','M7','M7b','M8','M9','M9b'))}; R.sort(key=lambda r:order[r[0]])
out=['sheet\tmaterial\treading\tread off\tmark\tmay be off by\ton the mark']+['\t'.join([s,m,t,g(v),g(k),'%.2g'%e,'yes' if ok(v,k,e) else 'NO']) for s,m,t,v,k,e in R]
open(KIT+'results-materials.tsv','w').write('\n'.join(out)+'\n')
bad=[l for l in out[1:] if l.endswith('NO')]; print(len(R),'readings,',len(bad),'off the mark'); print('\n'.join(bad[:40]))
from collections import Counter; print(Counter(r[0] for r in R))
