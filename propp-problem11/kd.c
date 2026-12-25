// det mod p of Kasteleyn matrix; input: n m, then m lines "r c t" (t=1 weight 1, t=2 weight sqrt(-1)); then K primes on cmdline via stdin "K p1 .. pK"
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static u64 pw(u64 a,u64 e,u64 p){u64 r=1;a%=p;while(e){if(e&1)r=r*a%p;a=a*a%p;e>>=1;}return r;}
int main(){
  int n,m; if(scanf("%d %d",&n,&m)!=2) return 1;
  int *R=malloc(m*sizeof(int)),*C=malloc(m*sizeof(int)),*T=malloc(m*sizeof(int));
  for(int k=0;k<m;k++) scanf("%d %d %d",&R[k],&C[k],&T[k]);
  int K; scanf("%d",&K);
  u64 *A=malloc((size_t)n*n*sizeof(u64));
  for(int q=0;q<K;q++){
    u64 p; scanf("%lu",&p);
    u64 I=0; for(u64 a=2;;a++){u64 r=pw(a,(p-1)/4,p); if(r*r%p==p-1){I=r;break;}}
    memset(A,0,(size_t)n*n*sizeof(u64));
    for(int k=0;k<m;k++) A[(size_t)R[k]*n+C[k]] = T[k]==1?1:I;
    // per-row last nonzero column
    int *last=malloc(n*sizeof(int));
    for(int r=0;r<n;r++){int l=-1; for(int c=0;c<n;c++) if(A[(size_t)r*n+c]) l=c; last[r]=l;}
    u64 d=1;
    for(int c=0;c<n;c++){
      int piv=-1; for(int r=c;r<n;r++) if(A[(size_t)r*n+c]){piv=r;break;}
      if(piv<0){d=0;break;}
      if(piv!=c){ for(int j=c;j<n;j++){u64 t=A[(size_t)c*n+j];A[(size_t)c*n+j]=A[(size_t)piv*n+j];A[(size_t)piv*n+j]=t;} int t=last[c];last[c]=last[piv];last[piv]=t; d=(p-d)%p; }
      u64 pv=A[(size_t)c*n+c]; d=d*pv%p; u64 inv=pw(pv,p-2,p); int lc=last[c];
      for(int r=c+1;r<n;r++){ u64 a=A[(size_t)r*n+c]; if(!a) continue;
        u64 f=a*inv%p; u64 *rr=A+(size_t)r*n, *cr=A+(size_t)c*n;
        for(int j=c;j<=lc;j++){ if(cr[j]) rr[j]=(rr[j]+(p-f)*cr[j])%p; }
        if(lc>last[r]) last[r]=lc; }
    }
    printf("%lu\n",d); free(last);
  }
  return 0;}
