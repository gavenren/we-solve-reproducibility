"""Independent SAT check of the 52-vertex counterexample to Jaeger's Petersen coloring conjecture
(Goedgebeur, Jooken, Macajova, Mattiolo, Mazzuoccolo, Ulyanov, arXiv:2608.10028, Section 3).
The graph is rebuilt from the paper's verbal construction: W = Petersen minus two adjacent vertices,
F = Wtop + Wbot + one subdivision vertex (17 vertices, 5 dangling edges), G = three copies of F
joined cyclically (blue of F_i to red of F_{i+1}) plus a central vertex."""
import itertools, networkx as nx
from pysat.solvers import Cadical153
from pysat.card import CardEnc
P=nx.petersen_graph(); PE=[tuple(sorted(e)) for e in P.edges()]
def W(tag):
    # Petersen minus u=0, v=1 (adjacent); dangling: i1,o1 at u's other nbrs, i2,o2 at v's other nbrs
    g=nx.relabel_nodes(P.subgraph([x for x in P if x not in (0,1)]).copy(), lambda x:(tag,x))
    a=[x for x in P[0] if x!=1]; b=[x for x in P[1] if x!=0]
    return g, {'i1':(tag,a[0]),'o1':(tag,a[1]),'i2':(tag,b[0]),'o2':(tag,b[1])}
def F(tag):
    gt,t=W(tag+'t'); gb,b=W(tag+'b'); g=nx.union(gt,gb); s=(tag,'s')
    g.add_edge(t['o2'],b['i1'])                  # e_L
    g.add_edge(t['o1'],s); g.add_edge(s,b['i2']) # subdivided connection, e at s
    return g, {'r1':t['i1'],'r2':b['o2'],'b1':t['i2'],'b2':b['o1'],'e':s}
def G(cross):
    g=nx.Graph(); D=[]
    for i in range(3):
        h,d=F(f'F{i}'); g=nx.union(g,h); D.append(d)
    for i in range(3):
        j=(i+1)%3
        if cross: g.add_edge(D[i]['b1'],D[j]['r2']); g.add_edge(D[i]['b2'],D[j]['r1'])
        else:     g.add_edge(D[i]['b1'],D[j]['r1']); g.add_edge(D[i]['b2'],D[j]['r2'])
        g.add_edge(D[i]['e'],'v')
    return g
def petersen_colorable(g):
    E=[tuple(e) for e in g.edges()]; idx={}
    var=lambda i,k: i*len(PE)+k+1
    cl=[]; top=len(E)*len(PE)
    for i in range(len(E)):
        enc=CardEnc.equals([var(i,k) for k in range(len(PE))],1,top_id=top); top=max(top,enc.nv); cl+=enc.clauses
    adj=lambda f,h: f!=h and len(set(f)&set(h))==1
    inc={x:[i for i,e in enumerate(E) if x in e] for x in g}
    for x,es in inc.items():
        for i,j in itertools.combinations(es,2):
            for k,f in enumerate(PE):
                for l,h in enumerate(PE):
                    if not adj(f,h): cl.append([-var(i,k),-var(j,l)])
    with Cadical153(bootstrap_with=cl) as s: return s.solve()
# sanity checks: Petersen graph itself and 3-edge-colourable cubic graphs must be colourable
print("sanity: Petersen graph colourable:", petersen_colorable(P))
print("sanity: K4 colourable:", petersen_colorable(nx.complete_graph(4)))
print("sanity: 3-cube colourable:", petersen_colorable(nx.hypercube_graph(3)))
for cross in (False,True):
    g=G(cross)
    print(f"pairing={'crossed' if cross else 'straight'}: n={g.number_of_nodes()} m={g.number_of_edges()} cubic={set(dict(g.degree()).values())=={3}} "
          f"bridges={len(list(nx.bridges(g)))} edge-connectivity={nx.edge_connectivity(g)} girth={nx.girth(g)} -> Petersen colourable: {petersen_colorable(g)}")
