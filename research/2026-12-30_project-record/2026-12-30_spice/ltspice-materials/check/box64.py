"""One whole charge on one voxel of a box of about 64, plus one capacitor for all that lies outside the box: how close to the endless net?"""
import numpy as np
from nets import rows,kelvin
from diamond import diamond
from uneven import foam
def tile(net,pos,shape,cell):
    """repeat a net over a box. cell: the box's repeat vectors in units of the net's own (3x3 ints), returns n, walls (i,j,C), side of the box"""
    A=net['A']; B=np.array(cell)@A; inv=np.linalg.inv(B); r=range(-12,13); S={}
    for a in r:
        for b in r:
            for c in r:
                for k,p in enumerate(pos):
                    x=(np.array(p)+np.array((a,b,c))@A)@inv
                    if np.all(x>-1e-9) and np.all(x<1-1e-9): S[tuple(np.round(x,6)%1)]=len(S)
    out=[]
    def idx(x): x=np.round(x-np.floor(x+1e-9),6)%1; return S[tuple(np.round(x,6)+0.0)]
    for a in list(S):
        for k,p in enumerate(pos): pass
    P=np.array(sorted(S,key=S.get))@B
    for a in r:
        for b in r:
            for c in r:
                o=np.array((a,b,c))@A
                for i,j,R,v,C in net['links']:
                    x=(np.array(pos[i])+o)@inv
                    if np.all(x>-1e-9) and np.all(x<1-1e-9): out.append((idx(x),idx((np.array(pos[i])+o+np.array(v))@inv),C))
    return len(S),out,abs(np.linalg.det(B))**(1/3),P
def charge(n,walls,side):
    K=np.zeros((n,n))
    for i,j,C in walls:
        if i!=j: K[i,i]+=C; K[j,j]+=C; K[i,j]-=C; K[j,i]-=C
    d=np.diag(np.linalg.pinv(K)); return d,d+0.225785/side
def boxes():
    A0=2**(1/3); e=np.eye(3,dtype=int)
    net,_,_,C,L=diamond()
    o={'rows':tile(rows(),[np.zeros(3)],None,e*4),
       'ours':tile(kelvin(A0),[np.zeros(3)],None,3*np.array([[0,1,1],[1,0,1],[1,1,0]])),
       't11b':tile(net,[np.zeros(3),np.array([.5,.5,.5])],None,2*np.array([[-1,1,1],[1,-1,1],[1,1,-1]]))}
    F=foam(64,3); o['uneven']=(64,[(i,j,C) for i,j,R,v,C in F['links']],4.0,F['P']); return o
if __name__=='__main__':
    for k,(n,w,s,P) in boxes().items():
        d,f=charge(n,w,s); print(k,n,'voxels',len(w),'walls, side',round(s,4),'box alone',d.mean().round(5),'with the far part',f.mean().round(5),'spread',f.std().round(5),f.min().round(5),f.max().round(5))
