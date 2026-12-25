# con_11b93c02 (directed path-cost arborescence) and con_c85d1aa0 (root-dependent spanning tree):
# brute-force both reductions from CNF on random small formulas (3 variables, up to 3 clauses, clauses up to 3 literals)
import itertools, random, networkx as nx
from networkx.algorithms.tree.mst import SpanningTreeIterator
random.seed(11)
def build(k,clauses):
    arcs=[]
    for i in range(k): arcs+= [('r',('t',i)),('r',('f',i)),(('t',i),('v',i)),(('f',i),('v',i))]
    for j,C in enumerate(clauses):
        for (i,s) in C: arcs.append((('v',i),('q',j)))
    def c(dest,a):  # destination-specific arc cost
        if dest[0]!='q': return 0
        C=dict(clauses[dest[1]]); u,w=a
        if w[0]=='v' and u[0] in 'tf' and w[1] in C:
            s=C[w[1]]; return int((u[0]=='f' and s) or (u[0]=='t' and not s))
        return 0
    return arcs,c
def unsat_min(k,clauses):
    return min(sum(not any(x[i]==s for i,s in C) for C in clauses) for x in itertools.product([False,True],repeat=k))
def orient(T,root):
    return list(nx.bfs_edges(T,root))
tested=0; trees=0; bad=0
for trial in range(120):
    k=random.randint(1,3); m=random.randint(1,3)
    clauses=[]
    for _ in range(m):
        vs=random.sample(range(k),random.randint(1,k)); clauses.append([(i,random.random()<0.5) for i in vs])
    arcs,c=build(k,clauses); fwd=set(arcs); M=m+1
    G=nx.Graph(); G.add_edges_from(arcs); V=list(G.nodes)
    best_dir=None; best_und=None
    for T in SpanningTreeIterator(G):
        trees+=1
        Tr=orient(T,'r'); isfwd=all(a in fwd for a in Tr)
        # directed objective (only for forward trees = arborescences of the DAG)
        parent={w:u for u,w in Tr}
        def path(v):
            P=[]
            while v!='r': P.append((parent[v],v)); v=parent[v]
            return P
        if isfwd:
            val=sum(c(v,a) for v in V if v!='r' for a in path(v))
            best_dir=val if best_dir is None else min(best_dir,val)
        # root-dependent undirected objective
        tot=0
        for root in V:
            for (u,w) in orient(T,root):
                if (u,w) in fwd: continue
                tot+= M if root=='r' else c(root,(w,u))
        best_und=tot if best_und is None else min(best_und,tot)
    um=unsat_min(k,clauses); tested+=1
    bad+= (best_dir!=um) or (best_und!=um)
print(f'{tested} random CNF instances, {trees} spanning trees enumerated: mismatches (directed or root-dependent optimum vs min #unsatisfied clauses) = {bad}')
# gate clauses: AND/OR/NOT truth tables
ok=all(((not z or a) and (not z or b) and (z or not a or not b))==(z==(a and b)) and ((z or not a) and (z or not b) and (not z or a or b))==(z==(a or b)) for z,a,b in itertools.product([0,1],repeat=3))
ok&=all(((not z or not a) and (z or a))==(z!=a) for z,a in itertools.product([0,1],repeat=2))
print('Tseitin gate clauses correct:',ok)
