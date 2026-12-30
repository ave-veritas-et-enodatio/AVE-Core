# the strong force's coupling against scale: four-loop running (standard beta function), with matching at the charm and
# bottom thresholds kept simple (continuous). Anchored at 0.118 at 91.19 GeV.
import numpy as np
from scipy.integrate import solve_ivp
z3=1.2020569
def b(n):
    return ((33-2*n)/(12*np.pi),(153-19*n)/(24*np.pi**2),(2857-5033/9*n+325/27*n*n)/(128*np.pi**3),
      ((149753/6+3564*z3)-(1078361/162+6508/27*z3)*n+(50065/162+6472/81*z3)*n*n+1093/729*n**3)/(4*np.pi)**4)
def run(a,q0,q1,n):
    c=b(n); f=lambda t,y:[-y[0]**2*(c[0]+c[1]*y[0]+c[2]*y[0]**2+c[3]*y[0]**3)]
    s=solve_ivp(f,(np.log(q0**2),np.log(q1**2)),[a],rtol=1e-9,atol=1e-12); return s.y[0,-1]
a=0.118; ab=run(a,91.19,4.18,5); ac=run(ab,4.18,1.27,4)
print('91 GeV',a,' 4.18',round(ab,4),' tau 1.777:',round(run(ab,4.18,1.777,4),3),' charm',round(ac,3),' 1 GeV:',round(run(ac,1.27,1.0,3),3),' proton 0.938:',round(run(ac,1.27,0.938,3),3))
print('scale ratio 91.19/0.938 =',91.19/0.938,'  91.19/1.777 =',91.19/1.777)
