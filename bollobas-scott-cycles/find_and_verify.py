# Bollobas-Scott weighted cycle question (AIM Conjecture 6.23, record prb_fbfbee84...).
# (1) Out-only block H on 7 vertices (support found by local search, see README): exact LP optimum over that support,
#     rationalised weights, exhaustive check of all simple directed cycles with Fractions.
# (2) One-way reverse gluing (as described in the record): G = H + reversed copy H' + weight-1 arcs x' -> x.
#     Exhaustive exact check: every vertex has weighted in- and outdegree > 1, every simple directed cycle has weight < 1.
from fractions import Fraction as Fr
import numpy as np, itertools
from scipy.optimize import linprog
D=[(0,1),(0,2),(0,3),(0,5),(1,2),(1,3),(1,5),(2,4),(2,5),(2,6),(3,0),(3,1),(3,2),(3,5),(4,2),(4,5),(5,0),(5,1),(5,2),(5,3),(6,2),(6,5)]
n=7
def cycles(nv,arcs):
    out=[[] for _ in range(nv)]
    for i,(u,v) in enumerate(arcs): out[u].append((v,i))
    res=[]
    def dfs(s,u,vis,path):
        for v,i in out[u]:
            if v==s: res.append(path+[i])
            elif v>s and not vis>>v&1: dfs(s,v,vis|1<<v,path+[i])
    for s in range(nv): dfs(s,s,1<<s,[])
    return res
CY=cycles(n,D); m=len(D)
A=[];b=[]
for v in range(n):
    row=np.zeros(m+1); row[m]=1
    for i,(u,w) in enumerate(D):
        if u==v: row[i]=-1
    A.append(row); b.append(0)
for C in CY:
    row=np.zeros(m+1); row[C]=1; A.append(row); b.append(1)
c=np.zeros(m+1); c[m]=-1
r=linprog(c,A_ub=np.array(A),b_ub=b,bounds=[(0,1)]*m+[(0,None)],method='highs')
print('H: %d vertices, %d arcs, %d simple cycles; LP optimum s* = %.12f'%(n,m,len(CY),r.x[m]))
p=[Fr(x).limit_denominator(1000) for x in r.x[:m]]
# exact verification for H
outd=[sum(p[i] for i,(u,_) in enumerate(D) if u==v) for v in range(n)]
cw=max(sum(p[i] for i in C) for C in CY)
print('H rational weights:',{D[i]:str(p[i]) for i in range(m) if p[i]})
print('H exact: min outdegree =',min(outd),' max simple-cycle weight =',cw,' all weights in [0,1]:',all(0<=x<=1 for x in p))
# scale so that the max cycle weight is < 1 while outdegrees stay > 1
lam=(min(outd)+cw)/(2*cw*min(outd))   # outdeg*lam > 1 > cw*lam when min(outd) > cw
lam=1/((min(outd)+cw)/2)
q=[x*lam for x in p]
assert all(x<=1 for x in q)
print('scaled by',lam,': min outdegree',min(sum(q[i] for i,(u,_) in enumerate(D) if u==v) for v in range(n)),' max cycle',max(sum(q[i] for i in C) for C in CY))
# gluing
G=[(u,v) for (u,v) in D]+[(n+v,n+u) for (u,v) in D]+[(n+x,x) for x in range(n)]
gw=q+q+[Fr(1)]*n
N=2*n
ind=[sum(gw[i] for i,(_,v) in enumerate(G) if v==x) for x in range(N)]
outg=[sum(gw[i] for i,(u,_) in enumerate(G) if u==x) for x in range(N)]
CG=cycles(N,G)
print('G: %d vertices, %d arcs, %d simple cycles'%(N,len(G),len(CG)))
print('G exact: min indegree =',min(ind),' min outdegree =',min(outg),' max simple-cycle weight =',max(sum(gw[i] for i in C) for C in CG))
print('G is simple loopless, no multi-arcs:',len(set(G))==len(G) and all(u!=v for u,v in G))
# control: the cycle enumerator on the complete digraph K_4^* (expected 20 cycles: 6 two-cycles + 8 three-cycles + 6 four-cycles)
print('control: simple cycles of K_4^* =',len(cycles(4,[(u,v) for u in range(4) for v in range(4) if u!=v])))
