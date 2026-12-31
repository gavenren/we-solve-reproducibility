# Independent re-check of the 14-vertex example with networkx.simple_cycles (no shared code with find_and_verify.py).
from fractions import Fraction as Fr
import networkx as nx
w={(0,2):'1/4',(0,5):'4/5',(1,2):'1/4',(1,5):'4/5',(2,4):'1/4',(2,5):'11/20',(2,6):'1/4',(3,2):'1/4',(3,5):'4/5',(4,2):'3/4',(4,5):'3/10',(5,0):'1/5',(5,1):'1/5',(5,2):'9/20',(5,3):'1/5',(6,2):'3/4',(6,5):'3/10'}
lam=Fr(40,41)
G=nx.DiGraph()
for (u,v),x in w.items():
    G.add_edge(u,v,p=Fr(x)*lam); G.add_edge(7+v,7+u,p=Fr(x)*lam)
for x in range(7): G.add_edge(7+x,x,p=Fr(1))
print('vertices',G.number_of_nodes(),'arcs (positive weight)',G.number_of_edges())
print('min out',min(sum(d['p'] for _,_,d in G.out_edges(v,data=True)) for v in G),'min in',min(sum(d['p'] for _,_,d in G.in_edges(v,data=True)) for v in G))
cs=list(nx.simple_cycles(G)); ws=[sum(G[c[i]][c[(i+1)%len(c)]]['p'] for i in range(len(c))) for c in cs]
print('simple cycles',len(cs),'max weight',max(ws),'weights attained',sorted(set(ws))[-3:])
print('all arc weights in [0,1]:',all(0<=d['p']<=1 for *_,d in G.edges(data=True)))
print('strongly connected:',nx.is_strongly_connected(G))
for u,v in sorted(G.edges()): print(u,v,G[u][v]['p'])
