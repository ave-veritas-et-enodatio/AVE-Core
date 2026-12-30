"""Sheet 16d by sums, without a circuit: what the star's middle saves, how hard a long arm pulls, and one color alone fed against the middle.
A string on the same six-walled net gives the pull of a step and what one end costs. Arms up to 10 steps (2 fm)."""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from marks_slip import *
def strip(n,m=6):
    """joules of a string of n steps along a row of six-walled voxels, m rows on each side"""
    N=Net('six',[(i,j) for j in range(-m,m+1) for i in range(-3*m,n+3*m) if -m<=i+j/2<=n+m]); Q=np.zeros((len(N.w),2)); N.road([(k,0) for k in range(n+1)],COLOR[0],Q); return rest(N,Q,CW6,VC6)[0]
if __name__=='__main__':
    a,b=strip(8),strip(12); pull=(b-a)/4; ends=b-12*pull; S={n:star(n,n+4)[0] for n in range(1,11)}
    print('string: %.1f MeV a step, its two ends together %.1f'%(pull,ends)); print('arm over string:',{n:round(float((S[n+1]-S[n])/3/pull),3) for n in range(1,10)})
    print('three strings with an end each, less the star:',{n:round(float(1.5*ends+3*n*pull-S[n]),1) for n in S},'MeV. Lattices: 131 +- 7 (arXiv 1703.06247)')
    for n in(2,3,4):
        N=Net('six',hexes(n+3)); Q=np.zeros((len(N.w),2)); N.road([(k,0) for k in range(n,-1,-1)],COLOR[0],Q); print('one color alone, fed against the middle, %d steps: %.0f MeV'%(n,rest(N,Q,CW6,VC6)[0]))
