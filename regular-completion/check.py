"""Regular completion lemma: if 0<=d<=D, D-d even, n>=max(D+2,2d+2), every d-regular n-vertex graph has a spanning
D-regular supergraph (equivalently the complement has a (D-d)-factor). Exhaustive over all d-regular graphs (nauty-geng -d -D)
for n<=11, by backtracking for a k-factor in the complement. Also records cases just outside the hypotheses that fail."""
import subprocess, sys
def parse_g6(s):
    s=s.strip(); n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+=[(v>>(5-i))&1 for i in range(6)]
    adj=[[0]*n for _ in range(n)]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: adj[i][j]=adj[j][i]=1
            k+=1
    return n,adj
def has_factor(n,adj,k):
    E=[(i,j) for i in range(n) for j in range(i+1,n) if not adj[i][j]]
    need=[k]*n; avail=[0]*n
    for i,j in E: avail[i]+=1; avail[j]+=1
    def rec(t):
        if t==len(E): return all(x==0 for x in need)
        i,j=E[t]
        avail[i]-=1; avail[j]-=1
        ok=False
        if need[i]>0 and need[j]>0:
            need[i]-=1; need[j]-=1
            if need[i]<=avail[i] and need[j]<=avail[j]: ok=rec(t+1)
            need[i]+=1; need[j]+=1
        if not ok and need[i]<=avail[i] and need[j]<=avail[j]: ok=rec(t+1)
        avail[i]+=1; avail[j]+=1
        return ok
    return rec(0)
N=int(sys.argv[1]) if len(sys.argv)>1 else 11
tot=0
for n in range(2,N+1):
    for d in range(0,n):
        if (n*d)%2: continue
        gs=subprocess.run(['nauty-geng','-q','-d%d'%d,'-D%d'%d,str(n)],capture_output=True,text=True).stdout.split()
        for D in range(d,n):
            if (D-d)%2 or n<max(D+2,2*d+2): continue
            for g in gs:
                nn,adj=parse_g6(g); assert has_factor(nn,adj,D-d),(g,d,D); tot+=1
print(f"n<=%d: {tot} (graph, D) instances satisfying the hypotheses, all completable"%N)
# outside the hypotheses: n = 2d+1 (complement degree d)
fails=[]
for n in range(4,N+1):
    for d in range(1,n):
        if (n*d)%2 or n>=2*d+2: continue
        gs=subprocess.run(['nauty-geng','-q','-d%d'%d,'-D%d'%d,str(n)],capture_output=True,text=True).stdout.split()
        for D in range(d+2,n-1,2):
            bad=sum(1 for g in gs if not has_factor(*parse_g6(g),D-d))
            if bad: fails.append((n,d,D,bad,len(gs)))
print("outside n>=2d+2 (D<=n-2): failures (n,d,D,#bad,#graphs):",fails[:12])
