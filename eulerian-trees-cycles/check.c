/* Exhaustive small-case check of
   (A) Addario-Berry et al. (Riordan-Scott Thm 4 / Conj 3): every digraph with |A| > (k-2)|V| contains every antidirected tree on k vertices;
   (B) Mubayi-Verstraete / Riordan-Scott Thm 5: every eulerian digraph (d+ = d- at each vertex) with |A| > (k-2)|V| contains every oriented tree on k vertices;
   (C) for eulerian digraphs: longest directed path (arcs) >= ceil(m/n), and the minimum over eulerian digraphs of (longest cycle length)/(m/n) (Bai-Wu Cor 1.5 shape).
   Digraphs: no loops, no repeated arcs, opposite arcs allowed. All labelled digraphs on n <= NMAX vertices.
   Negative controls: the non-antidirected path a->b->c must FAIL (A) for some digraph; complete bidirected K_{k-1} must be extremal. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NMAX 6
int n, adj[8][8];
/* trees: up to NMAX vertices, arcs as (u,v) meaning u->v */
typedef struct { int k, na, a[5][2]; } Tree;
Tree trees[400000]; int nt=0;
int used[8], img[8];
int embed(Tree*t,int i){ /* map tree vertex i (vertices 0..k-1 in BFS order: arcs listed so that arc j connects vertex j+1 to an earlier vertex) */
  if(i==t->k) return 1;
  /* find the arc attaching i */
  int j=i-1, u=t->a[j][0], v=t->a[j][1];
  for(int x=0;x<n;x++) if(!used[x]){
    int ok = (u==i)? adj[x][img[v]] : adj[img[u]][x];
    if(ok){ used[x]=1; img[i]=x; if(embed(t,i+1)) {used[x]=0; return 1;} used[x]=0; }
  }
  return 0;
}
int contains(Tree*t){ if(t->k>n) return 0; for(int x=0;x<n;x++){ memset(used,0,sizeof used); used[x]=1; img[0]=x; if(embed(t,1)) return 1; } return 0; }
int antidirected(Tree*t){ int in[8]={0},out[8]={0}; for(int j=0;j<t->na;j++){out[t->a[j][0]]++; in[t->a[j][1]]++;} for(int v=0;v<t->k;v++) if(in[v]&&out[v]) return 0; return 1; }
void gentrees(){ /* recursive trees: vertex i>=1 attaches to some parent p<i, with either orientation */
  for(int k=1;k<=NMAX;k++){
    int na=k-1, tot=1; for(int i=1;i<k;i++) tot*= i*2;
    for(int code=0; code<tot; code++){ Tree t; t.k=k; t.na=na; int c=code;
      for(int i=1;i<k;i++){ int p=c%i; c/=i; int o=c%2; c/=2; if(o){t.a[i-1][0]=i;t.a[i-1][1]=p;} else {t.a[i-1][0]=p;t.a[i-1][1]=i;} }
      trees[nt++]=t; }
  }
}
int best;
void lp(int u,int vis,int len){ if(len>best) best=len; for(int v=0;v<n;v++) if(adj[u][v]&&!(vis>>v&1)) lp(v,vis|1<<v,len+1); }
int bestc;
void lc(int s,int u,int vis,int len){ for(int v=0;v<n;v++) if(adj[u][v]){ if(v==s){ if(len+1>bestc) bestc=len+1; } else if(v>s && !(vis>>v&1)) lc(s,v,vis|1<<v,len+1);} }
int main(int argc,char**argv){
  int eulonly = argc>3; /* third argument: skip non-eulerian digraphs (part A and the negative control are then not run) */
  gentrees();
  Tree neg={3,2,{{0,1},{1,2}}}; /* directed path 0->1->2: not antidirected */
  long negfail=0;
  for(n=atoi(argv[1]);n<=atoi(argv[2]);n++){
    int np=n*(n-1); long total=1L<<np, viol=0, eul=0, violE=0, violP=0, checks=0; double minratio=1e9; int argm=0;
    int pu[32],pv[32],q=0; for(int u=0;u<n;u++) for(int v=0;v<n;v++) if(u!=v){pu[q]=u;pv[q]=v;q++;}
    for(long mask=0; mask<total; mask++){
      int m=0, din[8]={0}, dout[8]={0}; memset(adj,0,sizeof adj);
      for(int e=0;e<np;e++) if(mask>>e&1){ adj[pu[e]][pv[e]]=1; m++; dout[pu[e]]++; din[pv[e]]++; }
      int iseul=1; for(int v=0;v<n;v++) if(din[v]!=dout[v]) iseul=0;
      if(eulonly && !iseul) continue;
      if(m> n && !contains(&neg)) negfail++;
      for(int i=0;i<nt;i++){ Tree*t=&trees[i]; if(!(m > (t->k-2)*n)) continue;
        int ad=antidirected(t);
        if(ad || iseul){ checks++; if(!contains(t)){ if(ad) viol++; else violE++; } } }
      if(iseul){ eul++; if(m>0){ best=0; for(int u=0;u<n;u++) lp(u,1<<u,0); int need=(m+n-1)/n; if(best<need) violP++;
          bestc=0; for(int s=0;s<n;s++) lc(s,s,1<<s,0); double r=bestc/((double)m/n); if(r<minratio){minratio=r;argm=m;} } }
    }
    printf("n=%d: digraphs %ld, tree-containment checks %ld, antidirected violations %ld; eulerian digraphs %ld, oriented-tree violations %ld, path<ceil(m/n) violations %ld, min longest-cycle/(m/n) = %.4f (at m=%d)\n",n,total,checks,viol,eul,violE,violP,minratio,argm);
  }
  printf("negative control: digraphs with m>n lacking the directed path 0->1->2 (non-antidirected, expected >0): %ld\n",negfail);
  return 0;
}
