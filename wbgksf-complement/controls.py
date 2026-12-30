# Negative/positive controls for the detectors in check.py, run on small graphs with known answers.
import re
src=open('check.py').read()
defs=src[src.index('FULL=(1<<n)-1'):src.index("H=comp(adj)")]+src[src.index('def even_pairs'):src.index("print('even pairs of H:'")]+src[src.index('def bk'):src.index('cl=[]; bk')]+src[src.index('def two_joins'):src.index("print('2-joins of W:'")]
import itertools
def graph(N,edges):
    g={'n':N,'names':[str(i) for i in range(N)],'adj':[0]*N}
    for a,b in edges: g['adj'][a]|=1<<b; g['adj'][b]|=1<<a
    return g
def run(N,edges):
    ns={'itertools':itertools,'n':N,'names':[str(i) for i in range(N)]}
    exec(defs,ns); adj=[0]*N
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    return ns,adj
cyc=lambda N:[(i,(i+1)%N) for i in range(N)]
for N in (5,6,7,8):
    ns,adj=run(N,cyc(N)); print('C%d: odd hole %s | even pairs %s | 2-joins %s'%(N,ns['has_odd_hole'](adj),ns['even_pairs'](adj),ns['two_joins'](adj,2)))
ns,adj=run(5,[(0,1),(1,2),(2,0),(2,3),(3,4),(4,2)])   # bowtie: clique cutset {2}
cl=[]; 
ns['cl']=cl
def bk(R,P,X,g):
    cl.append(R)
    while P:
        v=(P&-P).bit_length()-1; P&=P-1; bk(R|1<<v,P&g[v],X&g[v],g)
bk(0,(1<<5)-1,0,adj)
print('bowtie clique cutsets:',[c for c in cl if c and not ns['connected'](((1<<5)-1)&~c,adj)])
