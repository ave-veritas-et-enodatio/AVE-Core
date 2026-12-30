// generic small-net solver. local dim d, N corners, seams; terms with 16 labels per seam (x K kinds)
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double complex Z; typedef unsigned char u8;
typedef struct { int N,d,nsec; long D; long codes; int *idx; u8 *dig; long pw[16]; int *nend; int a; } B;
static int MAXE=999;
void setmax(int m){MAXE=m;}
static int NE=0;
static void rec(B*b,int k,long code,u8*dg,int nq,const int*q,int*rem,int pass,const int*qmin,const int*qmax){
  if(k==b->N){ for(int c=0;c<nq;c++) if(rem[c]) return;
    if(pass){ b->idx[code]=(int)b->D; memcpy(b->dig+b->D*b->N,dg,b->N);} b->D++; return; }
  for(int l=0;l<b->d;l++){ int ok=1; for(int c=0;c<nq;c++){ rem[c]-=q[l*nq+c]; }
    int left=b->N-k-1; for(int c=0;c<nq;c++) if(rem[c]<left*qmin[c]||rem[c]>left*qmax[c]) ok=0;
    NE+=b->nend[l]; if(ok&&NE<=MAXE){ dg[k]=l; rec(b,k+1,code+l*b->pw[k],dg,nq,q,rem,pass,qmin,qmax);} NE-=b->nend[l];
    for(int c=0;c<nq;c++) rem[c]+=q[l*nq+c]; }
}
B* mk(int N,int d,int nq,const int*q,const int*target,const int*nend,int a){
  B*b=calloc(1,sizeof(B)); b->N=N;b->d=d;b->a=a; b->pw[0]=1; for(int i=1;i<=N;i++) b->pw[i]=b->pw[i-1]*d; b->codes=b->pw[N];
  b->idx=malloc(b->codes*sizeof(int)); for(long i=0;i<b->codes;i++) b->idx[i]=-1;
  b->nend=malloc(d*sizeof(int)); memcpy(b->nend,nend,d*sizeof(int));
  int qmin[8],qmax[8],rem[8]; for(int c=0;c<nq;c++){qmin[c]=99;qmax[c]=-99;for(int l=0;l<d;l++){int v=q[l*nq+c]; if(v<qmin[c])qmin[c]=v; if(v>qmax[c])qmax[c]=v;}}
  u8 dg[16]; memcpy(rem,target,nq*sizeof(int)); b->D=0; rec(b,0,0,dg,nq,q,rem,0,qmin,qmax);
  b->dig=malloc(b->D*N); b->D=0; memcpy(rem,target,nq*sizeof(int)); rec(b,0,0,dg,nq,q,rem,1,qmin,qmax); return b; }
long dim(B*b){return b->D;}
void fr(B*b){free(b->idx);free(b->dig);free(b->nend);free(b);}
// terms: list start tst[li*d+lj]..tst[+1], tdi,tdj new local states, tlab label, tsg sign. amp[seam*nlab+lab]
void matvec(B*b,int ns,const int*si,const int*sj,const int*tst,const int*tli,const int*tlj,const int*tlab,const double*tsg,int nlab,const Z*amp,const double*xs,const Z*v,Z*w){
  int N=b->N,d=b->d; long D=b->D; long*pw=b->pw; 
  for(long s=0;s<D;s++){ const u8*g=b->dig+s*N; double n=0; for(int i=0;i<N;i++) n+=xs[i]*b->nend[g[i]]; w[s]=n*v[s]; }
  int maxt=tst[d*d]; Z*cf=malloc(2*maxt*sizeof(Z)); long*dl=malloc(maxt*sizeof(long));
  for(int e=0;e<ns;e++){ int i=si[e],j=sj[e]; const Z*am=amp+e*nlab; int lo=i<j?i:j,hi=i<j?j:i;
    // compress zero amplitudes
    int *st=malloc((d*d+1)*sizeof(int)); int c=0;
    for(int p=0;p<d*d;p++){ st[p]=c; for(int t=tst[p];t<tst[p+1];t++){ Z a=am[tlab[t]]; if(cabs(a)<1e-13) continue; cf[2*c]=a*tsg[t]; cf[2*c+1]=conj(a*tsg[t]); dl[c]=(tli[t]-p/d)*pw[i]+(tlj[t]-p%d)*pw[j]; c++; } } st[d*d]=c;
    for(long s=0;s<D;s++){ const u8*g=b->dig+s*N; int p=g[i]*d+g[j]; if(st[p]==st[p+1]) continue;
      int sg=1; if(b->a<0){ int m=0; for(int k=lo+1;k<hi;k++) m+=b->nend[g[k]]; if(m&1) sg=-1; }
      long code=0; for(int k=0;k<N;k++) code+=g[k]*pw[k];
      Z acc=0,vs=sg*v[s];
      for(int t=st[p];t<st[p+1];t++){ int r=b->idx[code+dl[t]]; if(r<0) continue; w[r]+=cf[2*t]*vs; acc+=cf[2*t+1]*v[r]; }
      w[s]+=sg*acc; }
    free(st); }
  free(cf);free(dl);
}
// expectation <v|O_{e,lab}|v>
void expect(B*b,int ns,const int*si,const int*sj,const int*tst,const int*tli,const int*tlj,const int*tlab,const double*tsg,int nlab,const Z*v,Z*out,double*nav){
  int N=b->N,d=b->d; long D=b->D; long*pw=b->pw; memset(out,0,ns*nlab*sizeof(Z)); *nav=0;
  for(long s=0;s<D;s++){ const u8*g=b->dig+s*N; int n=0; for(int i=0;i<N;i++) n+=b->nend[g[i]]; *nav+=n*(creal(v[s])*creal(v[s])+cimag(v[s])*cimag(v[s])); }
  for(int e=0;e<ns;e++){ int i=si[e],j=sj[e]; int lo=i<j?i:j,hi=i<j?j:i;
    for(long s=0;s<D;s++){ const u8*g=b->dig+s*N; int p=g[i]*d+g[j]; if(tst[p]==tst[p+1]) continue;
      int sg=1; if(b->a<0){ int m=0; for(int k=lo+1;k<hi;k++) m+=b->nend[g[k]]; if(m&1) sg=-1; }
      long code=0; for(int k=0;k<N;k++) code+=g[k]*pw[k];
      for(int t=tst[p];t<tst[p+1];t++){ int r=b->idx[code+(tli[t]-g[i])*pw[i]+(tlj[t]-g[j])*pw[j]]; if(r<0) continue; out[e*nlab+tlab[t]]+=conj(v[r])*v[s]*sg*tsg[t]; } } }
}
static Z dot(long D,const Z*a,const Z*b){ double r=0,m=0; for(long i=0;i<D;i++){ double ar=creal(a[i]),ai=cimag(a[i]),br=creal(b[i]),bi=cimag(b[i]); r+=ar*br+ai*bi; m+=ar*bi-ai*br;} return r+I*m; }
// 3x3 hermitian generalized via Gram-Schmidt then jacobi
static double low(int n,Z H[3][3],Z y[3]){ // lowest eig by shifted power-free: use Jacobi
  Z V[3][3]={{1,0,0},{0,1,0},{0,0,1}};
  for(int sw=0;sw<60;sw++){ double off=0; for(int p=0;p<n;p++)for(int q=p+1;q<n;q++) off+=cabs(H[p][q]); if(off<1e-15) break;
    for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){ double ab=cabs(H[p][q]); if(ab<1e-18) continue; Z ph=H[p][q]/ab; double th=0.5*atan2(2*ab,creal(H[q][q]-H[p][p])); double c=cos(th),s=sin(th);
      // new p = c*p - s*conj(ph)*q ; new q = s*ph*p + c*q
      for(int k=0;k<n;k++){ Z a=H[k][p],b=H[k][q]; H[k][p]=c*a-s*conj(ph)*b; H[k][q]=s*ph*a+c*b; Z va=V[k][p],vb=V[k][q]; V[k][p]=c*va-s*conj(ph)*vb; V[k][q]=s*ph*va+c*vb; }
      for(int k=0;k<n;k++){ Z a=H[p][k],b=H[q][k]; H[p][k]=c*a-s*ph*b; H[q][k]=s*conj(ph)*a+c*b; } } }
  int m=0; for(int p=1;p<n;p++) if(creal(H[p][p])<creal(H[m][m])) m=p; for(int k=0;k<n;k++) y[k]=V[k][m]; return creal(H[m][m]); }
// LOCG. v in/out start vector; returns energy; tol on residual norm
double ground(B*b,int ns,const int*si,const int*sj,const int*tst,const int*tli,const int*tlj,const int*tlab,const double*tsg,int nlab,const Z*amp,const double*xs,Z*v,int maxit,double tol,int*its){
  long D=b->D; int N=b->N; Z*Hv=malloc(D*sizeof(Z)),*r=malloc(D*sizeof(Z)),*Hr=malloc(D*sizeof(Z)),*p=calloc(D,sizeof(Z)),*Hp=calloc(D,sizeof(Z));
#define MV(a,b_) matvec(b,ns,si,sj,tst,tli,tlj,tlab,tsg,nlab,amp,xs,a,b_)
  double nn=sqrt(creal(dot(D,v,v))); for(long i=0;i<D;i++) v[i]/=nn; MV(v,Hv); double E=creal(dot(D,v,Hv)); int hp=0,it;
  for(it=0;it<maxit;it++){ double rr=0; for(long i=0;i<D;i++){ Z q=Hv[i]-E*v[i]; r[i]=q; rr+=creal(q)*creal(q)+cimag(q)*cimag(q);} rr=sqrt(rr); if(rr<tol) break;
    for(long s=0;s<D;s++){ const u8*g=b->dig+s*N; double n=0; for(int i=0;i<N;i++) n+=xs[i]*b->nend[g[i]]; double den=n-E; if(den<0.7) den=0.7; r[s]/=den; }
    // orthonormalise r against v,p
    for(int rep=0;rep<2;rep++){ Z c=dot(D,v,r); for(long i=0;i<D;i++) r[i]-=c*v[i]; if(hp){ c=dot(D,p,r); for(long i=0;i<D;i++) r[i]-=c*p[i]; } double n2=sqrt(creal(dot(D,r,r))); for(long i=0;i<D;i++) r[i]/=n2; }
    MV(r,Hr); int n=hp?3:2; Z H[3][3]; 
    H[0][0]=E;H[1][1]=creal(dot(D,r,Hr)); H[0][1]=dot(D,v,Hr);H[1][0]=conj(H[0][1]);
    if(hp){H[2][2]=creal(dot(D,p,Hp));H[0][2]=dot(D,v,Hp);H[2][0]=conj(H[0][2]);H[1][2]=dot(D,r,Hp);H[2][1]=conj(H[1][2]);}
    Z y[3]; E=low(n,H,y); Z y2=hp?y[2]:0; Z pv=0; 
    // new v = y0 v + y1 r + y2 p ; new p = combination orth to new v : take q=y1 r+y2 p, minus proj
    double a2=creal(y[1]*conj(y[1])+y2*conj(y2)); // |q|^2 ; q.v_new = a2
    for(long i=0;i<D;i++){ Z q=y[1]*r[i]+y2*p[i],Hq=y[1]*Hr[i]+y2*Hp[i]; Z nv=y[0]*v[i]+q,nHv=y[0]*Hv[i]+Hq; p[i]=q-a2*nv; Hp[i]=Hq-a2*nHv; v[i]=nv; Hv[i]=nHv; }
    double np=sqrt(creal(dot(D,p,p))); if(np>1e-13){ for(long i=0;i<D;i++){p[i]/=np;Hp[i]/=np;} hp=1; Z c=dot(D,v,p); for(long i=0;i<D;i++){p[i]-=c*v[i];Hp[i]-=c*Hv[i];} } else hp=0;
    nn=sqrt(creal(dot(D,v,v))); for(long i=0;i<D;i++){v[i]/=nn;Hv[i]/=nn;} (void)pv; }
  *its=it; free(Hv);free(r);free(Hr);free(p);free(Hp); return E; }
void getdig(B*b,u8*o){ memcpy(o,b->dig,b->D*b->N); }
