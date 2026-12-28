"""Subdivision transfer (record prb_0ecb1239): network (G,c) -> subdivided graph with vertex weights W_u = 1 (original), W_{m_e} = c_e.
(1) exact identity P_W^2(u,v) = Q_c(u,v) = (I+P_c)/2 on original vertices (checked to machine precision on random networks);
(2) ratio t_mix(lazy lifted chain; 1/4) / t_mix(Q_c; 1/4), worst-start TV, on random networks incl. conductances spread over 1e-4..1e4,
    paths, cycles, barbells, binary trees with skewed conductances. The record reports universal constants c0 <= ratio <= C0."""
import numpy as np, networkx as nx
rng=np.random.default_rng(2)
def tmix(P,eps=0.25,tmax=10**9):
    n=P.shape[0]; w,V=np.linalg.eig(P.T); pi=np.real(V[:,np.argmin(abs(w-1))]); pi=pi/pi.sum()
    M=np.eye(n); t=0
    # doubling then bisection on t
    def d(t): Pt=np.linalg.matrix_power(P,t); return 0.5*np.abs(Pt-pi).sum(1).max()
    hi=1
    while d(hi)>eps:
        hi*=2
        if hi>tmax: return np.inf
    lo=hi//2
    while hi-lo>1:
        mid=(lo+hi)//2
        if d(mid)>eps: lo=mid
        else: hi=mid
    return hi
def build(G,c):
    nodes=list(G.nodes()); idx={u:i for i,u in enumerate(nodes)}; n=len(nodes); E=list(G.edges())
    # Q_c
    C=np.zeros((n,n))
    for (u,v),ce in zip(E,c): C[idx[u],idx[v]]+=ce; C[idx[v],idx[u]]+=ce
    Pc=C/C.sum(1,keepdims=True); Q=(np.eye(n)+Pc)/2
    # lifted
    N=n+len(E); A=np.zeros((N,N)); W=np.concatenate([np.ones(n),c])
    for k,(u,v) in enumerate(E):
        m=n+k; A[idx[u],m]=A[m,idx[u]]=1; A[idx[v],m]=A[m,idx[v]]=1
    PW=A*W[None,:]; PW/=PW.sum(1,keepdims=True)
    return Q,PW,n
worst=(np.inf,0); errs=0
fams=[]
for _ in range(12):
    G=nx.connected_watts_strogatz_graph(14,4,0.3,seed=int(rng.integers(1e9))); fams.append(("WS14",G))
fams+= [("path20",nx.path_graph(20)),("cycle21",nx.cycle_graph(21)),("barbell6",nx.barbell_graph(6,3)),("tree31",nx.balanced_tree(2,4)),("grid5",nx.grid_2d_graph(5,5))]
for name,G in fams:
    for spread in (0,1,2,4):
        c=10**rng.uniform(-spread,spread,G.number_of_edges())
        Q,PW,n=build(G,c)
        errs=max(errs,np.abs((PW@PW)[:n,:n]-Q).max())
        lazy=(np.eye(PW.shape[0])+PW)/2
        r=tmix(lazy)/tmix(Q)
        worst=(min(worst[0],r),max(worst[1],r))
        print(f"{name:9s} spread 1e+-{spread}: t_mix(Q_c)={tmix(Q):9.0f}  t_mix(lifted lazy)={tmix(lazy):10.0f}  ratio={r:.3f}")
print(f"max |P_W^2 - Q_c| on original block: {errs:.2e};  ratio range over all {len(fams)*4} networks: [{worst[0]:.3f}, {worst[1]:.3f}]")
