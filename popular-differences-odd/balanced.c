// Search for "balanced critical" sets B in an abelian group Gamma = Z/m1 x Z/m2 x Z/m3:
// |B| = M (even, >= 4), 0 in B, every nonzero difference occurs exactly 0 or M/2 times,
// |B-B| = 2M-1. (Then B-B is automatically aperiodic? we check stabilizer too.)
// Usage: balanced m1 m2 m3 M
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,mo[3],M; int *SUB; int B[64]; long long found=0; int *cnt;
static inline int addg(int a,int b){int r=0,mul=1;for(int i=0;i<3;i++){int x=a%mo[i],y=b%mo[i];r+=((x+y)%mo[i])*mul;a/=mo[i];b/=mo[i];mul*=mo[i];}return r;}
static inline int negg(int a){int r=0,mul=1;for(int i=0;i<3;i++){int x=a%mo[i];r+=((mo[i]-x)%mo[i])*mul;a/=mo[i];mul*=mo[i];}return r;}
// partial check: counts of differences among chosen elements must not exceed M/2; distinct nonzero diffs <= 2M-2
int ndist;
void rec(int depth,int start){
  if(depth==M){ if(ndist!=2*M-2) return;
     for(int x=1;x<n;x++) if(cnt[x]&&cnt[x]!=M/2) return;
     { // require B-B aperiodic (trivial stabilizer)
       for(int g=1;g<n;g++){int per=1; for(int x=0;x<n;x++){ int inx=(x==0)||cnt[x]; if(inx){int y=addg(x,g); int iny=(y==0)||cnt[y]; if(!iny){per=0;break;}}} if(per) return;} }
     found++; if(found<=3){printf("FOUND B=");for(int i=0;i<M;i++)printf("%d ",B[i]);printf("\n");fflush(stdout);} return;}
  for(int c=start;c<n;c++){
    int ok=1,i; int added=0;
    for(i=0;i<depth;i++){int d1=SUB[c*n+B[i]],d2=SUB[B[i]*n+c];
       if(cnt[d1]==0)ndist++; cnt[d1]++; if(cnt[d2]==0)ndist++; cnt[d2]++; added=i+1;
       if(cnt[d1]>M/2||cnt[d2]>M/2||ndist>2*M-2){ok=0;break;}}
    if(ok){B[depth]=c;rec(depth+1,c+1);}
    for(int j=0;j<added;j++){int d1=SUB[c*n+B[j]],d2=SUB[B[j]*n+c];cnt[d1]--; if(!cnt[d1])ndist--; cnt[d2]--; if(!cnt[d2])ndist--;}
  }
}
int main(int argc,char**argv){mo[0]=atoi(argv[1]);mo[1]=atoi(argv[2]);mo[2]=atoi(argv[3]);M=atoi(argv[4]);n=mo[0]*mo[1]*mo[2];
  SUB=malloc(sizeof(int)*n*n);cnt=calloc(n,sizeof(int));
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)SUB[a*n+b]=addg(a,negg(b));
  B[0]=0; ndist=0; rec(1,1);
  printf("group %dx%dx%d M=%d found=%lld\n",mo[0],mo[1],mo[2],M,found);}
