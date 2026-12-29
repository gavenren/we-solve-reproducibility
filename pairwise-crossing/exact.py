"""Exact T(P) (largest pairwise-crossing family of segments) for random point sets and for convex position,
via maximum clique in the crossing graph (networkx). Sanity data only: T(P) <= floor(n/2), = floor(n/2) in convex position."""
import random, itertools, networkx as nx
def cross(p,q,r,s):
    o=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return o(p,q,r)*o(p,q,s)<0 and o(r,s,p)*o(r,s,q)<0
def T(P):
    E=list(itertools.combinations(range(len(P)),2)); G=nx.Graph(); G.add_nodes_from(range(len(E)))
    for i,j in itertools.combinations(range(len(E)),2):
        (a,b),(c,d)=E[i],E[j]
        if len({a,b,c,d})==4 and cross(P[a],P[b],P[c],P[d]): G.add_edge(i,j)
    return max(len(c) for c in nx.find_cliques(G))
import math
random.seed(0)
for n in range(6,15,2):
    conv=[(math.cos(2*math.pi*i/n),math.sin(2*math.pi*i/n)) for i in range(n)]
    vals=[T([(random.random(),random.random()) for _ in range(n)]) for _ in range(30)]
    print(f"n={n}: convex position T={T(conv)}; 30 uniform random sets: min T={min(vals)}, max T={max(vals)} (floor(n/2)={n//2})",flush=True)
