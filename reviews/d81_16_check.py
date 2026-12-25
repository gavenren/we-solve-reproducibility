"""Numerical checks for ECON-D81-16-A3 (finite experiments separating beliefs, preferences, ambiguity)."""
import numpy as np, itertools
from scipy.optimize import linprog
rng=np.random.default_rng(1)
# --- Theorem 1: log-odds identity D vec(W) = ell, and Theorem 2's identifying design
mx=0;rec=0
for _ in range(300):
    m=rng.integers(1,5); r=rng.integers(1,5); lam=rng.uniform(.2,5)
    p=rng.dirichlet(np.ones(m)); 
    if m>1 and rng.random()<.3: p[rng.integers(m)]=0; p/=p.sum()
    u=np.r_[0,np.sort(rng.uniform(0,1,r-1)),1]; W=np.outer(p,u[1:])
    menus=[rng.integers(0,r+1,(rng.integers(2,5),m)) for _ in range(3)]
    for A in menus:
        V=(p[None,:]*u[A]).sum(1); pi=np.exp(lam*V); pi/=pi.sum()
        for a in range(1,len(A)):
            D=np.zeros((m,r))
            for s in range(m):
                if A[a,s]>0: D[s,A[a,s]-1]+=1
                if A[0,s]>0: D[s,A[0,s]-1]-=1
            mx=max(mx,abs(np.log(pi[a]/pi[0])/lam-(D*W).sum()))
    # identifying design: bets c_r on state s<m, sure c_j j<r, against sure c_0, one menu
    acts=[np.where(np.arange(m)==s,r,0) for s in range(m-1)]+[np.full(m,j) for j in range(1,r)]
    A=np.array([np.zeros(m,int)]+acts) if acts else np.zeros((1,m),int)
    V=(p[None,:]*u[A]).sum(1); pi=np.exp(lam*V); pi/=pi.sum(); ell=np.log(pi[1:]/pi[0])/lam
    ph=np.r_[ell[:m-1],1-ell[:m-1].sum()]; uh=np.r_[0,ell[m-1:],1]
    assert len(ell)==m+r-2
    rec=max(rec,abs(ph-p).max(),abs(uh-u).max())
print(f"Thm1 log-odds identity max err {mx:.1e} (300 random models, zero priors included); Thm2 design with m+r-2 log odds recovers (p,u), max err {rec:.1e}")
# worked examples
roots=np.roots([1,-1,3/16]); print("example: pu=3/16, p+u=1 ->",sorted(roots))
ps=np.linspace(0.001,1,1000); ok=[(1-1/(2*q)) for q in ps]; feas=ps[[0<x<1 for x in ok]]
print(f"nonattained example: feasible p in ({feas.min():.3f}, {feas.max():.3f}]  (claimed (1/2,1])")
# --- Theorems 3,4 and Proposition: maxmin with m=3
def lp(c,Aub,bub,Aeq,beq,n,sense=1):
    res=linprog(sense*np.asarray(c),A_ub=Aub if len(Aub) else None,b_ub=bub if len(bub) else None,A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*n,method='highs')
    return res
def Hcons(ds,vs,m):
    return -np.array(ds),-np.array(vs),np.ones((1,m)),np.array([1.])
viol=0;att=0;jointbad=0;vbad=0;trials=0
for t in range(400):
    m=3; J=rng.integers(1,4)
    Kpts=rng.dirichlet(np.ones(m),size=rng.integers(1,5))
    ulev=np.r_[0,np.sort(rng.uniform(0,1,2)),1]
    ds=[ulev[rng.integers(0,4,m)] for _ in range(J)]
    vs=[(Kpts@d).min() for d in ds]
    Aub,bub,Aeq,beq=Hcons(ds,vs,m)
    h=rng.uniform(0,1,m)
    lo=lp(h,Aub,bub,Aeq,beq,m).fun
    facemax=[];fpts=[]
    for d,v in zip(ds,vs):
        res=lp(h,Aub,bub,np.vstack([Aeq,d]),np.r_[beq,v],m,-1); facemax.append(-res.fun); fpts.append(res.x)
    hi=min(facemax)
    true=(Kpts@h).min()
    viol+= not(lo-1e-7<=true<=hi+1e-7)
    # upper construction: hull of face maximizers is compatible and attains hi
    F=np.array(fpts); assert all(abs((F@d).min()-v)<1e-7 for d,v in zip(ds,vs))
    att=max(att,abs((F@h).min()-hi))
    # random compatible K: points in faces + points in H: lower value in [lo,hi]
    for _ in range(5):
        pts=[]
        for d,v in zip(ds,vs):
            c=rng.normal(size=m); pts.append(lp(c,Aub,bub,np.vstack([Aeq,d]),np.r_[beq,v],m).x)
        for _ in range(2): pts.append(lp(rng.normal(size=m),Aub,bub,Aeq,beq,m).x)
        P=np.array(pts); val=(P@h).min(); viol+= not(lo-1e-7<=val<=hi+1e-7)
    # joint system with L=2: (w1,w2) from true K must be feasible; witness hull of a feasible point reproduces it
    hs=[h,rng.uniform(0,1,m)]; wtrue=[(Kpts@hh).min() for hh in hs]
    nv=(J+2)*m
    def joint(w):
        A=[];b=[];E=[];e=[]
        blocks=list(range(J+2))
        for k in blocks:
            for d,v in zip(ds,vs):
                row=np.zeros(nv); row[k*m:(k+1)*m]=-d; A.append(row); b.append(-v)
            for l,hh in enumerate(hs):
                row=np.zeros(nv); row[k*m:(k+1)*m]=-hh; A.append(row); b.append(-w[l])
            row=np.zeros(nv); row[k*m:(k+1)*m]=1; E.append(row); e.append(1)
        for j,(d,v) in enumerate(zip(ds,vs)):
            row=np.zeros(nv); row[j*m:(j+1)*m]=d; E.append(row); e.append(v)
        for l,hh in enumerate(hs):
            row=np.zeros(nv); row[(J+l)*m:(J+l+1)*m]=hh; E.append(row); e.append(w[l])
        return linprog(np.zeros(nv),A_ub=np.array(A),b_ub=np.array(b),A_eq=np.array(E),b_eq=np.array(e),bounds=[(0,None)]*nv,method='highs')
    res=joint(wtrue); jointbad+= res.status!=0
    if res.status==0:
        P=res.x.reshape(-1,m)
        jointbad+= any(abs((P@d).min()-v)>1e-6 for d,v in zip(ds,vs)) or any(abs((P@hh).min()-w)>1e-6 for hh,w in zip(hs,wtrue))
    # Proposition: vertex criterion
    cons=[(np.eye(m)[s],0.) for s in range(m)]+list(zip(ds,vs))
    verts=[]
    for (a1,b1),(a2,b2) in itertools.combinations(cons,2):
        M=np.vstack([a1,a2,np.ones(m)])
        if abs(np.linalg.det(M))<1e-10: continue
        x=np.linalg.solve(M,[b1,b2,1])
        if (x>=-1e-9).all() and all(x@d>=v-1e-9 for d,v in zip(ds,vs)): 
            if not any(np.allclose(x,y,atol=1e-8) for y in verts): verts.append(x)
    def singleton_face(vx):
        for d,v in zip(ds,vs):
            if abs(vx@d-v)>1e-8: continue
            E2=np.vstack([Aeq,d]); e2=np.r_[beq,v]
            if all(abs(lp(c,Aub,bub,E2,e2,m).fun-lp(c,Aub,bub,E2,e2,m,-1).fun*-1)<1e-8 for c in np.eye(m)): return True
        return False
    forced=all(singleton_face(vx) for vx in verts)
    if not forced:
        trials+=1
        vx=[vx for vx in verts if not singleton_face(vx)][0]
        pts=[]
        for d,v in zip(ds,vs):
            E2=np.vstack([Aeq,d]); e2=np.r_[beq,v]
            best=None
            for c in list(np.eye(m))+list(-np.eye(m)):
                x=lp(c,Aub,bub,E2,e2,m).x
                if np.abs(x-vx).max()>1e-6: best=x;break
            if best is None: vbad+=1; break
            pts.append(best)
        else:
            P=np.array(pts)
            # hull omits vx: vx not a convex combination of P (LP feasibility)
            r2=linprog(np.zeros(len(P)),A_eq=np.vstack([P.T,np.ones(len(P))]),b_eq=np.r_[vx,1],bounds=[(0,None)]*len(P),method='highs')
            vbad+= r2.status==0 or any(abs((P@d).min()-v)>1e-7 for d,v in zip(ds,vs))
print(f"Thm4 interval: {viol} violations in 400 instances x 6 compatible sets; upper endpoint attained by face-maximizer hull, max err {att:.1e}")
print(f"Thm4 joint system (L=2): {jointbad} failures (true values feasible; witness hull reproduces observations and policy values)")
print(f"Prop (vertex criterion): {trials} non-identified instances, alternative compatible hull omitting the unforced vertex built in all but {vbad}")
