"""The crossing 'go and return exchanged plus two units per partner's end' (p=-1 in whirl_of_a_swap.py), written in other labels.
P1 = line 1 + partner 1 , P2 = partner 2 - line 2.  Question: is it then a plain exchange of go and return, and which counts survive on a net that has it at every step?"""
import numpy as np, itertools
J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
S=np.array([[0,0,-1,-2],[0,0,0,-1],[-1,2,0,0],[0,-1,0,0]])   # columns: images of line1, partner1, line2, partner2
S=np.column_stack([[0,0,-1,0],[0,0,2,-1],[-1,0,0,0],[-2,-1,0,0]])
T=np.zeros((4,4),int); T[2,0]=1; T[3,1]=-1; T[0,2]=1; T[1,3]=-1
B=np.column_stack([[1,0,0,0],[1,1,0,0],[0,0,1,0],[0,0,-1,1]])  # new labels: line1, P1, line2, P2
Bi=np.round(np.linalg.inv(B)).astype(int)
print("lossless",(S.T@J@S==J).all(),"commutes with a film run backwards",(S@T==T@S).all())
print("pairings kept by the new labels",(B.T@J@B==J).all())
print("S in new labels (columns line1,P1,line2,P2):\n",Bi@S@B)
print("T in new labels:\n",Bi@T@B)
print("up, down in new labels:",Bi@np.array([1,1,0,0]),Bi@np.array([0,0,1,-1]))
def kept(S,name):
    out=[f for f in itertools.product((-2,-1,0,1,2),repeat=4) if any(f) and (np.array(f)@S==np.array(f)).all()]
    M=np.array(out); r=np.linalg.matrix_rank(M)
    up=np.array([1,1,0,0]); dn=np.array([0,0,1,-1])
    same=all(f@up==f@dn for f in M)
    print(name,": counts kept on a net with it at every step:",r,"; up and down alike in all of them:",same)
plain=np.zeros((4,4),int); plain[2,0]=plain[3,1]=plain[0,2]=plain[1,3]=1
rev=-plain
gyr=np.column_stack([[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]])
for M,n in ((plain,"plain swap"),(rev,"swap with go and return exchanged"),(gyr,"line for partner line"),(S,"go and return exchanged plus two units")): kept(M,n)
