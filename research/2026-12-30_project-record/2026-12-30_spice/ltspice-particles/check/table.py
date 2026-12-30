import sys,json; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from marks import M; from engine import KIT,TMP
R=json.load(open(TMP+'final_rest.json'))+json.load(open(TMP+'final_push.json')); G={(r['bench'],r['particle']):r for r in R}
rows=[['bench','particle','what','wanted','circuit','within','agrees','measured','against the measured value','where the wanted value comes from']]; bad=0
for (b,p),l in M.items():
    if b[0]=='9':
        x=G[('2 push',p)]['extra']; g=[x['gap']/x['given']]
    else: g=G[(b,p)]['got']
    assert len(g)==len(l),(b,p,g,l)
    for (w,want,tol,meas,src),v in zip(l,g):
        ok=abs(v-want)<=tol; bad+=not ok
        vs='' if meas is None else ('passes, %.2g off'%(abs(v-meas)/abs(meas)) if meas and abs(v-meas)<=2e-3*abs(meas) else 'passes' if meas==v or (meas==0 and abs(v)<1e-6) else 'FAILS' )
        if b[0]=='8': vs='FAILS: stays below' if v<2.07 else 'passes: reaches it'
        rows.append([b,p,w,'%.6g'%want,'%.6g'%(0 if abs(v)<1e-12 else v),'%g'%tol,'yes' if ok else 'NO','' if meas is None else '%.8g'%meas,vs,src])
open(KIT+'results.tsv','w').write('\n'.join('\t'.join(r) for r in rows)+'\n')
for r in rows: print(' | '.join(r[:9]))
print(len(rows)-1,'rows,',bad,'off the mark')
