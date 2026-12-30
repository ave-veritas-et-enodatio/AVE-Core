"""Step 5: rows for the picture of all pulls, straight from the board's loaded run. 2026-12-30."""
import sys; sys.path[:0]=['/tmp/s5','/mnt/project-files/ee-map/step5']
import io, contextlib, json
with contextlib.redirect_stdout(io.StringIO()): import board as B
rows,judge=B.rows,B.judge
lab=dict(el2='cesium',el1='rubidium',ps2='older split',ps4='2S to 2P0',ta8='electron door with a light',wz2='CDF’s W',wz1='all other W’s',nu16='LSND',nu17='MiniBooNE',nu18='',nu19='gallium, two tanks')
name=dict(electron='Electron',light='Light',positronium='Positronium',muon='Muon',tau='Tau',filter='Weak filter',Higgs='Higgs',neutrinos='Neutrinos')
out=[]; W=.2
order=['light','electron','positronium','muon','tau','filter','Higgs','neutrinos']
for g in order:
    v=[(judge(i,2)[1],i) for i in rows if rows[i]['group']==g and judge(i,2)[1] is not None]; v.sort(); cnt={}
    for p,i in v:
        b=round(p/W); k=cnt.get(b,0); cnt[b]=k+1
        w=rows[i]['what'].replace("'",'’')
        out.append(dict(id=i,group=name[g],what=w[0].upper()+w[1:],off=round(p,2),bin=b,up=k,miss='yes' if not judge(i,2)[0] else 'no',label=lab.get(i,'')))
    print(g,len(v),'highest pile',max(cnt.values()),'range',round(v[0][0],2),round(v[-1][0],2))
open('figure_rows.json','w').write(json.dumps(out,ensure_ascii=False))
js='['+','.join("{id:'%s',group:'%s',what:'%s',off:%s,bin:%d,up:%d,miss:'%s',label:'%s'}"%(r['id'],r['group'],r['what'],r['off'],r['bin'],r['up'],r['miss'],r['label']) for r in out)+']'
open('figure_rows.js','w').write(js); print(len(out),len(js))
