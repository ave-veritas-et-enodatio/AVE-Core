# Three numbers I had carried on the check's word, worked out again by hand formulas. Nothing stepped in time.
import numpy as np
print('1) What a stretch costs light\'s noise on rows tied to nearest neighbors, by what is held fixed (units hbar c/s a part, stiffness = 2 x the number in front of h^2)')
def E(b,n=200):                       # b_i = 1/length_i^2 ; two sideways waves, half a quantum each -> mean beat
    k=(np.arange(n)+0.5)*np.pi/n; s=np.sin(k/2)**2
    X,Y,Z=np.meshgrid(b[0]*s,b[1]*s,b[2]*s,indexing='ij',sparse=True)
    return np.mean(2*np.sqrt(X+Y+Z))
def second(f,h=0.02): return (f(h)-2*f(0)+f(-h))/h**2
for n in (100,200):
    vol=second(lambda h:E((np.exp(-h),np.exp(h),1),n)); link=second(lambda h:E((1-h,1+h,1),n)); leng=second(lambda h:E(((1+h/2)**-2,(1-h/2)**-2,1),n))
    metr=second(lambda h:E((1/(1+h),1/(1-h),1),n))
    print(f'   grid {n}: mean beat {E((1,1,1),n):.4f}; volume held exactly {vol:.4f}; first order set to nought in each link\'s strength {link:.4f}; in each length {leng:.4f}; in each length squared {metr:.4f}')
print('2) Where one beat can go flat and still outrun light at a lean of 1.5: f(k)=k sqrt(1+(k/a)^p) along each row, squares added')
for a,p in ((2.2,6),(2.2,8),(2.5,6),(2.0,6),(2.4,8)):
    lean=1.5; k=a*(lean**2-1)**(1/p); f=lambda q:q*np.sqrt(1+(q/a)**p)
    # largest beat of a lost wave: beat = lean x (turn along the lean's way), any direction of lean; search over turns up to k along each row
    g=np.linspace(0,np.pi,81); X,Y,Z=np.meshgrid(g,g,g,indexing='ij',sparse=True); w=np.sqrt(f(X)**2+f(Y)**2+f(Z)**2); K=np.sqrt(X**2+Y**2+Z**2)
    lost=w<=lean*K+1e-12
    print(f'   a={a}, p={p}: along a row lost waves turn round at {k:.2f} a part, beat {f(k):.2f} c/s; over all directions up to {w[lost].max():.2f} c/s; the beat at the middle of the zone\'s face would be {f(np.pi):.2f}')
print('3) Runaway for waves that never run perfectly straight (light: turning number 1 and up), growth = sum of (2l+1) N_l/(2 pi rho), rho = 0.0995 W^2')
W=2.0e36; RoverC=2*6.674e-11*68*1.989e30/2.998e8**3; yr=3.156e7
one=0.39/(2*np.pi*0.0995*W**2)
allw=(3*0.39+5*0.05+sum((2*l+1)*0.5/l**2 for l in range(3,401))+np.log(W/400.))/(2*np.pi*0.0995*W**2)
print(f'   68 suns, W={W:.1e}: R/c={RoverC:.2e} s; the best single lane {RoverC/one/yr:.1e} years; all lanes together (at most) {RoverC/allw/yr:.1e} years')
