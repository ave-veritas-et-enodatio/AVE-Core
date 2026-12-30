// y += H x on all 16^N states (no charge fixed). Seam list: i,j,u, M[2][2] complex (e at i, p at j), t, eta. Ways a,b,c in signs.
#include <complex.h>
#include <stdint.h>
typedef double complex C;
static inline int par(uint64_t x){return __builtin_parityll(x);}
void mv(int N,int S,const int*Ia,const int*Ja,const double*U,const C*M,double t,double eta,double x,int a,int b,int c,int room,const C*v,C*y){
  uint64_t D=1ull<<(4*N);
  // mask of modes that an operator on mode m of corner i must pass
  uint64_t mk[16][4];
  for(int i=0;i<N;i++)for(int m=0;m<4;m++){uint64_t k=0;for(int q=0;q<m;q++){int same=((q<2)==(m<2));if((same?b:c)<0)k|=1ull<<(4*i+q);} if(a<0)k|=(1ull<<(4*i))-1; mk[i][m]=k;}
  #pragma omp parallel for schedule(static,4096)
  for(uint64_t s=0;s<D;s++){
    C r=x*__builtin_popcountll(s)*v[s];
    if(room){int bad=0;for(int i=0;i<N;i++)if(__builtin_popcountll((s>>(4*i))&15)>room)bad=1; if(bad){y[s]=0;continue;}}
    for(int k=0;k<S;k++){int i=Ia[k],j=Ja[k];double u=U[k];
      for(int m=0;m<4;m++){ // steps: s <- s' : destination has end at one, source at the other
        uint64_t bi=1ull<<(4*i+m),bj=1ull<<(4*j+m);int oi=(s&bi)!=0,oj=(s&bj)!=0;
        if(oi!=oj){uint64_t d=oi?bi:bj,f=oi?bj:bi;uint64_t mid=s&~d; // state after killing at source; before creating
          uint64_t sr=mid|f; if(room){int cs=__builtin_popcountll((sr>>(4*(oi?j:i)))&15); if(cs>room)continue;}
          int sg=par(mid&mk[oi?i:j][m])^par(mid&mk[oi?j:i][m]); double am=-t*(m<2?1.0:eta)*u; r+=(sg?-am:am)*v[sr];}
      }
      for(int o=0;o<2;o++){int ie=o?j:i,ip=o?i:j;double w=o?-u:u;
        for(int p=0;p<2;p++)for(int q=0;q<2;q++){C z=w*M[4*k+2*p+q]; if(cabs(z)<1e-14)continue;
          uint64_t be=1ull<<(4*ie+p),bp=1ull<<(4*ip+2+q);int oe=(s&be)!=0,op=(s&bp)!=0; if(oe!=op)continue;
          uint64_t lo=s&~be&~bp; // e+ p+ |lo>: create p first, then e
          int sg=par(lo&mk[ip][2+q])^par((lo|bp)&mk[ie][p]);
          if(oe) r+=(sg?-z:z)*v[lo];
          else {uint64_t hi=s|be|bp; if(room){ if(__builtin_popcountll((hi>>(4*i))&15)>room||__builtin_popcountll((hi>>(4*j))&15)>room)continue;} r+=(sg?-conj(z):conj(z))*v[hi];}
        }}
    } y[s]=r; }
}
