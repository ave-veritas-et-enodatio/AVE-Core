import importlib.util
from collections import Counter
spec=importlib.util.spec_from_file_location('cc','/home/user/audit48/mine/proof/rules-cleanup/check_cleanup.py'); cc=importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
wf=cc.wf; import copy; O=copy.deepcopy(wf.MAP)
STAY=[s['id'] for s in cc.SORT if s['proposed']==cc.STAY]; OURS=[n['id'] for n in cc.NEW if n['for']!='known']; K=[n['id'] for n in cc.NEW if n['for']=='known']
print([ (k,wf.MAP[k]['name'],wf.MAP[k]['leans_on']) for k in wf.ROWS if 'amil' in wf.MAP[k]['name']])
def go(label,links,orsq=False):
    wf.MAP=copy.deepcopy(O); m=cc.cleaned()
    for k,v in links: m[k]['leans_on']=(m[k]['leans_on']+' '+v).strip()
    if orsq: m['.4668']['leans_on']=m['.4668']['leans_on'].replace('.10571','.10571|u:nodir')
    cc.use(m); R=set(wf.ROWS); L=STAY+OURS+K
    loose={r:[j for j in wf.rests(r) if wf.MAP[j]['kind']=='unlisted' and j!='u:one'] for r in wf.ROWS}
    print(label,len(L),'| no line:',{r:v for r,v in loose.items() if v} or 'none','| idle:',[wf.MAP[k]['name'] for k in L if not R&wf.falls([k])] or 'none')
H=[('.4925','k:which'),('.26664','k:which'),('r01','k:which')]
fam=[k for k in wf.ROWS if 'amil' in wf.MAP[k]['name']][0]
go('as proposed',[]); go('halves',H); go('halves+three',H+[(fam,'k:three')]); go('and the or',H+[(fam,'k:three')],True)
