# usage: webb2_curves.py picture.png   where the picture is made with
# pdftoppm -f 12 -l 12 -r 500 -x 2050 -y 780 -W 1800 -H 1420 -png 2601.22245.pdf picture
# the red curve (their own lens of the small cluster) lies under the blue one between 80 and 150 kpc, and is read as other lines there: use 200 kpc and out
# Reads the enclosed-weight curves off Fig. 8 of arXiv:2601.22245 (picture rendered from its PDF).
import sys, numpy as np
from PIL import Image
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
H,W,_=im.shape
# axis calibration from the frame and ticks: x=303 is 10 kpc, x=1223 is 100 kpc; y=1380 is 1e12, y=383 is 1e14
x10,x100=303.,1223.
y12,y14=1380.,383.
def px(r): return x10+(x100-x10)*np.log10(r/10.)
def mass(y): return 10**(12+2*(y12-y)/(y12-y14))
cols={'S this work (red)':(255,0,0),'S C25 (purple)':(128,0,128),'S R21 (blue)':(0,0,255),
      'M this work (orange)':(255,165,0),'M C25 (cyan)':(0,255,255),'M R21 (green)':(0,128,0)}
for r in (80,100,150,200,250,300):
    x=int(round(px(r)))
    out=[]
    for n,c in cols.items():
        col=im[:,x,:]
        d=np.abs(col-np.array(c)).max(axis=1)
        ys=np.where(d<40)[0]
        # total curves are the uppermost ones: take the first contiguous run from the top below the frame
        ys=ys[ys>60]
        if len(ys)==0: out.append((n,None)); continue
        run=[ys[0]]
        for y in ys[1:]:
            if y-run[-1]<=1: run.append(y)
            else: break
        out.append((n,mass(np.mean(run))/1e13))
    print(r,'kpc:', ', '.join(f"{n} {v:.2f}" if v else f"{n} -" for n,v in out))
