"""Their part 4 for 'every wall stands square', once the new line may stand in for it wherever the check of the settling test says so."""
import importlib.util
spec=importlib.util.spec_from_file_location('cc','/home/user/audit48/mine/proof/rules-cleanup/check_cleanup.py'); cc=importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
wf=cc.wf; m=cc.cleaned()
print('as it is:',end=' '); cc.use(m); print(sorted(set(wf.ROWS)&wf.falls(['.10571'])))
for k in ('.4668','.12480'): m[k]['leans_on']=m[k]['leans_on'].replace('.10571','.10571|u:nodir')
cc.use(m); print('either-or: rows that fall without square walls:',sorted(set(wf.ROWS)&wf.falls(['.10571'])))
