"""Type A generalized cluster complexes Delta^m(A_n) = complexes of m-allowable dissections of the (m(n+1)+2)-gon
(m-diagonals: split the polygon into two parts dissectable into (m+2)-gons, i.e. j-i == 1 mod m; faces: pairwise noncrossing sets).
Checks (over Q): vertex count m*n(n+1)/2 + n; pure of dim n-1; Cohen-Macaulay via vanishing reduced homology of all links below top;
(m+1)-CM in Baclawski's sense (every deletion of < m+1 vertices is CM of the same dimension); sharpness: some deletion of m+1 vertices is not.
Athanasiadis-Tzanaki (math/0606018) prove (m+1)-CM for all finite root systems."""
import itertools, numpy as np, sys
from fractions import Fraction
def diagonals(N,m):
    D=[]
    for i in range(N):
        for j in range(i+2,N):
            if i==0 and j==N-1: continue
            if (j-i)%m==1%m and (j-i)>=2: D.append((i,j))
    return D
def cross(a,b):
    (i,j),(k,l)=a,b
    if len({i,j,k,l})<4: return False
    return (i<k<j)!=(i<l<j)
def faces_all(D,n):
    F=[()]
    idx=range(len(D))
    out=[[()]]
    cur=[()]
    for d in range(1,n+1):
        nxt=[]
        for f in cur:
            start=f[-1]+1 if f else 0
            for v in range(start,len(D)):
                if all(not cross(D[v],D[u]) for u in f): nxt.append(f+(v,))
        out.append(nxt); cur=nxt
    return out
def rank_mod_p(M,p=1000003):
    M=M.copy()%p; r=0; rows,cols=M.shape
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i,c]: piv=i;break
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]; inv=pow(int(M[r,c]),p-2,p); M[r]=(M[r]*inv)%p
        for i in range(rows):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%p
        r+=1
        if r==rows: break
    return r
def reduced_betti(facets_by_dim):
    # facets_by_dim: list of lists of sorted tuples, index k = faces with k vertices (k>=1); include empty face
    dims=len(facets_by_dim)
    ranks=[]; nk=[len(facets_by_dim[k]) for k in range(dims)]
    bd=[0]*dims
    for k in range(1,dims):
        lower={f:i for i,f in enumerate(facets_by_dim[k-1])}
        if nk[k]==0 or nk[k-1]==0: bd[k]=0; continue
        M=np.zeros((nk[k-1],nk[k]),dtype=np.int64)
        for j,f in enumerate(facets_by_dim[k]):
            for t in range(len(f)):
                M[lower[f[:t]+f[t+1:]],j]=(-1)**t
        bd[k]=rank_mod_p(M)
    # reduced betti in degree k-1 (faces with k vertices): nk[k]-bd[k]-bd[k+1]
    return [nk[k]-bd[k]-(bd[k+1] if k+1<dims else 0) for k in range(dims)]
def complex_from(allf,keep):
    return [[f for f in layer if all(v in keep for v in f)] for layer in allf]
def is_CM(layers,dim_top):
    # layers[k]: faces with k vertices; CM iff for every face F, link has reduced homology only in top degree
    allfaces=[f for layer in layers for f in layer]
    top=max(k for k in range(len(layers)) if layers[k])
    if top!=dim_top: return False
    S=set(allfaces)
    for F in allfaces:
        Fs=set(F)
        lk=[[] for _ in range(top-len(F)+1)]
        for G in allfaces:
            if Fs.issubset(G):
                rest=tuple(sorted(set(G)-Fs)); lk[len(rest)].append(rest)
        b=reduced_betti(lk)
        if any(b[k] for k in range(len(b)-1)): return False
        # purity: every maximal face of link has top size
    return True
for n,m in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(4,1)]:
    N=m*(n+1)+2; D=diagonals(N,m); allf=faces_all(D,n)
    V=len(D); assert V==m*n*(n+1)//2+n,(n,m,V)
    full=set(range(V))
    ok=all(is_CM(complex_from(allf,full-set(A)),n) for r in range(m+1) for A in itertools.combinations(range(V),r))
    sharp=any(not is_CM(complex_from(allf,full-set(A)),n) for A in itertools.combinations(range(V),m+1))
    print(f"A_{n}, m={m}: {V} vertices, {len(allf[n])} facets; (m+1)-CM: {ok}; some (m+1)-deletion not CM (sharp): {sharp}",flush=True)
# rank-two graph claims (record): Delta^m(A_2) is (m+1)-regular with vertex connectivity m+1
import networkx as nx
for m in range(1,7):
    N=3*m+2; D=diagonals(N,m); G=nx.Graph(); G.add_nodes_from(range(len(D)))
    G.add_edges_from((a,b) for a in range(len(D)) for b in range(a+1,len(D)) if not cross(D[a],D[b]))
    degs=set(dict(G.degree()).values())
    print(f"Delta^{m}(A_2): {G.number_of_nodes()} vertices, degrees {degs}, vertex connectivity {nx.node_connectivity(G)}")
