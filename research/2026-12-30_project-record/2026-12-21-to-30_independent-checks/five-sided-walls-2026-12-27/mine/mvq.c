// y = H x on states of charge 0 only. st: list (sorted), at: table state -> place. Seams with spin transport left out (trees and flat walls don't need it). form: 0 real, 1 quarter.
#include <complex.h>
#include <stdint.h>
typedef double complex C;
static inline int par(uint32_t x){return __builtin_parity(x);}
void mvq(long D,const uint32_t*st,const int32_t*at,int N,int S,const int*Ia,const int*Ja,const double*U,const C*M,double t,double eta,double x,int a,int b,int c,int quarter,const C*v,C*y){
  uint32_t mk[8][4];
  for(int i=0;i<N;i++)for(int m=0;m<4;m++){uint32_t k=0;for(int q=0;q<m;q++){int same=((q<2)==(m<2));if((same?b:c)<0)k|=1u<<(4*i+q);} if(a<0)k|=(1u<<(4*i))-1; mk[i][m]=k;}
  C hf=quarter?I:1, p1=quarter?I:1, p2=quarter?I:-1;
  #pragma omp parallel for schedule(static,4096)
  for(long r0=0;r0<D;r0++){ uint32_t s=st[r0]; C r=x*__builtin_popcount(s)*v[r0];
    for(int k=0;k<S;k++){int i=Ia[k],j=Ja[k];double u=U[k];
      for(int m=0;m<4;m++){uint32_t bi=1u<<(4*i+m),bj=1u<<(4*j+m);int oi=(s&bi)!=0,oj=(s&bj)!=0;
        if(oi!=oj){uint32_t mid=s&~(oi?bi:bj),sr=mid|(oi?bj:bi);int sg=par(mid&mk[oi?i:j][m])^par(mid&mk[oi?j:i][m]);
          C am=-t*(m<2?1.0:eta)*u*(oj?hf:conj(hf)); r+=(sg?-am:am)*v[at[sr]];}}   // end now at j: came i to j
      for(int o=0;o<2;o++){int ie=o?j:i,ip=o?i:j;C w=(o?p2:p1)*u;
        for(int p=0;p<2;p++)for(int q=0;q<2;q++){C z=w*M[4*k+2*p+q]; if(cabs(z)<1e-14)continue;
          uint32_t be=1u<<(4*ie+p),bp=1u<<(4*ip+2+q);int oe=(s&be)!=0,op=(s&bp)!=0; if(oe!=op)continue;
          uint32_t lo=s&~be&~bp; int sg=par(lo&mk[ip][2+q])^par((lo|bp)&mk[ie][p]);
          if(oe) r+=(sg?-z:z)*v[at[lo]]; else r+=(sg?-conj(z):conj(z))*v[at[s|be|bp]];}}
    } y[r0]=r; }
}
