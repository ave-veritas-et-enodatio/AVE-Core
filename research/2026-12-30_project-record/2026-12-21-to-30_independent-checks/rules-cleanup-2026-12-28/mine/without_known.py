"""Their own test 3, but with the five lines on known physics left out of the count, as the headline 35 leaves them out."""
import sys,importlib.util
sys.path.insert(0,'/home/user/audit48/mine/proof/rules-cleanup')
spec=importlib.util.spec_from_file_location('cc','/home/user/audit48/mine/proof/rules-cleanup/check_cleanup.py'); cc=importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
wf=cc.wf; m=cc.cleaned()
for k in m:
    if k.startswith('k:'): m[k]['kind']='unlisted'
cc.use(m)
for r in wf.ROWS:
    loose=[k for k in wf.rests(r) if wf.MAP[k]['kind']=='unlisted']; print(r,wf.MAP[r]['name'][:50],'|',[wf.MAP[k]['name'] for k in loose])
print('rows that fall without k:',sorted(set(wf.ROWS)&wf.falls([k for k in m if k.startswith('k:')])))
for k in [x for x in m if m[x]['kind'] in('in',)]:
    pass
# what if u:nodir may stand in for square walls everywhere
for k,x in m.items():
    if '.10571' in x['leans_on']: print('leans on square walls:',k,x['name'],'|',x['leans_on'])
print({k:wf.MAP[k]['leans_on'] for k in ('r03','r12','r13','r10','r11','s01')})
