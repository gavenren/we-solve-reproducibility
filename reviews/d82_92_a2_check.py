"""Numerical checks for ECON-D82-92-A2 (type-grid LP with a two-sided continuum profit certificate)."""
import numpy as np, math
from scipy.optimize import linprog
rng=np.random.default_rng(7)
# ---- 1. transport lemma (3) on random menus ----
viol=0;tests=0
for trial in range(20000):
    d=rng.integers(1,4); n=rng.integers(1,8)
    qs=np.vstack([np.zeros(d),rng.random((n,d))])          # Q=[0,1]^d, contains 0
    cost=lambda q: 0.5*np.sum(q**2,axis=-1)                  # C convex, C(0)=0, C>=0
    ts=np.concatenate([[0.0],rng.uniform(-1,2,n)])
    x=rng.random(d); y=np.clip(x+rng.normal(0,0.2,d),0,1)
    va=x@qs.T-ts; a=int(np.argmax(va))
    P=np.sqrt(d)*np.sqrt(d)  # H*R with H=R=sqrt(d)
    A=np.sqrt(d)
    pi=ts-cost(qs)
    if pi[a]>P: continue
    eta=rng.uniform(0.01,1)
    teta=ts-eta*pi
    vb=y@qs.T-teta; best=vb.max()
    for b in np.where(vb>=best-1e-12)[0]:
        lhs=teta[b]-cost(qs[b]); rhs=pi[a]-eta*P-(1-eta)*A*np.linalg.norm(y-x)/eta
        tests+=1
        if lhs<rhs-1e-9: viol+=1
print("transport lemma (3): random menus/types/eta, all maximizers b:",tests,"tests, violations",viol)
# ---- 2. LP on a 2-d instance: Theta=Q=[0,1]^2, uniform f, C(q)=max(0.3(q1+q2), q1+q2-1) ----
def solve(m):
    h=math.sqrt(2)/m  # cell diameter
    xs=[((i+.5)/m,(j+.5)/m) for i in range(m) for j in range(m)]; N=len(xs); p=1/N
    # variables q1_i,q2_i,u_i,c_i  (4N)
    nv=4*N; c=np.zeros(nv)
    for i,(a,b) in enumerate(xs):
        c[4*i]=-p*a; c[4*i+1]=-p*b; c[4*i+2]=p; c[4*i+3]=p
    rows=[];rhs=[]
    for i in range(N):
        for j in range(N):
            if i==j: continue
            r=np.zeros(nv); r[4*j+2]=1; r[4*i+2]=-1
            r[4*j]=xs[i][0]-xs[j][0]; r[4*j+1]=xs[i][1]-xs[j][1]
            rows.append(r);rhs.append(0)
        r=np.zeros(nv); r[4*i]=.3;r[4*i+1]=.3;r[4*i+3]=-1; rows.append(r);rhs.append(0)
        r=np.zeros(nv); r[4*i]=1;r[4*i+1]=1;r[4*i+3]=-1; rows.append(r);rhs.append(1)
    R=math.sqrt(2);D=math.sqrt(2)
    bounds=[(0,1),(0,1),(0,R*D),(None,None)]*N
    res=linprog(c,A_ub=np.array(rows),b_ub=np.array(rhs),bounds=bounds,method='highs')
    z=res.x.reshape(N,4); F=-res.fun
    return xs,z,F,h
def C(q): return np.maximum(0.3*q.sum(-1),q.sum(-1)-1)
H=math.sqrt(2);R=math.sqrt(2);P=H*R;A=math.sqrt(2)
g=np.linspace(0,1,401); TT=np.array([(a,b) for a in g for b in g])
out=[]
for m in [3,5,8,12]:
    xs,z,F,h=solve(m)
    qs=np.vstack([[0,0],z[:,:2]]); ts=np.concatenate([[0],[xs[i][0]*z[i,0]+xs[i][1]*z[i,1]-z[i,2] for i in range(len(xs))]])
    pi=ts-C(qs)
    for eta in [math.sqrt(A*h/P), 0.05]:
        teta=ts-eta*pi
        choice=np.argmax(TT@qs.T-teta,axis=1)
        prof=np.mean(teta[choice]-C(qs[choice]))
        E=eta*P+(1-eta)*A*h/eta
        out.append((m,eta,F,prof,E))
        assert prof>=F-E-1e-9
print("m (grid side), eta, finite value V_h, continuum profit of transformed menu (401^2 type grid), E(h,eta):")
for m,eta,F,prof,E in out: print(f"  m={m:2d} eta={eta:.3f}  V_h={F:.5f}  Pi_out={prof:.5f}  F-E={F-E:.5f}")
Vh={m:F for m,eta,F,prof,E in out}
print("two-sided bound consistency: all |V_h(m)-V_h(m')| <= E(m)+E(m') (optimal eta):",
      all(abs(Vh[m]-Vh[k])<=2*math.sqrt(P*A*math.sqrt(2)/m)+2*math.sqrt(P*A*math.sqrt(2)/k) for m in Vh for k in Vh))
print("largest transformed-menu profit seen (type-grid evaluation, illustrative only):",max(o[3] for o in out))
