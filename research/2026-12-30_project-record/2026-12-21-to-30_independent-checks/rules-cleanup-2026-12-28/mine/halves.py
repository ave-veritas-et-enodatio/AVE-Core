"""Rows that fall if 'an electron is a wave of two halves' had a line of its own."""
import importlib.util
spec=importlib.util.spec_from_file_location('cc','/home/user/audit48/mine/proof/rules-cleanup/check_cleanup.py'); cc=importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
wf=cc.wf; m=cc.cleaned(); m['k:halves']={'id':'k:halves','kind':'in','name':'halves','leans_on':'','said_by':'','note':''}
for k in ('.4925','.26664'): m[k]['leans_on']=(m[k]['leans_on']+' k:halves').strip()
cc.use(m); print('rows on two halves',sorted(set(wf.ROWS)&wf.falls(['k:halves'])))
