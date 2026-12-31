# Local search over support digraphs D on n vertices: s*(D) = max min outdeg s.t. every simple cycle of D has weight <= 1, p in [0,1].
import numpy as np, sys, random
from scipy.optimize import linprog
n=int(sys.argv[1]); seed=int(sys.argv[2]); random.seed(seed); np.random.seed(seed)
def maxcycle(arcs,p,target):
    W={}; out=[[] for _ in range(n)]
    for (u,v),x in zip(arcs,p): out[u].append((v,x))
    for u in range(n): out[u].sort(key=lambda t:-t[1])
    mo=[max([x for _,x in out[u]],default=0) for u in range(n)]
    best=[target,None]
    def dfs(s,u,vis,w,path,rem):
        if w+mo[u]+rem<=best[0]: return
        for v,pw in out[u]:
            if v==s:
                if w+pw>best[0]: best[0]=w+pw; best[1]=path+[s]
            elif v>s and not vis>>v&1: dfs(s,v,vis|1<<v,w+pw,path+[v],rem-mo[v])
    for s in range(n): dfs(s,s,1<<s,0.0,[s],sum(mo[v] for v in range(s+1,n)))
    return best
def sstar(arcs):
    ai={a:i for i,a in enumerate(arcs)}; m=len(arcs); cyc=[]
    base=[]
    for v in range(n):
        row=np.zeros(m+1); row[m]=1
        for i,(u,w) in enumerate(arcs):
            if u==v: row[i]=-1
        base.append(row)
    for it in range(400):
        A=list(base); b=[0]*n
        for C in cyc:
            row=np.zeros(m+1)
            for a,c in zip(C,C[1:]): row[ai[(a,c)]]=1
            A.append(row); b.append(1)
        c=np.zeros(m+1); c[m]=-1
        r=linprog(c,A_ub=np.array(A),b_ub=b,bounds=[(0,1)]*m+[(0,None)],method='highs')
        p=r.x[:m]; s=r.x[m]
        w,C=maxcycle(arcs,p,1+1e-9)
        if C is None: return s,p
        cyc.append(C)
    return s,p
allarcs=[(u,v) for u in range(n) for v in range(n) if u!=v]
D=set(random.sample(allarcs,int(len(allarcs)*0.3)))
for u in range(n):
    if not any(a[0]==u for a in D): D.add((u,(u+1)%n))
cur,_=sstar(sorted(D)); best=cur
for step in range(int(sys.argv[3])):
    D2=set(D)
    for _ in range(random.randint(1,3)):
        a=random.choice(allarcs)
        if a in D2: D2.discard(a)
        else: D2.add(a)
    if any(not any(a[0]==u for a in D2) for u in range(n)): continue
    s,p=sstar(sorted(D2))
    if s>=cur-1e-12:
        D,cur=D2,s
        if s>best+1e-9: best=s; print(step,'best',round(best,6),'arcs',len(D),flush=True)
    if best>1+1e-9: print('FOUND',sorted(D)); break
print('final',best)
import pickle; pickle.dump(sorted(D),open('/tmp/bs/D_%d_%d.pkl'%(n,seed),'wb'))
