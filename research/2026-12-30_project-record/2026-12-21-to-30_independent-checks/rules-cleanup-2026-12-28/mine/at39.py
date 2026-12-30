import importlib.util
spec=importlib.util.spec_from_file_location('cc','/home/user/audit48/mine/proof/rules-cleanup/check_cleanup.py'); cc=importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
wf=cc.wf; m=cc.cleaned()
STAY=[s['id'] for s in cc.SORT if s['proposed']==cc.STAY]; OURS=[n['id'] for n in cc.NEW if n['for']!='known']
m['k:three']['kind']='unlisted'
for k in ('.4925','.26664','r01'): m[k]['leans_on']=(m[k]['leans_on']+' k:which').strip()
cc.use(m); R=set(wf.ROWS); L=STAY+OURS+['k:gravity','k:weak','k:color','k:which']
print(len(L), 'loose', {r:[j for j in wf.rests(r) if wf.MAP[j]['kind']=='unlisted' and j!='u:one'] for r in wf.ROWS if [j for j in wf.rests(r) if wf.MAP[j]['kind']=='unlisted' and j!='u:one']}, 'idle', [k for k in L if not R&wf.falls([k])])
print('rows on the halves', sorted(R&wf.falls(['k:which'])))
f={s['id']:s['for'] for s in cc.SORT}|{n['id']:n['for'] for n in cc.NEW}; f['u:reach']='any'
from collections import Counter; c=Counter('any' if f[k] in('any','known') else 'hardware' for k in L); print(c)
