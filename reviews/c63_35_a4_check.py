"""Numerical checks for ECON-C63-35-A4 (stationary error certificates, endogenous capital price)."""
import random, math
from fractions import Fraction as Fr
random.seed(3)
def W1(atoms1,atoms2):
    # W1 on the line = integral |F1-F2|; atoms: list of (x,w)
    pts=sorted(set([x for x,_ in atoms1]+[x for x,_ in atoms2]))
    F1=F2=0;tot=0
    for i,x in enumerate(pts[:-1]):
        F1+=sum(w for y,w in atoms1 if y==x);F2+=sum(w for y,w in atoms2 if y==x)
        tot+=abs(F1-F2)*(pts[i+1]-x)
    return tot
Y={'-':1,'0':8,'+':14}
def bR(s,a,R): return min(1,max(0,(Y[s]+R*a-8)/3))
def Psi(r,L,u,nmax=400): return min(r**n+u*sum((r*L)**j for j in range(n)) for n in range(nmax))
# ---- 0. household optimum by brute force ----
bad=0
for R in [5,5.3,5.5,6]:
  for s in '-0+':
    for a in [0,0.1,0.37,0.5,0.6,1]:
      grid=[k/20000 for k in range(20001) if k/20000<Y[s]+R*a]
      best=max(grid,key=lambda b: math.log(Y[s]+R*a-b)+0.5*math.log(4+b))
      if abs(best-bR(s,a,R))>1e-4: bad+=1
print("closed-form policy (5)-(6) vs brute-force maximization on 72 (R,s,a) cases: failures",bad)
# ---- 1. certificate (15) on random admissible candidates ----
viol=0;cnt=0
for trial in range(3000):
    r=random.choice([0.2,0.4,6/11,0.7,0.9]);p=1-r
    m=random.randint(1,6); xs=[random.random() for _ in range(m)]
    if random.random()<0.5: xs+= [0.0,1.0]
    ws=[random.random() for _ in xs]; Z=sum(ws); nu=[(x,w/Z) for x,w in zip(xs,ws)]
    K=sum(x*w for x,w in nu); R=6-K; L=R/3
    pert=random.choice([0,1e-3,1e-2,0.1])
    pol={s:{x:min(1,max(0,bR(s,x,R)+random.uniform(-pert,pert))) for x in xs} for s in '-0+'}
    eta=max(abs(pol[s][x]-bR(s,x,R)) for s in '-0+' for x in xs)
    pr={'-':p/2,'0':r,'+':p/2}
    nuP=[(pol[s][x],w*pr[s]) for x,w in nu for s in '-0+']
    rho=W1(nu,nuP); lam=[(0.0,.5),(1.0,.5)]
    w=W1(nu,lam); cert=Psi(r,L,eta+rho); cnt+=1
    if w>cert+1e-12: viol+=1
    # also (18)
    if (0.5-K)>0 and (0.5-K)>(eta+rho)/p+1e-12: viol+=1
print("Theorem 2 certificate W1(nu,lambda) <= Psi_{r,L_nu}(eta+rho), and (18), on",cnt,"random candidates: violations",viol)
# ---- 2. sharp family ----
def Phi(r,L,e):
    tot=0;u=0;j=0;p=1-r
    while True:
        uj=min(1,e*(L**j-1)/(L-1))
        if uj>=1: return tot+p*r**j/(1-r)
        tot+=p*r**j*uj; j+=1
def Phi20(r,L,e):
    p=1-r; N=math.ceil(math.log(1+(L-1)/e)/math.log(L))
    return p*e/(L-1)*sum((r*L)**j for j in range(N))-e/(L-1)*(1-r**N)+r**N
print("formula (20) vs direct sum, max abs diff:",max(abs(Phi(r,L,e)-Phi20(r,L,e)) for r in [0.3,6/11,0.8] for L in [11/6,1.7,2] for e in [1e-1,1e-3,1e-6]))
def Ke(r,e):
    lo,hi=0.5,1.0
    for _ in range(200):
        mid=(lo+hi)/2
        if mid<0.5+0.5*Phi(r,2-mid/3,e): lo=mid
        else: hi=mid
    return (lo+hi)/2
Ls=11/6
for r in [0.4,6/11,0.8]:
    alpha=-math.log(r)/math.log(Ls); rows=[]
    for e in [1e-3,1e-5,1e-7,1e-9]:
        K=Ke(r,e); D=K-0.5; L=(6-K)/3
        # invariance & residual check of the candidate
        p=1-r; atoms=[];j=0
        while True:
            uj=min(1,e*(L**j-1)/(L-1))
            if uj>=1: break
            atoms.append((uj,p/2*r**j)); j+=1
        massat1=0.5+p/2*r**j/(1-r)
        mean=sum(x*w for x,w in atoms)+massat1
        rows.append((e,D,D/(0.5*Phi(r,Ls,e)),abs(mean-K)))
    if r<6/11: ref=lambda e: r/(1-r*Ls)*e/2
    elif abs(r-6/11)<1e-12: ref=lambda e: r/math.log(Ls)*e*math.log(1/e)/2
    else: ref=lambda e: e**alpha
    print(f"r={r:.4f}: e, Delta_e, Delta_e/(Phi*/2), |mean-K_e|, Delta_e/reference-rate")
    for e,D,ratio,err in rows: print(f"   {e:.0e} {D:.3e} {ratio:.6f} {err:.1e} {D/ref(e):.4f}")
# ---- 3. exact-household variant: rho_e between r p e/2 and r e ----
r=0.7;p=0.3;e=1e-4;K=Ke(r,e);L=(6-K)/3
atoms=[];j=0
while True:
    uj=min(1,e*(L**j-1)/(L-1))
    if uj>=1: break
    atoms.append((uj,p/2*r**j)); j+=1
atoms.append((1.0,0.5+p/2*r**j/(1-r)))
rho=r*sum(w*(min(1,L*x+e)-min(1,L*x)) for x,w in atoms)
print("exact-household variant, r=0.7, e=1e-4: rho_e/e =",rho/e," bounds [rp/2, r] = [",r*p/2,",",r,"]")
