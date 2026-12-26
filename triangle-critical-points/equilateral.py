"""Equilateral triangle, side 1: build the second Neumann eigenspace exactly from
plane waves invariant under the reflection group, then count non-vertex critical
points (interior and open edges) of u_theta = cos(theta) e1 + sin(theta) e2."""
import numpy as np, itertools
s3=np.sqrt(3)
V=np.array([[0,0],[1,0],[.5,s3/2]])
# translation lattice of the reflection group: 2*height normals
a1=np.array([0,s3]); a2=np.array([1.5,s3/2])
A=np.array([a1,a2]); B=2*np.pi*np.linalg.inv(A).T  # rows b1,b2, b_i.a_j=2pi delta
ks=[];
for m,n in itertools.product(range(-4,5),repeat=2):
    k=m*B[0]+n*B[1]; ks.append(k)
ks=np.array(ks); nrm=np.round((ks**2).sum(1),8)
lev=sorted(set(nrm))[1]; K=ks[nrm==lev]
K=np.array([k for k in K if (k[0]>1e-9) or (abs(k[0])<1e-9 and k[1]>0)])  # one of each +-k pair
print("mu =",lev,"=16pi^2/9?",np.isclose(lev,16*np.pi**2/9),"#k",len(K))
# reflections across the three side lines
def refl(p,q):
    d=(q-p)/np.linalg.norm(q-p); M=2*np.outer(d,d)-np.eye(2); return M,p-M@p
Rs=[refl(V[0],V[1]),refl(V[1],V[2]),refl(V[2],V[0])]
basis=lambda X:np.concatenate([np.cos(X@K.T),np.sin(X@K.T)],1)
rng=np.random.default_rng(0); X=rng.random((400,2))*2-0.5
rows=[basis(X@M.T+c)-basis(X) for M,c in Rs]
Mx=np.vstack(rows); _,sv,Vt=np.linalg.svd(Mx); null=Vt[sv.size-0:] if False else Vt[np.sum(sv>1e-9):]
print("invariant dim",null.shape[0], "smallest sv",sv[-3:])
def grad(c,P):
    ph=P@K.T; g=(-np.sin(ph)*c[:len(K)]+np.cos(ph)*c[len(K):])@K; return g
def hess(c,P):
    ph=P@K.T; w=(-np.cos(ph)*c[:len(K)]-np.sin(ph)*c[len(K):]); return np.einsum('nk,ki,kj->nij',w,K,K)
assert null.shape[0]==2
C=null  # 2 x 2|K|
T=np.array([[x,y] for x in np.linspace(0,1,40) for y in np.linspace(0,1,40)]); T=T[(T[:,1]<=s3*T[:,0])&(T[:,1]<=s3*(1-T[:,0]))]
for c in C:
    # Neumann check: normal derivative on the three sides
    for p,q in [(V[0],V[1]),(V[1],V[2]),(V[2],V[0])]:
        t=np.linspace(0.01,.99,50)[:,None]; P=p+t*(q-p); d=(q-p)/np.linalg.norm(q-p); n=np.array([d[1],-d[0]])
        assert np.abs(grad(c,P)@n).max()<1e-10
print("Neumann condition holds on all sides for both basis functions")
def inside(P,tol=-1e-12):
    l1=P[:,1]; l2=s3*(1-P[:,0])-P[:,1]; l3=s3*P[:,0]-P[:,1]; return np.min([l1,l2,l3],0)>=tol
def crit_points(c):
    # Newton from a grid; keep converged points in closed triangle away from vertices
    g=np.linspace(0,1,121); P=np.array([(x,y) for x in g for y in g*s3/2]); P=P[inside(P)]
    for _ in range(60):
        G=grad(c,P); H=hess(c,P)
        d=np.einsum('nij,nj->ni',np.linalg.pinv(H),G)
        P=P-np.clip(d,-.05,.05)
    G=np.linalg.norm(grad(c,P),axis=1); ok=(G<1e-9)&inside(P,-1e-9)
    P=P[ok]; P=P[np.min(np.linalg.norm(P[:,None]-V[None],axis=2),1)>1e-6]
    out=[]
    for p in P:
        if all(np.linalg.norm(p-q)>1e-6 for q in out): out.append(p)
    return out
worst=0; hist={}
for th in np.linspace(0,np.pi,721)[:-1]:
    c=np.cos(th)*C[0]+np.sin(th)*C[1]
    cp=crit_points(c); worst=max(worst,len(cp)); hist[len(cp)]=hist.get(len(cp),0)+1
    if len(cp)>1: print("VIOLATION",th,cp)
# vertex values for interpretation (Remark 6.5(ii))
print("non-vertex critical point counts over 720 directions:",hist,"max",worst)

def val(c,P):
    ph=P@K.T; return np.cos(ph)@c[:len(K)]+np.sin(ph)@c[len(K):]
# directions where u vanishes at a vertex (antisymmetric eigenfunctions)
for vi in range(3):
    a=val(C[0],V[vi:vi+1])[0]; b=val(C[1],V[vi:vi+1])[0]
    th=np.arctan2(-a,b)%np.pi; c=np.cos(th)*C[0]+np.sin(th)*C[1]
    cp=crit_points(c); vv=val(c,V)
    print(f"u vanishing at vertex {vi}: vertex values {np.round(vv/np.abs(vv).max(),6)}, non-vertex critical points {[tuple(np.round(p,6)) for p in cp]}, |grad|={[float(np.linalg.norm(grad(c,p[None]))) for p in cp]}")
# finer sweep near those directions
cnt={}
for th in np.linspace(0,np.pi,1441)[:-1]+np.pi/2880:
    c=np.cos(th)*C[0]+np.sin(th)*C[1]; n=len(crit_points(c)); cnt[n]=cnt.get(n,0)+1
print("fine sweep (1440 further directions, offset half a step):",cnt)
