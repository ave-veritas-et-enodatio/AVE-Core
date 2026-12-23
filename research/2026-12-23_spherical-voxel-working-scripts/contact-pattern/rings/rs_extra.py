# Extra, not frozen: what kind of set the zero levels of the half-filled sea make (surface, lines or points), by counting.
import numpy as np, itertools, json, pickle, math, time
from br_dress import PRIM, PINV
D=pickle.load(open('rs_list.pkl','rb')); pats=D['pats']; tail,head,pos=D['tail'],D['head'],D['pos']
LV=json.load(open('rs_levels.json')); kinds=[k['patterns'] for k in LV['kinds']]
L=4; d=pos[head]-pos[tail]; f=d@PINV/L; f-=np.round(f); d=(f*L)@PRIM
def cls(i):
    c=i//4; n=(c//16,(c//4)%4,c%4); return ((n[0]%2)*4+(n[1]%2)*2+(n[2]%2))*4+i%4
ct=np.array([cls(i) for i in tail]); ch=np.array([cls(i) for i in head])
# the 48 kinds of contact of the block of 32: one of each
key={}; 
for c in range(len(tail)): key.setdefault((ct[c],ch[c],tuple(np.round(d[c],6))),c)
sel=np.array(sorted(key.values())); assert len(sel)==48
B32=2*np.pi*PINV.T/2
M=30; rng=np.random.default_rng(5); off=rng.random(3)/M          # a grid of 30 a side in the zone of the block of 32, moved off the special points
g=np.array(list(itertools.product(range(M),repeat=3)))
K=((g/M)+off)@B32
out=[]
for kq,m in enumerate(kinds):
    i=m[0]; sg=1.0-2.0*pats[i]['A32'].astype(float)
    assert all((sg[ct==ct[c]][ (ch[ct==ct[c]]==ch[c]) ]==sg[c]).all() for c in sel)
    ph=-sg[sel][None,:]*np.exp(1j*(K@d[sel].T))                  # (nk,48)
    H=np.zeros((len(K),32,32),complex)
    for j,c in enumerate(sel): H[:,ct[c],ch[c]]+=ph[:,j]; H[:,ch[c],ct[c]]+=ph[:,j].conj()
    E=np.linalg.eigvalsh(H)                                      # (nk,32)
    mn=np.abs(E).min(axis=1)
    ws=[0.01,0.02,0.04,0.08,0.16]
    share_k=[float((mn<w).mean()) for w in ws]; share_lv=[float((np.abs(E)<w).mean()) for w in ws]
    def slope(a): 
        a=np.array(a); ok=a>0
        return [float(math.log(a[j+1]/a[j])/math.log(2)) if a[j]>0 and a[j+1]>0 else None for j in range(len(a)-1)]
    low=float(E.min())
    o=dict(kind=kq,pattern=i,widths=ws,share_of_wave_vectors_with_a_level_within_width_of_zero=share_k,power_from_doubling=slope(share_k),
           share_of_levels_within_width_of_zero=share_lv,power_of_levels_from_doubling=slope(share_lv),
           lowest_level_on_this_grid=low,highest=float(E.max()),share_of_levels_below_minus_2=float((E<-2).mean()))
    out.append(o); print(json.dumps(o))
json.dump(out,open('rs_extra.json','w'),indent=1)
