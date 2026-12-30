"""The final run: every bench, every particle, from the drawings, against the marks. Writes results.tsv and curves.npz"""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bench import *; from marks import M
part=sys.argv[1]; OUT=TMP+'final_%s.json'%part
import json
def got(b,p):
    if b[0]=='0': r=s0(p); return [r['electron'],r['positron']],{'keeps':r['keeps']}
    if b[0]=='1': r=s1(p); return [r['rest'] if MeV[p] else (0.0 if abs(r['rest'])<1e-6 else r['rest']),r['pace'],r['off']],{}
    if b[0]=='2': r=s2(p); g=r['given']; return ([r['through']/g]+([r['through']/g,r['before'],r['after']] if p=='electron' else [r['after']] if p!='proton' else [])),{k:float(v) for k,v in r.items()}
    if b[0]=='3': ks,T=s3(p,np.round(np.arange(0,3.21,0.05),3)); f=lambda k:float(T[np.argmin(abs(ks-k))]); return [f(.5),f(2.),f(2.5),f(3.)],{'k':list(ks),'T':[float(x) for x in T]}
    if b[0]=='4': r=s4(p); return [r['rings_at'][0],r['third']/r['a'].max()],{}
    if b[0]=='5': r=s5(p); return [r['laps'][1],r['laps'][2]],{'laps':r['laps']}
    if b[0]=='6': r=s6(p); return [r['g_half'] if 'g_half' in r else r['field_seen']],{k:[float(x) for x in r[k]] for k in('up_notes','down_notes') if k in r}
    if b[0]=='7': r=s7(p); return [r['levels'][0],r['same']],{'levels':[float(x) for x in r['levels']]}
    if b[0]=='8': r=s8(p); return [r['mean'],r['lines']],{}
    if b[0]=='9': return None,{}
def job(b,p):
    try: g,x=got(b,p)
    except Exception as e_: return dict(bench=b,particle=p,error=repr(e_)[:200])
    return dict(bench=b,particle=p,got=[float(v) for v in g] if g else None,extra=x)
keys=[k for k in M if k[0][0]!='9' and ((part=='push')==(k[0][0]=='2'))]
R=par(job,keys,3 if part=='push' else 4); json.dump(R,open(OUT,'w')); print(part,len(R),'runs,',sum('error' in r for r in R),'errors',[r for r in R if 'error' in r][:3])
